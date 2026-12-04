#!/usr/bin/env python3
"""
Gera a figura do split do ClientHello (MTU 1280) a partir dos pcaps do E4.

Clássico (x25519) cabe em 1 segmento TCP; híbrido (X25519MLKEM768) parte em 2,
porque o ClientHello (~1,4 KB) passa do MSS de 1240 B (MTU 1280 - 40 B de
cabeçalhos IP+TCP). A figura é desenhada em escala de bytes a partir do tamanho
real do ClientHello lido do pcap.

Só biblioteca padrão (zlib para encodar o PNG). Sem matplotlib, sem instalar nada.

Uso:
    python3 figura_split.py [dir_resultados] [saida.png]
Padrão: lê de resultados/ e escreve resultados/split-clienthello-mtu1280.png
"""
import os
import struct
import sys
import zlib

MSS_1280 = 1240          # MTU 1280 - 20 (IP) - 20 (TCP)
PORTA_SERVIDOR = 4433


# ---------------------------------------------------------------------------
# Leitura do pcap (stdlib) para extrair o tamanho do ClientHello.
# ---------------------------------------------------------------------------
def ler_pcap(path):
    with open(path, "rb") as f:
        data = f.read()
    magic = struct.unpack("<I", data[:4])[0]
    endian = "<" if magic in (0xa1b2c3d4, 0xa1b23c4d) else ">"
    linktype = struct.unpack(endian + "I", data[20:24])[0]
    off, pkts = 24, []
    while off + 16 <= len(data):
        _, _, caplen, _ = struct.unpack(endian + "IIII", data[off:off+16])
        off += 16
        pkts.append(data[off:off+caplen])
        off += caplen
    return linktype, pkts


def _l3(pkt, linktype):
    if linktype == 1 and len(pkt) >= 14 and struct.unpack(">H", pkt[12:14])[0] == 0x0800:
        return pkt[14:]
    if linktype == 113 and len(pkt) >= 16 and struct.unpack(">H", pkt[14:16])[0] == 0x0800:
        return pkt[16:]
    if linktype == 0 and len(pkt) >= 4 and struct.unpack("<I", pkt[:4])[0] == 2:
        return pkt[4:]
    return None


def _tcp_payload_para_servidor(ipdata):
    if len(ipdata) < 20 or (ipdata[0] >> 4) != 4 or ipdata[9] != 6:
        return None
    ihl = (ipdata[0] & 0xf) * 4
    total = struct.unpack(">H", ipdata[2:4])[0]
    tcp = ipdata[ihl:total] if total else ipdata[ihl:]
    if len(tcp) < 20:
        return None
    _, dport = struct.unpack(">HH", tcp[:4])
    data_off = (tcp[12] >> 4) * 4
    payload = tcp[data_off:]
    if dport == PORTA_SERVIDOR and payload:
        return struct.unpack(">I", tcp[4:8])[0], payload
    return None


def tamanho_clienthello(path):
    """Tamanho do registro ClientHello (bytes) lido do primeiro fluxo
    cliente->servidor. O 1o burst de segmentos contíguos forma o ClientHello;
    paramos quando o salto de seq indica que já começaram outras flights."""
    linktype, pkts = ler_pcap(path)
    segs = []
    for pkt in pkts:
        l3 = _l3(pkt, linktype)
        if l3 is None:
            continue
        r = _tcp_payload_para_servidor(l3)
        if r:
            segs.append((r[0], len(r[1])))
    segs.sort()
    if not segs:
        raise SystemExit(f"sem payload cliente->servidor em {path}")
    # ClientHello = TLS record: byte 0x16 (handshake), bytes 3-4 = tamanho do
    # fragmento. Lemos o cabeçalho do registro do 1o segmento para o tamanho
    # exato, e contamos quantos segmentos ele ocupa.
    base_seq = segs[0][0]
    # tamanho do registro: ler os 5 bytes de cabeçalho TLS do 1o segmento
    linktype2, pkts2 = ler_pcap(path)
    primeiro_payload = None
    for pkt in pkts2:
        l3 = _l3(pkt, linktype2)
        if l3 is None:
            continue
        r = _tcp_payload_para_servidor(l3)
        if r and r[0] == base_seq:
            primeiro_payload = r[1]
            break
    rec_len = None
    if primeiro_payload and len(primeiro_payload) >= 5 and primeiro_payload[0] == 0x16:
        rec_len = struct.unpack(">H", primeiro_payload[3:5])[0] + 5  # +5 do header TLS
    # segmentos que compõem o ClientHello: os contíguos cobrindo rec_len bytes
    total_ch = rec_len if rec_len else segs[0][1]
    acc, nseg = 0, 0
    seq = base_seq
    for s_seq, s_len in segs:
        if s_seq != seq:
            break
        nseg += 1
        acc += s_len
        seq += s_len
        if acc >= total_ch:
            break
    return total_ch, nseg


