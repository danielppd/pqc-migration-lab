#!/usr/bin/env bash
# Orquestrador do E5 (roda NO HOST). Um comando reproduz o experimento:
#
#   1. sobe os conteineres (cliente, enlace, tres destinos, Traefik v3 e v2 com
#      suas sondas, controle positivo);
#   2. desliga os offloads em todas as interfaces e grava o estado antes e depois;
#   3. gera o plano com todas as condicoes em ordem aleatoria (semente gravada);
#   4. para cada condicao: ajusta MTU e espacamento, inicia a captura no ponto
#      de observacao, abre REPS conexoes com o cliente e extrai do pcap uma
#      linha por conexao para resultados/conexoes.csv;
#   5. gera as tabelas com analise.py, so a partir do CSV.
#
# O QUE A MEDICAO REPRESENTA
#   Parte 1: em qual segmento TCP cai a extensao server_name do ClientHello
#   hibrido enviado por tres clientes reais, em tres MTUs de caminho.
#   Parte 2: o que duas versoes do Traefik, com roteador TCP HostSNI em
#   passthrough e configuracao padrao, fazem com essas mesmas conexoes, com o
#   segundo segmento chegando logo apos o primeiro ou pelo menos 50 ms depois.
#   Controles: grupo classico (X25519) e o middlebox.py do E4, cuja falha e
#   conhecida de antemao e serve para mostrar que o arranjo detecta falha.
#
# O QUE NAO REPRESENTA
#   Nao mede prevalencia de inspetores na Internet nem o comportamento de
#   outros produtos ou de outras configuracoes do Traefik. Os tempos nao sao
#   medida de latencia. A rede e uma ponte virtual do Docker em uma maquina so.
#
# Uso:
#   ./run.sh              piloto: 50 conexoes por condicao
#   ./run.sh REPS         REPS conexoes por condicao (ex.: ./run.sh 5)
#   SEMENTE=123 ./run.sh  fixa a semente da ordem das condicoes
#
# Pre-requisito: Docker em execucao. Nada e instalado no host.

set -euo pipefail
cd "$(dirname "$0")"

REPS="${1:-50}"
SEMENTE="${SEMENTE:-$(date +%s)}"
PORTA=4433
R=resultados
DESTINOS="destino-alfa destino-beta destino-padrao"
REDE="cliente enlace $DESTINOS sonda-v3 sonda-v2 controle-e4"

dc() { docker compose "$@"; }
no() { dc exec -T "$@" </dev/null; }   # executa em um conteiner sem consumir stdin

ip_de() {
  case "$1" in
    traefik-v3) echo 172.29.0.31 ;;
    traefik-v2) echo 172.29.0.32 ;;
    controle-e4) echo 172.29.0.33 ;;
  esac
}

echo "== limpando resultados anteriores =="
rm -rf "$R/bruto" "$R/pcap"
rm -f "$R"/conexoes.csv "$R"/plano.csv "$R"/ambiente.txt "$R"/tabelas.md \
      "$R"/offloads-antes-depois.txt
mkdir -p "$R/bruto" "$R/pcap"

echo "== subindo conteineres =="
dc up -d --build

# ---------------------------------------------------------------------------
# 1) Offloads e rotas: uma vez por rodada, com o estado antes e depois gravado.
# ---------------------------------------------------------------------------
OFF="$R/offloads-antes-depois.txt"
for c in $REDE; do
  { echo "### $c"; no "$c" bash scripts/rede.sh preparar; } >> "$OFF" 2>&1
done
no enlace bash scripts/rede.sh espacar 0

echo "== aguardando destinos e inspetores =="
pronto() {  # $1 = ip
  no cliente bash -c "printf 'GET /id.html HTTP/1.0\r\n\r\n' | timeout 5 openssl s_client \
    -connect $1:$PORTA -servername alfa.e5.test -tls1_3 -groups X25519 -ign_eof 2>/dev/null \
    | grep -q destino="
}
for ip in 172.29.0.11 172.29.0.12 172.29.0.13 172.29.0.31 172.29.0.32; do
  for tentativa in $(seq 1 30); do
    pronto "$ip" && break
    [ "$tentativa" = 30 ] && { echo "sem resposta de $ip" >&2; exit 1; }
    sleep 1
  done
done

# ---------------------------------------------------------------------------
# 2) Ambiente (reprodutibilidade). Sem nome de maquina nem caminho de usuario.
# ---------------------------------------------------------------------------
AMB="$R/ambiente.txt"
{
  echo "data_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "git_sha=$(git rev-parse HEAD 2>/dev/null || echo NA)"
  # codigo do experimento alterado em relacao ao commit? (resultados/ nao conta)
  if [ -n "$(git status --porcelain -- . ':!resultados' 2>/dev/null)" ]; then echo "git_dirty=sim"; else echo "git_dirty=nao"; fi
  echo "repeticoes=$REPS"
  echo "semente=$SEMENTE"
  echo "host=$(uname -srm)"
  echo "kernel_conteineres=$(no cliente uname -srm)"
  echo "docker_server=$(docker info --format '{{.ServerVersion}}')"
  echo "imagem_e5=$(docker image inspect e5-posicao-sni --format '{{.Id}}')"
  echo "debian=$(no cliente cat /etc/debian_version)"
  echo "openssl=$(no cliente openssl version)"
  echo "curl=$(no cliente curl --version | head -n1)"
  echo "curl_pacote=$(no cliente dpkg-query -W -f '${Version}' curl)"
  echo "chromium=$(no cliente chromium --version 2>/dev/null | head -n1)"
  echo "chromium_pacote=$(no cliente dpkg-query -W -f '${Version}' chromium)"
  echo "chromium_politica=$(no cliente cat /etc/chromium/policies/managed/e5.json)"
  echo "tshark=$(no cliente tshark --version 2>/dev/null | head -n1)"
  echo "tcpdump=$(no cliente tcpdump --version 2>&1 | head -n1)"
  echo "iproute2=$(no cliente tc -V)"
  echo "python=$(no cliente python3 --version)"
  for v in v3 v2; do
    IMG="$(awk -v s="  traefik-$v:" '$0 == s {f=1} f && /image:/ {print $2; exit}' docker-compose.yml)"
    echo "traefik_${v}_imagem=$IMG"
    echo "traefik_${v}_digest=$(docker image inspect "$IMG" --format '{{index .RepoDigests 0}}')"
    echo "traefik_${v}_versao=$(no "traefik-$v" traefik version | tr '\n' ' ')"
  done
} > "$AMB"
echo "== ambiente salvo em $AMB =="

