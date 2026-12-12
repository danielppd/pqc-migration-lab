#!/usr/bin/env bash
# Regera resultados/conexoes.csv, as amostras de pcap e resultados/tabelas.md a
# partir das capturas completas de resultados/bruto, sem medir de novo. Serve
# para aplicar uma correcao do extrator ou da analise a uma rodada ja feita.
# Roda NO HOST, com os conteineres da rodada ainda no ar, e acrescenta a
# resultados/ambiente.txt o commit do codigo usado na reextracao.
set -euo pipefail
cd "$(dirname "$0")/.."
R=resultados
no() { docker compose exec -T "$@" </dev/null; }

{
  echo "reextracao_data_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "reextracao_git_sha=$(git rev-parse HEAD 2>/dev/null || echo NA)"
  if [ -n "$(git status --porcelain -- . ':!resultados' 2>/dev/null)" ]; then echo "reextracao_git_dirty=sim"; else echo "reextracao_git_dirty=nao"; fi
} >> "$R/ambiente.txt"

no cliente python3 scripts/extrair.py --cabecalho > "$R/conexoes.csv"
while IFS=, read -r ORDEM ID PARTE INSPETOR ALVO CLIENTE GRUPO MTU ESP <&3; do
  [ "$ORDEM" = "ordem" ] && continue
  if [ "$INSPETOR" = "nenhum" ]; then PONTO=cliente; else PONTO=inspetor; fi
  no cliente python3 scripts/extrair.py --pcap "/e5/$R/bruto/$ID.pcap" \
    --conexoes "/e5/$R/bruto/$ID.conexoes.csv" \
    --parte "$PARTE" --inspetor "$INSPETOR" --cliente "$CLIENTE" --grupo "$GRUPO" \
    --mtu "$MTU" --espacamento "$ESP" --ponto-captura "$PONTO" \
    --amostra "/e5/$R/pcap/$ID.pcap" >> "$R/conexoes.csv"
done 3< "$R/plano.csv"

no cliente python3 analise.py resultados > "$R/tabelas.md"
echo "== pronto: $R/conexoes.csv e $R/tabelas.md regerados de $R/bruto =="