# ---------------------------------------------------------------------------
# PNG mínimo (RGB, stdlib).
# ---------------------------------------------------------------------------
class Tela:
    def __init__(self, w, h, bg=(255, 255, 255)):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i+3] = bytes(c)

    def ret(self, x0, y0, x1, y1, c):
        for y in range(max(0, y0), min(self.h, y1)):
            base = (y * self.w) * 3
            for x in range(max(0, x0), min(self.w, x1)):
                i = base + x * 3
                self.px[i:i+3] = bytes(c)

    def borda(self, x0, y0, x1, y1, c, t=2):
        self.ret(x0, y0, x1, y0 + t, c)
        self.ret(x0, y1 - t, x1, y1, c)
        self.ret(x0, y0, x0 + t, y1, c)
        self.ret(x1 - t, y0, x1, y1, c)

    def vlinha_trace(self, x, y0, y1, c, t=2, on=8, off=6):
        y = y0
        while y < y1:
            self.ret(x, y, x + t, min(y1, y + on), c)
            y += on + off

    def png(self, path):
        raw = bytearray()
        for y in range(self.h):
            raw.append(0)  # filtro None
            start = y * self.w * 3
            raw += self.px[start:start + self.w * 3]
        comp = zlib.compress(bytes(raw), 9)

        def chunk(tag, data):
            c = tag + data
            return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xffffffff)

        ihdr = struct.pack(">IIBBBBB", self.w, self.h, 8, 2, 0, 0, 0)
        with open(path, "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\n")
            f.write(chunk(b"IHDR", ihdr))
            f.write(chunk(b"IDAT", comp))
            f.write(chunk(b"IEND", b""))


# ---------------------------------------------------------------------------
# Fonte bitmap 5x7 mínima (só os caracteres que usamos).
# ---------------------------------------------------------------------------
FONT = {
    "A": ["01110","10001","10001","11111","10001","10001","10001"],
    "B": ["11110","10001","10001","11110","10001","10001","11110"],
    "C": ["01110","10001","10000","10000","10000","10001","01110"],
    "D": ["11110","10001","10001","10001","10001","10001","11110"],
    "E": ["11111","10000","10000","11110","10000","10000","11111"],
    "F": ["11111","10000","10000","11110","10000","10000","10000"],
    "G": ["01110","10001","10000","10111","10001","10001","01111"],
    "H": ["10001","10001","10001","11111","10001","10001","10001"],
    "I": ["01110","00100","00100","00100","00100","00100","01110"],
    "K": ["10001","10010","10100","11000","10100","10010","10001"],
    "L": ["10000","10000","10000","10000","10000","10000","11111"],
    "M": ["10001","11011","10101","10101","10001","10001","10001"],
    "N": ["10001","11001","10101","10011","10001","10001","10001"],
    "O": ["01110","10001","10001","10001","10001","10001","01110"],
    "P": ["11110","10001","10001","11110","10000","10000","10000"],
    "Q": ["01110","10001","10001","10001","10101","10010","01101"],
    "R": ["11110","10001","10001","11110","10100","10010","10001"],
    "S": ["01111","10000","10000","01110","00001","00001","11110"],
    "T": ["11111","00100","00100","00100","00100","00100","00100"],
    "U": ["10001","10001","10001","10001","10001","10001","01110"],
    "V": ["10001","10001","10001","10001","10001","01010","00100"],
    "X": ["10001","10001","01010","00100","01010","10001","10001"],
    "Y": ["10001","10001","01010","00100","00100","00100","00100"],
    "0": ["01110","10011","10101","10101","11001","10001","01110"],
    "1": ["00100","01100","00100","00100","00100","00100","01110"],
    "2": ["01110","10001","00001","00010","00100","01000","11111"],
    "3": ["11110","00001","00001","01110","00001","00001","11110"],
    "4": ["00010","00110","01010","10010","11111","00010","00010"],
    "5": ["11111","10000","11110","00001","00001","10001","01110"],
    "6": ["00110","01000","10000","11110","10001","10001","01110"],
    "7": ["11111","00001","00010","00100","01000","01000","01000"],
    "8": ["01110","10001","10001","01110","10001","10001","01110"],
    "9": ["01110","10001","10001","01111","00001","00010","01100"],
    " ": ["00000","00000","00000","00000","00000","00000","00000"],
    "(": ["00010","00100","01000","01000","01000","00100","00010"],
    ")": ["01000","00100","00010","00010","00010","00100","01000"],
    "=": ["00000","00000","11111","00000","11111","00000","00000"],
    "-": ["00000","00000","00000","11111","00000","00000","00000"],
    ":": ["00000","00100","00000","00000","00000","00100","00000"],
    ",": ["00000","00000","00000","00000","00000","00100","01000"],
    ".": ["00000","00000","00000","00000","00000","00100","00100"],
    "/": ["00001","00010","00100","00100","00100","01000","10000"],
}


