# E5: tabelas geradas de conexoes.csv (8280 conexões)

## Parte 1: posição do server_name, sem inspetor (captura no cliente)

| cliente | MTU | n | ClientHello (B) | segmentos (conexões) | ML-KEM oferecido | SNI fora do 1º seg | proporção | Wilson 95% | atravessa a fronteira | key_share antes do SNI | ordens distintas |
|---|---|---|---|---|---|---|---|---|---|---|---|
| openssl | 1500 | 20 | 1423 a 1423 | 1 (20) | 20/20 | 0/20 | 0,000 | 0,000 a 0,161 | 0 | 0/20 | 1 |
| openssl | 1420 | 20 | 1423 a 1423 | 2 (20) | 20/20 | 0/20 | 0,000 | 0,000 a 0,161 | 0 | 0/20 | 1 |
| openssl | 1280 | 20 | 1423 a 1423 | 2 (20) | 20/20 | 0/20 | 0,000 | 0,000 a 0,161 | 0 | 0/20 | 1 |
| curl | 1500 | 20 | 1572 a 1572 | 2 (20) | 20/20 | 0/20 | 0,000 | 0,000 a 0,161 | 0 | 0/20 | 1 |
| curl | 1420 | 20 | 1572 a 1572 | 2 (20) | 20/20 | 0/20 | 0,000 | 0,000 a 0,161 | 0 | 0/20 | 1 |
| curl | 1280 | 20 | 1572 a 1572 | 2 (20) | 20/20 | 0/20 | 0,000 | 0,000 a 0,161 | 0 | 0/20 | 1 |
| chromium | 1500 | 20 | 1920 a 2016 | 2 (20) | 20/20 | 9/20 | 0,450 | 0,258 a 0,658 | 0 | 11/20 | 20 |
| chromium | 1420 | 20 | 1920 a 2016 | 2 (20) | 20/20 | 12/20 | 0,600 | 0,387 a 0,781 | 0 | 12/20 | 20 |
| chromium | 1280 | 20 | 1920 a 2016 | 2 (20) | 20/20 | 10/20 | 0,500 | 0,299 a 0,701 | 0 | 10/20 | 20 |

## Parte 2: resumo por inspetor (primeiro ClientHello de cada medição)

| inspetor | ClientHello | n | rota correta | rota padrão | outra rota | reiniciada (RST) | encerrada (FIN) | tempo esgotado | outro |
|---|---|---|---|---|---|---|---|---|---|
| traefik-3.6.10 | clássico | 240 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.6.10 | híbrido, 1 segmento | 40 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.6.10 | híbrido, 2 ou mais segmentos | 320 | 318 | 0 | 0 | 0 | 0 | 0 | 2 |
| traefik-3.6.11 | clássico | 240 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.6.11 | híbrido, 1 segmento | 40 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.6.11 | híbrido, 2 ou mais segmentos | 320 | 318 | 0 | 0 | 0 | 0 | 0 | 2 |
| traefik-3.8.2 | clássico | 240 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.8.2 | híbrido, 1 segmento | 40 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.8.2 | híbrido, 2 ou mais segmentos | 320 | 319 | 0 | 0 | 0 | 0 | 0 | 1 |
| traefik-2.11.40 | clássico | 240 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.40 | híbrido, 1 segmento | 40 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.40 | híbrido, 2 ou mais segmentos | 320 | 320 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.41 | clássico | 240 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.41 | híbrido, 1 segmento | 40 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.41 | híbrido, 2 ou mais segmentos | 320 | 320 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.66 | clássico | 240 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.66 | híbrido, 1 segmento | 40 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.66 | híbrido, 2 ou mais segmentos | 320 | 320 | 0 | 0 | 0 | 0 | 0 | 0 |
| sniproxy-2.4.1 | clássico | 240 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| sniproxy-2.4.1 | híbrido, 1 segmento | 40 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| sniproxy-2.4.1 | híbrido, 2 ou mais segmentos | 320 | 155 | 0 | 0 | 5 | 160 | 0 | 0 |
| sniproxy-2.4.2 | clássico | 240 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| sniproxy-2.4.2 | híbrido, 1 segmento | 40 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| sniproxy-2.4.2 | híbrido, 2 ou mais segmentos | 320 | 320 | 0 | 0 | 0 | 0 | 0 | 0 |
| haproxy-doc | clássico | 240 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| haproxy-doc | híbrido, 1 segmento | 40 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| haproxy-doc | híbrido, 2 ou mais segmentos | 320 | 320 | 0 | 0 | 0 | 0 | 0 | 0 |
| haproxy-sem-accept | clássico | 240 | 1 | 239 | 0 | 0 | 0 | 0 | 0 |
| haproxy-sem-accept | híbrido, 1 segmento | 40 | 0 | 40 | 0 | 0 | 0 | 0 | 0 |
| haproxy-sem-accept | híbrido, 2 ou mais segmentos | 320 | 5 | 315 | 0 | 0 | 0 | 0 | 0 |
| haproxy-relato | clássico | 240 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| haproxy-relato | híbrido, 1 segmento | 40 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| haproxy-relato | híbrido, 2 ou mais segmentos | 320 | 160 | 0 | 0 | 0 | 160 | 0 | 0 |
| nginx | clássico | 240 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| nginx | híbrido, 1 segmento | 40 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| nginx | híbrido, 2 ou mais segmentos | 320 | 320 | 0 | 0 | 0 | 0 | 0 | 0 |
| envoy | clássico | 240 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| envoy | híbrido, 1 segmento | 40 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| envoy | híbrido, 2 ou mais segmentos | 320 | 320 | 0 | 0 | 0 | 0 | 0 | 0 |

