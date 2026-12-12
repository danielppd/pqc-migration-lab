#!/usr/bin/env bash
# Servidor de destino do E5 (roda DENTRO de cada conteiner destino-*).
#
# Sobe um openssl s_server TLS 1.3 identificavel de duas formas:
#   - certificado ECDSA P-256 de teste com CN e SAN iguais a NOME.e5.test,
#     emitido pela autoridade de teste da imagem (ver Dockerfile);
#   - pagina "id.html" servida por HTTP (opcao -WWW) com o texto "destino=NOME".
# O cliente pede "GET /id.html" e a resposta diz qual destino atendeu a conexao.
# A pagina declara um icone vazio (data:,) para que o navegador nao abra uma
# segunda conexao em busca de /favicon.ico.
#
# -num_tickets 0: o servidor nao emite tickets de sessao, entao nenhuma conexao
# posterior pode retomar sessao (PSK mudaria o ClientHello).
#
# Uso: servidor.sh NOME      (NOME = alfa | beta | padrao)

set -euo pipefail

NOME="${1:?uso: servidor.sh NOME}"
PORTA="${PORTA:-4433}"
GRUPOS="X25519MLKEM768:x25519"
DIR="$(mktemp -d)"
cd "$DIR"

echo "# destino $NOME: $(openssl version)"
printf '<!doctype html><html><head><link rel="icon" href="data:,"></head><body>destino=%s</body></html>\n' "$NOME" > id.html

exec openssl s_server -accept "$PORTA" -cert "/e5/pki/$NOME.pem" -key "/e5/pki/$NOME.key" \
  -tls1_3 -groups "$GRUPOS" -num_tickets 0 -WWW -quiet
