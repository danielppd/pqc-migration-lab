# Imagem do E4: servidor, cliente e middlebox usam a MESMA imagem.
# Debian trixie traz OpenSSL 3.5.9 (>= 3.5), que conhece X25519MLKEM768.
# Mesma base do E3 (reaproveitada), com dois acrescimos:
#   - tshark: dissecar o registro TLS e contar os segmentos TCP do ClientHello
#     por numero de sequencia TCP (nao so "pacotes na porta").
#   - python3: o middlebox do Regime 2 e um proxy TCP transparente em Python.
FROM debian:trixie-slim

# DEBIAN_FRONTEND evita o prompt interativo do tshark (captura por nao-root).
RUN apt-get update \
 && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
      openssl iproute2 tcpdump tshark ethtool iputils-ping python3 ca-certificates \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /e4
CMD ["sleep", "infinity"]