## Parte 2: proporção de rota correta por posição do server_name e espaçamento (ClientHello híbrido em 2 ou mais segmentos)

Cada célula traz rota correta/n = proporção (intervalo de Wilson de 95%). "Fora" reúne server_name no segundo segmento e atravessando a fronteira.

| inspetor | SNI no 1º seg, sem espaçamento | SNI no 1º seg, 55 ms | SNI fora do 1º seg, sem espaçamento | SNI fora do 1º seg, 55 ms |
|---|---|---|---|---|
| traefik-3.6.10 | 134/135 = 0,993 (0,959 a 0,999) | 131/131 = 1,000 (0,972 a 1,000) | 24/25 = 0,960 (0,805 a 0,993) | 29/29 = 1,000 (0,883 a 1,000) |
| traefik-3.6.11 | 128/128 = 1,000 (0,971 a 1,000) | 127/127 = 1,000 (0,971 a 1,000) | 30/32 = 0,938 (0,799 a 0,983) | 33/33 = 1,000 (0,896 a 1,000) |
| traefik-3.8.2 | 132/132 = 1,000 (0,972 a 1,000) | 122/122 = 1,000 (0,969 a 1,000) | 27/28 = 0,964 (0,823 a 0,994) | 38/38 = 1,000 (0,908 a 1,000) |
| traefik-2.11.40 | 123/123 = 1,000 (0,970 a 1,000) | 130/130 = 1,000 (0,971 a 1,000) | 37/37 = 1,000 (0,906 a 1,000) | 30/30 = 1,000 (0,886 a 1,000) |
| traefik-2.11.41 | 132/132 = 1,000 (0,972 a 1,000) | 130/130 = 1,000 (0,971 a 1,000) | 28/28 = 1,000 (0,879 a 1,000) | 30/30 = 1,000 (0,886 a 1,000) |
| traefik-2.11.66 | 125/125 = 1,000 (0,970 a 1,000) | 131/131 = 1,000 (0,972 a 1,000) | 35/35 = 1,000 (0,901 a 1,000) | 29/29 = 1,000 (0,883 a 1,000) |
| sniproxy-2.4.1 | 125/128 = 0,977 (0,933 a 0,992) | 0/132 = 0,000 (0,000 a 0,028) | 30/32 = 0,938 (0,799 a 0,983) | 0/28 = 0,000 (0,000 a 0,121) |
| sniproxy-2.4.2 | 129/129 = 1,000 (0,971 a 1,000) | 133/133 = 1,000 (0,972 a 1,000) | 31/31 = 1,000 (0,890 a 1,000) | 27/27 = 1,000 (0,875 a 1,000) |
| haproxy-doc | 136/136 = 1,000 (0,973 a 1,000) | 130/130 = 1,000 (0,971 a 1,000) | 24/24 = 1,000 (0,862 a 1,000) | 30/30 = 1,000 (0,886 a 1,000) |
| haproxy-sem-accept | 3/129 = 0,023 (0,008 a 0,066) | 0/130 = 0,000 (0,000 a 0,029) | 2/31 = 0,065 (0,018 a 0,207) | 0/30 = 0,000 (0,000 a 0,114) |
| haproxy-relato | 133/133 = 1,000 (0,972 a 1,000) | 0/135 = 0,000 (0,000 a 0,028) | 27/27 = 1,000 (0,875 a 1,000) | 0/25 = 0,000 (0,000 a 0,133) |
| nginx | 131/131 = 1,000 (0,972 a 1,000) | 136/136 = 1,000 (0,973 a 1,000) | 29/29 = 1,000 (0,883 a 1,000) | 24/24 = 1,000 (0,862 a 1,000) |
| envoy | 133/133 = 1,000 (0,972 a 1,000) | 125/125 = 1,000 (0,970 a 1,000) | 27/27 = 1,000 (0,875 a 1,000) | 35/35 = 1,000 (0,901 a 1,000) |

## Parte 2: resultado cruzado com a posição do server_name e o espaçamento (ClientHello híbrido)

