# E5: tabelas geradas de conexoes.csv (20700 conexões)

## Parte 1: posição do server_name, sem inspetor (captura no cliente)

| cliente | MTU | n | ClientHello (B) | segmentos (conexões) | ML-KEM oferecido | SNI fora do 1º seg | proporção | Wilson 95% | atravessa a fronteira | key_share antes do SNI | ordens distintas |
|---|---|---|---|---|---|---|---|---|---|---|---|
| openssl | 1500 | 50 | 1423 a 1423 | 1 (50) | 50/50 | 0/50 | 0,000 | 0,000 a 0,071 | 0 | 0/50 | 1 |
| openssl | 1420 | 50 | 1423 a 1423 | 2 (50) | 50/50 | 0/50 | 0,000 | 0,000 a 0,071 | 0 | 0/50 | 1 |
| openssl | 1280 | 50 | 1423 a 1423 | 2 (50) | 50/50 | 0/50 | 0,000 | 0,000 a 0,071 | 0 | 0/50 | 1 |
| curl | 1500 | 50 | 1572 a 1572 | 2 (50) | 50/50 | 0/50 | 0,000 | 0,000 a 0,071 | 0 | 0/50 | 1 |
| curl | 1420 | 50 | 1572 a 1572 | 2 (50) | 50/50 | 0/50 | 0,000 | 0,000 a 0,071 | 0 | 0/50 | 1 |
| curl | 1280 | 50 | 1572 a 1572 | 2 (50) | 50/50 | 0/50 | 0,000 | 0,000 a 0,071 | 0 | 0/50 | 1 |
| chromium | 1500 | 50 | 1920 a 2016 | 2 (50) | 50/50 | 27/50 | 0,540 | 0,404 a 0,670 | 2 | 29/50 | 50 |
| chromium | 1420 | 50 | 1920 a 2016 | 2 (50) | 50/50 | 17/50 | 0,340 | 0,224 a 0,478 | 0 | 17/50 | 50 |
| chromium | 1280 | 50 | 1920 a 2016 | 2 (50) | 50/50 | 27/50 | 0,540 | 0,404 a 0,670 | 0 | 27/50 | 50 |

## Parte 2: resumo por inspetor (primeiro ClientHello de cada medição)

| inspetor | ClientHello | n | rota correta | rota padrão | outra rota | reiniciada (RST) | encerrada (FIN) | tempo esgotado | outro |
|---|---|---|---|---|---|---|---|---|---|
| traefik-3.6.10 | clássico | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.6.10 | híbrido, 1 segmento | 100 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.6.10 | híbrido, 2 ou mais segmentos | 800 | 800 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.6.11 | clássico | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.6.11 | híbrido, 1 segmento | 100 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.6.11 | híbrido, 2 ou mais segmentos | 800 | 799 | 0 | 0 | 0 | 0 | 0 | 1 |
| traefik-3.8.2 | clássico | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.8.2 | híbrido, 1 segmento | 100 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-3.8.2 | híbrido, 2 ou mais segmentos | 800 | 800 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.40 | clássico | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.40 | híbrido, 1 segmento | 100 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.40 | híbrido, 2 ou mais segmentos | 800 | 800 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.41 | clássico | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.41 | híbrido, 1 segmento | 100 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.41 | híbrido, 2 ou mais segmentos | 800 | 800 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.66 | clássico | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.66 | híbrido, 1 segmento | 100 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| traefik-2.11.66 | híbrido, 2 ou mais segmentos | 800 | 800 | 0 | 0 | 0 | 0 | 0 | 0 |
| sniproxy-2.4.1 | clássico | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| sniproxy-2.4.1 | híbrido, 1 segmento | 100 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| sniproxy-2.4.1 | híbrido, 2 ou mais segmentos | 800 | 394 | 0 | 0 | 6 | 400 | 0 | 0 |
| sniproxy-2.4.2 | clássico | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| sniproxy-2.4.2 | híbrido, 1 segmento | 100 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| sniproxy-2.4.2 | híbrido, 2 ou mais segmentos | 800 | 800 | 0 | 0 | 0 | 0 | 0 | 0 |
| haproxy-doc | clássico | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| haproxy-doc | híbrido, 1 segmento | 100 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| haproxy-doc | híbrido, 2 ou mais segmentos | 800 | 800 | 0 | 0 | 0 | 0 | 0 | 0 |
| haproxy-sem-accept | clássico | 600 | 9 | 591 | 0 | 0 | 0 | 0 | 0 |
| haproxy-sem-accept | híbrido, 1 segmento | 100 | 0 | 100 | 0 | 0 | 0 | 0 | 0 |
| haproxy-sem-accept | híbrido, 2 ou mais segmentos | 800 | 7 | 793 | 0 | 0 | 0 | 0 | 0 |
| haproxy-relato | clássico | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| haproxy-relato | híbrido, 1 segmento | 100 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| haproxy-relato | híbrido, 2 ou mais segmentos | 800 | 399 | 0 | 0 | 0 | 401 | 0 | 0 |
| nginx | clássico | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| nginx | híbrido, 1 segmento | 100 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| nginx | híbrido, 2 ou mais segmentos | 800 | 800 | 0 | 0 | 0 | 0 | 0 | 0 |
| envoy | clássico | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 |
| envoy | híbrido, 1 segmento | 100 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| envoy | híbrido, 2 ou mais segmentos | 800 | 800 | 0 | 0 | 0 | 0 | 0 | 0 |

