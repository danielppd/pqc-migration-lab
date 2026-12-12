#!/usr/bin/env python3
"""
Analise do E5 (posicao do server_name e inspetor real).

Le resultados/conexoes.csv (uma linha por conexao) e imprime, em Markdown:
  1. Parte 1: por cliente e MTU, tamanho do ClientHello, segmentos TCP e a
     proporcao de conexoes com o server_name fora do primeiro segmento, com
     intervalo de Wilson de 95%.
  2. Parte 2: resultado por condicao sob o Traefik e o cruzamento do resultado
     com a posicao do server_name da mesma conexao.
  3. Comprovacao do espacamento entre o primeiro e o segundo segmento, e o
     momento em que o Traefik abre a conexao ao destino.
  4. Controle positivo (middlebox do E4).
  5. Checagens de sanidade.

"Fora do primeiro segmento" significa: a extensao server_name nao esta
inteira no primeiro segmento TCP (esta no segundo ou atravessa a fronteira).

So biblioteca padrao. Uso: python3 analise.py [dir_resultados]
"""
import csv
import math
import os
import statistics
import sys
from collections import Counter, defaultdict

RESULTADOS = ["rota_correta", "rota_padrao", "outra_rota",
              "conexao_reiniciada", "tempo_esgotado", "outro"]
ORDEM_CLIENTE = {"openssl": 0, "curl": 1, "chromium": 2}


