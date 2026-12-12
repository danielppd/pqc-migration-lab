# E5: tabelas geradas de conexoes.csv (4200 conexões)

## Parte 1: posição do server_name, sem inspetor (captura no cliente)

| cliente | MTU | n | ClientHello (B) | segmentos (conexões) | ML-KEM oferecido | SNI fora do 1º seg | proporção | Wilson 95% | atravessa a fronteira | key_share antes do SNI | ordens distintas |
|---|---|---|---|---|---|---|---|---|---|---|---|
| openssl | 1500 | 50 | 1423 a 1423 | 1 (50) | 50/50 | 0/50 | 0,000 | 0,000 a 0,071 | 0 | 0/50 | 1 |
| openssl | 1420 | 50 | 1423 a 1423 | 2 (50) | 50/50 | 0/50 | 0,000 | 0,000 a 0,071 | 0 | 0/50 | 1 |
| openssl | 1280 | 50 | 1423 a 1423 | 2 (50) | 50/50 | 0/50 | 0,000 | 0,000 a 0,071 | 0 | 0/50 | 1 |
| curl | 1500 | 50 | 1572 a 1572 | 2 (50) | 50/50 | 0/50 | 0,000 | 0,000 a 0,071 | 0 | 0/50 | 1 |
| curl | 1420 | 50 | 1572 a 1572 | 2 (50) | 50/50 | 0/50 | 0,000 | 0,000 a 0,071 | 0 | 0/50 | 1 |
| curl | 1280 | 50 | 1572 a 1572 | 2 (50) | 50/50 | 0/50 | 0,000 | 0,000 a 0,071 | 0 | 0/50 | 1 |
| chromium | 1500 | 50 | 1920 a 2016 | 2 (50) | 50/50 | 22/50 | 0,440 | 0,312 a 0,577 | 0 | 24/50 | 50 |
| chromium | 1420 | 50 | 1920 a 2016 | 2 (50) | 50/50 | 27/50 | 0,540 | 0,404 a 0,670 | 0 | 27/50 | 50 |
| chromium | 1280 | 50 | 1920 a 2016 | 2 (50) | 50/50 | 21/50 | 0,420 | 0,294 a 0,558 | 0 | 21/50 | 50 |

## Parte 2: resultado por condição, com Traefik (captura no inspetor)

| inspetor | cliente | grupo | MTU | espaçamento (ms) | n | rota correta | rota padrão | outra rota | reiniciada | tempo esgotado | outro | segmentos (conexões) | SNI fora do 1º seg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| traefik-v2 | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v2 | openssl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v2 | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v2 | openssl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v2 | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v2 | curl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v2 | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v2 | curl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v2 | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v2 | curl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v2 | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v2 | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 24/50 |
| traefik-v2 | chromium | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 31/50 |
| traefik-v2 | chromium | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 24/50 |
| traefik-v2 | chromium | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 17/50 |
| traefik-v2 | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 20/50 |
| traefik-v2 | chromium | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 29/50 |
| traefik-v3 | openssl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | openssl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | openssl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v3 | openssl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v3 | openssl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v3 | openssl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v3 | openssl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | openssl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | openssl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | openssl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | openssl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | openssl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | curl | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v3 | curl | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v3 | curl | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v3 | curl | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v3 | curl | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v3 | curl | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 0/50 |
| traefik-v3 | curl | classico | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | curl | classico | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | curl | classico | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | curl | classico | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | curl | classico | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | curl | classico | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 (50) | 0/50 |
| traefik-v3 | chromium | hibrido | 1500 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 18/50 |
| traefik-v3 | chromium | hibrido | 1500 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 21/50 |
| traefik-v3 | chromium | hibrido | 1420 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 24/50 |
| traefik-v3 | chromium | hibrido | 1420 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 26/50 |
| traefik-v3 | chromium | hibrido | 1280 | 0 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 19/50 |
| traefik-v3 | chromium | hibrido | 1280 | 55 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 2 (50) | 28/50 |

## Parte 2: resultado cruzado com a posição do server_name (ClientHello híbrido)

