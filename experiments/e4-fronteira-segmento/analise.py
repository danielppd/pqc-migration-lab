#!/usr/bin/env python3
"""
Analise do E4 (fronteira de segmento do ClientHello).

Le dois CSVs de resultados/ e imprime:
  1. Tabela da auditoria de segmentos: por (MTU, grupo), tamanho do ClientHello
     em bytes e numero de segmentos TCP que o compuseram.
  2. Taxa de sucesso do handshake sob o middlebox do Regime 2, por grupo, com
     intervalo de Wilson 95% (mesma regua de completion rate de Herzinger et
     al. 2026). Checagem de sanidade: clássico ~100%, hibrido ~0%.

So biblioteca padrao. Uso: python3 analise.py [dir_resultados]
"""
import csv
import math
import os
import sys

BASE = "x25519"
HIBRIDO = "X25519MLKEM768"


def wilson(suc, n, z=1.96):
    """Intervalo de Wilson 95% para uma proporcao. Retorna (p, lo, hi)."""
    if n == 0:
        return (0.0, 0.0, 0.0)
    p = suc / n
    denom = 1 + z * z / n
    centro = (p + z * z / (2 * n)) / denom
    margem = (z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / denom
    return (p, max(0.0, centro - margem), min(1.0, centro + margem))


def tabela_auditoria(caminho):
    if not os.path.exists(caminho):
        print(f"(auditoria: {caminho} nao encontrado)")
        return
    linhas = list(csv.DictReader(open(caminho, newline="")))
    print("# 1) Auditoria do split do ClientHello (conexao direta, offloads off)")
    print("mtu,grupo,clienthello_bytes,segmentos_tcp")
    for r in linhas:
        print(f"{r['mtu']},{r['grupo']},{r['clienthello_bytes']},{r['segmentos_tcp']}")
    print()


def tabela_sucesso(caminho):
    if not os.path.exists(caminho):
        print(f"(taxa de sucesso: {caminho} nao encontrado)")
        return
    linhas = list(csv.DictReader(open(caminho, newline="")))
    agg = {}  # grupo -> [suc, n]
    cond = {}
    for r in linhas:
        g = r["grupo"]
        agg.setdefault(g, [0, 0])
        agg[g][0] += int(r["sucesso"])
        agg[g][1] += 1
        cond[g] = (r["regime"], r["mtu"], r["perda_pct"])
    print("# 2) Taxa de sucesso do handshake sob o middlebox (Regime 2)")
    print("regime,mtu,perda_pct,grupo,n,sucessos,taxa,wilson95_lo,wilson95_hi")
    for g in sorted(agg):
        suc, n = agg[g]
        p, lo, hi = wilson(suc, n)
        reg, mtu, perda = cond[g]
        print(f"{reg},{mtu},{perda},{g},{n},{suc},"
              f"{p:.3f},{lo:.3f},{hi:.3f}")
    print()

    # Checagem de sanidade.
    print("# Checagem de sanidade")
    b = agg.get(BASE)
    h = agg.get(HIBRIDO)
    if b:
        tb = b[0] / b[1] if b[1] else 0
        ok_b = tb >= 0.95
        print(f"classico ({BASE}): taxa={tb:.3f} -> "
              f"{'OK (passa o filtro ~100%)' if ok_b else 'ALERTA: classico falhou, filtro mal modelado'}")
    if h:
        th = h[0] / h[1] if h[1] else 0
        ok_h = th <= 0.05
        print(f"hibrido ({HIBRIDO}): taxa={th:.3f} -> "
              f"{'OK (falha o filtro ~0%)' if ok_h else 'ALERTA: hibrido passou, filtro nao disparou'}")


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else "resultados"
    tabela_auditoria(os.path.join(d, "auditoria-segmentos.csv"))
    tabela_sucesso(os.path.join(d, "taxa-sucesso.csv"))


if __name__ == "__main__":
    main()