def texto(tela, x, y, s, c=(0, 0, 0), esc=2):
    s = s.upper()
    cx = x
    for ch in s:
        g = FONT.get(ch, FONT[" "])
        for ry, linha in enumerate(g):
            for rx, b in enumerate(linha):
                if b == "1":
                    tela.ret(cx + rx * esc, y + ry * esc,
                             cx + rx * esc + esc, y + ry * esc + esc, c)
        cx += (5 + 1) * esc
    return cx


# ---------------------------------------------------------------------------
# Desenho da figura.
# ---------------------------------------------------------------------------
def main():
    d = sys.argv[1] if len(sys.argv) > 1 else "resultados"
    saida = sys.argv[2] if len(sys.argv) > 2 else os.path.join(d, "split-clienthello-mtu1280.png")

    ch_classico, n_classico = tamanho_clienthello(os.path.join(d, "ch-x25519-1280.pcap"))
    ch_hibrido, n_hibrido = tamanho_clienthello(os.path.join(d, "ch-X25519MLKEM768-1280.pcap"))

    W, H = 980, 520
    t = Tela(W, H)

    AZUL = (37, 99, 235)       # 1o segmento
    LARANJA = (234, 88, 12)    # 2o segmento (transbordo)
    CINZA = (120, 120, 120)
    PRETO = (20, 20, 20)
    VERM = (200, 30, 30)

    # Escala: bytes -> pixels. MSS 1240 ocupa uma largura fixa.
    x0 = 70
    larg_mss = 620                      # pixels que representam o MSS (1240 B)
    esc = larg_mss / MSS_1280           # px por byte

    # Titulo
    texto(t, x0, 28, "SPLIT DO CLIENTHELLO - MTU 1280 (MSS 1240 B)", PRETO, 3)

    # Linha do MSS (fronteira do 1o segmento)
    x_mss = x0 + larg_mss
    t.vlinha_trace(x_mss, 80, 430, VERM, 3, on=12, off=8)
    texto(t, x_mss - 150, 60, "LIMITE DO 1 SEGMENTO", VERM, 2)

    def faixa(y, titulo, ch_bytes, nseg):
        altura = 70
        texto(t, x0, y - 26, titulo, PRETO, 2)
        prim = min(ch_bytes, MSS_1280)
        w1 = int(prim * esc)
        t.ret(x0, y, x0 + w1, y + altura, AZUL)
        t.borda(x0, y, x0 + w1, y + altura, PRETO, 2)
        texto(t, x0 + 10, y + 26, "SEG 1", (255, 255, 255), 2)
        if ch_bytes > MSS_1280:
            resto = ch_bytes - MSS_1280
            w2 = int(resto * esc)
            xr = x0 + w1
            t.ret(xr, y, xr + w2, y + altura, LARANJA)
            t.borda(xr, y, xr + w2, y + altura, PRETO, 2)
            texto(t, xr + 6, y + 26, "SEG 2", (255, 255, 255), 2)
        # rotulo de bytes e nseg
        texto(t, x0, y + altura + 10,
              "CLIENTHELLO " + str(ch_bytes) + " B = " + str(nseg) + " SEG TCP",
              CINZA, 2)

    faixa(130, "CLASSICO (X25519)", ch_classico, n_classico)
    faixa(300, "HIBRIDO (X25519MLKEM768)", ch_hibrido, n_hibrido)

    # Nota de fonte
    texto(t, x0, 470, "FONTE: PCAPS DO E4 (RESULTADOS/), CONTAGEM POR SEQUENCIA TCP", CINZA, 2)

    t.png(saida)
    print("figura:", saida)
    print(f"classico: {ch_classico} B, {n_classico} segmento(s)")
    print(f"hibrido:  {ch_hibrido} B, {n_hibrido} segmento(s)")


if __name__ == "__main__":
    main()