## Parte 2: proporção de rota correta por posição do server_name e espaçamento (ClientHello híbrido em 2 ou mais segmentos)

Cada célula traz rota correta/n = proporção (intervalo de Wilson de 95%). "Fora" reúne server_name no segundo segmento e atravessando a fronteira.

| inspetor | SNI no 1º seg, sem espaçamento | SNI no 1º seg, 55 ms | SNI fora do 1º seg, sem espaçamento | SNI fora do 1º seg, 55 ms |
|---|---|---|---|---|
| traefik-3.6.10 | 327/327 = 1,000 (0,988 a 1,000) | 321/321 = 1,000 (0,988 a 1,000) | 73/73 = 1,000 (0,950 a 1,000) | 79/79 = 1,000 (0,954 a 1,000) |
| traefik-3.6.11 | 322/322 = 1,000 (0,988 a 1,000) | 327/327 = 1,000 (0,988 a 1,000) | 77/78 = 0,987 (0,931 a 0,998) | 73/73 = 1,000 (0,950 a 1,000) |
| traefik-3.8.2 | 329/329 = 1,000 (0,988 a 1,000) | 321/321 = 1,000 (0,988 a 1,000) | 71/71 = 1,000 (0,949 a 1,000) | 79/79 = 1,000 (0,954 a 1,000) |
| traefik-2.11.40 | 318/318 = 1,000 (0,988 a 1,000) | 328/328 = 1,000 (0,988 a 1,000) | 82/82 = 1,000 (0,955 a 1,000) | 72/72 = 1,000 (0,949 a 1,000) |
| traefik-2.11.41 | 322/322 = 1,000 (0,988 a 1,000) | 324/324 = 1,000 (0,988 a 1,000) | 78/78 = 1,000 (0,953 a 1,000) | 76/76 = 1,000 (0,952 a 1,000) |
| traefik-2.11.66 | 330/330 = 1,000 (0,988 a 1,000) | 326/326 = 1,000 (0,988 a 1,000) | 70/70 = 1,000 (0,948 a 1,000) | 74/74 = 1,000 (0,951 a 1,000) |
| sniproxy-2.4.1 | 316/320 = 0,988 (0,968 a 0,995) | 0/324 = 0,000 (0,000 a 0,012) | 78/80 = 0,975 (0,913 a 0,993) | 0/76 = 0,000 (0,000 a 0,048) |
| sniproxy-2.4.2 | 324/324 = 1,000 (0,988 a 1,000) | 327/327 = 1,000 (0,988 a 1,000) | 76/76 = 1,000 (0,952 a 1,000) | 73/73 = 1,000 (0,950 a 1,000) |
| haproxy-doc | 327/327 = 1,000 (0,988 a 1,000) | 333/333 = 1,000 (0,989 a 1,000) | 73/73 = 1,000 (0,950 a 1,000) | 67/67 = 1,000 (0,946 a 1,000) |
| haproxy-sem-accept | 4/331 = 0,012 (0,005 a 0,031) | 0/318 = 0,000 (0,000 a 0,012) | 3/69 = 0,043 (0,015 a 0,120) | 0/82 = 0,000 (0,000 a 0,045) |
| haproxy-relato | 319/320 = 0,997 (0,983 a 0,999) | 0/325 = 0,000 (0,000 a 0,012) | 80/80 = 1,000 (0,954 a 1,000) | 0/75 = 0,000 (0,000 a 0,049) |
| nginx | 323/323 = 1,000 (0,988 a 1,000) | 324/324 = 1,000 (0,988 a 1,000) | 77/77 = 1,000 (0,952 a 1,000) | 76/76 = 1,000 (0,952 a 1,000) |
| envoy | 322/322 = 1,000 (0,988 a 1,000) | 330/330 = 1,000 (0,988 a 1,000) | 78/78 = 1,000 (0,953 a 1,000) | 70/70 = 1,000 (0,948 a 1,000) |

## Parte 2: resultado cruzado com a posição do server_name e o espaçamento (ClientHello híbrido)