| inspetor | espaçamento (ms) | posição do SNI | n | rota correta | rota padrão | outra rota | reiniciada (RST) | encerrada (FIN) | tempo esgotado | outro | proporção de rota correta | Wilson 95% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| traefik-3.6.10 | 0 | primeiro | 135 | 134 | 0 | 0 | 0 | 0 | 0 | 1 | 0,993 | 0,959 a 0,999 |
| traefik-3.6.10 | 0 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| traefik-3.6.10 | 0 | segundo | 25 | 24 | 0 | 0 | 0 | 0 | 0 | 1 | 0,960 | 0,805 a 0,993 |
| traefik-3.6.10 | 55 | primeiro | 131 | 131 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,972 a 1,000 |
| traefik-3.6.10 | 55 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| traefik-3.6.10 | 55 | segundo | 29 | 29 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,883 a 1,000 |
| traefik-3.6.11 | 0 | primeiro | 128 | 128 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,971 a 1,000 |
| traefik-3.6.11 | 0 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| traefik-3.6.11 | 0 | segundo | 32 | 30 | 0 | 0 | 0 | 0 | 0 | 2 | 0,938 | 0,799 a 0,983 |
| traefik-3.6.11 | 55 | primeiro | 127 | 127 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,971 a 1,000 |
| traefik-3.6.11 | 55 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| traefik-3.6.11 | 55 | segundo | 33 | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,896 a 1,000 |
| traefik-3.8.2 | 0 | primeiro | 132 | 132 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,972 a 1,000 |
| traefik-3.8.2 | 0 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| traefik-3.8.2 | 0 | segundo | 28 | 27 | 0 | 0 | 0 | 0 | 0 | 1 | 0,964 | 0,823 a 0,994 |
| traefik-3.8.2 | 55 | primeiro | 122 | 122 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| traefik-3.8.2 | 55 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| traefik-3.8.2 | 55 | segundo | 38 | 38 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,908 a 1,000 |
| traefik-2.11.40 | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| traefik-2.11.40 | 0 | primeiro | 123 | 123 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,970 a 1,000 |
| traefik-2.11.40 | 0 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| traefik-2.11.40 | 0 | segundo | 36 | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,904 a 1,000 |
| traefik-2.11.40 | 55 | primeiro | 130 | 130 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,971 a 1,000 |
| traefik-2.11.40 | 55 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| traefik-2.11.40 | 55 | segundo | 30 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,886 a 1,000 |
| traefik-2.11.41 | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| traefik-2.11.41 | 0 | primeiro | 132 | 132 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,972 a 1,000 |
| traefik-2.11.41 | 0 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| traefik-2.11.41 | 0 | segundo | 27 | 27 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,875 a 1,000 |
| traefik-2.11.41 | 55 | primeiro | 130 | 130 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,971 a 1,000 |
| traefik-2.11.41 | 55 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| traefik-2.11.41 | 55 | segundo | 30 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,886 a 1,000 |
| traefik-2.11.66 | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| traefik-2.11.66 | 0 | primeiro | 125 | 125 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,970 a 1,000 |
| traefik-2.11.66 | 0 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| traefik-2.11.66 | 0 | segundo | 34 | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,898 a 1,000 |
| traefik-2.11.66 | 55 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| traefik-2.11.66 | 55 | primeiro | 131 | 131 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,972 a 1,000 |
| traefik-2.11.66 | 55 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| traefik-2.11.66 | 55 | segundo | 28 | 28 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,879 a 1,000 |
| sniproxy-2.4.1 | 0 | primeiro | 128 | 125 | 0 | 0 | 3 | 0 | 0 | 0 | 0,977 | 0,933 a 0,992 |
| sniproxy-2.4.1 | 0 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| sniproxy-2.4.1 | 0 | segundo | 32 | 30 | 0 | 0 | 2 | 0 | 0 | 0 | 0,938 | 0,799 a 0,983 |
| sniproxy-2.4.1 | 55 | atravessa | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0,000 | 0,000 a 0,793 |
| sniproxy-2.4.1 | 55 | primeiro | 132 | 0 | 0 | 0 | 0 | 132 | 0 | 0 | 0,000 | 0,000 a 0,028 |
| sniproxy-2.4.1 | 55 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| sniproxy-2.4.1 | 55 | segundo | 27 | 0 | 0 | 0 | 0 | 27 | 0 | 0 | 0,000 | 0,000 a 0,125 |
| sniproxy-2.4.2 | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| sniproxy-2.4.2 | 0 | primeiro | 129 | 129 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,971 a 1,000 |
| sniproxy-2.4.2 | 0 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| sniproxy-2.4.2 | 0 | segundo | 30 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,886 a 1,000 |
| sniproxy-2.4.2 | 55 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| sniproxy-2.4.2 | 55 | primeiro | 133 | 133 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,972 a 1,000 |
| sniproxy-2.4.2 | 55 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| sniproxy-2.4.2 | 55 | segundo | 26 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,871 a 1,000 |
| haproxy-doc | 0 | primeiro | 136 | 136 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,973 a 1,000 |
| haproxy-doc | 0 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| haproxy-doc | 0 | segundo | 24 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,862 a 1,000 |
| haproxy-doc | 55 | primeiro | 130 | 130 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,971 a 1,000 |
| haproxy-doc | 55 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| haproxy-doc | 55 | segundo | 30 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,886 a 1,000 |
| haproxy-sem-accept | 0 | primeiro | 129 | 3 | 126 | 0 | 0 | 0 | 0 | 0 | 0,023 | 0,008 a 0,066 |
| haproxy-sem-accept | 0 | primeiro (ClientHello em 1 segmento) | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 0,000 | 0,000 a 0,161 |
| haproxy-sem-accept | 0 | segundo | 31 | 2 | 29 | 0 | 0 | 0 | 0 | 0 | 0,065 | 0,018 a 0,207 |
| haproxy-sem-accept | 55 | atravessa | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0,000 | 0,000 a 0,793 |
| haproxy-sem-accept | 55 | primeiro | 130 | 0 | 130 | 0 | 0 | 0 | 0 | 0 | 0,000 | 0,000 a 0,029 |
| haproxy-sem-accept | 55 | primeiro (ClientHello em 1 segmento) | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 0,000 | 0,000 a 0,161 |
| haproxy-sem-accept | 55 | segundo | 29 | 0 | 29 | 0 | 0 | 0 | 0 | 0 | 0,000 | 0,000 a 0,117 |
| haproxy-relato | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| haproxy-relato | 0 | primeiro | 133 | 133 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,972 a 1,000 |
| haproxy-relato | 0 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| haproxy-relato | 0 | segundo | 26 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,871 a 1,000 |
| haproxy-relato | 55 | primeiro | 135 | 0 | 0 | 0 | 0 | 135 | 0 | 0 | 0,000 | 0,000 a 0,028 |
| haproxy-relato | 55 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| haproxy-relato | 55 | segundo | 25 | 0 | 0 | 0 | 0 | 25 | 0 | 0 | 0,000 | 0,000 a 0,133 |
| nginx | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| nginx | 0 | primeiro | 131 | 131 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,972 a 1,000 |
| nginx | 0 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| nginx | 0 | segundo | 28 | 28 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,879 a 1,000 |
| nginx | 55 | primeiro | 136 | 136 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,973 a 1,000 |
| nginx | 55 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| nginx | 55 | segundo | 24 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,862 a 1,000 |
| envoy | 0 | primeiro | 133 | 133 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,972 a 1,000 |
| envoy | 0 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| envoy | 0 | segundo | 27 | 27 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,875 a 1,000 |
| envoy | 55 | primeiro | 125 | 125 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,970 a 1,000 |
| envoy | 55 | primeiro (ClientHello em 1 segmento) | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,839 a 1,000 |
| envoy | 55 | segundo | 35 | 35 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,901 a 1,000 |