def wilson(suc, n, z=1.96):
    """Intervalo de Wilson 95% para uma proporcao. Retorna (p, lo, hi)."""
    if n == 0:
        return (0.0, 0.0, 0.0)
    p = suc / n
    denom = 1 + z * z / n
    centro = (p + z * z / (2 * n)) / denom
    margem = (z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / denom
    return (p, max(0.0, centro - margem), min(1.0, centro + margem))


def num(x):
    return f"{x:.3f}".replace(".", ",")


def tabela(cabecalho, linhas):
    print("| " + " | ".join(cabecalho) + " |")
    print("|" + "|".join("---" for _ in cabecalho) + "|")
    for l in linhas:
        print("| " + " | ".join(str(c) for c in l) + " |")
    print()


def agrupar(linhas, *chaves):
    g = defaultdict(list)
    for r in linhas:
        g[tuple(r[k] for k in chaves)].append(r)
    return g


def dist(valores):
    c = Counter(valores)
    return ", ".join(f"{v or 'NA'} ({n})" for v, n in sorted(c.items()))


def contagens(rs):
    c = Counter(r["resultado"] for r in rs)
    return [c.get(k, 0) for k in RESULTADOS]


def fora(rs):
    return sum(1 for r in rs if r["sni_fora_1o_seg"] == "1")


def parte1(linhas):
    print("## Parte 1: posição do server_name, sem inspetor (captura no cliente)\n")
    out = []
    g = agrupar(linhas, "cliente", "mtu")
    for k in sorted(g, key=lambda k: (ORDEM_CLIENTE[k[0]], -int(k[1]))):
        rs = g[k]
        n = len(rs)
        tam = [int(r["ch_bytes"]) for r in rs if r["ch_bytes"]]
        k_fora = fora(rs)
        p, lo, hi = wilson(k_fora, n)
        out.append([
            k[0], k[1], n,
            f"{min(tam)} a {max(tam)}" if tam else "NA",
            dist(r["n_segmentos"] for r in rs),
            f"{sum(r['ofereceu_mlkem'] == '1' for r in rs)}/{n}",
            f"{k_fora}/{n}", num(p), f"{num(lo)} a {num(hi)}",
            sum(r["sni_segmento"] == "atravessa" for r in rs),
            f"{sum(r['key_share_antes_sni'] == '1' for r in rs)}/{n}",
            len({r["ordem_extensoes"] for r in rs}),
        ])
    tabela(["cliente", "MTU", "n", "ClientHello (B)", "segmentos (conexões)",
            "ML-KEM oferecido", "SNI fora do 1º seg", "proporção",
            "Wilson 95%", "atravessa a fronteira", "key_share antes do SNI",
            "ordens distintas"], out)


def parte2(linhas):
    print("## Parte 2: resultado por condição, com Traefik (captura no inspetor)\n")
    out = []
    g = agrupar(linhas, "inspetor", "cliente", "grupo", "mtu", "espacamento_ms")
    for k in sorted(g, key=lambda k: (k[0], ORDEM_CLIENTE[k[1]], k[2] != "hibrido",
                                      -int(k[3]), int(k[4]))):
        rs = g[k]
        out.append(list(k) + [len(rs)] + contagens(rs)
                   + [dist(r["n_segmentos"] for r in rs), f"{fora(rs)}/{len(rs)}"])
    tabela(["inspetor", "cliente", "grupo", "MTU", "espaçamento (ms)", "n",
            "rota correta", "rota padrão", "outra rota", "reiniciada",
            "tempo esgotado", "outro", "segmentos (conexões)",
            "SNI fora do 1º seg"], out)

    print("## Parte 2: resultado cruzado com a posição do server_name "
          "(ClientHello híbrido)\n")
    out = []
    hib = [r for r in linhas if r["grupo"] == "hibrido"]
    g = agrupar(hib, "inspetor", "espacamento_ms", "sni_segmento")
    for k in sorted(g, key=lambda k: (k[0], int(k[1]), k[2])):
        rs = g[k]
        out.append([k[0], k[1], k[2] or "sem ClientHello", len(rs)] + contagens(rs))
    tabela(["inspetor", "espaçamento (ms)", "posição do SNI", "n",
            "rota correta", "rota padrão", "outra rota", "reiniciada",
            "tempo esgotado", "outro"], out)


def espacamento(linhas):
    print("## Comprovação do espaçamento (intervalo entre o 1º e o 2º segmento "
          "do ClientHello, no pcap do inspetor)\n")
    out = []
    g = agrupar([r for r in linhas if r["intervalo_seg2_ms"]],
                "inspetor", "espacamento_ms")
    for k in sorted(g, key=lambda k: (k[0], int(k[1]))):
        v = [float(r["intervalo_seg2_ms"]) for r in g[k]]
        out.append([k[0], k[1], len(v), num(min(v)), num(statistics.median(v)),
                    num(max(v)), f"{sum(x >= 50 for x in v)}/{len(v)}"])
    tabela(["inspetor", "espaçamento pedido (ms)", "conexões com 2+ segmentos",
            "mínimo (ms)", "mediana (ms)", "máximo (ms)",
            "com intervalo de 50 ms ou mais"], out)


def decisao(linhas):
    print("## Momento da decisão do Traefik (do último segmento do ClientHello "
          "até o SYN ao destino, ClientHello em 2 segmentos)\n")
    out = []
    g = agrupar([r for r in linhas if r["espera_upstream_ms"]
                 and r["n_segmentos"] == "2"], "inspetor", "espacamento_ms")
    for k in sorted(g, key=lambda k: (k[0], int(k[1]))):
        v = [float(r["espera_upstream_ms"]) for r in g[k]]
        out.append([k[0], k[1], len(v), num(min(v)), num(statistics.median(v)),
                    num(max(v)), f"{sum(x < 0 for x in v)}/{len(v)}"])
    tabela(["inspetor", "espaçamento (ms)", "conexões", "mínimo (ms)",
            "mediana (ms)", "máximo (ms)", "SYN antes do último segmento"], out)


def controle(linhas):
    print("## Controle positivo: middlebox do E4 no lugar do inspetor\n")
    out = []
    g = agrupar(linhas, "cliente", "grupo", "mtu")
    for k in sorted(g, key=lambda k: (ORDEM_CLIENTE[k[0]], k[1] != "hibrido", -int(k[2]))):
        rs = g[k]
        c = Counter(r["resultado"] for r in rs)
        out.append(list(k) + [len(rs), dist(r["n_segmentos"] for r in rs),
                              c.get("rota_correta", 0),
                              c.get("conexao_reiniciada", 0),
                              len(rs) - c.get("rota_correta", 0)
                              - c.get("conexao_reiniciada", 0)])
    tabela(["cliente", "grupo", "MTU", "n", "segmentos (conexões)",
            "rota correta", "reiniciada", "outro"], out)


def sanidade(linhas):
    print("## Checagens de sanidade\n")

    def item(ok, texto):
        print(f"- [{'OK' if ok else 'FALHA'}] {texto}")

    def corretas(rs):
        return sum(r["resultado"] == "rota_correta" for r in rs)

    com_ch = [r for r in linhas if r["ch_bytes"]]
    traefik = [r for r in linhas if r["parte"] == "2"]
    ctrl = [r for r in linhas if r["parte"] == "controle"]

    tam = Counter(len(v) for v in agrupar(
        linhas, "parte", "inspetor", "cliente", "grupo", "mtu", "espacamento_ms").values())
    item(len(tam) == 1, "mesmo número de conexões em todas as condições: "
         + ", ".join(f"{c} condições com {n} conexões" for n, c in sorted(tam.items())))
    item(len(com_ch) == len(linhas),
         f"ClientHello encontrado no pcap em {len(com_ch)}/{len(linhas)} conexões")
    ruim = [r for r in com_ch if r["confere_tshark"] != "1"]
    item(not ruim, f"leitura própria do ClientHello confere com o dissector do tshark "
                   f"em {len(com_ch) - len(ruim)}/{len(com_ch)} conexões")
    # Mais de um ClientHello na mesma medicao: so o Chromium refaz a conexao,
    # em dois casos. (a) Apos RST do inspetor. (b) Por conta propria: o
    # navegador abandona o primeiro handshake depois da resposta do servidor
    # (ERR_CERT_VERIFIER_CHANGED no registro de rede do navegador) e reconecta.
    # No caso (b) o inspetor nao enviou RST e, havendo inspetor, todas as
    # conexoes da medicao foram entregues ao mesmo destino.
    multi = [r for r in linhas if r["n_fluxos_ch"] != "1"]
    apos_rst = [r for r in multi if r["cliente"] == "chromium"
                and r["resultado"] == "conexao_reiniciada"]
    propria = [r for r in multi if r["cliente"] == "chromium"
               and r["resultado"] != "conexao_reiniciada"
               and r["rst_do_inspetor"] == "0"
               and len(set(r["destino_upstream"].split("+"))) == 1]
    item(len(multi) == len(apos_rst) + len(propria),
         f"uma única conexão com ClientHello por medição em "
         f"{len(linhas) - len(multi)}/{len(linhas)}; nas outras {len(multi)}, o Chromium "
         f"refez a conexão após reinício pelo inspetor ({len(apos_rst)}) ou por conta "
         f"própria, sem reinício e com o mesmo destino nas duas ({len(propria)})")
    for grupo in ("hibrido", "classico"):
        rs = [r for r in com_ch if r["grupo"] == grupo]
        for cli in sorted({r["cliente"] for r in rs}, key=ORDEM_CLIENTE.get):
            sub = [r for r in rs if r["cliente"] == cli]
            k = sum(r["ofereceu_mlkem"] == "1" for r in sub)
            item(k == (len(sub) if grupo == "hibrido" else 0),
                 f"{cli}, grupo {grupo}: X25519MLKEM768 no key_share em "
                 f"{k}/{len(sub)} conexões")
    grande = [r for r in com_ch
              if max(int(x) for x in r["tam_segmentos"].split("+")) > int(r["mtu"]) - 40]
    item(not grande, f"nenhum segmento do ClientHello maior que MTU − 40 bytes "
                     f"({len(grande)} conexões fora do limite)")
    p1 = [r for r in linhas if r["parte"] == "1"]
    item(corretas(p1) == len(p1),
         f"Parte 1: handshake completo com o destino pedido em "
         f"{corretas(p1)}/{len(p1)} conexões")
    cl = [r for r in traefik if r["grupo"] == "classico"]
    item(corretas(cl) == len(cl),
         f"controle clássico sob o Traefik: rota correta em {corretas(cl)}/{len(cl)} conexões")
    e50 = [float(r["intervalo_seg2_ms"]) for r in traefik
           if r["espacamento_ms"] != "0" and r["intervalo_seg2_ms"]]
    e0 = [float(r["intervalo_seg2_ms"]) for r in traefik
          if r["espacamento_ms"] == "0" and r["intervalo_seg2_ms"]]
    if e50:
        item(min(e50) >= 50, f"com espaçamento, intervalo de pelo menos 50 ms: menor observado "
                             f"{num(min(e50))} ms em {len(e50)} conexões")
    if e0:
        item(max(e0) < 50, f"sem espaçamento: maior intervalo observado "
                           f"{num(max(e0))} ms em {len(e0)} conexões")
    div = [r for r in traefik if r["resultado_cliente"].startswith("destino:")
           and set(r["destino_upstream"].split("+")) != {r["resultado_cliente"].split(":")[1]}]
    item(not div, f"destino lido pelo cliente igual ao destino da conexão aberta pelo "
                  f"Traefik no pcap ({len(div)} divergências)")
    c_cl = [r for r in ctrl if r["grupo"] == "classico"]
    c_1 = [r for r in ctrl if r["grupo"] == "hibrido" and r["n_segmentos"] == "1"]
    c_2 = [r for r in ctrl if r["grupo"] == "hibrido" and r["n_segmentos"] not in ("", "1")]
    c_2r = sum(r["resultado"] == "conexao_reiniciada" for r in c_2)
    item(corretas(c_cl) == len(c_cl),
         f"controle positivo, clássico: rota correta em {corretas(c_cl)}/{len(c_cl)}")
    item(corretas(c_1) == len(c_1),
         f"controle positivo, híbrido em 1 segmento: rota correta em {corretas(c_1)}/{len(c_1)}")
    item(c_2r == len(c_2),
         f"controle positivo, híbrido em 2 ou mais segmentos: conexão reiniciada em "
         f"{c_2r}/{len(c_2)}")


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else "resultados"
    caminho = os.path.join(d, "conexoes.csv")
    with open(caminho, newline="") as fh:
        linhas = list(csv.DictReader(fh))
    print(f"# E5: tabelas geradas de {os.path.basename(caminho)} "
          f"({len(linhas)} conexões)\n")
    parte1([r for r in linhas if r["parte"] == "1"])
    parte2([r for r in linhas if r["parte"] == "2"])
    espacamento([r for r in linhas if r["parte"] == "2"])
    decisao([r for r in linhas if r["parte"] == "2"])
    controle([r for r in linhas if r["parte"] == "controle"])
    sanidade(linhas)


if __name__ == "__main__":
    main()