| inspetor | espaçamento (ms) | posição do SNI | n | rota correta | rota padrão | outra rota | reiniciada (RST) | encerrada (FIN) | tempo esgotado | outro | proporção de rota correta | Wilson 95% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| traefik-3.6.10 | 0 | primeiro | 327 | 327 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| traefik-3.6.10 | 0 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| traefik-3.6.10 | 0 | segundo | 73 | 73 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,950 a 1,000 |
| traefik-3.6.10 | 55 | primeiro | 321 | 321 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| traefik-3.6.10 | 55 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| traefik-3.6.10 | 55 | segundo | 79 | 79 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,954 a 1,000 |
| traefik-3.6.11 | 0 | primeiro | 322 | 322 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| traefik-3.6.11 | 0 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| traefik-3.6.11 | 0 | segundo | 78 | 77 | 0 | 0 | 0 | 0 | 0 | 1 | 0,987 | 0,931 a 0,998 |
| traefik-3.6.11 | 55 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| traefik-3.6.11 | 55 | primeiro | 327 | 327 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| traefik-3.6.11 | 55 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| traefik-3.6.11 | 55 | segundo | 72 | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,949 a 1,000 |
| traefik-3.8.2 | 0 | primeiro | 329 | 329 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| traefik-3.8.2 | 0 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| traefik-3.8.2 | 0 | segundo | 71 | 71 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,949 a 1,000 |
| traefik-3.8.2 | 55 | atravessa | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,342 a 1,000 |
| traefik-3.8.2 | 55 | primeiro | 321 | 321 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| traefik-3.8.2 | 55 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| traefik-3.8.2 | 55 | segundo | 77 | 77 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,952 a 1,000 |
| traefik-2.11.40 | 0 | primeiro | 318 | 318 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| traefik-2.11.40 | 0 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| traefik-2.11.40 | 0 | segundo | 82 | 82 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,955 a 1,000 |
| traefik-2.11.40 | 55 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| traefik-2.11.40 | 55 | primeiro | 328 | 328 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| traefik-2.11.40 | 55 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| traefik-2.11.40 | 55 | segundo | 71 | 71 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,949 a 1,000 |
| traefik-2.11.41 | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| traefik-2.11.41 | 0 | primeiro | 322 | 322 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| traefik-2.11.41 | 0 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| traefik-2.11.41 | 0 | segundo | 77 | 77 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,952 a 1,000 |
| traefik-2.11.41 | 55 | primeiro | 324 | 324 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| traefik-2.11.41 | 55 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| traefik-2.11.41 | 55 | segundo | 76 | 76 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,952 a 1,000 |
| traefik-2.11.66 | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| traefik-2.11.66 | 0 | primeiro | 330 | 330 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| traefik-2.11.66 | 0 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| traefik-2.11.66 | 0 | segundo | 69 | 69 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,947 a 1,000 |
| traefik-2.11.66 | 55 | primeiro | 326 | 326 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| traefik-2.11.66 | 55 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| traefik-2.11.66 | 55 | segundo | 74 | 74 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,951 a 1,000 |
| sniproxy-2.4.1 | 0 | atravessa | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,438 a 1,000 |
| sniproxy-2.4.1 | 0 | primeiro | 320 | 316 | 0 | 0 | 4 | 0 | 0 | 0 | 0,988 | 0,968 a 0,995 |
| sniproxy-2.4.1 | 0 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| sniproxy-2.4.1 | 0 | segundo | 77 | 75 | 0 | 0 | 2 | 0 | 0 | 0 | 0,974 | 0,910 a 0,993 |
| sniproxy-2.4.1 | 55 | atravessa | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0,000 | 0,000 a 0,793 |
| sniproxy-2.4.1 | 55 | primeiro | 324 | 0 | 0 | 0 | 0 | 324 | 0 | 0 | 0,000 | 0,000 a 0,012 |
| sniproxy-2.4.1 | 55 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| sniproxy-2.4.1 | 55 | segundo | 75 | 0 | 0 | 0 | 0 | 75 | 0 | 0 | 0,000 | 0,000 a 0,049 |
| sniproxy-2.4.2 | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| sniproxy-2.4.2 | 0 | primeiro | 324 | 324 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| sniproxy-2.4.2 | 0 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| sniproxy-2.4.2 | 0 | segundo | 75 | 75 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,951 a 1,000 |
| sniproxy-2.4.2 | 55 | primeiro | 327 | 327 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| sniproxy-2.4.2 | 55 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| sniproxy-2.4.2 | 55 | segundo | 73 | 73 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,950 a 1,000 |
| haproxy-doc | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| haproxy-doc | 0 | primeiro | 327 | 327 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| haproxy-doc | 0 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| haproxy-doc | 0 | segundo | 72 | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,949 a 1,000 |
| haproxy-doc | 55 | atravessa | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,438 a 1,000 |
| haproxy-doc | 55 | primeiro | 333 | 333 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,989 a 1,000 |
| haproxy-doc | 55 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| haproxy-doc | 55 | segundo | 64 | 64 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,943 a 1,000 |
| haproxy-sem-accept | 0 | primeiro | 331 | 4 | 327 | 0 | 0 | 0 | 0 | 0 | 0,012 | 0,005 a 0,031 |
| haproxy-sem-accept | 0 | primeiro (ClientHello em 1 segmento) | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 0,000 | 0,000 a 0,071 |
| haproxy-sem-accept | 0 | segundo | 69 | 3 | 66 | 0 | 0 | 0 | 0 | 0 | 0,043 | 0,015 a 0,120 |
| haproxy-sem-accept | 55 | primeiro | 318 | 0 | 318 | 0 | 0 | 0 | 0 | 0 | 0,000 | 0,000 a 0,012 |
| haproxy-sem-accept | 55 | primeiro (ClientHello em 1 segmento) | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 0,000 | 0,000 a 0,071 |
| haproxy-sem-accept | 55 | segundo | 82 | 0 | 82 | 0 | 0 | 0 | 0 | 0 | 0,000 | 0,000 a 0,045 |
| haproxy-relato | 0 | primeiro | 320 | 319 | 0 | 0 | 0 | 1 | 0 | 0 | 0,997 | 0,983 a 0,999 |
| haproxy-relato | 0 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| haproxy-relato | 0 | segundo | 80 | 80 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,954 a 1,000 |
| haproxy-relato | 55 | primeiro | 325 | 0 | 0 | 0 | 0 | 325 | 0 | 0 | 0,000 | 0,000 a 0,012 |
| haproxy-relato | 55 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| haproxy-relato | 55 | segundo | 75 | 0 | 0 | 0 | 0 | 75 | 0 | 0 | 0,000 | 0,000 a 0,049 |
| nginx | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| nginx | 0 | primeiro | 323 | 323 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| nginx | 0 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| nginx | 0 | segundo | 76 | 76 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,952 a 1,000 |
| nginx | 55 | primeiro | 324 | 324 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| nginx | 55 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| nginx | 55 | segundo | 76 | 76 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,952 a 1,000 |
| envoy | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| envoy | 0 | primeiro | 322 | 322 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| envoy | 0 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| envoy | 0 | segundo | 77 | 77 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,952 a 1,000 |
| envoy | 55 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,207 a 1,000 |
| envoy | 55 | primeiro | 330 | 330 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,988 a 1,000 |
| envoy | 55 | primeiro (ClientHello em 1 segmento) | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,929 a 1,000 |
| envoy | 55 | segundo | 69 | 69 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,947 a 1,000 |