## Parte 2: controle clássico (X25519) por inspetor

| inspetor | espaçamento (ms) | n | segmentos (conexões) | rota correta | rota padrão | outra rota | reiniciada (RST) | encerrada (FIN) | tempo esgotado | outro | proporção de rota correta | Wilson 95% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| traefik-3.6.10 | 0 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| traefik-3.6.10 | 55 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| traefik-3.6.11 | 0 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| traefik-3.6.11 | 55 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| traefik-3.8.2 | 0 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| traefik-3.8.2 | 55 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| traefik-2.11.40 | 0 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| traefik-2.11.40 | 55 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| traefik-2.11.41 | 0 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| traefik-2.11.41 | 55 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| traefik-2.11.66 | 0 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| traefik-2.11.66 | 55 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| sniproxy-2.4.1 | 0 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| sniproxy-2.4.1 | 55 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| sniproxy-2.4.2 | 0 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| sniproxy-2.4.2 | 55 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| haproxy-doc | 0 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| haproxy-doc | 55 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| haproxy-sem-accept | 0 | 120 | 1 (120) | 1 | 119 | 0 | 0 | 0 | 0 | 0 | 0,008 | 0,001 a 0,046 |
| haproxy-sem-accept | 55 | 120 | 1 (120) | 0 | 120 | 0 | 0 | 0 | 0 | 0 | 0,000 | 0,000 a 0,031 |
| haproxy-relato | 0 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| haproxy-relato | 55 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| nginx | 0 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| nginx | 55 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| envoy | 0 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |
| envoy | 55 | 120 | 1 (120) | 120 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,969 a 1,000 |

## Parte 2: novas tentativas do Chromium

A unidade de análise é a primeira conexão. Esta tabela mostra, à parte, quantas navegações terminaram com a resposta do destino pedido só por causa de uma nova conexão aberta pelo próprio navegador.

| inspetor | espaçamento (ms) | navegações | 1ª conexão com rota correta | 1ª conexão sem rota correta | dessas, terminaram bem pela nova tentativa | dessas, terminaram em erro | navegações que terminaram bem | navegações com mais de um ClientHello |
|---|---|---|---|---|---|---|---|---|
| traefik-3.6.10 | 0 | 60 | 58 | 2 | 2 | 0 | 60/60 | 6 |
| traefik-3.6.10 | 55 | 60 | 60 | 0 | 0 | 0 | 60/60 | 0 |
| traefik-3.6.11 | 0 | 60 | 58 | 2 | 2 | 0 | 60/60 | 13 |
| traefik-3.6.11 | 55 | 60 | 60 | 0 | 0 | 0 | 60/60 | 0 |
| traefik-3.8.2 | 0 | 60 | 59 | 1 | 1 | 0 | 60/60 | 4 |
| traefik-3.8.2 | 55 | 60 | 60 | 0 | 0 | 0 | 60/60 | 1 |
| traefik-2.11.40 | 0 | 60 | 60 | 0 | 0 | 0 | 60/60 | 8 |
| traefik-2.11.40 | 55 | 60 | 60 | 0 | 0 | 0 | 60/60 | 1 |
| traefik-2.11.41 | 0 | 60 | 60 | 0 | 0 | 0 | 60/60 | 12 |
| traefik-2.11.41 | 55 | 60 | 60 | 0 | 0 | 0 | 60/60 | 0 |
| traefik-2.11.66 | 0 | 60 | 60 | 0 | 0 | 0 | 60/60 | 2 |
| traefik-2.11.66 | 55 | 60 | 60 | 0 | 0 | 0 | 60/60 | 3 |
| sniproxy-2.4.1 | 0 | 60 | 55 | 5 | 4 | 1 | 59/60 | 11 |
| sniproxy-2.4.1 | 55 | 60 | 0 | 60 | 0 | 60 | 0/60 | 60 |
| sniproxy-2.4.2 | 0 | 60 | 60 | 0 | 0 | 0 | 60/60 | 8 |
| sniproxy-2.4.2 | 55 | 60 | 60 | 0 | 0 | 0 | 60/60 | 0 |
| haproxy-doc | 0 | 60 | 60 | 0 | 0 | 0 | 60/60 | 3 |
| haproxy-doc | 55 | 60 | 60 | 0 | 0 | 0 | 60/60 | 0 |
| haproxy-sem-accept | 0 | 60 | 3 | 57 | 0 | 57 | 3/60 | 4 |
| haproxy-sem-accept | 55 | 60 | 0 | 60 | 0 | 60 | 0/60 | 0 |
| haproxy-relato | 0 | 60 | 60 | 0 | 0 | 0 | 60/60 | 6 |
| haproxy-relato | 55 | 60 | 0 | 60 | 0 | 60 | 0/60 | 60 |
| nginx | 0 | 60 | 60 | 0 | 0 | 0 | 60/60 | 6 |
| nginx | 55 | 60 | 60 | 0 | 0 | 0 | 60/60 | 0 |
| envoy | 0 | 60 | 60 | 0 | 0 | 0 | 60/60 | 5 |
| envoy | 55 | 60 | 60 | 0 | 0 | 0 | 60/60 | 0 |

