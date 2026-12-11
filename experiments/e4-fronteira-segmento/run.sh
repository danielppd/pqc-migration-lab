#!/usr/bin/env bash
# Orquestrador do E4 (roda NO HOST). Comando unico para reproduzir a entrega:
#
#   1. sobe os 3 containers (cliente -> middlebox -> servidor);
#   2. AUDITORIA do split do ClientHello: para x25519 e X25519MLKEM768, com MTU
#      1500 e 1280, captura o ClientHello e conta os segmentos TCP (per-sequence);
#   3. REGIME 2: sobe o middlebox (valida ClientHello no 1o segmento) e mede a
#      taxa de sucesso do handshake para os dois grupos, perda 0%, MTU 1280;
#   4. escreve CSVs em resultados/ e um ambiente.txt com versoes e SHA do git.
#
# Uso:
#   ./run.sh                piloto de verificacao: REPS=20 por grupo no Regime 2
#   ./run.sh REPS           REPS repeticoes por grupo (ex.: ./run.sh 50)
#
# Pre-requisito: Docker rodando. Nada e instalado no host; tudo nos containers.

set -euo pipefail
cd "$(dirname "$0")"

REPS="${1:-20}"
SRV_IP="172.31.0.10"
MBX_IP="172.31.0.30"
PORT="4433"
IFACE="eth0"

mkdir -p resultados

echo "== subindo containers =="
docker compose up -d --build

echo "== preparando servidor TLS =="
docker compose exec -d servidor sh -c "PORT=$PORT scripts/servidor.sh"
sleep 3

# ---------------------------------------------------------------------------
# 1) AMBIENTE (reprodutibilidade): versoes, SO, CPU, SHA do git, data.
# ---------------------------------------------------------------------------
AMB="resultados/ambiente.txt"
{
  echo "data_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "git_sha=$(git rev-parse HEAD 2>/dev/null || echo NA)"
  echo "git_dirty=$([ \"$(git status --porcelain 2>/dev/null | wc -l | tr -d ' ')\" != 0 ] && echo sim || echo nao)"
  echo "host_uname=$(uname -srm)"
  echo "docker_server=$(docker info --format '{{.ServerVersion}}' 2>/dev/null)"
  echo "openssl_container=$(docker compose exec -T servidor openssl version 2>/dev/null)"
  echo "tshark_container=$(docker compose exec -T cliente tshark --version 2>/dev/null | head -1)"
  echo "imagem=e4-fronteira (debian:trixie-slim)"
} > "$AMB"
echo "== ambiente salvo em $AMB =="

# ---------------------------------------------------------------------------
# 2) AUDITORIA do split do ClientHello (conexao DIRETA ao servidor; sem middlebox)
#    Para cada MTU, netem zera perda/RTT e desliga offloads (inclusive LRO).
# ---------------------------------------------------------------------------
AUD="resultados/auditoria-segmentos.csv"
echo "mtu,grupo,clienthello_bytes,segmentos_tcp" > "$AUD"
OFFLOAD_LOG="resultados/offloads-antes-depois.txt"
: > "$OFFLOAD_LOG"

for mtu in 1500 1280; do
  echo "== auditoria MTU=$mtu =="
  # netem.sh loga o estado dos offloads (inclui LRO) antes/depois; guardamos.
  {
    echo "### cliente eth0, MTU=$mtu"
    docker compose exec -T cliente  bash scripts/netem.sh "$IFACE" 0 0 "$mtu"
    echo "### servidor eth0, MTU=$mtu"
    docker compose exec -T servidor bash scripts/netem.sh "$IFACE" 0 0 "$mtu"
  } >> "$OFFLOAD_LOG" 2>&1
  for grupo in x25519 X25519MLKEM768; do
    PCAP="/e4/resultados/ch-${grupo}-${mtu}.pcap"
    LINHA="$(docker compose exec -T cliente \
      bash scripts/auditoria-clienthello.sh "$SRV_IP" "$PORT" "$grupo" "$IFACE" "$PCAP")"
    # LINHA = grupo,ch_bytes,segmentos  -> prefixa mtu
    echo "${mtu},${LINHA}" >> "$AUD"
  done
done
echo "== auditoria salva em $AUD =="

# ---------------------------------------------------------------------------
# 3) REGIME 2: middlebox valida ClientHello no 1o segmento. MTU 1280 (o hibrido
#    parte em 2 segmentos). MSS modelado = 1240 (= 1280 - 40 de cabecalhos).
#    Mede taxa de sucesso: clientes conectam NO MIDDLEBOX, nao no servidor.
# ---------------------------------------------------------------------------
echo "== Regime 2: netem MTU=1280 nas 3 pontas =="
docker compose exec -T cliente   bash scripts/netem.sh "$IFACE" 0 0 1280 >/dev/null 2>&1
docker compose exec -T middlebox bash scripts/netem.sh "$IFACE" 0 0 1280 >/dev/null 2>&1
docker compose exec -T servidor  bash scripts/netem.sh "$IFACE" 0 0 1280 >/dev/null 2>&1

echo "== subindo middlebox (mss=1240) =="
# containers sao recriados por "docker compose up -d --build" acima, entao nao
# ha middlebox antigo escutando; nada a matar.
docker compose exec -d middlebox sh -c \
  "python3 scripts/middlebox.py --listen 0.0.0.0:$PORT --upstream $SRV_IP:$PORT --mss 1240 --log /e4/resultados/middlebox.log"
sleep 2

SUC="resultados/taxa-sucesso.csv"
echo "regime,mtu,perda_pct,grupo,repeticao,sucesso,detalhe" > "$SUC"
for grupo in x25519 X25519MLKEM768; do
  echo "== medindo sucesso sob middlebox: grupo=$grupo reps=$REPS =="
  docker compose exec -T cliente \
    bash scripts/medir-sucesso.sh "$MBX_IP" "$PORT" "$grupo" "$REPS" \
    | while IFS= read -r linha; do
        echo "regime2,1280,0,${linha}" >> "$SUC"
      done
done
echo "== taxa de sucesso salva em $SUC =="

echo "== limpando netem =="
for c in cliente middlebox servidor; do
  docker compose exec -T "$c" bash scripts/netem.sh "$IFACE" clear >/dev/null 2>&1 || true
done

echo
echo "== ANALISE =="
python3 analise.py

echo
echo "== pronto. CSVs em resultados/ =="
ls -1 resultados/*.csv
