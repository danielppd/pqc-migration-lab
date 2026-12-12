# E5: posição do server_name e inspetores reais

O E4 mostrou que o ClientHello híbrido se divide em dois segmentos TCP com MTU
reduzida, mas o efeito dessa divisão foi medido contra um middlebox escrito
para falhar nesse caso, de modo que o resultado decorria da regra. O E5 troca
as duas pontas por software real e separa a pergunta em duas partes:

1. **Parte 1, sem inspetor.** Com clientes reais (`openssl s_client`, `curl`,
   Chromium), em qual segmento TCP cai a extensão `server_name` quando o
   ClientHello híbrido se divide? O Chromium permuta a ordem das extensões a
   cada conexão, então a posição do SNI em relação à fronteira do segmento é
   uma variável aleatória, e a sua distribuição não sai da especificação.
2. **Parte 2, com inspetores reais.** Um inspetor que roteia TLS pelo SNI sem
   terminar a conexão precisa ler o SNI do ClientHello para escolher o destino.
   O que cada um faz com essas mesmas conexões, com o segundo segmento chegando
   logo após o primeiro e chegando pelo menos 50 ms depois? Entram cinco
   programas, com a imagem publicada por cada projeto: Traefik (seis versões,
   três antes e três depois de uma correção ligada ao ClientHello), sniproxy
   (antes e depois de uma correção), HAProxy (a configuração do manual e duas
   sem a regra que o manual recomenda), nginx e Envoy. O comportamento não é
   escrito no experimento: sai do que cada programa faz, e os casos foram
   escolhidos por terem relato público de falha ou correção, listados na seção
   de inspetores.

A primeira rodada (piloto) mediu só o Traefik v3.8.2 e v2.11.66; os dados dela
estão no histórico do repositório (commit `61bcc99`). A rodada atual repete
aquelas condições e acrescenta os outros inspetores. As duas foram executadas
no Docker Desktop. A matriz foi depois repetida em Linux nativo, com 20
conexões por condição, e a seção final traz o resultado.

## Arquitetura

```
 rede acesso 172.29.1.0/24            rede servico 172.29.0.0/24

 cliente (.20) ──── enlace (.2 | .2) ──┬── destino-alfa (.11)     Parte 1
                    roteador           ├── destino-beta (.12)
                    espaçamento        ├── destino-padrao (.13)
                                       ├── inspetor + sonda (13)  Parte 2
                                       └── controle-e4 (.33)      controle positivo
```

- **Destinos.** Três servidores TLS 1.3 ([`scripts/servidor.py`](scripts/servidor.py),
  módulo `ssl` do Python sobre o OpenSSL do sistema, grupos `X25519MLKEM768` e
  `x25519`, uma thread por conexão), cada um com certificado de nome próprio
  (`alfa.e5.test`, `beta.e5.test`, `padrao.e5.test`) emitido por uma autoridade
  de teste gerada na construção da imagem, e uma página que diz qual destino
  respondeu. No piloto o destino era o `openssl s_server`, que atende uma
  conexão por vez; a troca está explicada em "Resultados inesperados".
- **Inspetores.** Treze contêineres, cada um com a imagem publicada pelo
  projeto, sem alteração, fixada por tag (lista na próxima seção). Cada um tem
  uma sonda, contêiner da imagem do E5 que divide o namespace de rede com o
  inspetor, por onde se ajustam MTU e offloads e se captura o tráfego visto
  por ele.
- **Enlace.** Contêiner roteador entre o cliente e a rede de serviço, onde o
  espaçamento entre segmentos é imposto (ver adiante por que não no cliente).
- **Controle positivo.** O `middlebox.py` do E4, montado direto de
  `../e4-fronteira-segmento/scripts/`, sem cópia nem alteração.

## Inspetores e fontes primárias

Todos roteiam por SNI sem terminar o TLS, com dois nomes de destino próprio
(`alfa.e5.test`, `beta.e5.test`) e, onde o programa tem o conceito, uma rota
padrão para qualquer outra conexão. Nenhum tempo limite ou buffer ligado à
leitura do ClientHello foi alterado em nenhum deles. A fonte primária de cada
caso foi lida antes de montar a configuração.

| inspetor | imagem | configuração | o que se sabia antes de medir |
|---|---|---|---|
| `traefik-3.6.10` | `traefik:v3.6.10` | [`traefik/`](traefik/) | anterior ao PR 12787 |
| `traefik-3.6.11` | `traefik:v3.6.11` | a mesma | primeira v3 com o PR 12787 |
| `traefik-3.8.2` | `traefik:v3.8.2` | a mesma | posterior ao PR 12787 (versão do piloto) |
| `traefik-2.11.40` | `traefik:v2.11.40` | a mesma | anterior ao PR 12787 |
| `traefik-2.11.41` | `traefik:v2.11.41` | a mesma | primeira v2 com o PR 12787 |
| `traefik-2.11.66` | `traefik:v2.11.66` | a mesma | posterior ao PR 12787 (versão do piloto) |
| `sniproxy-2.4.1` | `ghcr.io/mosajjal/sniproxy:v2.4.1` | [`sniproxy/sniproxy.yaml`](sniproxy/sniproxy.yaml) | relato 210: falha com ClientHello em mais de um segmento |
| `sniproxy-2.4.2` | `ghcr.io/mosajjal/sniproxy:v2.4.2` | a mesma | versão que corrige o relato 210 |
| `haproxy-doc` | `haproxy:3.4.9` | [`haproxy/doc.cfg`](haproxy/doc.cfg) | configuração do manual |
| `haproxy-sem-accept` | `haproxy:3.4.9` | [`haproxy/sem-accept.cfg`](haproxy/sem-accept.cfg) | a do manual sem a regra `accept`; não recomendada |
| `haproxy-relato` | `haproxy:3.4.9` | [`haproxy/relato.cfg`](haproxy/relato.cfg) | trecho publicado no relato 3148; não recomendada |
| `nginx` | `nginx:1.30.9` | [`nginx/nginx.conf`](nginx/nginx.conf) | exemplo da documentação |
| `envoy` | `envoyproxy/envoy:v1.40.2` | [`envoy/envoy.yaml`](envoy/envoy.yaml) | filtro `tls_inspector` com valores padrão |

As versões de HAProxy, nginx e Envoy eram as estáveis correntes de cada
projeto na data da rodada; os digests das imagens ficam em
`resultados/ambiente.txt`.

