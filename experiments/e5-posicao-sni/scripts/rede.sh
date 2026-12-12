#!/usr/bin/env bash
# Ajustes de rede do E5 (roda DENTRO dos conteineres; precisa de NET_ADMIN).
# Atua em todas as interfaces do conteiner com endereco 172.29.x.x.
#
# Uso:
#   rede.sh preparar     registra offloads, desliga, registra de novo, cria rota
#   rede.sh mtu MTU      define a MTU das interfaces
#   rede.sh espacar MS   so no enlace: no maximo um pacote a cada MS ms no
#                        sentido cliente -> servico (0 remove o espacamento)
#   rede.sh estado       imprime offloads, MTU e disciplina de fila
#
# OFFLOADS. Com TSO ou GSO ligados o ClientHello sai do cliente como um unico
# quadro maior que a MTU e chega assim ao par (as interfaces sao virtuais), e
# com GRO ou LRO ligados o receptor junta segmentos antes da captura. Nos dois
# casos a contagem de segmentos esconderia a divisao. Por isso tx, rx, tso,
# gso, gro e lro sao desligados, com o estado anterior e o posterior impressos
# (quem chama grava em resultados/offloads-antes-depois.txt). Em interface
# virtual alguns aparecem como "fixed" e nao mudam; o erro e ignorado e o
# estado final fica registrado.
#
# ESPACAMENTO. O mecanismo e "tc qdisc netem slot MS MS packets 1": a fila
# libera no maximo um pacote por janela de MS ms. Ele e aplicado no ENLACE, na
# interface voltada para a rede de servico, e nao no cliente. Motivo: a pilha
# TCP do Linux monta o ClientHello como um bloco unico e o entrega assim a
# disciplina de fila; a divisao em segmentos acontece depois dela. Uma fila na
# saida do cliente trata os dois segmentos como um pacote so e nao os separa.
# No enlace os segmentos ja chegam separados (GRO desligado) e cada um ocupa
# uma janela.
#   O que o espacamento representa: um caminho em que o segundo segmento do
#   ClientHello chega ao inspetor pelo menos MS ms depois do primeiro, de modo
#   que o inspetor precisa decidir entre esperar e agir com dados parciais.
#   O que nao representa: um enlace real especifico. Todo pacote do cliente,
#   e nao so o segundo segmento, espera a sua janela; os tempos de handshake
#   dessa condicao nao servem como medida de latencia.
# A comprovacao de que o intervalo existiu e feita por conexao, no pcap
# capturado no lado do inspetor (coluna intervalo_seg2_ms).

set -euo pipefail

ACAO="${1:?uso: rede.sh preparar | mtu MTU | espacar MS | estado}"
CAMPOS='^(tx-checksumming|rx-checksumming|tcp-segmentation-offload|generic-segmentation-offload|generic-receive-offload|large-receive-offload):'

interfaces() { ip -o -4 addr show | awk '$4 ~ /^172\.29\./ {print $2}'; }
tem_rede() { ip -o -4 addr show | awk -v r="$1" '$4 ~ r {a=1} END {exit !a}'; }
iface_servico() { ip -o -4 addr show | awk '$4 ~ /^172\.29\.0\./ {print $2}'; }

case "$ACAO" in
  preparar)
    for i in $(interfaces); do
      echo "# offloads em $i ANTES de desligar:"
      ethtool -k "$i" | grep -E "$CAMPOS"
      for off in tx rx tso gso gro lro; do
        ethtool -K "$i" "$off" off >/dev/null 2>&1 || true
      done
      echo "# offloads em $i DEPOIS de desligar (tx rx tso gso gro lro):"
      ethtool -k "$i" | grep -E "$CAMPOS"
    done
    # Rotas: o cliente alcanca a rede de servico pelo enlace e vice-versa.
    if tem_rede '^172\\.29\\.1\\.' && ! tem_rede '^172\\.29\\.0\\.'; then
      ip route replace 172.29.0.0/24 via 172.29.1.2
    elif tem_rede '^172\\.29\\.0\\.' && ! tem_rede '^172\\.29\\.1\\.'; then
      ip route replace 172.29.1.0/24 via 172.29.0.2
    fi
    ;;
  mtu)
    MTU="${2:?faltou MTU}"
    for i in $(interfaces); do ip link set dev "$i" mtu "$MTU"; done
    ;;
  espacar)
    MS="${2:?faltou MS}"
    I="$(iface_servico)"
    tc qdisc del dev "$I" root 2>/dev/null || true
    if [ "$MS" != "0" ]; then
      tc qdisc add dev "$I" root netem slot "${MS}ms" "${MS}ms" packets 1
    fi
    ;;
  estado)
    for i in $(interfaces); do
      echo "# $i: mtu $(cat /sys/class/net/"$i"/mtu), fila: $(tc qdisc show dev "$i" | head -n1)"
      ethtool -k "$i" | grep -E "$CAMPOS"
    done
    ;;
  *)
    echo "acao desconhecida: $ACAO" >&2; exit 2 ;;
esac
