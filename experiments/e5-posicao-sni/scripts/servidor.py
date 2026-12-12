#!/usr/bin/env python3
"""
Destino TLS do E5 (roda DENTRO dos conteineres destino-*).

Servidor TLS 1.3 minimo, com uma thread por conexao, que responde a qualquer
pedido HTTP com uma pagina que diz qual destino atendeu ("destino=NOME") e
encerra a conexao. Usa o modulo ssl do Python sobre o OpenSSL do sistema; os
grupos aceitos (X25519MLKEM768 e x25519) vem do arquivo de configuracao do
OpenSSL preparado por servidor.sh.

Por que nao o "openssl s_server": ele atende uma conexao por vez. Um inspetor
que mantenha aberta a conexao ao destino depois de o cliente encerrar (o
sniproxy faz isso quando o cliente fecha sem o aviso de encerramento do TLS,
caso do Chromium) deixava o destino preso, e todas as conexoes seguintes ao
mesmo destino esgotavam o tempo, qualquer que fosse o inspetor. Com uma thread
por conexao, uma conexao pendurada nao afeta as outras.

O que representa: um servidor de destino que completa o handshake TLS 1.3 com
o grupo hibrido ou com o classico e identifica quem respondeu.
O que nao representa: um servidor web real; nao ha retomada de sessao
(num_tickets = 0), como antes, para que cada conexao tenha ClientHello completo.

Uso: servidor.py NOME
"""
import socket
import ssl
import sys
import threading

PORTA = 4433
LIMITE = 30   # segundos sem dados ate desistir de uma conexao


def atender(ctx, bruto, pagina):
    try:
        bruto.settimeout(LIMITE)
        with ctx.wrap_socket(bruto, server_side=True) as tls:
            pedido = b""
            while b"\r\n\r\n" not in pedido and len(pedido) < 16384:
                parte = tls.recv(4096)
                if not parte:
                    break
                pedido += parte
            if pedido:
                tls.sendall(b"HTTP/1.0 200 ok\r\nContent-Type: text/html\r\n"
                            b"Content-Length: %d\r\nConnection: close\r\n\r\n"
                            % len(pagina) + pagina)
            try:
                # aviso de encerramento do TLS, sem esperar muito pelo do par
                tls.settimeout(2)
                tls.unwrap()
            except (OSError, ssl.SSLError):
                pass
    except (OSError, ssl.SSLError):
        pass                          # handshake abandonado ou conexao caida
    finally:
        try:
            bruto.close()
        except OSError:
            pass


def main():
    nome = sys.argv[1]
    pagina = (b'<html><head><link rel="icon" href="data:,"></head>'
              b"<body>destino=%s</body></html>\n" % nome.encode())
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.minimum_version = ctx.maximum_version = ssl.TLSVersion.TLSv1_3
    ctx.load_cert_chain(f"/e5/pki/{nome}.pem", f"/e5/pki/{nome}.key")
    ctx.num_tickets = 0
    with socket.create_server(("0.0.0.0", PORTA), backlog=128) as srv:
        while True:
            conn, _ = srv.accept()
            threading.Thread(target=atender, args=(ctx, conn, pagina),
                             daemon=True).start()


if __name__ == "__main__":
    main()
