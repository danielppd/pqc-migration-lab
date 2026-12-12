#!/usr/bin/env bash
# Clientes TLS do E5 (roda DENTRO do conteiner cliente).
#
# Abre REPS conexoes TLS 1.3 novas, uma por vez, contra DESTINO_IP:4433, com um
# dos tres clientes, pede "GET /id.html" e registra o que o cliente observou.
#
#   openssl   openssl s_client com -servername e um unico grupo (linha de base
#             minima, como no E4, agora com SNI).
#   curl      curl ligado ao OpenSSL do sistema. No caso hibrido usa os grupos
#             padrao da biblioteca; no classico, --curves X25519.
#   chromium  Chromium headless, perfil novo e processo novo a cada conexao
#             (sem retomada de sessao), QUIC desligado. So existe o caso
#             hibrido: a versao instalada nao tem politica nem opcao que
#             desligue o acordo pos-quantico (ver README).
#
# O que isto representa: o ClientHello que cada cliente de fato envia, na
# versao instalada e com as opcoes acima.
# O que nao representa: a populacao de navegadores em uso. O Chromium roda com
# perfil vazio, sem as variacoes de configuracao distribuidas ao Chrome
# estavel.
#
# Os tres clientes validam o certificado do destino contra a autoridade de
# teste da imagem. Se o inspetor entregar a conexao a outro destino, o nome do
# certificado nao confere: curl e Chromium recusam (certificado_inesperado) e
# o openssl, que nao aborta por padrao, le a resposta do destino errado.
#
# O nome pedido alterna entre os NOMES informados (alfa e beta por padrao), de
# modo que a rota correta depende de o SNI ter sido lido.
#
# Saida CSV, uma linha por conexao:
#   repeticao,nome,t_ini,t_fim,resultado_cliente,detalhe
# resultado_cliente: destino:NOME | certificado_inesperado | reiniciada |
#                    tempo_esgotado | resposta_sem_destino | outro
#
# Uso: clientes.sh CLIENTE GRUPO DESTINO_IP REPS [NOMES]
#      CLIENTE = openssl | curl | chromium     GRUPO = hibrido | classico

set -uo pipefail

CLIENTE="${1:?cliente}"
GRUPO="${2:?grupo}"
IP="${3:?destino ip}"
REPS="${4:?reps}"
read -r -a NOMES <<< "${5:-alfa beta}"
PORTA=4433
LIMITE=12          # segundos por conexao (openssl e curl)
LIMITE_CHROMIUM=20

for ((i = 0; i < REPS; i++)); do
  NOME="${NOMES[$((i % ${#NOMES[@]}))]}"
  HOST="${NOME}.e5.test"
  T_INI="$(date +%s.%N)"
  RC=0
  case "$CLIENTE" in
    openssl)
      [ "$GRUPO" = "hibrido" ] && G="X25519MLKEM768" || G="X25519"
      SAIDA="$(printf 'GET /id.html HTTP/1.0\r\n\r\n' | timeout "$LIMITE" \
        openssl s_client -connect "$IP:$PORTA" -servername "$HOST" -tls1_3 \
        -groups "$G" -CAfile /e5/pki/ca.pem -ign_eof 2>&1)" || RC=$?
      ;;
    curl)
      EXTRA=()
      [ "$GRUPO" = "classico" ] && EXTRA=(--curves X25519)
      SAIDA="$(curl -sS --cacert /e5/pki/ca.pem --max-time "$LIMITE" "${EXTRA[@]}" \
        --resolve "$HOST:$PORTA:$IP" "https://$HOST:$PORTA/id.html" 2>&1)" || RC=$?
      [ "$RC" = "28" ] && RC=124
      ;;
    chromium)
      if [ "$GRUPO" != "hibrido" ]; then
        echo "chromium so tem o caso hibrido" >&2; exit 2
      fi
      PERFIL="$(mktemp -d)"
      SAIDA="$(timeout "$LIMITE_CHROMIUM" chromium --headless --no-sandbox \
        --disable-gpu --disable-dev-shm-usage --no-first-run --disable-quic \
        --user-data-dir="$PERFIL" \
        --host-resolver-rules="MAP $HOST $IP" \
        --dump-dom "https://$HOST:$PORTA/id.html" 2>&1)" || RC=$?
      # o stderr entra na saida: em falha, o modo headless escreve ali
      # "Page load failed: net::ERR_..." e o DOM vem vazio.
      rm -rf "$PERFIL"
      ;;
    *)
      echo "cliente desconhecido: $CLIENTE" >&2; exit 2 ;;
  esac
  T_FIM="$(date +%s.%N)"

  DESTINO="$(printf '%s' "$SAIDA" | grep -o -E 'destino=[a-z]+' | head -n1 | cut -d= -f2)"
  ERRO="$(printf '%s' "$SAIDA" | grep -o -E 'net::ERR_[A-Z_]+|errno=[0-9]+|curl: \([0-9]+\)' | head -n1 | sed 's/net:://' | tr -d ' :()')"
  if [ -n "$DESTINO" ]; then
    RES="destino:$DESTINO"; DET="rc=$RC"
  elif [ "$RC" = "124" ] || [ "$ERRO" = "ERR_TIMED_OUT" ] || [ "$ERRO" = "ERR_CONNECTION_TIMED_OUT" ]; then
    RES="tempo_esgotado"; DET="rc=$RC ${ERRO}"
  elif printf '%s' "$SAIDA" | grep -q -i -E 'errno=104|reset by peer|ERR_CONNECTION_RESET'; then
    RES="reiniciada"; DET="rc=$RC ${ERRO}"
  elif printf '%s' "$SAIDA" | grep -q -E 'ERR_CERT_|curl: \((60|51)\)'; then
    RES="certificado_inesperado"; DET="rc=$RC ${ERRO}"
  elif printf '%s' "$SAIDA" | grep -q -E 'HTTP/1\.|<html|404 page not found' && [ -z "$ERRO" ]; then
    RES="resposta_sem_destino"; DET="rc=$RC"
  else
    RES="outro"; DET="rc=$RC ${ERRO}"
  fi
  echo "${i},${NOME},${T_INI},${T_FIM},${RES},${DET% }"
done