## Parte 2: resultado por condição (captura no inspetor)

| inspetor | cliente | grupo | MTU | espaçamento (ms) | n | rota correta | rota padrão | outra rota | reiniciada (RST) | encerrada (FIN) | tempo esgotado | outro | segmentos (conexões) | SNI fora do 1º seg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| traefik-3.6.10 | openssl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | openssl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | openssl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.10 | openssl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.10 | openssl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.10 | openssl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.10 | openssl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | openssl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | openssl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | openssl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | openssl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | openssl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | curl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.10 | curl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.10 | curl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.10 | curl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.10 | curl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.10 | curl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.10 | curl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | curl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | curl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | curl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | curl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | curl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.10 | chromium | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |
| traefik-3.6.10 | chromium | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 8/20 |
| traefik-3.6.10 | chromium | hibrido | 1420 | 0 | 20 | 19 | 0 | 0 | 0 | 0 | 0 | 1 | 2 (20) | 8/20 |
| traefik-3.6.10 | chromium | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 9/20 |
| traefik-3.6.10 | chromium | hibrido | 1280 | 0 | 20 | 19 | 0 | 0 | 0 | 0 | 0 | 1 | 2 (20) | 7/20 |
| traefik-3.6.10 | chromium | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 12/20 |
| traefik-3.6.11 | openssl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | openssl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | openssl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.11 | openssl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.11 | openssl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.11 | openssl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.11 | openssl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | openssl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | openssl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | openssl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | openssl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | openssl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | curl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.11 | curl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.11 | curl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.11 | curl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.11 | curl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.11 | curl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.6.11 | curl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | curl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | curl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | curl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | curl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | curl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.6.11 | chromium | hibrido | 1500 | 0 | 20 | 19 | 0 | 0 | 0 | 0 | 0 | 1 | 2 (20) | 14/20 |
| traefik-3.6.11 | chromium | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| traefik-3.6.11 | chromium | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 5/20 |
| traefik-3.6.11 | chromium | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 12/20 |
| traefik-3.6.11 | chromium | hibrido | 1280 | 0 | 20 | 19 | 0 | 0 | 0 | 0 | 0 | 1 | 2 (20) | 13/20 |
| traefik-3.6.11 | chromium | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |
| traefik-3.8.2 | openssl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | openssl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | openssl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.8.2 | openssl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.8.2 | openssl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.8.2 | openssl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.8.2 | openssl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | openssl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | openssl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | openssl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | openssl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | openssl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | curl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.8.2 | curl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.8.2 | curl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.8.2 | curl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.8.2 | curl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.8.2 | curl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-3.8.2 | curl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | curl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | curl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | curl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | curl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | curl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-3.8.2 | chromium | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |
| traefik-3.8.2 | chromium | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |
| traefik-3.8.2 | chromium | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 7/20 |
| traefik-3.8.2 | chromium | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 12/20 |
| traefik-3.8.2 | chromium | hibrido | 1280 | 0 | 20 | 19 | 0 | 0 | 0 | 0 | 0 | 1 | 2 (20) | 11/20 |
| traefik-3.8.2 | chromium | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 16/20 |
| traefik-2.11.40 | openssl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | openssl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | openssl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.40 | openssl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.40 | openssl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.40 | openssl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.40 | openssl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | openssl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | openssl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | openssl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | openssl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | openssl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | curl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.40 | curl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.40 | curl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.40 | curl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.40 | curl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.40 | curl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.40 | curl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | curl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | curl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | curl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | curl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | curl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.40 | chromium | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 13/20 |
| traefik-2.11.40 | chromium | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 6/20 |
| traefik-2.11.40 | chromium | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 12/20 |
| traefik-2.11.40 | chromium | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 13/20 |
| traefik-2.11.40 | chromium | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 12/20 |
| traefik-2.11.40 | chromium | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| traefik-2.11.41 | openssl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | openssl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | openssl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.41 | openssl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.41 | openssl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.41 | openssl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.41 | openssl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | openssl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | openssl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | openssl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | openssl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | openssl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | curl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.41 | curl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.41 | curl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.41 | curl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.41 | curl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.41 | curl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.41 | curl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | curl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | curl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | curl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | curl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | curl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.41 | chromium | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 8/20 |
| traefik-2.11.41 | chromium | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |
| traefik-2.11.41 | chromium | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 12/20 |
| traefik-2.11.41 | chromium | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| traefik-2.11.41 | chromium | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 8/20 |
| traefik-2.11.41 | chromium | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 9/20 |
| traefik-2.11.66 | openssl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | openssl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | openssl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.66 | openssl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.66 | openssl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.66 | openssl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.66 | openssl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | openssl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | openssl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | openssl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | openssl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | openssl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | curl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.66 | curl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.66 | curl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.66 | curl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.66 | curl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.66 | curl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| traefik-2.11.66 | curl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | curl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | curl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | curl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | curl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | curl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| traefik-2.11.66 | chromium | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |
| traefik-2.11.66 | chromium | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |
| traefik-2.11.66 | chromium | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| traefik-2.11.66 | chromium | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |
| traefik-2.11.66 | chromium | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 14/20 |
| traefik-2.11.66 | chromium | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 9/20 |
| sniproxy-2.4.1 | openssl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | openssl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | openssl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.1 | openssl | hibrido | 1420 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.1 | openssl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.1 | openssl | hibrido | 1280 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.1 | openssl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | openssl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | openssl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | openssl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | openssl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | openssl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | curl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.1 | curl | hibrido | 1500 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.1 | curl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.1 | curl | hibrido | 1420 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.1 | curl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.1 | curl | hibrido | 1280 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.1 | curl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | curl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | curl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | curl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | curl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | curl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.1 | chromium | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 12/20 |
| sniproxy-2.4.1 | chromium | hibrido | 1500 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 9/20 |
| sniproxy-2.4.1 | chromium | hibrido | 1420 | 0 | 20 | 19 | 0 | 0 | 1 | 0 | 0 | 0 | 2 (20) | 10/20 |
| sniproxy-2.4.1 | chromium | hibrido | 1420 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 8/20 |
| sniproxy-2.4.1 | chromium | hibrido | 1280 | 0 | 20 | 16 | 0 | 0 | 4 | 0 | 0 | 0 | 2 (20) | 10/20 |
| sniproxy-2.4.1 | chromium | hibrido | 1280 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 11/20 |
| sniproxy-2.4.2 | openssl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | openssl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | openssl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.2 | openssl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.2 | openssl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.2 | openssl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.2 | openssl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | openssl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | openssl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | openssl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | openssl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | openssl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | curl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.2 | curl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.2 | curl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.2 | curl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.2 | curl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.2 | curl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| sniproxy-2.4.2 | curl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | curl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | curl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | curl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | curl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | curl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| sniproxy-2.4.2 | chromium | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 8/20 |
| sniproxy-2.4.2 | chromium | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| sniproxy-2.4.2 | chromium | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 12/20 |
| sniproxy-2.4.2 | chromium | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 8/20 |
| sniproxy-2.4.2 | chromium | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| sniproxy-2.4.2 | chromium | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 8/20 |
| haproxy-doc | openssl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | openssl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | openssl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-doc | openssl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-doc | openssl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-doc | openssl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-doc | openssl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | openssl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | openssl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | openssl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | openssl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | openssl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | curl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-doc | curl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-doc | curl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-doc | curl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-doc | curl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-doc | curl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-doc | curl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | curl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | curl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | curl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | curl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | curl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-doc | chromium | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 6/20 |
| haproxy-doc | chromium | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| haproxy-doc | chromium | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| haproxy-doc | chromium | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 8/20 |
| haproxy-doc | chromium | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 7/20 |
| haproxy-doc | chromium | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| haproxy-sem-accept | openssl | hibrido | 1500 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | openssl | hibrido | 1500 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | openssl | hibrido | 1420 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-sem-accept | openssl | hibrido | 1420 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-sem-accept | openssl | hibrido | 1280 | 0 | 20 | 2 | 18 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-sem-accept | openssl | hibrido | 1280 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-sem-accept | openssl | classico | 1500 | 0 | 20 | 1 | 19 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | openssl | classico | 1500 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | openssl | classico | 1420 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | openssl | classico | 1420 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | openssl | classico | 1280 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | openssl | classico | 1280 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | curl | hibrido | 1500 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-sem-accept | curl | hibrido | 1500 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-sem-accept | curl | hibrido | 1420 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-sem-accept | curl | hibrido | 1420 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-sem-accept | curl | hibrido | 1280 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-sem-accept | curl | hibrido | 1280 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-sem-accept | curl | classico | 1500 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | curl | classico | 1500 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | curl | classico | 1420 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | curl | classico | 1420 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | curl | classico | 1280 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | curl | classico | 1280 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-sem-accept | chromium | hibrido | 1500 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |
| haproxy-sem-accept | chromium | hibrido | 1500 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 7/20 |
| haproxy-sem-accept | chromium | hibrido | 1420 | 0 | 20 | 3 | 17 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 9/20 |
| haproxy-sem-accept | chromium | hibrido | 1420 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 13/20 |
| haproxy-sem-accept | chromium | hibrido | 1280 | 0 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 12/20 |
| haproxy-sem-accept | chromium | hibrido | 1280 | 55 | 20 | 0 | 20 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |
| haproxy-relato | openssl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | openssl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | openssl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-relato | openssl | hibrido | 1420 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-relato | openssl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-relato | openssl | hibrido | 1280 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-relato | openssl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | openssl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | openssl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | openssl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | openssl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | openssl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | curl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-relato | curl | hibrido | 1500 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-relato | curl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-relato | curl | hibrido | 1420 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-relato | curl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-relato | curl | hibrido | 1280 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 0/20 |
| haproxy-relato | curl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | curl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | curl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | curl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | curl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | curl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| haproxy-relato | chromium | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| haproxy-relato | chromium | hibrido | 1500 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 7/20 |
| haproxy-relato | chromium | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 7/20 |
| haproxy-relato | chromium | hibrido | 1420 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 8/20 |
| haproxy-relato | chromium | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 9/20 |
| haproxy-relato | chromium | hibrido | 1280 | 55 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 2 (20) | 10/20 |
| nginx | openssl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | openssl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | openssl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| nginx | openssl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| nginx | openssl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| nginx | openssl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| nginx | openssl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | openssl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | openssl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | openssl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | openssl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | openssl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | curl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| nginx | curl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| nginx | curl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| nginx | curl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| nginx | curl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| nginx | curl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| nginx | curl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | curl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | curl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | curl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | curl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | curl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| nginx | chromium | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| nginx | chromium | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |
| nginx | chromium | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 9/20 |
| nginx | chromium | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 8/20 |
| nginx | chromium | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 9/20 |
| nginx | chromium | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 6/20 |
| envoy | openssl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | openssl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | openssl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| envoy | openssl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| envoy | openssl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| envoy | openssl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| envoy | openssl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | openssl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | openssl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | openssl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | openssl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | openssl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | curl | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| envoy | curl | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| envoy | curl | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| envoy | curl | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| envoy | curl | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| envoy | curl | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 0/20 |
| envoy | curl | classico | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | curl | classico | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | curl | classico | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | curl | classico | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | curl | classico | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | curl | classico | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (20) | 0/20 |
| envoy | chromium | hibrido | 1500 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |
| envoy | chromium | hibrido | 1500 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| envoy | chromium | hibrido | 1420 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 11/20 |
| envoy | chromium | hibrido | 1420 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 14/20 |
| envoy | chromium | hibrido | 1280 | 0 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 6/20 |
| envoy | chromium | hibrido | 1280 | 55 | 20 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (20) | 10/20 |