## Parte 2: controle clássico (X25519) por inspetor

| inspetor | espaçamento (ms) | n | segmentos (conexões) | rota correta | rota padrão | outra rota | reiniciada (RST) | encerrada (FIN) | tempo esgotado | outro | proporção de rota correta | Wilson 95% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| traefik-3.6.10 | 0 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| traefik-3.6.10 | 55 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| traefik-3.6.11 | 0 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| traefik-3.6.11 | 55 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| traefik-3.8.2 | 0 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| traefik-3.8.2 | 55 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| traefik-2.11.40 | 0 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| traefik-2.11.40 | 55 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| traefik-2.11.41 | 0 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| traefik-2.11.41 | 55 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| traefik-2.11.66 | 0 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| traefik-2.11.66 | 55 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| sniproxy-2.4.1 | 0 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| sniproxy-2.4.1 | 55 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| sniproxy-2.4.2 | 0 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| sniproxy-2.4.2 | 55 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| haproxy-doc | 0 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| haproxy-doc | 55 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| haproxy-sem-accept | 0 | 300 | 1 (300) | 9 | 291 | 0 | 0 | 0 | 0 | 0 | 0,030 | 0,016 a 0,056 |
| haproxy-sem-accept | 55 | 300 | 1 (300) | 0 | 300 | 0 | 0 | 0 | 0 | 0 | 0,000 | 0,000 a 0,013 |
| haproxy-relato | 0 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| haproxy-relato | 55 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| nginx | 0 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| nginx | 55 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| envoy | 0 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |
| envoy | 55 | 300 | 1 (300) | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 1,000 | 0,987 a 1,000 |

## Parte 2: novas tentativas do Chromium

A unidade de análise é a primeira conexão. Esta tabela mostra, à parte, quantas navegações terminaram com a resposta do destino pedido só por causa de uma nova conexão aberta pelo próprio navegador.

| inspetor | espaçamento (ms) | navegações | 1ª conexão com rota correta | 1ª conexão sem rota correta | dessas, terminaram bem pela nova tentativa | dessas, terminaram em erro | navegações que terminaram bem | navegações com mais de um ClientHello |
|---|---|---|---|---|---|---|---|---|
| traefik-3.6.10 | 0 | 150 | 150 | 0 | 0 | 0 | 150/150 | 2 |
| traefik-3.6.10 | 55 | 150 | 150 | 0 | 0 | 0 | 150/150 | 70 |
| traefik-3.6.11 | 0 | 150 | 149 | 1 | 1 | 0 | 150/150 | 1 |
| traefik-3.6.11 | 55 | 150 | 150 | 0 | 0 | 0 | 150/150 | 88 |
| traefik-3.8.2 | 0 | 150 | 150 | 0 | 0 | 0 | 150/150 | 0 |
| traefik-3.8.2 | 55 | 150 | 150 | 0 | 0 | 0 | 150/150 | 75 |
| traefik-2.11.40 | 0 | 150 | 150 | 0 | 0 | 0 | 150/150 | 0 |
| traefik-2.11.40 | 55 | 150 | 150 | 0 | 0 | 0 | 150/150 | 67 |
| traefik-2.11.41 | 0 | 150 | 150 | 0 | 0 | 0 | 150/150 | 0 |
| traefik-2.11.41 | 55 | 150 | 150 | 0 | 0 | 0 | 150/150 | 71 |
| traefik-2.11.66 | 0 | 150 | 150 | 0 | 0 | 0 | 150/150 | 0 |
| traefik-2.11.66 | 55 | 150 | 150 | 0 | 0 | 0 | 150/150 | 70 |
| sniproxy-2.4.1 | 0 | 150 | 144 | 6 | 6 | 0 | 150/150 | 6 |
| sniproxy-2.4.1 | 55 | 150 | 0 | 150 | 0 | 150 | 0/150 | 150 |
| sniproxy-2.4.2 | 0 | 150 | 150 | 0 | 0 | 0 | 150/150 | 0 |
| sniproxy-2.4.2 | 55 | 150 | 150 | 0 | 0 | 0 | 150/150 | 64 |
| haproxy-doc | 0 | 150 | 150 | 0 | 0 | 0 | 150/150 | 0 |
| haproxy-doc | 55 | 150 | 150 | 0 | 0 | 0 | 150/150 | 81 |
| haproxy-sem-accept | 0 | 150 | 5 | 145 | 0 | 145 | 5/150 | 0 |
| haproxy-sem-accept | 55 | 150 | 0 | 150 | 0 | 150 | 0/150 | 6 |
| haproxy-relato | 0 | 150 | 150 | 0 | 0 | 0 | 150/150 | 0 |
| haproxy-relato | 55 | 150 | 0 | 150 | 0 | 150 | 0/150 | 150 |
| nginx | 0 | 150 | 150 | 0 | 0 | 0 | 150/150 | 0 |
| nginx | 55 | 150 | 150 | 0 | 0 | 0 | 150/150 | 67 |
| envoy | 0 | 150 | 150 | 0 | 0 | 0 | 150/150 | 0 |
| envoy | 55 | 150 | 150 | 0 | 0 | 0 | 150/150 | 70 |

