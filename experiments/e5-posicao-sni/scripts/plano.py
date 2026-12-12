#!/usr/bin/env python3
"""
Plano de execucao do E5: lista todas as condicoes e embaralha a ordem com uma
semente registrada. Saida CSV em stdout, uma linha por condicao.

Condicoes:
  Parte 1 (sem inspetor): 3 clientes x 3 MTUs, ClientHello hibrido.
  Parte 2 (um inspetor por vez): clientes x grupo x 3 MTUs x 2 espacamentos
    (0 = segundo segmento logo apos o primeiro; 55 = uma janela de 55 ms por
    pacote no enlace, margem de 5 ms para que a chegada ao inspetor fique em
    pelo menos 50 ms mesmo com a variacao do relogio).
  Controle positivo (middlebox.py do E4): clientes x grupo x 3 MTUs.
O Chromium entra so com o grupo hibrido (nao ha como desligar o ML-KEM).

A coluna "alvo" e o endereco do inspetor na rede de servico, o mesmo fixado
no docker-compose.yml. A sonda de cada inspetor se chama "sonda-" + inspetor.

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
# Inspetores da Parte 2, na ordem em que aparecem nas tabelas.
INSPETORES = {
    "traefik-3.6.10": "172.29.0.34",
    "traefik-3.6.11": "172.29.0.35",
    "traefik-3.8.2": "172.29.0.31",
    "traefik-2.11.40": "172.29.0.36",
    "traefik-2.11.41": "172.29.0.37",
    "traefik-2.11.66": "172.29.0.32",
    "sniproxy-2.4.1": "172.29.0.41",
    "sniproxy-2.4.2": "172.29.0.42",
    "haproxy-doc": "172.29.0.51",
    "haproxy-sem-accept": "172.29.0.52",
    "haproxy-relato": "172.29.0.53",
    "nginx": "172.29.0.61",
    "envoy": "172.29.0.71",
}
CONTROLE = ("controle-e4", "172.29.0.33")


def condicoes():
    for cliente in ("openssl", "curl", "chromium"):
        for mtu in MTUS:
            yield ("1", "nenhum", "", cliente, "hibrido", mtu, 0)
    for inspetor, alvo in INSPETORES.items():
        for cliente, grupo in CLIENTES_GRUPOS:
            for mtu in MTUS:
                for esp in (0, 55):
                    yield ("2", inspetor, alvo, cliente, grupo, mtu, esp)
    for cliente, grupo in CLIENTES_GRUPOS:
        for mtu in MTUS:
            yield ("controle", CONTROLE[0], CONTROLE[1], cliente, grupo, mtu, 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--semente", type=int, required=True)
    args = ap.parse_args()
    lista = list(condicoes())
    random.Random(args.semente).shuffle(lista)
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["ordem", "id", "parte", "inspetor", "alvo", "cliente", "grupo",
                "mtu", "espacamento_ms"])
    for n, (parte, insp, alvo, cli, grupo, mtu, esp) in enumerate(lista, 1):
        prefixo = parte if parte == "controle" else f"p{parte}-{insp}"
        ident = f"{prefixo}-{cli}-{grupo}-mtu{mtu}-esp{esp}"
        w.writerow([n, ident, parte, insp, alvo, cli, grupo, mtu, esp])


if __name__ == "__main__":
    main()