## Comprovação do espaçamento (intervalo entre o 1º e o 2º segmento do ClientHello, no pcap do inspetor)

| inspetor | espaçamento pedido (ms) | conexões com 2+ segmentos | mínimo (ms) | mediana (ms) | máximo (ms) | com intervalo de 50 ms ou mais |
|---|---|---|---|---|---|---|
| traefik-3.6.10 | 0 | 160 | 0,007 | 0,019 | 0,077 | 0/160 |
| traefik-3.6.10 | 55 | 160 | 54,963 | 55,019 | 55,241 | 160/160 |
| traefik-3.6.11 | 0 | 160 | 0,009 | 0,019 | 0,036 | 0/160 |
| traefik-3.6.11 | 55 | 160 | 54,964 | 55,018 | 55,184 | 160/160 |
| traefik-3.8.2 | 0 | 160 | 0,007 | 0,018 | 0,035 | 0/160 |
| traefik-3.8.2 | 55 | 160 | 54,973 | 55,016 | 55,219 | 160/160 |
| traefik-2.11.40 | 0 | 160 | 0,011 | 0,019 | 0,043 | 0/160 |
| traefik-2.11.40 | 55 | 160 | 54,967 | 55,020 | 55,184 | 160/160 |
| traefik-2.11.41 | 0 | 160 | 0,007 | 0,018 | 0,077 | 0/160 |
| traefik-2.11.41 | 55 | 160 | 54,979 | 55,021 | 55,219 | 160/160 |
| traefik-2.11.66 | 0 | 160 | 0,007 | 0,019 | 0,051 | 0/160 |
| traefik-2.11.66 | 55 | 160 | 54,944 | 55,014 | 55,752 | 160/160 |
| sniproxy-2.4.1 | 0 | 160 | 0,008 | 0,018 | 0,044 | 0/160 |
| sniproxy-2.4.1 | 55 | 160 | 54,949 | 55,011 | 55,187 | 160/160 |
| sniproxy-2.4.2 | 0 | 160 | 0,008 | 0,018 | 0,033 | 0/160 |
| sniproxy-2.4.2 | 55 | 160 | 54,964 | 55,020 | 55,234 | 160/160 |
| haproxy-doc | 0 | 160 | 0,007 | 0,018 | 0,031 | 0/160 |
| haproxy-doc | 55 | 160 | 54,977 | 55,014 | 55,235 | 160/160 |
| haproxy-sem-accept | 0 | 160 | 0,008 | 0,017 | 0,053 | 0/160 |
| haproxy-sem-accept | 55 | 160 | 54,971 | 55,016 | 55,184 | 160/160 |
| haproxy-relato | 0 | 160 | 0,017 | 0,034 | 0,063 | 0/160 |
| haproxy-relato | 55 | 160 | 54,958 | 55,011 | 55,248 | 160/160 |
| nginx | 0 | 160 | 0,007 | 0,019 | 0,041 | 0/160 |
| nginx | 55 | 160 | 54,965 | 55,016 | 55,232 | 160/160 |
| envoy | 0 | 160 | 0,010 | 0,018 | 0,052 | 0/160 |
| envoy | 55 | 160 | 54,973 | 55,020 | 55,217 | 160/160 |