## Parte 2: resultado por condição (captura no inspetor)

| inspetor | cliente | grupo | MTU | espaçamento (ms) | n | rota correta | rota padrão | outra rota | reiniciada (RST) | encerrada (FIN) | tempo esgotado | outro | segmentos (conexões) | SNI fora do 1º seg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| traefik-3.6.10 | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.10 | openssl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.10 | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.10 | openssl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.10 | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.10 | curl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.10 | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.10 | curl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.10 | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.10 | curl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.10 | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.10 | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 23/50 |
| traefik-3.6.10 | chromium | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 27/50 |
| traefik-3.6.10 | chromium | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 27/50 |
| traefik-3.6.10 | chromium | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 25/50 |
| traefik-3.6.10 | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 23/50 |
| traefik-3.6.10 | chromium | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 27/50 |
| traefik-3.6.11 | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.11 | openssl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.11 | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.11 | openssl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.11 | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.11 | curl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.11 | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.11 | curl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.11 | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.11 | curl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.6.11 | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.6.11 | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 28/50 |
| traefik-3.6.11 | chromium | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 21/50 |
| traefik-3.6.11 | chromium | hibrido | 1420 | 0 | 50 | 49 | 0 | 0 | 0 | 0 | 0 | 1 | 2 (50) | 27/50 |
| traefik-3.6.11 | chromium | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 26/50 |
| traefik-3.6.11 | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 23/50 |
| traefik-3.6.11 | chromium | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 26/50 |
| traefik-3.8.2 | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.8.2 | openssl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.8.2 | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.8.2 | openssl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.8.2 | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.8.2 | curl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.8.2 | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.8.2 | curl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.8.2 | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.8.2 | curl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-3.8.2 | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-3.8.2 | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 22/50 |
| traefik-3.8.2 | chromium | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 31/50 |
| traefik-3.8.2 | chromium | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 28/50 |
| traefik-3.8.2 | chromium | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 23/50 |
| traefik-3.8.2 | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 21/50 |
| traefik-3.8.2 | chromium | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 25/50 |
| traefik-2.11.40 | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.40 | openssl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.40 | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.40 | openssl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.40 | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.40 | curl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.40 | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.40 | curl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.40 | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.40 | curl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.40 | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.40 | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 23/50 |
| traefik-2.11.40 | chromium | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 21/50 |
| traefik-2.11.40 | chromium | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 27/50 |
| traefik-2.11.40 | chromium | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 26/50 |
| traefik-2.11.40 | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 32/50 |
| traefik-2.11.40 | chromium | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 25/50 |
| traefik-2.11.41 | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.41 | openssl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.41 | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.41 | openssl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.41 | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.41 | curl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.41 | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.41 | curl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.41 | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.41 | curl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.41 | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.41 | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 28/50 |
| traefik-2.11.41 | chromium | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 21/50 |
| traefik-2.11.41 | chromium | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 27/50 |
| traefik-2.11.41 | chromium | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 27/50 |
| traefik-2.11.41 | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 23/50 |
| traefik-2.11.41 | chromium | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 28/50 |
| traefik-2.11.66 | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.66 | openssl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.66 | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.66 | openssl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.66 | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.66 | curl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.66 | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.66 | curl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.66 | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.66 | curl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-2.11.66 | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-2.11.66 | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 26/50 |
| traefik-2.11.66 | chromium | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 23/50 |
| traefik-2.11.66 | chromium | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 24/50 |
| traefik-2.11.66 | chromium | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 29/50 |
| traefik-2.11.66 | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 20/50 |
| traefik-2.11.66 | chromium | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 22/50 |
| sniproxy-2.4.1 | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.1 | openssl | hibrido | 1420 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.1 | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.1 | openssl | hibrido | 1280 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.1 | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.1 | curl | hibrido | 1500 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.1 | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.1 | curl | hibrido | 1420 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.1 | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.1 | curl | hibrido | 1280 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.1 | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.1 | chromium | hibrido | 1500 | 0 | 50 | 48 | 0 | 0 | 2 | 0 | 0 | 0 | 2 (50) | 25/50 |
| sniproxy-2.4.1 | chromium | hibrido | 1500 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 27/50 |
| sniproxy-2.4.1 | chromium | hibrido | 1420 | 0 | 50 | 49 | 0 | 0 | 1 | 0 | 0 | 0 | 2 (50) | 27/50 |
| sniproxy-2.4.1 | chromium | hibrido | 1420 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 22/50 |
| sniproxy-2.4.1 | chromium | hibrido | 1280 | 0 | 50 | 47 | 0 | 0 | 3 | 0 | 0 | 0 | 2 (50) | 28/50 |
| sniproxy-2.4.1 | chromium | hibrido | 1280 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 27/50 |
| sniproxy-2.4.2 | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.2 | openssl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.2 | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.2 | openssl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.2 | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.2 | curl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.2 | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.2 | curl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.2 | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.2 | curl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| sniproxy-2.4.2 | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| sniproxy-2.4.2 | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 26/50 |
| sniproxy-2.4.2 | chromium | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 27/50 |
| sniproxy-2.4.2 | chromium | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 23/50 |
| sniproxy-2.4.2 | chromium | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 27/50 |
| sniproxy-2.4.2 | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 27/50 |
| sniproxy-2.4.2 | chromium | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 19/50 |
| haproxy-doc | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-doc | openssl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-doc | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-doc | openssl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-doc | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-doc | curl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-doc | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-doc | curl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-doc | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-doc | curl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-doc | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-doc | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 22/50 |
| haproxy-doc | chromium | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 21/50 |
| haproxy-doc | chromium | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 26/50 |
| haproxy-doc | chromium | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 24/50 |
| haproxy-doc | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 25/50 |
| haproxy-doc | chromium | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 22/50 |
| haproxy-sem-accept | openssl | hibrido | 1500 | 0 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | openssl | hibrido | 1500 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | openssl | hibrido | 1420 | 0 | 50 | 2 | 48 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-sem-accept | openssl | hibrido | 1420 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-sem-accept | openssl | hibrido | 1280 | 0 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-sem-accept | openssl | hibrido | 1280 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-sem-accept | openssl | classico | 1500 | 0 | 50 | 5 | 45 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | openssl | classico | 1500 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | openssl | classico | 1420 | 0 | 50 | 4 | 46 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | openssl | classico | 1420 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | openssl | classico | 1280 | 0 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | openssl | classico | 1280 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | curl | hibrido | 1500 | 0 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-sem-accept | curl | hibrido | 1500 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-sem-accept | curl | hibrido | 1420 | 0 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-sem-accept | curl | hibrido | 1420 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-sem-accept | curl | hibrido | 1280 | 0 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-sem-accept | curl | hibrido | 1280 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-sem-accept | curl | classico | 1500 | 0 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | curl | classico | 1500 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | curl | classico | 1420 | 0 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | curl | classico | 1420 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | curl | classico | 1280 | 0 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | curl | classico | 1280 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-sem-accept | chromium | hibrido | 1500 | 0 | 50 | 2 | 48 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 21/50 |
| haproxy-sem-accept | chromium | hibrido | 1500 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 23/50 |
| haproxy-sem-accept | chromium | hibrido | 1420 | 0 | 50 | 1 | 49 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 22/50 |
| haproxy-sem-accept | chromium | hibrido | 1420 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 30/50 |
| haproxy-sem-accept | chromium | hibrido | 1280 | 0 | 50 | 2 | 48 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 26/50 |
| haproxy-sem-accept | chromium | hibrido | 1280 | 55 | 50 | 0 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 29/50 |
| haproxy-relato | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-relato | openssl | hibrido | 1420 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-relato | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-relato | openssl | hibrido | 1280 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-relato | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-relato | curl | hibrido | 1500 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-relato | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-relato | curl | hibrido | 1420 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-relato | curl | hibrido | 1280 | 0 | 50 | 49 | 0 | 0 | 0 | 1 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-relato | curl | hibrido | 1280 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 0/50 |
| haproxy-relato | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| haproxy-relato | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 25/50 |
| haproxy-relato | chromium | hibrido | 1500 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 26/50 |
| haproxy-relato | chromium | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 23/50 |
| haproxy-relato | chromium | hibrido | 1420 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 24/50 |
| haproxy-relato | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 32/50 |
| haproxy-relato | chromium | hibrido | 1280 | 55 | 50 | 0 | 0 | 0 | 0 | 50 | 0 | 0 | 2 (50) | 25/50 |
| nginx | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| nginx | openssl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| nginx | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| nginx | openssl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| nginx | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| nginx | curl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| nginx | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| nginx | curl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| nginx | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| nginx | curl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| nginx | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| nginx | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 25/50 |
| nginx | chromium | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 24/50 |
| nginx | chromium | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 27/50 |
| nginx | chromium | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 30/50 |
| nginx | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 25/50 |
| nginx | chromium | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 22/50 |
| envoy | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| envoy | openssl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| envoy | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| envoy | openssl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| envoy | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| envoy | curl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| envoy | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| envoy | curl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| envoy | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| envoy | curl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| envoy | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| envoy | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 19/50 |
| envoy | chromium | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 27/50 |
| envoy | chromium | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 32/50 |
| envoy | chromium | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 23/50 |
| envoy | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 27/50 |
| envoy | chromium | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 20/50 |

