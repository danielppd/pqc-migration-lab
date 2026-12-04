#!/usr/bin/env bash
# Mede taxa de sucesso do handshake SOB o middlebox do Regime 2 (roda DENTRO do
# container cliente). Para um grupo e N repeticoes, tenta o handshake TLS 1.3
# contra o DESTINO (o middlebox) e registra, por repeticao, se completou.
#
# Sucesso = o s_client reportou "CONNECTION ESTABLISHED" e saiu 0.
# Falha    = RST/timeout/erro (o middlebox cortou por ClientHello partido).
#
# Saida CSV, uma linha por repeticao: grupo,repeticao,sucesso(0|1),detalhe
#
# Uso: medir-sucesso.sh DESTINO_IP PORT GRUPO REPS

set -euo pipefail

DST_IP="${1:?destino ip (middlebox)}"
PORT="${2:?port}"
GRUPO="${3:?grupo}"
REPS="${4:?reps}"

for ((i = 0; i < REPS; i++)); do
  SAIDA="$(echo | timeout 12 openssl s_client -connect "$DST_IP:$PORT" -tls1_3 \
            -groups "$GRUPO" -brief 2>&1 || true)"
  if echo "$SAIDA" | grep -q "CONNECTION ESTABLISHED"; then
    SUCESSO=1
    DET="established"
  else
    SUCESSO=0
    # resume o motivo em um token sem virgula
    DET="$(echo "$SAIDA" | grep -oE 'errno=[0-9]+|reset|refused|timeout' | head -n1)"
    DET="${DET:-sem_handshake}"
  fi
  echo "${GRUPO},${i},${SUCESSO},${DET}"
done
