# E4: fronteira de segmento do ClientHello (split audit + middlebox Regime 2)

Recorte da Entrega 3. Duas perguntas, medidas num ponto cada:

1. **Auditoria do split.** Em quantos segmentos TCP viaja o ClientHello do
   TLS 1.3 quando o grupo de troca de chaves é clássico (`x25519`) e quando é
   híbrido (`X25519MLKEM768`, ~1,4 KB), com MTU 1500 e 1280. Contagem por número
   de sequência TCP, não por pacotes na porta.
2. **Regime 2 (middlebox).** Sob um middlebox que valida o ClientHello só no 1º
   segmento TCP e corta a conexão se ele não couber ali, qual a taxa de sucesso
   do handshake para clássico vs híbrido, com perda 0%.

Reaproveita a infra do E3 (`experiments/e3-rede/`): mesma imagem Debian trixie
com OpenSSL 3.5, netem nos containers, offloads desligados. Acrescenta `tshark`,
um terceiro container (middlebox) e `lro` à lista de offloads desligados.

## Arquitetura

```
cliente (172.31.0.20)  -->  middlebox (172.31.0.30)  -->  servidor (172.31.0.10)
```

Três containers na rede `172.31.0.0/24`. A auditoria de segmentos é feita com o
cliente conectando **direto no servidor** (pilha limpa). A taxa de sucesso é
medida com o cliente conectando **no middlebox**, que repassa ao servidor só se
o ClientHello passar no filtro.

## Como rodar

```bash
cd experiments/e4-fronteira-segmento
./run.sh            # verificação: 20 handshakes por grupo no Regime 2
./run.sh 50         # 50 repetições por grupo
python3 analise.py  # reimprime as tabelas a partir dos CSVs
python3 figura_split.py  # gera a figura PNG do split a partir dos pcaps
```

Pré-requisito: Docker rodando. Nada é instalado no host; tudo roda nos
containers. O `run.sh` escreve em `resultados/`:

| arquivo | conteúdo |
|---|---|
| `auditoria-segmentos.csv` | uma linha por (MTU, grupo): bytes do ClientHello e nº de segmentos |
| `taxa-sucesso.csv` | uma linha por handshake sob o middlebox: sucesso 0/1 e motivo |
| `ch-<grupo>-<mtu>.pcap` | captura crua do ClientHello (evidência da contagem) |
| `offloads-antes-depois.txt` | estado dos offloads (inclui LRO) antes/depois de desligar |
| `middlebox.log` | decisão do middlebox por conexão (ACEITA/REJEITA + motivo) |
| `ambiente.txt` | SO, CPU, versões (OpenSSL, tshark, Docker), SHA do git, data |
| `split-clienthello-mtu1280.png` | figura do split (clássico 1 seg vs híbrido 2 seg, MTU 1280), gerada por `figura_split.py` a partir dos pcaps |

## Como se conta o número de segmentos

O `tshark` remonta o ClientHello a partir dos segmentos TCP e expõe, no frame do
ClientHello, o campo `tcp.segment` (um por segmento que o compôs). A auditoria
conta quantos `tcp.segment` há nesse frame; se o ClientHello coube em um único
segmento, não há remontagem e conta-se 1. É contagem por sequência TCP, não
"pacotes na porta" (que incluiria ACKs e o resto do handshake, como no piloto do
E3 que via 18/20).

**Offloads.** Antes de confiar na contagem, `netem.sh` desliga
`tx rx tso gso gro lro`. Se o GRO/LRO estivesse ligado, a NIC remontaria
segmentos recebidos antes do tcpdump e a contagem esconderia o split. Nesta
plataforma (veth do Docker no macOS), o LRO é `off [fixed]` (o hardware virtual
não permite ligar) e o GRO já vinha off; tx/rx/tso/gso vinham **on** e são
desligados. O estado antes/depois fica em `offloads-antes-depois.txt`.

## O modelo de middlebox (Regime 2)

Ver o cabeçalho de `scripts/middlebox.py` para a declaração completa do que o
modelo representa e, principalmente, **o que não representa**. Em resumo:

- É um proxy TCP transparente que lê só o 1º segmento (até MSS = MTU − 40 bytes)
  e exige o registro ClientHello inteiro ali. Se não couber, fecha com RST.
- O gatilho é determinístico: depende só de o ClientHello caber ou não no 1º
  segmento, não de perda nem de sorte.
- É um modelo de um tipo de dispositivo legado, declarado como premissa. **Não**
  afirma que "a Internet real falha" nem mede a prevalência desse comportamento.

## Por que o middlebox é necessário

Em netem puro (Regime 1, pilha TCP limpa) o kernel do servidor remonta os 2
segmentos do ClientHello sem erro: o handshake completa, o split só afetaria a
cauda de latência sob perda. O middlebox é o que torna o efeito do split em
falha **determinística** e observável num ponto, sem depender de perda. Sem ele,
com perda 0%, clássico e híbrido completam os dois.

## Resultado da rodada de verificação

Ver `resultados/*.csv`. Em uma rodada (20 handshakes por grupo, perda 0%):

Auditoria de segmentos:

| MTU | x25519 | X25519MLKEM768 |
|-----|--------|----------------|
| 1500 | 1 seg (221 B) | 1 seg (1397 B) |
| 1280 | 1 seg (221 B) | **2 seg (1402 B)** |

Taxa de sucesso sob o middlebox (MTU 1280, perda 0%), intervalo de Wilson 95%:

| grupo | n | sucessos | taxa | Wilson 95% |
|---|---|---|---|---|
| x25519 | 20 | 20 | 1,000 | 0,839–1,000 |
| X25519MLKEM768 | 20 | 0 | 0,000 | 0,000–0,161 |

Checagem de sanidade: clássico passa o filtro (~100%), híbrido 2-segmentos falha
(~0%). Os números acima são o que foi medido, e a interpretação fica restrita ao artigo.

## Limitações

- MTU 1500 não quebra o híbrido em 2 segmentos (MSS 1460 > 1402 B); o split só
  aparece com MTU reduzida (1280, MSS 1240). O middlebox foi medido com MTU 1280.
- O intervalo de Wilson com n=20 é largo (±0,16). Para apertar, aumentar as
  repetições (`./run.sh 200`), ainda uma rodada curta.
- O middlebox é um modelo, não a Internet. Ver a seção acima e o cabeçalho do
  script.
- Plataforma: Docker no macOS (veth virtual). A contagem de segmentos e a
  taxa de sucesso sob o filtro não dependem do relógio fino; para a cauda de
  p99 do Regime 1 o alvo é um Linux controlado (fora do escopo deste experimento).