## Momento da decisão do inspetor (do último segmento do ClientHello até o SYN ao destino, ClientHello em 2 ou mais segmentos)

Valor negativo: o inspetor abriu a conexão ao destino antes de o ClientHello chegar inteiro. Só entram as conexões em que o ClientHello foi repassado a algum destino.

| inspetor | espaçamento (ms) | conexões | repassadas | mínimo (ms) | mediana (ms) | máximo (ms) | SYN antes do último segmento |
|---|---|---|---|---|---|---|---|
| traefik-3.6.10 | 0 | 160 | 160 | 0,275 | 0,734 | 2,413 | 0/160 |
| traefik-3.6.10 | 55 | 160 | 160 | 0,373 | 1,462 | 2,959 | 0/160 |
| traefik-3.6.11 | 0 | 160 | 160 | 0,116 | 0,205 | 0,528 | 0/160 |
| traefik-3.6.11 | 55 | 160 | 160 | 0,169 | 0,489 | 2,191 | 0/160 |
| traefik-3.8.2 | 0 | 160 | 160 | 0,127 | 0,193 | 9,196 | 0/160 |
| traefik-3.8.2 | 55 | 160 | 160 | 0,154 | 0,471 | 0,802 | 0/160 |
| traefik-2.11.40 | 0 | 160 | 160 | 0,263 | 0,715 | 1,015 | 0/160 |
| traefik-2.11.40 | 55 | 160 | 160 | 0,400 | 1,365 | 2,105 | 0/160 |
| traefik-2.11.41 | 0 | 160 | 160 | 0,088 | 0,164 | 0,538 | 0/160 |
| traefik-2.11.41 | 55 | 160 | 160 | 0,151 | 0,455 | 0,984 | 0/160 |
| traefik-2.11.66 | 0 | 160 | 160 | 0,097 | 0,194 | 0,503 | 0/160 |
| traefik-2.11.66 | 55 | 160 | 160 | 0,151 | 0,437 | 2,868 | 0/160 |
| sniproxy-2.4.1 | 0 | 160 | 155 | 0,316 | 0,479 | 0,784 | 0/155 |
| sniproxy-2.4.1 | 55 | 160 | 0 | NA | NA | NA | NA |
| sniproxy-2.4.2 | 0 | 160 | 160 | 0,299 | 0,466 | 1,511 | 0/160 |
| sniproxy-2.4.2 | 55 | 160 | 160 | 0,356 | 1,117 | 2,112 | 0/160 |
| haproxy-doc | 0 | 160 | 160 | 0,042 | 0,089 | 0,367 | 0/160 |
| haproxy-doc | 55 | 160 | 160 | 0,088 | 0,318 | 0,637 | 0/160 |
| haproxy-sem-accept | 0 | 160 | 160 | -5,375 | -0,410 | 0,212 | 155/160 |
| haproxy-sem-accept | 55 | 160 | 160 | -110,046 | -109,774 | -108,777 | 160/160 |
| haproxy-relato | 0 | 160 | 160 | 0,079 | 0,133 | 0,605 | 0/160 |
| haproxy-relato | 55 | 160 | 0 | NA | NA | NA | NA |
| nginx | 0 | 160 | 160 | 0,040 | 0,095 | 0,281 | 0/160 |
| nginx | 55 | 160 | 160 | 0,111 | 0,311 | 0,664 | 0/160 |
| envoy | 0 | 160 | 160 | 0,139 | 0,224 | 0,472 | 0/160 |
| envoy | 55 | 160 | 160 | 0,205 | 0,619 | 0,988 | 0/160 |

