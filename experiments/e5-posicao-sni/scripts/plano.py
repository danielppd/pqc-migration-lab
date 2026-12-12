#!/usr/bin/env python3
"""
Plano de execucao do E5: lista todas as condicoes e embaralha a ordem com uma
semente registrada. Saida CSV em stdout, uma linha por condicao.

Condicoes:
  Parte 1 (sem inspetor): 3 clientes x 3 MTUs, ClientHello hibrido.
  Parte 2 (Traefik v3 e v2): clientes x grupo x 3 MTUs x 2 espacamentos
    (0 = segundo segmento logo apos o primeiro; 55 = uma janela de 55 ms por
    pacote no enlace, margem de 5 ms para que a chegada ao inspetor fique em
    pelo menos 50 ms mesmo com a variacao do relogio).
  Controle positivo (middlebox.py do E4): clientes x grupo x 3 MTUs.
O Chromium entra so com o grupo hibrido (nao ha como desligar o ML-KEM).

Uso: plano.py --semente N
"""
import argparse
import csv
import random
import sys

MTUS = [1500, 1420, 1280]
CLIENTES_GRUPOS = [("openssl", "hibrido"), ("openssl", "classico"),
                   ("curl", "hibrido"), ("curl", "classico"),
                   ("chromium", "hibrido")]


def condicoes():
    for cliente in ("openssl", "curl", "chromium"):
        for mtu in MTUS:
            yield ("1", "nenhum", cliente, "hibrido", mtu, 0)
    for inspetor in ("traefik-v3", "traefik-v2"):
        for cliente, grupo in CLIENTES_GRUPOS:
            for mtu in MTUS:
                for esp in (0, 55):
                    yield ("2", inspetor, cliente, grupo, mtu, esp)
    for cliente, grupo in CLIENTES_GRUPOS:
        for mtu in MTUS:
            yield ("controle", "controle-e4", cliente, grupo, mtu, 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--semente", type=int, required=True)
    args = ap.parse_args()
    lista = list(condicoes())
    random.Random(args.semente).shuffle(lista)
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["ordem", "id", "parte", "inspetor", "cliente", "grupo", "mtu",
                "espacamento_ms"])
    for n, (parte, insp, cli, grupo, mtu, esp) in enumerate(lista, 1):
        prefixo = parte if parte == "controle" else f"p{parte}-{insp}"
        ident = f"{prefixo}-{cli}-{grupo}-mtu{mtu}-esp{esp}"
        w.writerow([n, ident, parte, insp, cli, grupo, mtu, esp])


if __name__ == "__main__":
    main()