| inspetor | espaçamento (ms) | posição do SNI | n | rota correta | rota padrão | outra rota | reiniciada | tempo esgotado | outro |
|---|---|---|---|---|---|---|---|---|---|
| traefik-v2 | 0 | primeiro | 382 | 382 | 0 | 0 | 0 | 0 | 0 |
| traefik-v2 | 0 | segundo | 68 | 68 | 0 | 0 | 0 | 0 | 0 |
| traefik-v2 | 55 | atravessa | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| traefik-v2 | 55 | primeiro | 373 | 373 | 0 | 0 | 0 | 0 | 0 |
| traefik-v2 | 55 | segundo | 75 | 75 | 0 | 0 | 0 | 0 | 0 |
| traefik-v3 | 0 | atravessa | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| traefik-v3 | 0 | primeiro | 389 | 389 | 0 | 0 | 0 | 0 | 0 |
| traefik-v3 | 0 | segundo | 60 | 60 | 0 | 0 | 0 | 0 | 0 |
| traefik-v3 | 55 | primeiro | 375 | 375 | 0 | 0 | 0 | 0 | 0 |
| traefik-v3 | 55 | segundo | 75 | 75 | 0 | 0 | 0 | 0 | 0 |

## Comprovação do espaçamento (intervalo entre o 1º e o 2º segmento do ClientHello, no pcap do inspetor)

| inspetor | espaçamento pedido (ms) | conexões com 2+ segmentos | mínimo (ms) | mediana (ms) | máximo (ms) | com intervalo de 50 ms ou mais |
|---|---|---|---|---|---|---|
| traefik-v2 | 0 | 400 | 0,004 | 0,024 | 0,370 | 0/400 |
| traefik-v2 | 55 | 400 | 54,866 | 56,635 | 65,099 | 400/400 |
| traefik-v3 | 0 | 400 | 0,004 | 0,022 | 3,209 | 0/400 |
| traefik-v3 | 55 | 400 | 54,877 | 56,782 | 64,089 | 400/400 |

## Momento da decisão do Traefik (do último segmento do ClientHello até o SYN ao destino, ClientHello em 2 segmentos)

| inspetor | espaçamento (ms) | conexões | mínimo (ms) | mediana (ms) | máximo (ms) | SYN antes do último segmento |
|---|---|---|---|---|---|---|
| traefik-v2 | 0 | 400 | 0,051 | 0,198 | 13,905 | 0/400 |
| traefik-v2 | 55 | 400 | 0,125 | 0,355 | 10,276 | 0/400 |
| traefik-v3 | 0 | 400 | 0,072 | 0,220 | 8,474 | 0/400 |
| traefik-v3 | 55 | 400 | 0,128 | 0,355 | 2,829 | 0/400 |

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

- [OK] mesmo número de conexões em todas as condições: 84 condições com 50 conexões
- [OK] ClientHello encontrado no pcap em 4200/4200 conexões
- [OK] leitura própria do ClientHello confere com o dissector do tshark em 4200/4200 conexões
- [OK] uma única conexão com ClientHello por medição em 3974/4200; nas outras 226, o Chromium refez a conexão após reinício pelo inspetor (150) ou por conta própria, sem reinício e com o mesmo destino nas duas (76)
- [OK] openssl, grupo hibrido: X25519MLKEM768 no key_share em 900/900 conexões
- [OK] curl, grupo hibrido: X25519MLKEM768 no key_share em 900/900 conexões
- [OK] chromium, grupo hibrido: X25519MLKEM768 no key_share em 900/900 conexões
- [OK] openssl, grupo classico: X25519MLKEM768 no key_share em 0/750 conexões
- [OK] curl, grupo classico: X25519MLKEM768 no key_share em 0/750 conexões
- [OK] nenhum segmento do ClientHello maior que MTU − 40 bytes (0 conexões fora do limite)
- [OK] Parte 1: handshake completo com o destino pedido em 450/450 conexões
- [OK] controle clássico sob o Traefik: rota correta em 1200/1200 conexões
- [OK] com espaçamento, intervalo de pelo menos 50 ms: menor observado 54,866 ms em 800 conexões
- [OK] sem espaçamento: maior intervalo observado 3,209 ms em 800 conexões
- [OK] destino lido pelo cliente igual ao destino da conexão aberta pelo Traefik no pcap (0 divergências)
- [OK] controle positivo, clássico: rota correta em 300/300
- [OK] controle positivo, híbrido em 1 segmento: rota correta em 50/50
- [OK] controle positivo, híbrido em 2 ou mais segmentos: conexão reiniciada em 400/400
