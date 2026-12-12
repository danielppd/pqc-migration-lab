# pqc-migration-lab

Artigo e experimentos de uma pesquisa sobre a troca de chaves híbrida X25519MLKEM768 no TLS 1.3, com recorte na fronteira de segmento TCP do ClientHello, em qual segmento fica o SNI e como inspetores de SNI de código aberto tratam a divisão.

## Estrutura de pastas

```
artigo.pdf                  # versão mais recente do artigo
experiments/
  e1-bytes-handshake/       # tamanho das mensagens de handshake por grupo
  e2-cpu/                   # tempo de processamento do handshake, sem rede
  e3-rede/                  # handshake sob rede emulada com Docker e netem
  e4-fronteira-segmento/    # segmentos TCP do ClientHello e modelo de middlebox
  e5-posicao-sni/           # posição do server_name por cliente e inspetores de SNI reais
```

Cada experimento tem um README com o método, os pré-requisitos, o comando de execução e os resultados, e guarda os dados brutos em `resultados/`.
