# Imagem do E5: clientes (openssl s_client, curl, Chromium), servidores de
# destino (openssl s_server), enlace, sondas de captura e controle positivo
# usam a MESMA imagem. Base igual a do E3 e do E4 (Debian trixie, OpenSSL 3.5),
# com dois acrescimos: curl (ligado ao OpenSSL do sistema) e Chromium.
# As versoes instaladas sao gravadas em resultados/ambiente.txt a cada rodada.
FROM debian:trixie-slim

# DEBIAN_FRONTEND evita o prompt interativo do tshark.
RUN apt-get update \
 && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
      openssl curl chromium iproute2 tcpdump tshark ethtool iputils-ping \
      procps python3 ca-certificates \
 && rm -rf /var/lib/apt/lists/*

# Certificados de teste, gerados na construcao da imagem e validos por 365
# dias: uma autoridade certificadora propria e um certificado ECDSA P-256 por
# destino (alfa, beta, padrao), com o nome no SAN. As chaves existem so nesta
# imagem local de laboratorio.
RUN mkdir -p /e5/pki && cd /e5/pki \
 && openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes \
      -keyout ca.key -out ca.pem -subj "/CN=AC de teste do E5" -days 365 \
      -addext "basicConstraints=critical,CA:TRUE" \
      -addext "keyUsage=critical,keyCertSign,cRLSign" \
 && for n in alfa beta padrao; do \
      openssl req -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes \
        -keyout $n.key -out $n.csr -subj "/CN=$n.e5.test" \
   && printf 'subjectAltName=DNS:%s.e5.test\nbasicConstraints=CA:FALSE\nkeyUsage=digitalSignature\nextendedKeyUsage=serverAuth\n' $n > $n.ext \
   && openssl x509 -req -in $n.csr -CA ca.pem -CAkey ca.key -CAcreateserial \
        -out $n.pem -days 365 -extfile $n.ext \
   || exit 1; done

# Politicas do Chromium (documentadas na lista de politicas do navegador):
#   CACertificates: confia na autoridade de teste, de modo que o navegador
#     valida o certificado do destino pelo caminho normal, sem opcao de
#     ignorar erros de certificado.
#   NetworkPredictionOptions = 2: desliga a pre-conexao; sem isso o navegador
#     abre duas conexoes TLS por navegacao e a unidade de medida e uma conexao.
# Nenhuma das duas altera o conteudo do ClientHello.
RUN mkdir -p /etc/chromium/policies/managed \
 && printf '{"NetworkPredictionOptions": 2, "CACertificates": ["%s"]}\n' \
      "$(openssl x509 -in /e5/pki/ca.pem -outform DER | base64 -w0)" \
      > /etc/chromium/policies/managed/e5.json

WORKDIR /e5
CMD ["sleep", "infinity"]
