#!/usr/bin/env bash
# Auditoria do split do ClientHello (roda DENTRO do container cliente).
#
# Para um grupo de troca de chaves, captura UMA conexao TLS 1.3 com tcpdump,
# salva o pcap, e com tshark mede:
#   - o tamanho do registro TLS do ClientHello (bytes);
#   - em quantos SEGMENTOS TCP esse ClientHello foi transmitido.
#
# Como se conta o numero de segmentos:
#   O tshark remonta o ClientHello a partir dos segmentos TCP e expoe, no frame
#   do ClientHello, o campo tcp.segment (um por segmento que o compos). Contamos
#   quantos tcp.segment ha nesse frame. Se o ClientHello coube num unico segmento,
#   nao ha remontagem e o campo nao aparece: isso conta como 1 segmento.
#   Essa contagem e por NUMERO DE SEQUENCIA TCP, nao "pacotes na porta", entao
#   nao mistura ACKs nem o resto do handshake.
#
# Pre-requisito: offloads desligados (netem.sh ja faz, inclusive LRO); senao a
# NIC remonta os segmentos antes do tcpdump e a contagem some.
#
# Uso: auditoria-clienthello.sh SERVIDOR_IP PORT GRUPO IFACE PCAP_OUT

set -euo pipefail

SRV_IP="${1:?servidor ip}"
PORT="${2:?port}"
GRUPO="${3:?grupo}"
IFACE="${4:?iface}"
PCAP="${5:?pcap de saida}"

# tcpdump em arquivo (-w). Capturamos a janela inteira da conexao: so o
# ClientHello (primeiro fluxo cliente->servidor) interessa, mas gravar tudo
# deixa o pcap auditavel depois.
tcpdump -i "$IFACE" -n -w "$PCAP" "tcp port $PORT and host $SRV_IP" >/dev/null 2>&1 &
TCPD_PID=$!
sleep 0.6  # o tcpdump precisa estar capturando antes do SYN

timeout 15 openssl s_client -connect "$SRV_IP:$PORT" -tls1_3 \
  -groups "$GRUPO" -brief </dev/null >/dev/null 2>&1 || true

sleep 0.6
kill "$TCPD_PID" 2>/dev/null || true
wait "$TCPD_PID" 2>/dev/null || true

# --- Dissecacao com tshark ---------------------------------------------------
# Filtra o frame do ClientHello (handshake type 1) e extrai:
#   tls.handshake.type        -> confirma que e ClientHello (1)
#   tls.record.length         -> tamanho do registro TLS (payload do handshake)
#   tcp.segment               -> um por segmento TCP que compos o ClientHello
#
# tshark lista os tcp.segment separados por virgula quando ha remontagem.
LINHA="$(tshark -r "$PCAP" -Y 'tls.handshake.type == 1' \
    -T fields \
    -e tls.record.length \
    -e tcp.segment \
    -e tcp.reassembled.length 2>/dev/null | head -n1)"

REC_LEN="$(echo "$LINHA" | awk -F'\t' '{print $1}')"
SEGMENTS_FIELD="$(echo "$LINHA" | awk -F'\t' '{print $2}')"
REASM_LEN="$(echo "$LINHA" | awk -F'\t' '{print $3}')"

# Conta segmentos: se tcp.segment veio preenchido, conta os itens (virgula);
# se veio vazio, o ClientHello coube num unico segmento -> 1.
if [ -n "$SEGMENTS_FIELD" ]; then
  N_SEG=$(echo "$SEGMENTS_FIELD" | tr ',' '\n' | grep -c . )
else
  N_SEG=1
fi

# Tamanho do ClientHello em bytes: preferir o comprimento remontado (payload
# TLS sobre TCP); cai para tls.record.length se nao houve remontagem.
CH_BYTES="${REASM_LEN:-$REC_LEN}"
CH_BYTES="${CH_BYTES:-NA}"

# Saida CSV de uma linha (quem chama prefixa mtu etc.): grupo,ch_bytes,segmentos
echo "${GRUPO},${CH_BYTES},${N_SEG}"