# ---------------------------------------------------------------------------
# 3) Plano: todas as condicoes, ordem embaralhada com a semente gravada.
# ---------------------------------------------------------------------------
no cliente python3 scripts/plano.py --semente "$SEMENTE" > "$R/plano.csv"
TOTAL=$(($(wc -l < "$R/plano.csv") - 1))
no cliente python3 scripts/extrair.py --cabecalho > "$R/conexoes.csv"

# ---------------------------------------------------------------------------
# 4) Laco das condicoes.
# ---------------------------------------------------------------------------
MTU_ATUAL=""
ESP_ATUAL=""
while IFS=, read -r ORDEM ID PARTE INSPETOR CLIENTE GRUPO MTU ESP <&3; do
  [ "$ORDEM" = "ordem" ] && continue

  if [ "$MTU" != "$MTU_ATUAL" ]; then
    for c in $REDE; do no "$c" bash scripts/rede.sh mtu "$MTU"; done
    MTU_ATUAL="$MTU"
  fi
  if [ "$ESP" != "$ESP_ATUAL" ]; then
    no enlace bash scripts/rede.sh espacar "$ESP"
    ESP_ATUAL="$ESP"
  fi

  NOMES="alfa beta"
  case "$INSPETOR" in
    nenhum)      CAPTURA=cliente;     PONTO=cliente;  ALVO="" ;;
    traefik-v3)  CAPTURA=sonda-v3;    PONTO=inspetor; ALVO="$(ip_de "$INSPETOR")" ;;
    traefik-v2)  CAPTURA=sonda-v2;    PONTO=inspetor; ALVO="$(ip_de "$INSPETOR")" ;;
    controle-e4) CAPTURA=controle-e4; PONTO=inspetor; ALVO="$(ip_de "$INSPETOR")"; NOMES="alfa"
      # Controle positivo: o middlebox do E4, sem alteracao, com o MSS da MTU
      # da condicao (MTU - 40), repassando ao destino alfa.
      dc exec -d controle-e4 python3 /e5/e4/middlebox.py --listen "0.0.0.0:$PORTA" \
        --upstream "172.29.0.11:$PORTA" --mss "$((MTU - 40))" \
        --log "/e5/resultados/bruto/$ID.middlebox.log"
      sleep 1 ;;
  esac

  PCAP="/e5/resultados/bruto/$ID.pcap"
  CON="$R/bruto/$ID.conexoes.csv"
  no "$CAPTURA" bash scripts/captura.sh iniciar "$PCAP"
  if [ -n "$ALVO" ]; then
    no cliente bash scripts/clientes.sh "$CLIENTE" "$GRUPO" "$ALVO" "$REPS" "$NOMES" > "$CON"
  else
    # Parte 1: sem inspetor, o cliente fala direto com o destino do nome pedido.
    : > "$CON"
    for ((i = 0; i < REPS; i++)); do
      if [ $((i % 2)) = 0 ]; then N=alfa; IPD=172.29.0.11; else N=beta; IPD=172.29.0.12; fi
      no cliente bash scripts/clientes.sh "$CLIENTE" "$GRUPO" "$IPD" 1 "$N" \
        | sed "s/^0,/$i,/" >> "$CON"
    done
  fi
  no "$CAPTURA" bash scripts/captura.sh parar
  [ "$INSPETOR" = "controle-e4" ] && no controle-e4 pkill -f middlebox.py

  no cliente python3 scripts/extrair.py --pcap "$PCAP" --conexoes "/e5/$CON" \
    --parte "$PARTE" --inspetor "$INSPETOR" --cliente "$CLIENTE" --grupo "$GRUPO" \
    --mtu "$MTU" --espacamento "$ESP" --ponto-captura "$PONTO" \
    --amostra "/e5/resultados/pcap/$ID.pcap" >> "$R/conexoes.csv"

  RESUMO="$(tail -n "$REPS" "$R/conexoes.csv" | awk -F, '{print $(NF-1)}' | sort | uniq -c | tr -s ' \n' ' ')"
  echo "[$ORDEM/$TOTAL] $ID:$RESUMO"
done 3< "$R/plano.csv"

# ---------------------------------------------------------------------------
# 5) Estado final da rede (prova de que os offloads ficaram desligados) e
#    volta a MTU 1500 sem espacamento.
# ---------------------------------------------------------------------------
{
  echo
  echo "##### estado ao final da rodada"
  for c in $REDE; do echo "### $c"; no "$c" bash scripts/rede.sh estado; done
} >> "$OFF" 2>&1
no enlace bash scripts/rede.sh espacar 0
for c in $REDE; do no "$c" bash scripts/rede.sh mtu 1500; done

echo
echo "== analise =="
no cliente python3 analise.py resultados > "$R/tabelas.md"
cat "$R/tabelas.md"
echo
echo "== pronto: $R/conexoes.csv e $R/tabelas.md =="
