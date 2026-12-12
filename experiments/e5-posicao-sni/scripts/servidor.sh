#!/usr/bin/env bash
# Servidor de destino do E5 (roda DENTRO de cada conteiner destino-*).
#
# Sobe scripts/servidor.py, um servidor TLS 1.3 com uma thread por conexao,
# identificavel de duas formas:
#   - certificado ECDSA P-256 de teste com CN e SAN iguais a NOME.e5.test,
#     emitido pela autoridade de teste da imagem (ver Dockerfile);
#   - resposta HTTP com o texto "destino=NOME" a qualquer pedido.
# O cliente pede "GET /id.html" e a resposta diz qual destino atendeu a conexao.
# A pagina declara um icone vazio (data:,) para que o navegador nao abra uma
# segunda conexao em busca de /favicon.ico.
#
# Os grupos de troca de chaves aceitos (X25519MLKEM768 e x25519) sao fixados
# por um arquivo de configuracao do OpenSSL, lido pelo modulo ssl do Python.
# O servidor nao emite tickets de sessao, entao nenhuma conexao posterior pode
# retomar sessao (PSK mudaria o ClientHello).
#
# Uso: servidor.sh NOME      (NOME = alfa | beta | padrao)

set -euo pipefail

NOME="${1:?uso: servidor.sh NOME}"
GRUPOS="X25519MLKEM768:x25519"
CONF="$(mktemp)"
cat > "$CONF" <<FIM
openssl_conf = padrao
[padrao]
ssl_conf = secao_ssl
[secao_ssl]
system_default = secao_sistema
[secao_sistema]
Groups = $GRUPOS
FIM

echo "# destino $NOME: $(openssl version), grupos $GRUPOS"
OPENSSL_CONF="$CONF" exec python3 /e5/scripts/servidor.py "$NOME"
