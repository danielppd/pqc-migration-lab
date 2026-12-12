# E5: posição do server_name e um inspetor real (piloto)

O E4 mostrou que o ClientHello híbrido se divide em dois segmentos TCP com MTU
reduzida, mas o efeito dessa divisão foi medido contra um middlebox escrito
para falhar nesse caso, de modo que o resultado decorria da regra. O E5 troca
as duas pontas por software real e separa a pergunta em duas partes:

1. **Parte 1, sem inspetor.** Com clientes reais (`openssl s_client`, `curl`,
   Chromium), em qual segmento TCP cai a extensão `server_name` quando o
   ClientHello híbrido se divide? O Chromium permuta a ordem das extensões a
   cada conexão, então a posição do SNI em relação à fronteira do segmento é
   uma variável aleatória, e a sua distribuição não sai da especificação.
2. **Parte 2, com inspetor real.** O Traefik, como roteador TCP com regra
   `HostSNI` e TLS em passthrough, precisa ler o SNI para escolher o destino.
   O que duas versões dele fazem com essas mesmas conexões, com o segundo
   segmento chegando logo após o primeiro e chegando pelo menos 50 ms depois?
   O resultado não era conhecido de antemão: há um relato de que o `HostSNI`
   deixa de casar com ML-KEM
   ([fórum do Traefik, tópico 29730](https://community.traefik.io/t/29730),
   sem confirmação dos mantenedores) e um relato de que versões atuais
   funcionam ([pqfault](https://github.com/BardLaudian/pqfault)).

Esta rodada é um piloto, executado no Docker Desktop. A rodada final será
repetida em Linux nativo; a seção final lista o que muda.

## Arquitetura

```
 rede acesso 172.29.1.0/24            rede servico 172.29.0.0/24

 cliente (.20) ──── enlace (.2 | .2) ──┬── destino-alfa (.11)     Parte 1
                    roteador           ├── destino-beta (.12)
                    espaçamento        ├── destino-padrao (.13)
                                       ├── traefik-v3 (.31) + sonda-v3   Parte 2
                                       ├── traefik-v2 (.32) + sonda-v2
                                       └── controle-e4 (.33)      controle positivo
```

- **Destinos.** Três `openssl s_server` (TLS 1.3, grupos `X25519MLKEM768` e
  `x25519`), cada um com certificado de nome próprio (`alfa.e5.test`,
  `beta.e5.test`, `padrao.e5.test`) emitido por uma autoridade de teste gerada
  na construção da imagem, e uma página `/id.html` que diz qual destino
  respondeu.
- **Inspetor.** Imagem oficial do Traefik, sem alteração, fixada por tag:
  `traefik:v3.8.2` (v3 mais recente na data da rodada) e `traefik:v2.11.66`
  (ramo v2 ainda distribuído). Cada um tem uma sonda, contêiner da imagem do E5
  que divide o namespace de rede com o Traefik, por onde se ajustam MTU e
  offloads e se captura o tráfego visto pelo inspetor.
- **Enlace.** Contêiner roteador entre o cliente e a rede de serviço, onde o
  espaçamento entre segmentos é imposto (ver adiante por que não no cliente).
- **Controle positivo.** O `middlebox.py` do E4, montado direto de
  `../e4-fronteira-segmento/scripts/`, sem cópia nem alteração.

### Configuração do Traefik

A mesma para as duas versões, em [`traefik/`](traefik/), com o mínimo que a
documentação oficial pede para rotear TLS por SNI sem terminar a conexão: um
ponto de entrada TCP, o provedor de arquivo e três roteadores TCP com
`tls.passthrough: true`, dois com `HostSNI` de nome exato e um
``HostSNI(`*`)`` como rota padrão. Nenhum tempo limite, buffer ou opção de TLS
foi alterado.

- v3: [TCP, TLS](https://doc.traefik.io/traefik/reference/routing-configuration/tcp/tls/)
  e [regras e prioridade](https://doc.traefik.io/traefik/reference/routing-configuration/tcp/routing/rules-and-priority/).
- v2.11: [roteadores TCP](https://doc.traefik.io/traefik/v2.11/routing/routers/#configuring-tcp-routers),
  seções `HostSNI` e `passthrough`.

## Clientes

| cliente | versão | caso híbrido | caso clássico (controle) |
|---|---|---|---|
| `openssl s_client` | OpenSSL 3.5.10 | `-groups X25519MLKEM768`, com `-servername` (linha de base mínima, um único key_share) | `-groups X25519` |
| `curl` | 8.14.1, ligado ao OpenSSL 3.5.10 | grupos padrão da biblioteca (key_share de X25519MLKEM768 e de X25519) | `--curves X25519` |
| Chromium headless | 156.0.8078.149 (pacote Debian) | padrão do navegador (key_share GREASE, X25519MLKEM768 e X25519) | não existe nesta versão |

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
mesmo com TSO e GSO desligados na interface. Um teste com o `netem slot` no
cliente mostrou os dois segmentos chegando ao inspetor com 44 µs de diferença.
No enlace os segmentos já chegam separados e cada um ocupa uma janela.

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
./run.sh                 # piloto: 50 conexões por condição (cerca de 30 minutos)
./run.sh 5               # rodada curta de verificação
SEMENTE=123 ./run.sh     # fixa a ordem das condições
python3 analise.py       # regenera as tabelas só a partir do CSV
docker compose down      # encerra os contêineres
```

Pré-requisito: Docker em execução. Nada é instalado no host; `analise.py` usa
só a biblioteca padrão do Python 3. São 84 condições (9 da Parte 1, 60 da
Parte 2, 15 do controle positivo), executadas em ordem aleatória com a semente
gravada em `resultados/ambiente.txt`.

| arquivo em `resultados/` | conteúdo |
|---|---|
| `conexoes.csv` | dados brutos, uma linha por conexão |
| `tabelas.md` | saída do `analise.py` |
| `plano.csv` | condições na ordem em que foram executadas |
| `ambiente.txt` | versões, digests das imagens, SHA do git, data, semente |
| `offloads-antes-depois.txt` | estado dos offloads antes e depois de desligar, por interface, e de novo ao final da rodada |
| `pcap/<condição>.pcap` | evidência: todos os fluxos TCP da primeira conexão de cada condição |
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
- `destino_upstream`, `rst_do_inspetor`, `bytes_resposta`: o que o inspetor fez.
- `resultado`: rota_correta | rota_padrao | outra_rota | conexao_reiniciada |
  tempo_esgotado | outro. Vem do que o cliente leu (qual destino respondeu, ou
  certificado de outro nome), conferido com o pcap.
- `confere_tshark`: a leitura do ClientHello feita pelo script, byte a byte, é
  comparada com a do dissector do tshark (tamanho, segmentos e nome no SNI).

Rigor mantido do E4: offloads `tx rx tso gso gro lro` desligados em todas as
interfaces com o estado antes e depois gravado; contagem por sequência TCP; um
pcap por condição; ambiente registrado sem nome de máquina; ordem aleatória
com semente; cabeçalho de cada script dizendo o que a medição representa e o
que não representa.

## Resultados do piloto

Rodada única, 50 conexões por condição, 84 condições, 4200 conexões, semente
1797035683. Tabelas completas em [`resultados/tabelas.md`](resultados/tabelas.md),
geradas por `analise.py` a partir de `resultados/conexoes.csv`. As 18 checagens
de sanidade passaram. Abaixo, primeiro o que foi medido, depois a interpretação.

### Parte 1, medido: posição do server_name (captura no cliente)

| cliente | MTU | ClientHello (B) | segmentos | SNI fora do 1º segmento | Wilson 95% | key_share antes do SNI | ordens distintas em 50 |
|---|---|---|---|---|---|---|---|
| openssl | 1500 | 1423 | 1 | 0/50 | 0,000 a 0,071 | 0/50 | 1 |
| openssl | 1420 | 1423 | 2 | 0/50 | 0,000 a 0,071 | 0/50 | 1 |
| openssl | 1280 | 1423 | 2 | 0/50 | 0,000 a 0,071 | 0/50 | 1 |
| curl | 1500 | 1572 | 2 | 0/50 | 0,000 a 0,071 | 0/50 | 1 |
| curl | 1420 | 1572 | 2 | 0/50 | 0,000 a 0,071 | 0/50 | 1 |
| curl | 1280 | 1572 | 2 | 0/50 | 0,000 a 0,071 | 0/50 | 1 |
| chromium | 1500 | 1920 a 2016 | 2 | 22/50 (0,440) | 0,312 a 0,577 | 24/50 | 50 |
| chromium | 1420 | 1920 a 2016 | 2 | 27/50 (0,540) | 0,404 a 0,670 | 27/50 | 50 |
| chromium | 1280 | 1920 a 2016 | 2 | 21/50 (0,420) | 0,294 a 0,558 | 21/50 | 50 |

- O Chromium ofereceu X25519MLKEM768 no key_share em 900/900 conexões da
  rodada, e nenhuma das 900 repetiu a ordem das extensões de outra.
- `openssl` e `curl` usam ordem fixa, com o `server_name` nos bytes 88 a 109 e
  147 a 168 do fluxo. Para eles a proporção não é aleatória e o intervalo de
  Wilson só expressa o tamanho da amostra.
- Só o ClientHello mínimo do `openssl` (1423 B) cabe em um segmento com MTU
  1500. O do `curl` com os grupos padrão (1572 B) e o do Chromium (quatro
  tamanhos, de 1920 a 2016 B) ocupam dois segmentos nas três MTUs.
- A posição do SNI depende só do cliente e da MTU, então as conexões do
  Chromium das três partes podem ser somadas (300 por MTU): 138/300 (0,460;
  Wilson 0,404 a 0,517) com MTU 1500, 142/300 (0,473; 0,418 a 0,530) com 1420 e
  142/300 (0,473; 0,418 a 0,530) com 1280.
- Com MTU 1420 e 1280 o SNI ficou fora do primeiro segmento exatamente nas
  conexões em que o key_share veio antes dele (142 de 142, nas duas). Com MTU
  1500, em 12 das 150 conexões com o key_share antes o SNI ainda coube no
  primeiro segmento, e em 3 ele atravessou a fronteira.

### Parte 2, medido: Traefik v3.8.2 e v2.11.66 (captura no inspetor)

| inspetor | cliente | grupo | n | ClientHello em 2 segmentos | SNI fora do 1º segmento | rota correta | qualquer outro resultado |
|---|---|---|---|---|---|---|---|
| traefik-v3 | openssl | híbrido | 300 | 200 | 0 | 300 | 0 |
| traefik-v3 | curl | híbrido | 300 | 300 | 0 | 300 | 0 |
| traefik-v3 | chromium | híbrido | 300 | 300 | 136 | 300 | 0 |
| traefik-v3 | openssl e curl | clássico | 600 | 0 | 0 | 600 | 0 |
| traefik-v2 | openssl | híbrido | 300 | 200 | 0 | 300 | 0 |
| traefik-v2 | curl | híbrido | 300 | 300 | 0 | 300 | 0 |
| traefik-v2 | chromium | híbrido | 300 | 300 | 145 | 300 | 0 |
| traefik-v2 | openssl e curl | clássico | 600 | 0 | 0 | 600 | 0 |

Cada linha soma as três MTUs e os dois espaçamentos (50 conexões por condição).
Resultado cruzado com a posição do SNI, só ClientHello híbrido:

| inspetor | espaçamento | SNI no 1º segmento | SNI fora do 1º segmento | rota correta |
|---|---|---|---|---|
| traefik-v3 | sem | 389 | 61 | 450/450 |
| traefik-v3 | 55 ms no enlace | 375 | 75 | 450/450 |
| traefik-v2 | sem | 382 | 68 | 450/450 |
| traefik-v2 | 55 ms no enlace | 373 | 77 | 450/450 |

Comprovação do espaçamento, no pcap do inspetor, nas 1600 conexões híbridas
em dois segmentos: sem espaçamento o segundo segmento chegou entre 0,004 e
3,209 ms depois do primeiro; com espaçamento, entre 54,866 e 65,099 ms, e em
800 de 800 conexões o intervalo foi de pelo menos 50 ms.

Momento da decisão: nas mesmas 1600 conexões o Traefik enviou o SYN ao destino
sempre depois da chegada do último segmento do ClientHello (de 0,051 a 13,905
ms depois, mediana entre 0,2 e 0,4 ms), nunca antes, e o destino da conexão
aberta por ele coincidiu com o destino lido pelo cliente em todas as conexões.

### Controles, medido

- **Clássico (X25519) sob o Traefik:** rota correta em 1200/1200.
- **Controle positivo (middlebox do E4):** clássico com rota correta em
  300/300; híbrido que coube em um segmento (`openssl`, MTU 1500) com rota
  correta em 50/50; híbrido em dois segmentos com conexão reiniciada em
  400/400. O arranjo detecta a falha quando ela existe.
- **Chromium clássico:** não executado, pelo motivo descrito na seção de
  clientes.

### Interpretação

- Com a configuração padrão, nenhuma das duas versões do Traefik deixou de
  rotear uma conexão híbrida, inclusive nas 152 em que o SNI estava fora do
  primeiro segmento e o segundo segmento chegou pelo menos 50 ms depois (0
  falhas em 152, limite superior de Wilson de 95% igual a 0,025). O momento do
  SYN ao destino indica o motivo: o Traefik espera o registro ClientHello
  completo antes de decidir. O relato do tópico 29730 não foi reproduzido
  nestas versões e nesta configuração; outras versões, a terminação de TLS no
  próprio Traefik e atrasos maiores não foram testados.
- O relato atribui a falha ao SNI ficar no segundo segmento com `curl` e
  OpenSSL. Nas versões medidas aqui isso não ocorre: o `server_name` do `curl`
  fica nos bytes 147 a 168 e está sempre no primeiro segmento, mesmo com o
  ClientHello dividido.
- A posição do SNI só é aleatória para o cliente que permuta extensões. No
  Chromium, perto de metade das conexões leva o SNI no segundo segmento, em
  qualquer das três MTUs, porque o key_share híbrido (cerca de 1,27 KB) cai
  antes ou depois dele com chance parecida. Um inspetor que lesse só o primeiro
  segmento falharia com o Chromium em cerca de metade das conexões e com
  `curl` e `openssl` em nenhuma. Essa frase é uma inferência a partir das
  posições medidas, não um resultado observado em um inspetor.

### Resultados inesperados e achados de método

1. **Fila no cliente não separa os segmentos do ClientHello.** A pilha TCP
   entrega o ClientHello à disciplina de fila como um bloco único (ver a seção
   de espaçamento). Consequência para o E3 e o E4: o `netem` aplicado no
   cliente age sobre o ClientHello inteiro, e não sobre cada segmento. Perda ou
   atraso por segmento precisa ser imposto em um salto intermediário.
2. **O Chromium refaz a conexão após RST.** Sob o controle positivo, cada
   navegação produziu dois ClientHello (três em 1 de 150), cada um com uma
   permutação nova. Um inspetor que falhasse só com o SNI no segundo segmento
   teria parte das falhas encoberta por essa segunda tentativa.
3. **O Chromium também refaz a conexão por conta própria.** Em 13 das 150
   medições da Parte 1, sem inspetor, houve dois ClientHello: o navegador
   abandona o primeiro handshake (o registro de rede do navegador mostra
   `ERR_CERT_VERIFIER_CHANGED`, uma reconfiguração do verificador de
   certificados logo após a partida) e reconecta. Com o espaçamento, que
   alonga o handshake, isso ocorreu em 51 de 300 medições. A conexão analisada
   é sempre o primeiro ClientHello da medição, e em todos esses casos o
   Traefik entregou as duas conexões ao mesmo destino.
4. **Não há como desligar o ML-KEM no Chromium 156**, logo não há controle
   clássico com o navegador.
5. **Captura curta exige `--immediate-mode` no tcpdump.** Sem a opção, uma
   condição que dura menos de um segundo terminava com o pcap vazio.

A coluna `espera_upstream_ms` foi acrescentada ao extrator depois da rodada, e
o CSV foi regenerado das mesmas capturas completas; as colunas que já
existiam ficaram idênticas nas 4200 linhas. As amostras de `resultados/pcap/`
foram regeneradas na mesma passada.

## Limitações

- **Plataforma do piloto.** Docker Desktop, com os contêineres em uma máquina
  virtual Linux e interfaces virtuais (LRO fixo em desligado). Os offloads das
  pontas das interfaces que ficam na ponte, fora dos contêineres, não são
  visíveis nem ajustáveis daqui. A checagem possível foi feita no ponto de
  captura: nenhum segmento do ClientHello passou de MTU − 40 bytes em 4200
  conexões.
- **Tamanho da amostra.** Com 50 conexões por condição o intervalo de Wilson
  do Chromium tem cerca de 0,13 para cada lado.
- **Um navegador, uma versão.** Chromium 156 com perfil vazio. Firefox e
  Chrome estável, que recebe variações de configuração, não foram medidos.
- **Um inspetor, uma configuração.** Só Traefik, duas versões, `HostSNI` em
  passthrough com valores padrão. Nada se afirma sobre outros produtos nem
  sobre a prevalência de inspetores que falham.
- **Dois níveis de espaçamento, sem perda.** Zero e pelo menos 50 ms, sem
  perda nem reordenação. Atrasos da ordem dos tempos limite do Traefik não
  foram testados.
- **Sem controle clássico do Chromium.**
- **Certificados de teste** valem 365 dias a partir da construção da imagem.

## O que muda na rodada final em Linux nativo

O `run.sh` não depende do macOS e o comando é o mesmo. Pontos a tratar:

1. **Pré-requisitos.** Docker Engine com o plugin Compose e módulo
   `sch_netem` disponível no kernel (em algumas distribuições ele vem em um
   pacote de módulos extras). Em x86-64 a imagem é construída do mesmo
   Dockerfile.
2. **Offloads do lado da ponte.** Em Linux nativo as pontas das interfaces
   virtuais ficam no host: registrar o estado delas com `ethtool -k` e
   desligar GRO ali, o que fecha a limitação de plataforma acima.
3. **Encaminhamento entre as duas redes.** O tráfego passa pelo contêiner
   enlace, não pelo host. Se regras de firewall do host bloquearem esse
   caminho, o `run.sh` para no teste de prontidão, antes de medir.
4. **Repetições.** Para a proporção do Chromium, 300 conexões por condição
   levam o intervalo a cerca de 0,06 para cada lado (`./run.sh 300`).
5. **Controle clássico do Chromium.** Só é possível com uma versão do
   navegador até a 146, que ainda aceita `PostQuantumKeyAgreementEnabled`.
   Seria outro cliente, e isso teria de ser declarado.
6. **Versões.** As tags do Traefik e o pacote do Chromium mudam com o tempo;
   `ambiente.txt` registra o que foi usado em cada rodada.