## Controle positivo: middlebox do E4 no lugar do inspetor

| cliente | grupo | MTU | n | segmentos (conexões) | rota correta | reiniciada | outro |
|---|---|---|---|---|---|---|---|
| openssl | hibrido | 1500 | 20 | 1 (20) | 20 | 0 | 0 |
| openssl | hibrido | 1420 | 20 | 2 (20) | 0 | 20 | 0 |
| openssl | hibrido | 1280 | 20 | 2 (20) | 0 | 20 | 0 |
| openssl | classico | 1500 | 20 | 1 (20) | 20 | 0 | 0 |
| openssl | classico | 1420 | 20 | 1 (20) | 20 | 0 | 0 |
| openssl | classico | 1280 | 20 | 1 (20) | 20 | 0 | 0 |
| curl | hibrido | 1500 | 20 | 2 (20) | 0 | 20 | 0 |
| curl | hibrido | 1420 | 20 | 2 (20) | 0 | 20 | 0 |
| curl | hibrido | 1280 | 20 | 2 (20) | 0 | 20 | 0 |
| curl | classico | 1500 | 20 | 1 (20) | 20 | 0 | 0 |
| curl | classico | 1420 | 20 | 1 (20) | 20 | 0 | 0 |
| curl | classico | 1280 | 20 | 1 (20) | 20 | 0 | 0 |
| chromium | hibrido | 1500 | 20 | 2 (20) | 0 | 20 | 0 |
| chromium | hibrido | 1420 | 20 | 2 (20) | 0 | 20 | 0 |
| chromium | hibrido | 1280 | 20 | 2 (20) | 0 | 20 | 0 |

## Checagens de sanidade

- [OK] mesmo número de conexões em todas as condições: 414 condições com 20 conexões
- [OK] ClientHello encontrado no pcap em 8280/8280 conexões
- [OK] leitura própria do ClientHello confere com o dissector do tshark em 8280/8280 conexões
- [OK] uma única conexão com ClientHello por medição em 8004/8280; nas outras 276, todas do Chromium (0 de outro cliente), a nova conexão veio depois de uma primeira conexão sem rota correta (194) ou por conta própria do navegador, com a primeira já em rota correta (82)
- [OK] primeira conexão fechada pelo próprio cliente antes de qualquer resposta (classe outro): 5 (traefik-3.6.10 chromium MTU 1280 espaçamento 0, traefik-3.6.10 chromium MTU 1420 espaçamento 0, traefik-3.6.11 chromium MTU 1280 espaçamento 0, traefik-3.6.11 chromium MTU 1500 espaçamento 0, traefik-3.8.2 chromium MTU 1280 espaçamento 0)
- [OK] openssl, grupo hibrido: X25519MLKEM768 no key_share em 1680/1680 conexões
- [OK] curl, grupo hibrido: X25519MLKEM768 no key_share em 1680/1680 conexões
- [OK] chromium, grupo hibrido: X25519MLKEM768 no key_share em 1680/1680 conexões
- [OK] openssl, grupo classico: X25519MLKEM768 no key_share em 0/1620 conexões
- [OK] curl, grupo classico: X25519MLKEM768 no key_share em 0/1620 conexões
- [OK] nenhum segmento do ClientHello maior que MTU − 40 bytes (0 conexões fora do limite)
- [OK] Parte 1: handshake completo com o destino pedido em 180/180 conexões
- [OK] com espaçamento, intervalo de pelo menos 50 ms: menor observado 54,944 ms em 2080 conexões
- [OK] sem espaçamento: maior intervalo observado 0,077 ms em 2080 conexões
- [OK] medições com uma única conexão: resultado tirado do pcap compatível com o observado pelo cliente em 7827/7827
- [OK] toda primeira conexão com bytes de resposta tem a conexão do inspetor ao destino identificada pelo random do ClientHello (0 sem identificação)
- [OK] controle positivo, clássico: rota correta em 120/120
- [OK] controle positivo, híbrido em 1 segmento: rota correta em 20/20
- [OK] controle positivo, híbrido em 2 ou mais segmentos: conexão reiniciada em 160/160
