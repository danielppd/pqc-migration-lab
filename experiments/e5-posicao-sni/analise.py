#!/usr/bin/env python3
"""
Analise do E5 (posicao do server_name e inspetor real).

Le resultados/conexoes.csv (uma linha por conexao) e imprime, em Markdown:
  1. Parte 1: por cliente e MTU, tamanho do ClientHello, segmentos TCP e a
     proporcao de conexoes com o server_name fora do primeiro segmento, com
     intervalo de Wilson de 95%.
  2. Parte 2, por inspetor: resumo, cruzamento do resultado com a posicao do
     server_name e com o espacamento (proporcao de rota correta com intervalo
     de Wilson por celula), controle classico, novas tentativas do Chromium e
     o detalhe por condicao. A unidade e o primeiro ClientHello de cada medicao.
  3. Comprovacao do espacamento entre o primeiro e o segundo segmento, e o
     momento em que cada inspetor abre a conexao ao destino.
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
              "conexao_reiniciada", "conexao_encerrada", "tempo_esgotado", "outro"]
ORDEM_CLIENTE = {"openssl": 0, "curl": 1, "chromium": 2}
INSPETORES = ["traefik-3.6.10", "traefik-3.6.11", "traefik-3.8.2",
              "traefik-2.11.40", "traefik-2.11.41", "traefik-2.11.66",
              "sniproxy-2.4.1", "sniproxy-2.4.2", "haproxy-doc",
              "haproxy-sem-accept", "haproxy-relato", "nginx", "envoy"]
CAB_RESULTADOS = ["rota correta", "rota padrão", "outra rota",
                  "reiniciada (RST)", "encerrada (FIN)", "tempo esgotado", "outro"]
# O cliente nao distingue bem os dois modos de termino pelo inspetor: apos um
# FIN ele ve fim inesperado ("outro") ou, se ainda escrever, reinicio.
TERMINO = {"conexao_reiniciada", "conexao_encerrada", "outro"}


def ordem_insp(nome):
    return (INSPETORES.index(nome) if nome in INSPETORES else len(INSPETORES), nome)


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


def corretas(rs):
    return sum(r["resultado"] == "rota_correta" for r in rs)


def celula(rs):
    """k/n de rota correta com a proporcao e o intervalo de Wilson."""
    if not rs:
        return "sem conexões"
    k, n = corretas(rs), len(rs)
    p, lo, hi = wilson(k, n)
    return f"{k}/{n} = {num(p)} ({num(lo)} a {num(hi)})"


def posicao(r):
    """Posicao do server_name para o cruzamento: primeiro | segundo | atravessa,
    com o caso de ClientHello em um unico segmento separado."""
    if r["n_segmentos"] == "1":
        return "primeiro (ClientHello em 1 segmento)"
    return r["sni_segmento"] or "sem ClientHello"


def parte2(linhas):
    hib = [r for r in linhas if r["grupo"] == "hibrido"]
    multi = [r for r in hib if r["n_segmentos"] not in ("", "1")]

    print("## Parte 2: resumo por inspetor (primeiro ClientHello de cada medição)\n")
    out = []
    for insp in sorted({r["inspetor"] for r in linhas}, key=ordem_insp):
        do_insp = [r for r in linhas if r["inspetor"] == insp]
        for rotulo, rs in (
                ("clássico", [r for r in do_insp if r["grupo"] == "classico"]),
                ("híbrido, 1 segmento", [r for r in do_insp if r["grupo"] == "hibrido"
                                         and r["n_segmentos"] == "1"]),
                ("híbrido, 2 ou mais segmentos", [r for r in do_insp if r in multi])):
            if rs:
                out.append([insp, rotulo, len(rs)] + contagens(rs))
    tabela(["inspetor", "ClientHello", "n"] + CAB_RESULTADOS, out)

    print("## Parte 2: proporção de rota correta por posição do server_name e "
          "espaçamento (ClientHello híbrido em 2 ou mais segmentos)\n")
    print("Cada célula traz rota correta/n = proporção (intervalo de Wilson de 95%). "
          "\"Fora\" reúne server_name no segundo segmento e atravessando a fronteira.\n")
    out = []
    for insp in sorted({r["inspetor"] for r in multi}, key=ordem_insp):
        rs = [r for r in multi if r["inspetor"] == insp]
        linha = [insp]
        for f in ("0", "1"):
            for esp in ("0", "55"):
                linha.append(celula([r for r in rs if r["sni_fora_1o_seg"] == f
                                     and r["espacamento_ms"] == esp]))
        out.append(linha)
    tabela(["inspetor", "SNI no 1º seg, sem espaçamento", "SNI no 1º seg, 55 ms",
            "SNI fora do 1º seg, sem espaçamento", "SNI fora do 1º seg, 55 ms"], out)

    print("## Parte 2: resultado cruzado com a posição do server_name e o "
          "espaçamento (ClientHello híbrido)\n")
    out = []
    g = defaultdict(list)
    for r in hib:
        g[(r["inspetor"], r["espacamento_ms"], posicao(r))].append(r)
    for k in sorted(g, key=lambda k: (ordem_insp(k[0]), int(k[1]), k[2])):
        rs = g[k]
        p, lo, hi = wilson(corretas(rs), len(rs))
        out.append([k[0], k[1], k[2], len(rs)] + contagens(rs)
                   + [num(p), f"{num(lo)} a {num(hi)}"])
    tabela(["inspetor", "espaçamento (ms)", "posição do SNI", "n"] + CAB_RESULTADOS
           + ["proporção de rota correta", "Wilson 95%"], out)

    print("## Parte 2: controle clássico (X25519) por inspetor\n")
    out = []
    g = agrupar([r for r in linhas if r["grupo"] == "classico"],
                "inspetor", "espacamento_ms")
    for k in sorted(g, key=lambda k: (ordem_insp(k[0]), int(k[1]))):
        rs = g[k]
        p, lo, hi = wilson(corretas(rs), len(rs))
        out.append(list(k) + [len(rs), dist(r["n_segmentos"] for r in rs)]
                   + contagens(rs) + [num(p), f"{num(lo)} a {num(hi)}"])
    tabela(["inspetor", "espaçamento (ms)", "n", "segmentos (conexões)"]
           + CAB_RESULTADOS + ["proporção de rota correta", "Wilson 95%"], out)

    print("## Parte 2: novas tentativas do Chromium\n")
    print("A unidade de análise é a primeira conexão. Esta tabela mostra, à parte, "
          "quantas navegações terminaram com a resposta do destino pedido só por "
          "causa de uma nova conexão aberta pelo próprio navegador.\n")
    out = []
    g = agrupar([r for r in linhas if r["cliente"] == "chromium"],
                "inspetor", "espacamento_ms")
    for k in sorted(g, key=lambda k: (ordem_insp(k[0]), int(k[1]))):
        rs = g[k]
        falhou = [r for r in rs if r["resultado"] != "rota_correta"]
        salvas = sum(r["salva_por_nova_tentativa"] == "1" for r in falhou)
        final_ok = sum(r["resultado_cliente"] == "destino:" + r["nome_pedido"] for r in rs)
        out.append(list(k) + [len(rs), corretas(rs), len(falhou), salvas,
                              len(falhou) - salvas, f"{final_ok}/{len(rs)}",
                              sum(r["n_fluxos_ch"] not in ("0", "1") for r in rs)])
    tabela(["inspetor", "espaçamento (ms)", "navegações",
            "1ª conexão com rota correta", "1ª conexão sem rota correta",
            "dessas, terminaram bem pela nova tentativa",
            "dessas, terminaram em erro", "navegações que terminaram bem",
            "navegações com mais de um ClientHello"], out)

    print("## Parte 2: resultado por condição (captura no inspetor)\n")
    out = []
    g = agrupar(linhas, "inspetor", "cliente", "grupo", "mtu", "espacamento_ms")
    for k in sorted(g, key=lambda k: (ordem_insp(k[0]), ORDEM_CLIENTE[k[1]],
                                      k[2] != "hibrido", -int(k[3]), int(k[4]))):
        rs = g[k]
        out.append(list(k) + [len(rs)] + contagens(rs)
                   + [dist(r["n_segmentos"] for r in rs), f"{fora(rs)}/{len(rs)}"])
    tabela(["inspetor", "cliente", "grupo", "MTU", "espaçamento (ms)", "n"]
           + CAB_RESULTADOS + ["segmentos (conexões)", "SNI fora do 1º seg"], out)


def espacamento(linhas):
    print("## Comprovação do espaçamento (intervalo entre o 1º e o 2º segmento "
          "do ClientHello, no pcap do inspetor)\n")
    out = []
    g = agrupar([r for r in linhas if r["intervalo_seg2_ms"]],
                "inspetor", "espacamento_ms")
    for k in sorted(g, key=lambda k: (ordem_insp(k[0]), int(k[1]))):
        v = [float(r["intervalo_seg2_ms"]) for r in g[k]]
        out.append([k[0], k[1], len(v), num(min(v)), num(statistics.median(v)),
                    num(max(v)), f"{sum(x >= 50 for x in v)}/{len(v)}"])
    tabela(["inspetor", "espaçamento pedido (ms)", "conexões com 2+ segmentos",
            "mínimo (ms)", "mediana (ms)", "máximo (ms)",
            "com intervalo de 50 ms ou mais"], out)


def decisao(linhas):
    print("## Momento da decisão do inspetor (do último segmento do ClientHello "
          "até o SYN ao destino, ClientHello em 2 ou mais segmentos)\n")
    print("Valor negativo: o inspetor abriu a conexão ao destino antes de o "
          "ClientHello chegar inteiro. Só entram as conexões em que o ClientHello "
          "foi repassado a algum destino.\n")
    out = []
    multi = [r for r in linhas if r["n_segmentos"] not in ("", "1")]
    g = agrupar(multi, "inspetor", "espacamento_ms")
    for k in sorted(g, key=lambda k: (ordem_insp(k[0]), int(k[1]))):
        v = [float(r["espera_upstream_ms"]) for r in g[k] if r["espera_upstream_ms"]]
        if v:
            out.append([k[0], k[1], len(g[k]), len(v), num(min(v)),
                        num(statistics.median(v)), num(max(v)),
                        f"{sum(x < 0 for x in v)}/{len(v)}"])
        else:
            out.append([k[0], k[1], len(g[k]), 0, "NA", "NA", "NA", "NA"])
    tabela(["inspetor", "espaçamento (ms)", "conexões", "repassadas", "mínimo (ms)",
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


def pelo_cliente(r):
    """Resultado que se deduz so do que o cliente observou (conferencia)."""
    rc = r["resultado_cliente"]
    if rc.startswith("destino:"):
        d = rc.split(":", 1)[1]
        return ("rota_correta" if d == r["nome_pedido"] else
                "rota_padrao" if d == "padrao" else "outra_rota")
    return {"resposta_sem_destino": "rota_padrao",
            "certificado_inesperado": "rota_padrao",
            "reiniciada": "conexao_reiniciada",
            "tempo_esgotado": "tempo_esgotado"}.get(rc, "outro")


def sanidade(linhas):
    print("## Checagens de sanidade\n")

    def item(ok, texto):
        print(f"- [{'OK' if ok else 'FALHA'}] {texto}")

    com_ch = [r for r in linhas if r["ch_bytes"]]
    p2 = [r for r in linhas if r["parte"] == "2"]
    insp = [r for r in linhas if r["parte"] in ("2", "controle")]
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
    # em dois casos. (a) A primeira conexao nao chegou ao destino pedido.
    # (b) Por conta propria: o navegador abandona o primeiro handshake depois
    # da resposta do servidor (ERR_CERT_VERIFIER_CHANGED no registro de rede
    # do navegador) e reconecta; nesse caso a primeira conexao teve rota
    # correta e o inspetor nao enviou RST.
    multi = [r for r in linhas if r["n_fluxos_ch"] not in ("0", "1")]
    nao_chromium = [r for r in multi if r["cliente"] != "chromium"]
    apos_falha = [r for r in multi if r["resultado"] != "rota_correta"]
    propria = [r for r in multi if r["resultado"] == "rota_correta"]
    item(not nao_chromium,
         f"uma única conexão com ClientHello por medição em "
         f"{len(linhas) - len(multi)}/{len(linhas)}; nas outras {len(multi)}, todas do "
         f"Chromium ({len(nao_chromium)} de outro cliente), a nova conexão veio depois de "
         f"uma primeira conexão sem rota correta ({len(apos_falha)}) ou por conta própria "
         f"do navegador, com a primeira já em rota correta ({len(propria)})")
    # Primeira conexao fechada pelo proprio cliente antes de qualquer resposta
    # e antes de qualquer termino pelo inspetor: fica na classe "outro" e nao
    # conta como falha do inspetor.
    abandono = [r for r in linhas if r["resultado"] == "outro"
                and r["primeiro_termino"] == "cliente"]
    onde = ", ".join(sorted({f"{r['inspetor']} {r['cliente']} MTU {r['mtu']} "
                             f"espaçamento {r['espacamento_ms']}" for r in abandono}))
    item(all(r["cliente"] == "chromium" for r in abandono),
         f"primeira conexão fechada pelo próprio cliente antes de qualquer resposta "
         f"(classe outro): {len(abandono)}" + (f" ({onde})" if onde else ""))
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
    e50 = [float(r["intervalo_seg2_ms"]) for r in p2
           if r["espacamento_ms"] != "0" and r["intervalo_seg2_ms"]]
    e0 = [float(r["intervalo_seg2_ms"]) for r in p2
          if r["espacamento_ms"] == "0" and r["intervalo_seg2_ms"]]
    if e50:
        item(min(e50) >= 50, f"com espaçamento, intervalo de pelo menos 50 ms: menor observado "
                             f"{num(min(e50))} ms em {len(e50)} conexões")
    if e0:
        item(max(e0) < 50, f"sem espaçamento: maior intervalo observado "
                           f"{num(max(e0))} ms em {len(e0)} conexões")
    # O resultado vem do pcap; nas medicoes com uma unica conexao ele precisa
    # coincidir com o que o cliente observou.
    unica = [r for r in insp if r["n_fluxos_ch"] == "1"]
    div = [r for r in unica if pelo_cliente(r) != r["resultado"]
           and not (pelo_cliente(r) in TERMINO and r["resultado"] in TERMINO)]
    item(not div, f"medições com uma única conexão: resultado tirado do pcap compatível "
                  f"com o observado pelo cliente em {len(unica) - len(div)}/{len(unica)}"
         + ("" if not div else "; divergências: "
            + dist(f"{r['inspetor']} {r['resultado']} x {r['resultado_cliente']}" for r in div)))
    sem_par = [r for r in insp if r["bytes_resposta"] not in ("", "0")
               and not r["destino_1a_conexao"]]
    item(not sem_par, f"toda primeira conexão com bytes de resposta tem a conexão do "
                      f"inspetor ao destino identificada pelo random do ClientHello "
                      f"({len(sem_par)} sem identificação)")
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