### Traefik

A mesma configuração para as seis versões, com o mínimo que a documentação
pede para rotear TLS por SNI sem terminar a conexão: um ponto de entrada TCP, o
provedor de arquivo e três roteadores TCP com `tls.passthrough: true`, dois com
`HostSNI` de nome exato e um ``HostSNI(`*`)`` como rota padrão.

- Documentação, v3: [TCP, TLS](https://doc.traefik.io/traefik/reference/routing-configuration/tcp/tls/)
  e [regras e prioridade](https://doc.traefik.io/traefik/reference/routing-configuration/tcp/routing/rules-and-priority/).
  v2.11: [roteadores TCP](https://doc.traefik.io/traefik/v2.11/routing/routers/#configuring-tcp-routers),
  seções `HostSNI` e `passthrough`.
- Relato: [fórum do Traefik, tópico 29730](https://community.traefik.io/t/29730),
  de 8 de março de 2026, de que o `HostSNI` deixa de casar com ML-KEM, sem
  confirmação dos mantenedores.
- Correção: [PR 12787, "Support fragmented TLS client hello"](https://github.com/traefik/traefik/pull/12787),
  incorporado em 11 de março de 2026 sobre o ramo v2.11. A descrição do PR fala
  em ClientHello fragmentado em mais de um **registro TLS** (RFC 5246, seção
  6.2.1), e não em segmentação TCP; a leitura do ClientHello passa a ser
  delegada à biblioteca TLS do Go.
- Presença da correção em cada tag, conferida de duas formas. No changelog, a
  entrada do PR 12787 aparece nas notas das versões
  [v3.6.11](https://github.com/traefik/traefik/releases/tag/v3.6.11) e
  [v2.11.41](https://github.com/traefik/traefik/releases/tag/v2.11.41). No
  código, o arquivo `pkg/server/router/tcp/router.go` das tags v3.6.10 e
  v2.11.40 ainda traz a leitura antiga (`Peek` do cabeçalho do registro e
  depois `Peek` do registro inteiro, pelo tamanho declarado); nas tags v3.6.11,
  v2.11.41, v3.8.2 e v2.11.66 esse trecho não existe mais. Portanto v3.6.10 e
  v2.11.40 são anteriores à correção, e as outras quatro, posteriores,
  **incluídas as duas versões do piloto (v3.8.2 e v2.11.66)**: o resultado do
  piloto não dizia nada sobre o relato do fórum, que é anterior à correção.

### sniproxy (mosajjal)

O sniproxy lê o SNI, resolve o nome por DNS e conecta ao endereço resolvido na
mesma porta em que escuta. Não tem rota padrão. Para funcionar no laboratório,
cinco chaves saem do padrão, nenhuma ligada à leitura do ClientHello (porta,
DNS interno do Docker, endereço público fixo, só IPv4 e permissão para destino
em endereço privado); estão comentadas no arquivo de configuração. Os nomes
`alfa.e5.test` e `beta.e5.test` são apelidos de rede dos destinos.

- Relato: [issue 210](https://github.com/mosajjal/sniproxy/issues/210), falha
  na extração do SNI quando o ClientHello ocupa mais de um segmento TCP, na
  versão 2.4.1; corrigido pelo [PR 211](https://github.com/mosajjal/sniproxy/pull/211),
  publicado na versão 2.4.2.
- Código lido (`pkg/https.go`): a 2.4.1 faz uma única leitura do socket, em um
  buffer de 2048 bytes, e interpreta o que veio; a 2.4.2 lê o cabeçalho do
  registro e depois o registro inteiro. A leitura única devolve o que já estiver
  no buffer do socket, então a falha da 2.4.1 depende de o segundo segmento já
  ter chegado quando o programa lê.

### HAProxy

Modo TCP, backend escolhido por `req.ssl_sni`, na versão 3.4.9, com três
configurações:

- `doc.cfg`: a do [manual, entrada do `req.ssl_sni`](https://docs.haproxy.org/3.4/configuration.html#7.3.5-req.ssl_sni),
  que recomenda esperar um ClientHello completo antes de escolher o backend,
  com `tcp-request inspect-delay` e `tcp-request content accept if
  { req.ssl_hello_type 1 }`.
- `sem-accept.cfg`: a mesma, sem a regra `tcp-request content accept`.
- `relato.cfg`: o trecho publicado no
  [relato 3148](https://github.com/haproxy/haproxy/issues/3148) (conexões com
  X25519MLKEM768 abortadas de forma intermitente): sem a regra `accept`, com
  `defer-accept` no `bind`, `option tcp-smart-accept` e o backend escolhido por
  um mapa de SNI. Fora do relato ficaram `mptcp@` e `tfo` no `bind`, que os
  clientes do experimento não usam.

No relato, o mantenedor explica que sem nenhuma regra `tcp-request content` o
`inspect-delay` não tem efeito e o `req.ssl_sni` é avaliado com o que houver no
buffer quando a conexão é aceita; com `defer-accept` o kernel só entrega a
conexão depois do primeiro segmento de dados, o que basta enquanto o
ClientHello cabe em um segmento. O relato foi fechado como funcionamento
conforme o projeto: é erro de configuração, não defeito do HAProxy. As duas
configurações sem a regra entram para medir o efeito desse erro, e não como
configuração recomendada.

### nginx

Módulo `stream` com `ssl_preread on` e um `map` de `$ssl_preread_server_name`
para o destino, como no exemplo "Selecting an upstream based on server name" da
[documentação do módulo ngx_stream_ssl_preread_module](https://nginx.org/en/docs/stream/ngx_stream_ssl_preread_module.html).
Versão 1.30.9 (ramo estável).

### Envoy

Filtro de listener `tls_inspector` e cadeias de filtros escolhidas por
`server_names`, cada uma com um `tcp_proxy`, mais uma cadeia padrão, como
descrito na [documentação do TLS Inspector](https://www.envoyproxy.io/docs/envoy/v1.40.2/configuration/listeners/listener_filters/tls_inspector).
Versão 1.40.2.

## Clientes

| cliente | versão | caso híbrido | caso clássico (controle) |
|---|---|---|---|
| `openssl s_client` | OpenSSL 3.5.10 | `-groups X25519MLKEM768`, com `-servername` (linha de base mínima, um único key_share) | `-groups X25519` |
| `curl` | 8.14.1, ligado ao OpenSSL 3.5.10 | grupos padrão da biblioteca (key_share de X25519MLKEM768 e de X25519) | `--curves X25519` |
| Chromium headless | 156.0.8078.149 (pacote Debian) | padrão do navegador (key_share GREASE, X25519MLKEM768 e X25519) | não existe nesta versão |

O ClientHello mínimo do `openssl` tem 1423 B aqui e 1397 a 1402 B no E4 por
dois motivos: o E4 não enviava `server_name`, extensão que com o nome
`alfa.e5.test` ocupa 21 B (1402 + 21 = 1423), e o E4 registrava o tamanho do
registro sem o cabeçalho de 5 B quando o ClientHello cabia em um segmento
(1397) e com o cabeçalho quando era remontado (1402).

As versões exatas de cada rodada ficam em `resultados/ambiente.txt`. Que o
grupo `X25519MLKEM768` (0x11EC) foi de fato oferecido é conferido no pcap de
cada conexão (coluna `ofereceu_mlkem`), não presumido.

**Chromium.** Cada conexão usa processo novo e perfil novo (`--user-data-dir`
temporário), sem retomada de sessão (os destinos também não emitem tickets), e
`--disable-quic`. Duas políticas do navegador são instaladas na imagem, ambas
da [lista oficial de políticas](https://chromeenterprise.google/policies/) e
nenhuma com efeito sobre o ClientHello: `CACertificates`, para que o navegador
valide o certificado de teste pelo caminho normal, e `NetworkPredictionOptions`
com valor 2, que desliga a pré-conexão (sem ela o navegador abre duas conexões
TLS por navegação).

**Controle clássico do Chromium: indisponível.** A política que desligava o
acordo pós-quântico, `PostQuantumKeyAgreementEnabled`, consta na definição de
políticas do código do Chromium 156 como obsoleta e suportada só entre as
versões 116 e 146, e o arquivo `net/base/features.cc` da mesma versão não tem
mais nenhuma opção de recurso para ML-KEM. A conferência no pcap confirma: com
a política em `false`, e também com a opção antiga
`--disable-features=PostQuantumKyber`, o ClientHello continuou trazendo o
key_share 0x11EC. Por isso o Chromium entra só com o caso híbrido, e o controle
clássico é feito com `openssl` e `curl`.

## MTUs do caminho

| MTU | por que este valor |
|---|---|
| 1500 | Ethernet, o caso comum. |
| 1420 | MTU que o `wg-quick` do WireGuard adota sobre um enlace de 1500 bytes (1500 − 80), representando caminhos com túnel. |
| 1280 | MTU mínima que todo enlace IPv6 deve suportar (RFC 8200, seção 5); é o piso que um caminho com túneis pode atingir e o valor usado no E4. |

A MTU é aplicada nas interfaces de todos os contêineres, como no E4. Com a
opção de timestamps do TCP, cada segmento leva no máximo MTU − 52 bytes de
dados.

## Espaçamento entre o primeiro e o segundo segmento

O fator tem dois níveis: sem espaçamento (o segundo segmento chega logo após o
primeiro) e com espaçamento (pelo menos 50 ms depois). O mecanismo é
`tc qdisc netem slot 55ms 55ms packets 1`, que libera no máximo um pacote por
janela de 55 ms; os 5 ms acima de 50 são margem para a variação do relógio.

Ele é aplicado no **enlace**, na interface voltada para a rede de serviço, e
não na saída do cliente. Na saída do cliente o mecanismo não funciona: desde o
Linux 4.17 a pilha TCP monta o ClientHello como um bloco único e o entrega
assim à disciplina de fila, e a divisão em segmentos acontece depois dela,
mesmo com TSO e GSO desligados na interface. No enlace os segmentos já chegam
separados e cada um ocupa uma janela. A afirmação tem três apoios:

- **Kernel.** O commit
  [`0a6b2a1dc2a2`, "tcp: switch to GSO being always on"](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0a6b2a1dc2a2105f178255fe495eb914b09cb37a)
  (Eric Dumazet, fevereiro de 2018, presente a partir do Linux 4.17) faz o TCP
  usar GSO sempre, qualquer que seja a configuração da interface: o campo
  `sk_route_forced_caps = NETIF_F_GSO` em `net/ipv4/tcp.c` existe na v4.17 e
  não na v4.16. Com isso, uma escrita maior que o MSS desce como um único
  bloco, dividido em segmentos só na entrega à interface, depois da disciplina
  de fila.
- **netem.** Em `net/sched/sch_netem.c` (função `netem_enqueue`), o `netem` só
  divide um bloco GSO quando vai corrompê-lo (comportamento introduzido pelo
  commit [`6071bd1aa13e`, "netem: Segment GSO packets on enqueue"](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6071bd1aa13ed9e41824bafad845b7b7f4df5cfd)).
  Perda, atraso e janela (`slot`) são sorteados e aplicados por bloco.
- **Medição.** Um teste com o `netem slot` no cliente mostrou os dois segmentos
  do ClientHello chegando ao inspetor com 44 µs de diferença.

Consequência para as ameaças à validade do E3 e do E4, que aplicam o `netem`
dentro dos contêineres das duas pontas: a perda e o atraso configurados na
saída de quem envia valem para o ClientHello inteiro (ou para o voo inteiro do
servidor), e não para cada segmento. Um ClientHello híbrido em dois segmentos
não tem, ali, o dobro de chance de perder um segmento. Perda ou atraso por
segmento precisa ser imposto em um salto intermediário, como o enlace do E5.

A comprovação é feita por conexão, no pcap capturado no lado do inspetor
(coluna `intervalo_seg2_ms`), e resumida na tabela de comprovação abaixo.

O que o espaçamento representa: um caminho em que o inspetor recebe o começo
do ClientHello e só depois de um intervalo perceptível recebe o resto, de modo
que precisa escolher entre esperar e decidir com dados parciais. O que não
representa: um enlace real específico. Todos os pacotes do cliente esperam a
sua janela, não só o segundo segmento, e os tempos dessa condição não servem
como medida de latência.

## Como rodar

```bash
cd experiments/e5-posicao-sni
./run.sh                 # 50 conexões por condição (414 condições, cerca de 2 h 15 min)
./run.sh 5               # rodada curta de verificação
SEMENTE=123 ./run.sh     # fixa a ordem das condições
python3 analise.py       # regenera as tabelas só a partir do CSV
bash scripts/reextrair.sh  # regenera CSV, amostras e tabelas das capturas em resultados/bruto
docker compose down      # encerra os contêineres
```

Pré-requisito: Docker em execução. Em Linux nativo são necessários também o
módulo `sch_netem` (`sudo modprobe sch_netem`) e um limite de instâncias de
inotify maior que o padrão de 128, porque os seis contêineres do Traefik não
sobem sem ele (`sudo sysctl fs.inotify.max_user_instances=1024`); o sintoma é
o `run.sh` parar em `sem resposta de 172.29.0.31`. Nada é instalado no host; `analise.py` usa
só a biblioteca padrão do Python 3. São 414 condições (9 da Parte 1, 390 da
Parte 2, sendo 30 por inspetor, e 15 do controle positivo), executadas em
ordem aleatória com a semente gravada em `resultados/ambiente.txt`. Cada
rodada recria os contêineres.

| arquivo em `resultados/` | conteúdo |
|---|---|
| `conexoes.csv` | dados brutos, uma linha por conexão |
| `tabelas.md` | saída do `analise.py` |
| `plano.csv` | condições na ordem em que foram executadas |
| `ambiente.txt` | versões, digests das imagens, SHA do git, data, semente e, se houve reextração, o SHA do código que a fez |
| `offloads-antes-depois.txt` | estado dos offloads antes e depois de desligar, por interface, e de novo ao final da rodada |
| `pcap/<condição>.pcap` | evidência: todos os fluxos TCP da primeira medição de cada condição |
| `pcap/<condição>-falha.pcap` | evidência: os fluxos da primeira medição da condição cujo resultado não foi rota correta, quando houve |
| `bruto/` | capturas completas e registros por condição (não versionado) |

## O que é medido em cada conexão

Tudo sai do pcap, por [`scripts/extrair.py`](scripts/extrair.py):

- `ch_bytes`: tamanho do registro TLS do ClientHello, com o cabeçalho de 5 bytes.
- `n_segmentos`, `tam_segmentos`: segmentos TCP que o transportaram, contados
  por número de sequência (intervalos distintos do fluxo do cliente que cobrem
  bytes do ClientHello), não por pacotes na porta.
- `sni_inicio`, `sni_fim`: deslocamento da extensão `server_name` no fluxo TCP.
- `sni_segmento`: primeiro | segundo | atravessa. `sni_fora_1o_seg` vale 1
  quando a extensão não está inteira no primeiro segmento.
- `key_share_antes_sni`, `key_share_grupos`, `ordem_extensoes`.
- `intervalo_seg2_ms`: intervalo entre a chegada do primeiro e do segundo segmento.
- `destino_1a_conexao`: destino da conexão que o inspetor abriu para este
  ClientHello, identificada pelo campo `random` do ClientHello, que o inspetor
  repassa sem alterar. `espera_upstream_ms`: tempo entre a chegada do último
  segmento do ClientHello e o SYN dessa conexão; valor negativo indica decisão
  tomada antes de o ClientHello chegar inteiro.
- `rst_do_inspetor`, `fin_do_inspetor`, `bytes_resposta`: o que voltou ao
  cliente na primeira conexão. `primeiro_termino`: quem enviou o primeiro FIN
  ou RST dessa conexão, fin | rst quando foi o inspetor, cliente quando foi o
  próprio cliente.
- `resultado`: rota_correta | rota_padrao | outra_rota | conexao_reiniciada |
  conexao_encerrada | tempo_esgotado | outro. **A unidade é o primeiro
  ClientHello de cada medição**, e com inspetor o resultado sai do pcap:
  destino da conexão aberta pelo inspetor quando houve resposta; sem resposta,
  conexão reiniciada quando o inspetor terminou a conexão primeiro e com RST,
  conexão encerrada quando terminou primeiro e com FIN; tempo esgotado quando
  o inspetor não terminou a conexão e o cliente desistiu por tempo; outro nos
  demais casos, entre eles a conexão que o próprio cliente fechou antes de
  qualquer resposta. A classe conexão encerrada não estava na lista inicial e
  foi separada de outro por ser o modo de falha de dois inspetores. Nas
  medições com uma única conexão o resultado é conferido com o que o cliente
  leu.
- `resultado_cliente`: desfecho final visto pelo cliente, que pode incluir uma
  nova conexão aberta por ele. `salva_por_nova_tentativa` vale 1 quando a
  primeira conexão não teve rota correta e, ainda assim, o cliente terminou com
  a resposta do destino pedido.
- `confere_tshark`: a leitura do ClientHello feita pelo script, byte a byte, é
  comparada com a do dissector do tshark (tamanho, segmentos e nome no SNI).

Rigor mantido do E4: offloads `tx rx tso gso gro lro` desligados em todas as
interfaces com o estado antes e depois gravado; contagem por sequência TCP; um
pcap por condição; ambiente registrado sem nome de máquina; ordem aleatória
com semente; cabeçalho de cada script dizendo o que a medição representa e o
que não representa.

## Resultados

Rodada única no Docker Desktop, 50 conexões por condição, 414 condições, 20.700
conexões, semente 1797039699, cerca de 2 h 15 min de execução, código do commit
`33b4b25`. Tabelas completas em [`resultados/tabelas.md`](resultados/tabelas.md),
geradas por `analise.py` a partir de `resultados/conexoes.csv`. Abaixo, primeiro
o que foi medido, depois a interpretação.

Depois da rodada, uma correção do extrator (commit `de578c1`, descrita em
"Resultados inesperados") mudou a classe de 1 das 20.700 conexões, e o CSV, as
amostras de pcap e as tabelas foram regerados das mesmas capturas completas com
`scripts/reextrair.sh`, sem nova medição; `resultados/ambiente.txt` registra os
dois commits. As demais 20.699 linhas ficaram idênticas nas colunas que já
existiam.

Das 19 checagens de sanidade, 18 passaram e 1 falhou: em 1 das 5200 conexões
com espaçamento o intervalo entre o primeiro e o segundo segmento foi de
47,719 ms, abaixo dos 50 ms exigidos (nas outras 5199, de 54,358 a 82,706 ms,
mediana 56,557 ms). Foi uma conexão do `curl` com o `traefik-3.6.10`, que teve
rota correta; no pcap, o primeiro segmento saiu do enlace com atraso e o
segundo no instante previsto. O critério não foi alterado e a checagem aparece
como falha em `tabelas.md`.

### Parte 1, medido: posição do server_name (captura no cliente)

| cliente | MTU | ClientHello (B) | segmentos | SNI fora do 1º segmento | Wilson 95% | key_share antes do SNI | ordens distintas em 50 |
|---|---|---|---|---|---|---|---|
| openssl | 1500 | 1423 | 1 | 0/50 | 0,000 a 0,071 | 0/50 | 1 |
| openssl | 1420 | 1423 | 2 | 0/50 | 0,000 a 0,071 | 0/50 | 1 |
| openssl | 1280 | 1423 | 2 | 0/50 | 0,000 a 0,071 | 0/50 | 1 |
| curl | 1500 | 1572 | 2 | 0/50 | 0,000 a 0,071 | 0/50 | 1 |
| curl | 1420 | 1572 | 2 | 0/50 | 0,000 a 0,071 | 0/50 | 1 |
| curl | 1280 | 1572 | 2 | 0/50 | 0,000 a 0,071 | 0/50 | 1 |
| chromium | 1500 | 1920 a 2016 | 2 | 27/50 (0,540) | 0,404 a 0,670 | 29/50 | 50 |
| chromium | 1420 | 1920 a 2016 | 2 | 17/50 (0,340) | 0,224 a 0,478 | 17/50 | 50 |
| chromium | 1280 | 1920 a 2016 | 2 | 27/50 (0,540) | 0,404 a 0,670 | 27/50 | 50 |

- O Chromium ofereceu X25519MLKEM768 no key_share em 4200/4200 conexões da
  rodada, e nenhuma das 4200 repetiu a ordem das extensões de outra.
- `openssl` e `curl` usam ordem fixa, com o `server_name` nos bytes 88 a 109 e
  147 a 168 do fluxo, em 4200/4200 conexões híbridas de cada um. Para eles a
  proporção não é aleatória e o intervalo de Wilson só expressa o tamanho da
  amostra.
- Só o ClientHello mínimo do `openssl` (1423 B) cabe em um segmento com MTU
  1500. O do `curl` com os grupos padrão (1572 B) e o do Chromium (quatro
  tamanhos, de 1920 a 2016 B) ocupam dois segmentos nas três MTUs. Os
  ClientHello clássicos têm 247 B (`openssl`) e 517 B (`curl`), sempre em um
  segmento.
- A posição do SNI depende só do cliente e da MTU, então as conexões do
  Chromium de todas as partes podem ser somadas (1400 por MTU): 682/1400
  (0,487; Wilson 0,461 a 0,513) com MTU 1500, 715/1400 (0,511; 0,485 a 0,537)
  com 1420 e 700/1400 (0,500; 0,474 a 0,526) com 1280.
- Com MTU 1420 e 1280 o SNI ficou fora do primeiro segmento exatamente nas
  conexões em que o key_share veio antes dele (715 de 715 e 700 de 700). Com
  MTU 1500, em 52 das 734 conexões com o key_share antes o SNI ainda coube no
  primeiro segmento, e em 20 ele atravessou a fronteira.

### Parte 2, medido: classe observada por inspetor (captura no inspetor)

Unidade: o primeiro ClientHello de cada medição. Cada linha soma os três
clientes e as três MTUs. "Híbrido em 1 segmento" é o `openssl` com MTU 1500.
Onde só aparece "rota correta", todas as conexões da célula tiveram essa classe.

| inspetor | clássico (n = 600) | híbrido em 1 segmento (n = 100) | híbrido em 2 segmentos, sem espaçamento (n = 400) | híbrido em 2 segmentos, 55 ms (n = 400) |
|---|---|---|---|---|
| traefik-3.6.10 | rota correta | rota correta | rota correta | rota correta |
| traefik-3.6.11 | rota correta | rota correta | 399 rota correta, 1 outro (fechada pelo Chromium) | rota correta |
| traefik-3.8.2 | rota correta | rota correta | rota correta | rota correta |
| traefik-2.11.40 | rota correta | rota correta | rota correta | rota correta |
| traefik-2.11.41 | rota correta | rota correta | rota correta | rota correta |
| traefik-2.11.66 | rota correta | rota correta | rota correta | rota correta |
| sniproxy-2.4.1 | rota correta | rota correta | 394 rota correta, 6 reiniciada (RST) | **400 encerrada (FIN)** |
| sniproxy-2.4.2 | rota correta | rota correta | rota correta | rota correta |
| haproxy-doc | rota correta | rota correta | rota correta | rota correta |
| haproxy-sem-accept | **591 rota padrão**, 9 rota correta | **100 rota padrão** | **393 rota padrão**, 7 rota correta | **400 rota padrão** |
| haproxy-relato | rota correta | rota correta | 399 rota correta, 1 encerrada (FIN) | **400 encerrada (FIN)** |
| nginx | rota correta | rota correta | rota correta | rota correta |
| envoy | rota correta | rota correta | rota correta | rota correta |

Nenhuma conexão teve as classes outra rota ou tempo esgotado. As 6 conexões
reiniciadas pelo `sniproxy-2.4.1` sem espaçamento são todas do Chromium (6 de
150; `openssl` e `curl`, 0 de 250). A conexão encerrada pelo `haproxy-relato`
sem espaçamento é do `curl` com MTU 1280, com 0,088 ms entre os dois segmentos.
As 16 conexões que o `haproxy-sem-accept` roteou certo são todas sem
espaçamento (11 do `openssl`, 5 do Chromium, nenhuma do `curl`).

Conferência com os registros dos próprios inspetores, lidos ao final da rodada
(ficam em `resultados/bruto/`, não versionados): o `sniproxy-2.4.1` registrou
600 vezes `failed to extract SNI`, a soma das 406 primeiras conexões sem rota
correta com as 194 novas tentativas do Chromium que tiveram o mesmo fim; o
`haproxy-relato` registrou 585 conexões sem servidor escolhido (`<NOSRV>`), a
soma das 401 com 184 novas tentativas; o `sniproxy-2.4.2` não registrou
nenhuma falha de extração.

### Parte 2, medido: posição do server_name e espaçamento

Proporção de rota correta no ClientHello híbrido em dois segmentos, com
intervalo de Wilson de 95% por célula. "Fora" reúne `server_name` no segundo
segmento e atravessando a fronteira (só o Chromium produz esses casos).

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

Em nenhum inspetor a proporção com o SNI fora do primeiro segmento se separa da
proporção com o SNI no primeiro segmento, dentro do mesmo espaçamento. A
conexão que falta no `traefik-3.6.11` (77/78) é a que o próprio Chromium
fechou, classe outro. Nos dois
inspetores que falham só com espaçamento, a falha é total nas duas posições:
`sniproxy-2.4.1`, 0/324 e 0/76; `haproxy-relato`, 0/325 e 0/75. Nos dez
inspetores sem nenhuma falha, as células com o SNI fora do primeiro segmento e
55 ms de espaçamento têm de 67 a 79 conexões cada, todas com rota correta
(limite inferior de Wilson entre 0,946 e 0,954).

### Parte 2, medido: novas tentativas do Chromium

A classe é sempre a da primeira conexão. A tabela mostra, à parte, quantas
navegações terminaram com a página do destino pedido só por causa de uma nova
conexão aberta pelo próprio navegador.

| inspetor | espaçamento | navegações | 1ª conexão com rota correta | 1ª conexão sem rota correta | dessas, terminaram bem pela nova tentativa | navegações que terminaram bem |
|---|---|---|---|---|---|---|
| sniproxy-2.4.1 | sem | 150 | 144 | 6 | 6 | 150 |
| sniproxy-2.4.1 | 55 ms | 150 | 0 | 150 | 0 | 0 |
| haproxy-relato | sem | 150 | 150 | 0 | 0 | 150 |
| haproxy-relato | 55 ms | 150 | 0 | 150 | 0 | 0 |
| haproxy-sem-accept | sem | 150 | 5 | 145 | 0 | 5 |
| haproxy-sem-accept | 55 ms | 150 | 0 | 150 | 0 | 0 |
| traefik-3.6.11 | sem | 150 | 149 | 1 | 1 | 150 |
| os outros dez casos (inspetor e espaçamento) | os dois | 150 cada | 150 | 0 | 0 | 150 |

- Com espaçamento, diante do `sniproxy-2.4.1` e do `haproxy-relato`, o
  navegador abriu uma segunda conexão nas 300 navegações, uma terceira em 77 e
  uma quarta em 1, cada uma com permutação nova das extensões, e todas
  terminaram do mesmo modo. Nenhuma navegação foi salva.
- Diante do `haproxy-sem-accept` o navegador recebeu o certificado do destino
  padrão, recusou o nome e quase nunca tentou de novo (6 de 295).
- `openssl` e `curl` não refazem a conexão. Diante do `sniproxy-2.4.1` e do
  `haproxy-relato`, as conexões encerradas terminaram em erro de handshake
  (`curl` com código 35). Diante do `haproxy-sem-accept`, o `curl` recusou o
  certificado do destino padrão (código 60) e o `openssl s_client`, que como
  usado aqui não confere o nome do certificado, leu a página do destino padrão.
- Por conta própria, sem falha na primeira conexão, o Chromium abriu um segundo
  ClientHello em 723 das 1500 navegações com espaçamento e rota correta, em 2
  das 1798 sem espaçamento e em nenhuma das 150 da Parte 1. Nesses casos as
  duas conexões foram entregues ao mesmo destino.

### Parte 2, medido: momento da decisão

Tempo entre a chegada do último segmento do ClientHello ao inspetor e o SYN que
ele envia ao destino, nas conexões híbridas em dois segmentos que foram
repassadas (tabela por inspetor e espaçamento em `tabelas.md`).

- Nos doze inspetores que não são o `haproxy-sem-accept`, o SYN ao destino veio
  sempre depois do último segmento, em 8793 de 8793 conexões repassadas, de
  0,019 a 13,611 ms depois. Isso inclui as versões do Traefik anteriores à
  correção e as conexões que o `sniproxy-2.4.1` e o `haproxy-relato` chegaram a
  repassar.
- O `haproxy-sem-accept` enviou o SYN antes do último segmento em 388 de 400
  conexões sem espaçamento e em 400 de 400 com espaçamento (mediana de 114 ms
  antes, ou seja, antes mesmo do primeiro segmento de dados). Com ClientHello
  em um segmento, enviou o SYN antes de o ClientHello chegar em 673 de 700.
- O `sniproxy-2.4.1` e o `haproxy-relato`, com espaçamento, não abriram
  conexão a nenhum destino: encerraram a conexão do cliente com FIN depois do
  primeiro segmento, e os segmentos seguintes receberam RST.

Comprovação do espaçamento, no pcap do lado do inspetor, nas 10.400 conexões
híbridas em dois segmentos da Parte 2: sem espaçamento o segundo segmento
chegou entre 0,001 e 0,207 ms depois do primeiro (mediana 0,009 ms); com
espaçamento, entre 47,719 e 82,706 ms (mediana 56,557 ms), com 50 ms ou mais em
5199 de 5200.

### Controles, medido

- **Clássico (X25519), por inspetor:** rota correta em 600/600 em doze
  inspetores; no `haproxy-sem-accept`, rota padrão em 591/600 (291/300 sem
  espaçamento, 300/300 com).
- **Controle positivo (middlebox do E4):** clássico com rota correta em
  300/300; híbrido que coube em um segmento (`openssl`, MTU 1500) com rota
  correta em 50/50; híbrido em dois segmentos com conexão reiniciada em
  400/400. O arranjo detecta a falha quando ela existe.
- **Chromium clássico:** não executado, pelo motivo descrito na seção de
  clientes.

### Interpretação

- **Traefik.** As seis versões rotearam todas as conexões, inclusive as duas
  anteriores ao PR 12787 (v3.6.10 e v2.11.40), com o SNI fora do primeiro
  segmento e o segundo segmento chegando 55 ms depois (79/79 e 72/72). O relato
  do tópico 29730 não foi reproduzido em nenhuma delas com `HostSNI` em
  passthrough. A leitura do código é coerente com isso: a versão antiga já
  esperava o registro TLS inteiro antes de decidir, e o momento do SYN ao
  destino confirma. A correção do PR 12787 trata de ClientHello dividido em
  mais de um registro TLS, o que nenhum dos três clientes faz, portanto este
  experimento não exercita o caminho corrigido, e a diferença entre antes e
  depois da correção não aparece em segmentação TCP. A causa do relato do
  fórum não foi identificada aqui.
- **sniproxy.** A versão 2.4.1 falha com o ClientHello híbrido em dois
  segmentos quando o segundo chega depois de o programa ler (sempre com 55 ms,
  6 vezes em 400 sem espaçamento), e nunca com o ClientHello em um segmento,
  clássico ou híbrido. A versão 2.4.2 não falhou em nenhuma conexão. É o caso
  do relato 210, e a diferença entre as versões é a que o código indica:
  leitura única contra leitura do registro inteiro.
- **HAProxy.** Com a configuração do manual não houve falha. Sem a regra
  `accept`, o resultado depende de detalhes da configuração: no
  `haproxy-relato` (`defer-accept`, backend por mapa, sem backend padrão) a
  falha tem o mesmo desenho do sniproxy 2.4.1, só com ClientHello em dois
  segmentos e segundo segmento atrasado; no `haproxy-sem-accept` o roteamento
  falha quase sempre, com ClientHello clássico ou híbrido, porque a decisão é
  tomada antes de qualquer dado chegar. Este segundo caso não é efeito do
  ClientHello híbrido. Os dois só aparecem com configuração que o manual
  desaconselha, e o projeto os trata como erro de configuração.
- **nginx e Envoy.** Com a configuração da documentação, nenhuma falha; os dois
  esperam o ClientHello completo.
- **Posição do SNI.** Não teve efeito em nenhum dos treze inspetores. Os que
  falham agem com o ClientHello incompleto e falham mesmo quando o
  `server_name` já chegou inteiro no primeiro segmento (caso de todas as
  conexões do `curl` e do `openssl`); os que não falham esperam o registro
  completo. A hipótese do piloto, de um inspetor que leria só o primeiro
  segmento e falharia com o Chromium em cerca de metade das conexões, não foi
  observada em nenhum dos programas medidos. A variável que decidiu o
  resultado foi o ClientHello caber ou não em um segmento, combinado com o
  tempo de chegada do segundo.
- **Espaçamento.** O nível sem espaçamento do laboratório é o caso mais
  favorável (mediana de 9 µs entre os segmentos), e mesmo nele o
  `sniproxy-2.4.1` falhou em 6 de 400 e o `haproxy-relato` em 1 de 400.
  Intervalos entre 0,2 ms e 47 ms não foram medidos, de modo que o limiar a
  partir do qual a falha passa a ser regra não é conhecido.
- **Nova tentativa do navegador.** Não encobre a falha quando ela vem do
  atraso do segundo segmento, porque a nova conexão passa pelo mesmo caminho
  (0 de 300 navegações salvas). Encobriu as 6 falhas do `sniproxy-2.4.1` sem
  espaçamento, que um observador que olhasse só o desfecho da navegação não
  veria.

### Resultados inesperados e achados de método

1. **A posição do SNI não importou.** A Parte 1 mostra que ela é aleatória no
   Chromium, e a Parte 2 mostra que nenhum dos inspetores medidos é sensível a
   ela (ver interpretação).
2. **Dois inspetores terminam a conexão com FIN, e não com RST.** O
   `sniproxy-2.4.1` e o `haproxy-relato` fecham a conexão do cliente depois do
   primeiro segmento, e só os segmentos seguintes recebem RST. Por isso a
   classe conexão encerrada (FIN) foi separada de conexão reiniciada (RST): o
   primeiro sinal de término enviado pelo inspetor decide a classe.
3. **O `haproxy-sem-accept` falha também com o ClientHello clássico.** A regra
   que falta não tem relação com o tamanho do ClientHello.
4. **Fila no cliente não separa os segmentos do ClientHello.** A pilha TCP
   entrega o ClientHello à disciplina de fila como um bloco único (ver a seção
   de espaçamento). Consequência para o E3 e o E4: o `netem` aplicado nas
   pontas age sobre o ClientHello inteiro, e não sobre cada segmento.
5. **O destino `openssl s_server` do piloto travava com o sniproxy.** Ele
   atende uma conexão por vez, e o sniproxy não repassa ao destino o FIN do
   cliente, de modo que uma conexão que o Chromium fecha sem `close_notify`
   ficava aberta no destino e as seguintes esperavam na fila até o tempo
   limite. Em uma rodada curta isso apareceu como 2 tempos esgotados sob o
   `sniproxy-2.4.2`, que não tinham relação com a leitura do ClientHello. O
   destino foi trocado por `scripts/servidor.py`, com uma thread por conexão e
   os mesmos grupos, e a rodada inteira foi refeita com ele.
6. **O Chromium fecha conexões por conta própria.** Em uma medição com o
   `traefik-3.6.11`, o navegador enviou FIN 1,7 ms depois do ClientHello, antes
   de qualquer resposta, e abriu outra conexão, que teve rota correta. A
   primeira versão do extrator contava o FIN que o Traefik devolveu como
   término pelo inspetor; a correção olha quem terminou primeiro, e a conexão
   passou de conexão encerrada para outro (coluna `primeiro_termino` igual a
   `cliente`). Foi a única linha alterada.
7. **O Chromium refaz a conexão com o handshake alongado.** Com espaçamento,
   perto de metade das navegações com rota correta teve um segundo ClientHello
   (723 de 1500). No piloto, o registro de rede do navegador mostrava
   `ERR_CERT_VERIFIER_CHANGED` nesses casos, uma reconfiguração do verificador
   de certificados logo após a partida; nesta rodada o registro não foi
   coletado. A unidade de análise, o primeiro ClientHello, não é afetada.
8. **Não há como desligar o ML-KEM no Chromium 156**, logo não há controle
   clássico com o navegador.
9. **Captura curta exige `--immediate-mode` no tcpdump.** Sem a opção, uma
   condição que dura menos de um segundo terminava com o pcap vazio.

## Limitações

- **Plataforma.** Docker Desktop, com os contêineres em uma máquina virtual
  Linux e interfaces virtuais (LRO fixo em desligado). Os offloads das pontas
  das interfaces que ficam na ponte, fora dos contêineres, não são visíveis nem
  ajustáveis daqui. A checagem possível foi feita no ponto de captura: nenhum
  segmento do ClientHello passou de MTU − 40 bytes em 20.700 conexões. A
  rodada em Linux nativo (seção final) registra essas pontas e repete os
  resultados, com amostra menor.
- **Falhas que só aparecem com configuração fora do recomendado.** As do
  `haproxy-sem-accept` e do `haproxy-relato` dependem de omitir a regra que o
  manual do HAProxy recomenda; com a configuração do manual não houve falha.
  A do `sniproxy-2.4.1` aparece com a configuração funcional mínima, em uma
  versão já corrigida pelo projeto.
- **Configuração do sniproxy.** Cinco chaves fora do padrão foram necessárias
  para o programa funcionar em rede isolada; nenhuma trata da leitura do
  ClientHello, mas o arranjo não é o de uso típico (resolução de nomes
  públicos).
- **Uma versão e uma configuração por caso.** Para HAProxy, nginx e Envoy, uma
  versão estável cada. Nada se afirma sobre outras versões, outros modos (por
  exemplo terminação de TLS no próprio inspetor) nem sobre a prevalência, na
  Internet, de inspetores que falham.
- **Fragmentação em registros TLS não exercitada.** Os três clientes enviam o
  ClientHello em um único registro, então o caminho corrigido pelo PR 12787 do
  Traefik não foi testado.
- **Dois níveis de espaçamento, sem perda.** Zero e cerca de 55 ms, sem perda
  nem reordenação. Não há medida do limiar entre os dois níveis, nem de atrasos
  da ordem dos tempos limite dos inspetores.
- **Tamanho da amostra.** Com 50 conexões por condição, as células de
  Chromium com o SNI fora do primeiro segmento têm de 67 a 82 conexões por
  inspetor e espaçamento; uma taxa de falha abaixo de cerca de 5% nessas
  células não seria distinguida de zero.
- **Um navegador, uma versão.** Chromium 156 com perfil vazio. Firefox e
  Chrome estável, que recebe variações de configuração, não foram medidos.
- **Sem controle clássico do Chromium.**
- **Certificados de teste** valem 365 dias a partir da construção da imagem.

## O que não foi possível rodar

- **Controle clássico com o Chromium:** a versão 156 não tem como desligar o
  ML-KEM (seção de clientes).
- **`mptcp@` e `tfo` da configuração do relato 3148 do HAProxy:** ficaram fora
  do `relato.cfg`, porque os clientes do experimento não usam MPTCP nem TCP
  Fast Open; o restante do trecho publicado foi mantido.
- **Rota padrão no sniproxy:** o programa não tem o conceito, então a classe
  rota padrão não se aplica a ele.

Todas as imagens pedidas existem para a arquitetura usada e subiram; nenhum
inspetor ou versão ficou de fora.

## Rodada em Linux nativo

A matriz de 414 condições foi repetida em Ubuntu com kernel 7.0.0-38 (x86-64)
e Docker Engine 29.5.3, sem máquina virtual, com 20 conexões por condição
(8280 conexões, `./run.sh 20`, código do commit `3e302ed`). Os dados estão em
[`resultados-linux/`](resultados-linux/), com os mesmos arquivos de
`resultados/` e mais o `offloads-host.txt`. As 19 checagens de sanidade
passaram.

| medida | Docker Desktop (50 por condição) | Linux nativo (20 por condição) |
|---|---|---|
| Chromium, SNI fora do 1º segmento, MTU 1500 | 682/1400 (0,461 a 0,513) | 263/540 (0,445 a 0,529) |
| Chromium, MTU 1420 | 715/1400 (0,485 a 0,537) | 270/540 (0,458 a 0,542) |
| Chromium, MTU 1280 | 700/1400 (0,474 a 0,526) | 272/540 (0,462 a 0,546) |
| Chromium, total | 2097/4200 (0,484 a 0,514) | 805/1620 (0,473 a 0,521) |
| openssl e curl, SNI fora do 1º segmento | 0/8400 | 0/3240 |
| `sniproxy-2.4.1`, híbrido em 2 segmentos, rota correta sem espaçamento e com 55 ms | 394/400 e 0/400 | 155/160 e 0/160 |
| `haproxy-relato`, idem | 399/400 e 0/400 | 160/160 e 0/160 |
| `haproxy-sem-accept`, rota correta, clássico e híbrido | 9/600 e 7/900 | 1/240 e 5/360 |
| outros dez casos, híbridas sem rota correta | 1 (fechada pelo Chromium) | 5 (fechadas pelo Chromium) |
| intervalo com espaçamento, mínimo, mediana e máximo (ms) | 47,719, 56,557 e 82,706 | 54,944, 55,016 e 55,752 |
| controle positivo, híbrido em 2 segmentos reiniciado | 400/400 | 160/160 |

- **O que se repetiu.** A proporção do Chromium, a ausência de efeito da
  posição do SNI (com 55 ms, `sniproxy-2.4.1` encerrou 132 de 132 conexões com
  o SNI no primeiro segmento e 28 de 28 fora dele; `haproxy-relato`, 135 de 135
  e 25 de 25), a dependência do espaçamento e o momento da decisão (fora o
  `haproxy-sem-accept`, SYN ao destino sempre depois do último segmento, em
  3515 de 3515 conexões).
- **O que mudou.** O espaçamento ficou mais regular e a checagem dos 50 ms,
  que falhou em uma conexão no Docker Desktop, passou. As novas conexões que o
  Chromium abre por conta própria, com a primeira já em rota correta, mudaram
  de perfil: 5 de 600 navegações com espaçamento e 74 de 713 sem ele, contra
  723 de 1500 e 2 de 1798 no Docker Desktop, além de 3 de 60 na Parte 1. A
  causa não foi isolada. As cinco conexões fechadas pelo próprio Chromium
  antes de qualquer resposta ocorreram diante do Traefik 3.6.10, 3.6.11 e
  3.8.2, sem espaçamento, e as navegações terminaram bem pela nova tentativa.
- **Offloads no host.** As 26 pontas de interface virtual no host foram
  registradas durante a rodada: GRO e LRO desligados em todas, TSO e GSO
  ligados, sem ajuste. Dentro dos contêineres os offloads foram desligados
  como antes, e nenhum segmento do ClientHello passou de MTU − 40 bytes.
- **Limites desta rodada.** Com 20 conexões por condição, as células com o SNI
  fora do primeiro segmento e espaçamento têm de 24 a 38 conexões por
  inspetor. Continuam por fazer os níveis intermediários de espaçamento, o
  controle clássico do Chromium (só possível com versão até a 146, que ainda
  aceita `PostQuantumKeyAgreementEnabled`) e um segundo navegador.
