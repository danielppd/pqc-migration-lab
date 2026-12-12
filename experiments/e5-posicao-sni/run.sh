#!/usr/bin/env bash
# Orquestrador do E5 (roda NO HOST). Um comando reproduz o experimento:
#
#   1. sobe os conteineres (cliente, enlace, tres destinos, os inspetores com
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
#   Parte 2: o que cada inspetor (Traefik em seis versoes, sniproxy em duas,
#   HAProxy em tres configuracoes, nginx e Envoy, todos roteando pelo SNI sem
#   terminar o TLS) faz com essas mesmas conexoes, com o segundo segmento
#   chegando logo apos o primeiro ou pelo menos 50 ms depois. A unidade e o
#   primeiro ClientHello de cada medicao.
#   Controles: grupo classico (X25519) e o middlebox.py do E4, cuja falha e
#   conhecida de antemao e serve para mostrar que o arranjo detecta falha.
#
# O QUE NAO REPRESENTA
#   Nao mede prevalencia de inspetores na Internet nem o comportamento de
#   outros produtos, versoes ou configuracoes. Os tempos nao sao medida de
#   latencia. A rede e uma ponte virtual do Docker em uma maquina so.
#
# Uso:
#   ./run.sh              50 conexoes por condicao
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
BASE="cliente enlace $DESTINOS"        # presentes em todas as condicoes

dc() { docker compose "$@"; }
no() { dc exec -T "$@" </dev/null; }   # executa em um conteiner sem consumir stdin

# Inspetores e sondas saem do docker-compose.yml: cada inspetor tem uma sonda
# chamada "sonda-" + nome do inspetor.
SONDAS="$(dc config --services | grep '^sonda-' | sort)"
INSPETORES="$(echo "$SONDAS" | sed 's/^sonda-//')"
REDE="$BASE $SONDAS controle-e4"

echo "== limpando resultados anteriores =="
rm -rf "$R/bruto" "$R/pcap"
rm -f "$R"/conexoes.csv "$R"/plano.csv "$R"/ambiente.txt "$R"/tabelas.md \
      "$R"/offloads-antes-depois.txt
mkdir -p "$R/bruto" "$R/pcap"

# Conteineres novos a cada rodada: nenhuma conexao pendurada de uma rodada
# anterior, e as sondas sempre no namespace de rede atual do seu inspetor.
echo "== subindo conteineres =="
dc down --remove-orphans >/dev/null 2>&1 || true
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
# Plano: todas as condicoes, ordem embaralhada com a semente gravada. Vem antes
# da espera porque traz o endereco de cada inspetor.
no cliente python3 scripts/plano.py --semente "$SEMENTE" > "$R/plano.csv"
TOTAL=$(($(wc -l < "$R/plano.csv") - 1))
ALVOS="$(awk -F, 'NR > 1 && $3 == "2" {print $5}' "$R/plano.csv" | sort -u)"
for ip in 172.29.0.11 172.29.0.12 172.29.0.13 $ALVOS; do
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
  for i in $INSPETORES; do
    IMG="$(docker inspect "e5-$i" --format '{{.Config.Image}}')"
    echo "inspetor_${i}_imagem=$IMG"
    echo "inspetor_${i}_digest=$(docker image inspect "$IMG" --format '{{index .RepoDigests 0}}')"
    case "$i" in
      traefik-*)  V="$(no "$i" traefik version 2>&1)" ;;
      sniproxy-*) V="$(no "$i" /sniproxy --version 2>&1)" ;;
      haproxy-*)  V="$(no "$i" haproxy -v 2>&1)" ;;
      nginx)      V="$(no "$i" nginx -v 2>&1)" ;;
      envoy)      V="$(no "$i" envoy --version 2>&1)" ;;
      *)          V="" ;;
    esac
    echo "inspetor_${i}_versao=$(echo "$V" | tr -s '\n' ' ')"
  done
} > "$AMB"
echo "== ambiente salvo em $AMB =="

# ---------------------------------------------------------------------------
# 3) Laco das condicoes (o plano foi gerado antes da espera pelos inspetores).
# ---------------------------------------------------------------------------
no cliente python3 scripts/extrair.py --cabecalho > "$R/conexoes.csv"
MTU_ATUAL=""
ESP_ATUAL=""
while IFS=, read -r ORDEM ID PARTE INSPETOR ALVO CLIENTE GRUPO MTU ESP <&3; do
  [ "$ORDEM" = "ordem" ] && continue

  NOMES="alfa beta"
  case "$INSPETOR" in
    nenhum)      CAPTURA=cliente;           PONTO=cliente ;;
    controle-e4) CAPTURA=controle-e4;       PONTO=inspetor; NOMES="alfa" ;;
    *)           CAPTURA="sonda-$INSPETOR"; PONTO=inspetor ;;
  esac

  # MTU: cliente, enlace e destinos quando ela muda; o inspetor da condicao,
  # sempre (os demais inspetores nao participam e ficam como estavam).
  if [ "$MTU" != "$MTU_ATUAL" ]; then
    for c in $BASE; do no "$c" bash scripts/rede.sh mtu "$MTU"; done
    MTU_ATUAL="$MTU"
  fi
  [ "$CAPTURA" != "cliente" ] && no "$CAPTURA" bash scripts/rede.sh mtu "$MTU"
  if [ "$ESP" != "$ESP_ATUAL" ]; then
    no enlace bash scripts/rede.sh espacar "$ESP"
    ESP_ATUAL="$ESP"
  fi

  case "$INSPETOR" in
    controle-e4)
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
# 4) Estado final da rede (prova de que os offloads ficaram desligados) e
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