## Comprovação do espaçamento (intervalo entre o 1º e o 2º segmento do ClientHello, no pcap do inspetor)

| inspetor | espaçamento pedido (ms) | conexões com 2+ segmentos | mínimo (ms) | mediana (ms) | máximo (ms) | com intervalo de 50 ms ou mais |
|---|---|---|---|---|---|---|
| traefik-3.6.10 | 0 | 400 | 0,003 | 0,009 | 0,133 | 0/400 |
| traefik-3.6.10 | 55 | 400 | 47,719 | 56,581 | 64,453 | 399/400 |
| traefik-3.6.11 | 0 | 400 | 0,001 | 0,009 | 0,060 | 0/400 |
| traefik-3.6.11 | 55 | 400 | 54,956 | 56,802 | 65,155 | 400/400 |
| traefik-3.8.2 | 0 | 400 | 0,003 | 0,009 | 0,077 | 0/400 |
| traefik-3.8.2 | 55 | 400 | 54,959 | 56,582 | 65,048 | 400/400 |
| traefik-2.11.40 | 0 | 400 | 0,002 | 0,009 | 0,052 | 0/400 |
| traefik-2.11.40 | 55 | 400 | 54,968 | 56,644 | 65,061 | 400/400 |
| traefik-2.11.41 | 0 | 400 | 0,002 | 0,009 | 0,088 | 0/400 |
| traefik-2.11.41 | 55 | 400 | 54,883 | 56,658 | 65,077 | 400/400 |
| traefik-2.11.66 | 0 | 400 | 0,001 | 0,009 | 0,072 | 0/400 |
| traefik-2.11.66 | 55 | 400 | 54,358 | 56,889 | 65,120 | 400/400 |
| sniproxy-2.4.1 | 0 | 400 | 0,003 | 0,010 | 0,063 | 0/400 |
| sniproxy-2.4.1 | 55 | 400 | 54,982 | 56,032 | 63,834 | 400/400 |
| sniproxy-2.4.2 | 0 | 400 | 0,003 | 0,009 | 0,039 | 0/400 |
| sniproxy-2.4.2 | 55 | 400 | 54,627 | 56,861 | 65,182 | 400/400 |
| haproxy-doc | 0 | 400 | 0,003 | 0,010 | 0,043 | 0/400 |
| haproxy-doc | 55 | 400 | 54,929 | 56,445 | 60,111 | 400/400 |
| haproxy-sem-accept | 0 | 400 | 0,003 | 0,009 | 0,085 | 0/400 |
| haproxy-sem-accept | 55 | 400 | 54,939 | 56,855 | 65,123 | 400/400 |
| haproxy-relato | 0 | 400 | 0,020 | 0,039 | 0,207 | 0/400 |
| haproxy-relato | 55 | 400 | 54,971 | 56,138 | 60,208 | 400/400 |
| nginx | 0 | 400 | 0,002 | 0,009 | 0,036 | 0/400 |
| nginx | 55 | 400 | 54,916 | 56,850 | 69,764 | 400/400 |
| envoy | 0 | 400 | 0,003 | 0,009 | 0,049 | 0/400 |
| envoy | 55 | 400 | 54,967 | 56,364 | 82,706 | 400/400 |

