#!/usr/bin/env python3
"""
Middlebox do Regime 2: proxy TCP transparente que valida o ClientHello no
PRIMEIRO segmento TCP da conexao.

MODELO (o que isto representa)
------------------------------
Um dispositivo de rede legado (firewall/IDS/proxy) que decide o que fazer com a
conexao olhando apenas o inicio dela. Ele le o primeiro segmento TCP que o
cliente envia e espera encontrar ali o registro TLS do ClientHello INTEIRO
(cabecalho de 5 bytes + corpo do handshake). Se o ClientHello estiver completo
no primeiro segmento, o dispositivo libera a conexao e passa a repassar bytes
nos dois sentidos (proxy transparente). Se o ClientHello NAO couber no primeiro
segmento (ficou partido em 2+ segmentos TCP, como o hibrido X25519MLKEM768 com
MTU reduzida), o dispositivo corta a conexao (fecha com RST / descarta).

O gatilho e deterministico: a decisao depende so de o registro ClientHello caber
ou nao no primeiro segmento. Nao ha perda nem sorte envolvida.

O QUE ISTO NAO E
----------------
- NAO e "a Internet real falha com ClientHello grande". E um MODELO de um tipo
  de dispositivo legado, declarado como premissa do experimento.
- NAO mede a prevalencia desse comportamento na Internet. Nao se afirma, aqui,
  com que frequencia middleboxes assim existem.
- NAO inspeciona SNI, ALPN nem conteudo; so verifica a completude do registro
  ClientHello no 1o segmento. E o caso minimo que distingue 1 vs 2 segmentos.
- NAO cobre fragmentacao de record TLS pelo proprio cliente (o OpenSSL manda o
  ClientHello num unico record; o que varia e o fatiamento em segmentos TCP).

COMO LE "O PRIMEIRO SEGMENTO"
-----------------------------
Um proxy em espaco de usuario le do buffer do socket, nao segmentos TCP crus; o
kernel pode juntar segmentos ja chegados num unico recv(). Para modelar "olhar
so o 1o segmento" de forma honesta, o proxy:
  1. faz UM unico recv() de ate MSS bytes (MSS = MTU - 40, default 1240 p/ 1280);
  2. interpreta esse primeiro bloco como "o 1o segmento";
  3. exige o registro ClientHello completo dentro dele.
Como o kernel entrega no maximo um segmento por vez quando o proximo ainda nao
chegou, e como o cliente envia o 2o segmento so depois do 1o, o 1o recv() pega
exatamente o 1o segmento na pratica. O cap em MSS garante que, mesmo que dois
segmentos ja estejam no buffer, o middlebox so "ve" o primeiro.

Uso: middlebox.py --listen 0.0.0.0:4433 --upstream 172.31.0.10:4433 \
                  --mss 1240 [--log /e4/resultados/middlebox.log]
"""
import argparse
import socket
import struct
import sys
import threading
import time


def log(logfile, msg):
    line = f"{time.strftime('%H:%M:%S')} {msg}"
    print(line, flush=True)
    if logfile:
        with open(logfile, "a") as f:
            f.write(line + "\n")


def clienthello_completo(primeiro_bloco):
    """Retorna (ok, detalhe). Verifica se o 1o bloco TCP contem um registro TLS
    Handshake/ClientHello INTEIRO.

    Estrutura do TLS record: byte0 = content_type (22 = handshake),
    byte1-2 = versao, byte3-4 = comprimento (big-endian) do payload do record.
    O record inteiro ocupa 5 + comprimento bytes. Dentro do payload, o 1o byte
    do handshake (byte5) deve ser 1 (ClientHello).
    """
    if len(primeiro_bloco) < 5:
        return False, f"bloco curto demais ({len(primeiro_bloco)} B) p/ cabecalho TLS"
    content_type = primeiro_bloco[0]
    if content_type != 22:
        return False, f"nao e handshake (content_type={content_type})"
    rec_len = struct.unpack(">H", primeiro_bloco[3:5])[0]
    total_record = 5 + rec_len
    hs_type = primeiro_bloco[5] if len(primeiro_bloco) >= 6 else None
    if hs_type != 1:
        return False, f"handshake nao e ClientHello (hs_type={hs_type})"
    if len(primeiro_bloco) < total_record:
        return (False,
                f"ClientHello partido: 1o segmento tem {len(primeiro_bloco)} B, "
                f"record precisa de {total_record} B")
    return True, f"ClientHello completo no 1o segmento ({total_record} B)"


def repassar(origem, destino):
    try:
        while True:
            dados = origem.recv(65535)
            if not dados:
                break
            destino.sendall(dados)
    except OSError:
        pass
    finally:
        for s in (origem, destino):
            try:
                s.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass


def atender(cli, cli_addr, upstream, mss, logfile):
    try:
        # UM recv limitado a MSS = "o primeiro segmento".
        primeiro = cli.recv(mss)
        ok, detalhe = clienthello_completo(primeiro)
        if not ok:
            log(logfile, f"REJEITA {cli_addr}: {detalhe}")
            # RST: SO_LINGER com timeout 0 faz o close enviar RST, nao FIN.
            cli.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER,
                           struct.pack("ii", 1, 0))
            cli.close()
            return
        log(logfile, f"ACEITA  {cli_addr}: {detalhe}")
        srv = socket.create_connection(upstream)
        # Repassa o primeiro bloco ja lido, depois liga os dois sentidos.
        srv.sendall(primeiro)
        t1 = threading.Thread(target=repassar, args=(cli, srv), daemon=True)
        t2 = threading.Thread(target=repassar, args=(srv, cli), daemon=True)
        t1.start()
        t2.start()
        t1.join()
        t2.join()
    except OSError as e:
        log(logfile, f"ERRO    {cli_addr}: {e}")
    finally:
        try:
            cli.close()
        except OSError:
            pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--listen", required=True, help="host:port")
    ap.add_argument("--upstream", required=True, help="host:port")
    ap.add_argument("--mss", type=int, default=1240,
                    help="bytes do 1o segmento visiveis (MTU-40); default 1240")
    ap.add_argument("--log", default=None)
    args = ap.parse_args()

    lh, lp = args.listen.rsplit(":", 1)
    uh, up = args.upstream.rsplit(":", 1)
    upstream = (uh, int(up))

    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((lh, int(lp)))
    srv.listen(128)
    log(args.log, f"middlebox escutando em {args.listen}, upstream {args.upstream}, "
                  f"mss={args.mss}")
    while True:
        cli, cli_addr = srv.accept()
        threading.Thread(target=atender,
                         args=(cli, cli_addr, upstream, args.mss, args.log),
                         daemon=True).start()


if __name__ == "__main__":
    main()
