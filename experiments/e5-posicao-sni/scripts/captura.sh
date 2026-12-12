#!/usr/bin/env bash
# Captura do trafego TLS do E5 (roda DENTRO do conteiner que observa).
#
# Uso:
#   captura.sh iniciar ARQUIVO.pcap    comeca a gravar tcp/4433 em segundo plano
#   captura.sh parar                   encerra a gravacao e espera o arquivo fechar
#
# Ponto de captura: na Parte 1 e o cliente; na Parte 2 e a sonda, que divide o
# namespace de rede com o inspetor, logo o pcap contem o que chegou a
# interface do inspetor e o que ele enviou aos destinos.

set -euo pipefail

ACAO="${1:?uso: captura.sh iniciar ARQUIVO | parar}"
PIDF=/tmp/captura.pid
IFACE="$(ip -o -4 addr show | awk '$4 ~ /^172\.29\./ {print $2; exit}')"

case "$ACAO" in
  iniciar)
    ARQ="${2:?faltou arquivo}"
    rm -f "$ARQ"
    # --immediate-mode: cada pacote e entregue ao tcpdump assim que chega; sem
    # isso os pacotes ficam ate 1 s no buffer do kernel e uma condicao curta
    # terminaria com o arquivo vazio.
    setsid nohup tcpdump -i "$IFACE" -n --immediate-mode -U -w "$ARQ" \
      "tcp port 4433" >/dev/null 2>&1 &
    echo $! > "$PIDF"
    # O cabecalho do pcap (24 bytes) so e escrito depois de a captura abrir.
    for _ in $(seq 1 50); do
      [ "$(stat -c %s "$ARQ" 2>/dev/null || echo 0)" -ge 24 ] && exit 0
      sleep 0.1
    done
    echo "tcpdump nao iniciou" >&2; exit 1
    ;;
  parar)
    sleep 0.4   # deixa chegar o fim da ultima conexao
    PID="$(cat "$PIDF")"
    kill -INT "$PID" 2>/dev/null || true
    for _ in $(seq 1 100); do
      kill -0 "$PID" 2>/dev/null || break
      sleep 0.05
    done
    rm -f "$PIDF"
    ;;
  *)
    echo "acao desconhecida: $ACAO" >&2; exit 2 ;;
esac