## Momento da decisão do inspetor (do último segmento do ClientHello até o SYN ao destino, ClientHello em 2 ou mais segmentos)

Valor negativo: o inspetor abriu a conexão ao destino antes de o ClientHello chegar inteiro. Só entram as conexões em que o ClientHello foi repassado a algum destino.

| inspetor | espaçamento (ms) | conexões | repassadas | mínimo (ms) | mediana (ms) | máximo (ms) | SYN antes do último segmento |
|---|---|---|---|---|---|---|---|
| traefik-3.6.10 | 0 | 400 | 400 | 0,147 | 0,243 | 8,544 | 0/400 |
| traefik-3.6.10 | 55 | 400 | 400 | 0,262 | 0,905 | 12,372 | 0/400 |
| traefik-3.6.11 | 0 | 400 | 400 | 0,044 | 0,106 | 5,603 | 0/400 |
| traefik-3.6.11 | 55 | 400 | 400 | 0,112 | 0,436 | 1,932 | 0/400 |
| traefik-3.8.2 | 0 | 400 | 400 | 0,047 | 0,090 | 1,332 | 0/400 |
| traefik-3.8.2 | 55 | 400 | 400 | 0,114 | 0,378 | 2,001 | 0/400 |
| traefik-2.11.40 | 0 | 400 | 400 | 0,137 | 0,219 | 2,681 | 0/400 |
| traefik-2.11.40 | 55 | 400 | 400 | 0,245 | 0,806 | 4,006 | 0/400 |
| traefik-2.11.41 | 0 | 400 | 400 | 0,039 | 0,083 | 2,285 | 0/400 |
| traefik-2.11.41 | 55 | 400 | 400 | 0,103 | 0,365 | 2,171 | 0/400 |
| traefik-2.11.66 | 0 | 400 | 400 | 0,038 | 0,081 | 4,699 | 0/400 |
| traefik-2.11.66 | 55 | 400 | 400 | 0,100 | 0,328 | 1,910 | 0/400 |
| sniproxy-2.4.1 | 0 | 400 | 394 | 0,114 | 0,277 | 3,775 | 0/394 |
| sniproxy-2.4.1 | 55 | 400 | 0 | NA | NA | NA | NA |
| sniproxy-2.4.2 | 0 | 400 | 400 | 0,127 | 0,256 | 4,155 | 0/400 |
| sniproxy-2.4.2 | 55 | 400 | 400 | 0,274 | 0,796 | 13,611 | 0/400 |
| haproxy-doc | 0 | 400 | 400 | 0,020 | 0,042 | 2,357 | 0/400 |
| haproxy-doc | 55 | 400 | 400 | 0,077 | 0,272 | 1,840 | 0/400 |
| haproxy-sem-accept | 0 | 400 | 400 | -1,019 | -0,181 | 0,886 | 388/400 |
| haproxy-sem-accept | 55 | 400 | 400 | -129,865 | -114,144 | -109,205 | 400/400 |
| haproxy-relato | 0 | 400 | 399 | 0,019 | 0,072 | 0,659 | 0/399 |
| haproxy-relato | 55 | 400 | 0 | NA | NA | NA | NA |
| nginx | 0 | 400 | 400 | 0,019 | 0,040 | 0,223 | 0/400 |
| nginx | 55 | 400 | 400 | 0,065 | 0,289 | 1,637 | 0/400 |
| envoy | 0 | 400 | 400 | 0,044 | 0,108 | 1,195 | 0/400 |
| envoy | 55 | 400 | 400 | 0,142 | 0,530 | 6,379 | 0/400 |

## Controle positivo: middlebox do E4 no lugar do inspetor

| cliente | grupo | MTU | n | segmentos (conexões) | rota correta | reiniciada | outro |
|---|---|---|---|---|---|---|---|
| openssl | hibrido | 1500 | 50 | 1 (50) | 50 | 0 | 0 |
| openssl | hibrido | 1420 | 50 | 2 (50) | 0 | 50 | 0 |
| openssl | hibrido | 1280 | 50 | 2 (50) | 0 | 50 | 0 |
| openssl | classico | 1500 | 50 | 1 (50) | 50 | 0 | 0 |
| openssl | classico | 1420 | 50 | 1 (50) | 50 | 0 | 0 |
| openssl | classico | 1280 | 50 | 1 (50) | 50 | 0 | 0 |
| curl | hibrido | 1500 | 50 | 2 (50) | 0 | 50 | 0 |
| curl | hibrido | 1420 | 50 | 2 (50) | 0 | 50 | 0 |
| curl | hibrido | 1280 | 50 | 2 (50) | 0 | 50 | 0 |
| curl | classico | 1500 | 50 | 1 (50) | 50 | 0 | 0 |
| curl | classico | 1420 | 50 | 1 (50) | 50 | 0 | 0 |
| curl | classico | 1280 | 50 | 1 (50) | 50 | 0 | 0 |
| chromium | hibrido | 1500 | 50 | 2 (50) | 0 | 50 | 0 |
| chromium | hibrido | 1420 | 50 | 2 (50) | 0 | 50 | 0 |
| chromium | hibrido | 1280 | 50 | 2 (50) | 0 | 50 | 0 |

## Checagens de sanidade

- [OK] mesmo número de conexões em todas as condições: 414 condições com 50 conexões
- [OK] ClientHello encontrado no pcap em 20700/20700 conexões
- [OK] leitura própria do ClientHello confere com o dissector do tshark em 20700/20700 conexões
- [OK] uma única conexão com ClientHello por medição em 19512/20700; nas outras 1188, todas do Chromium (0 de outro cliente), a nova conexão veio depois de uma primeira conexão sem rota correta (463) ou por conta própria do navegador, com a primeira já em rota correta (725)
- [OK] primeira conexão fechada pelo próprio cliente antes de qualquer resposta (classe outro): 1 (traefik-3.6.11 chromium MTU 1420 espaçamento 0)
- [OK] openssl, grupo hibrido: X25519MLKEM768 no key_share em 4200/4200 conexões
- [OK] curl, grupo hibrido: X25519MLKEM768 no key_share em 4200/4200 conexões
- [OK] chromium, grupo hibrido: X25519MLKEM768 no key_share em 4200/4200 conexões
- [OK] openssl, grupo classico: X25519MLKEM768 no key_share em 0/4050 conexões
- [OK] curl, grupo classico: X25519MLKEM768 no key_share em 0/4050 conexões
- [OK] nenhum segmento do ClientHello maior que MTU − 40 bytes (0 conexões fora do limite)
- [OK] Parte 1: handshake completo com o destino pedido em 450/450 conexões
- [FALHA] com espaçamento, intervalo de pelo menos 50 ms: menor observado 47,719 ms em 5200 conexões
- [OK] sem espaçamento: maior intervalo observado 0,207 ms em 5200 conexões
- [OK] medições com uma única conexão: resultado tirado do pcap compatível com o observado pelo cliente em 19062/19062
- [OK] toda primeira conexão com bytes de resposta tem a conexão do inspetor ao destino identificada pelo random do ClientHello (0 sem identificação)
- [OK] controle positivo, clássico: rota correta em 300/300
- [OK] controle positivo, híbrido em 1 segmento: rota correta em 50/50
- [OK] controle positivo, híbrido em 2 ou mais segmentos: conexão reiniciada em 400/400
