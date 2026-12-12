#!/usr/bin/env python3
"""
Extracao do E5: de um pcap com as conexoes de uma condicao e do registro do
que o cliente observou, produz uma linha de CSV por conexao.

O QUE E MEDIDO, POR CONEXAO
  - tamanho do registro TLS do ClientHello (cabecalho de 5 bytes incluido);
  - numero de segmentos TCP que o transportaram, contado por numero de
    sequencia: cada segmento e um intervalo [seq, seq+len) do fluxo do cliente
    que cobre bytes do ClientHello; retransmissoes do mesmo intervalo contam
    uma vez. Nao e contagem de pacotes na porta;
  - deslocamento, em bytes do fluxo TCP, da extensao server_name (do primeiro
    byte do tipo ate o ultimo byte do conteudo) e o segmento em que ela cai:
    primeiro | segundo | terceiro | atravessa (comeca em um e termina em outro);
  - ordem das extensoes, grupos do key_share, se o key_share vem antes do
    server_name e se o grupo X25519MLKEM768 (0x11EC) foi oferecido;
  - intervalo entre a chegada do primeiro e do segundo segmento do ClientHello;
  - na Parte 2, para qual destino o inspetor repassou ESTE ClientHello
    (destino_1a_conexao), se o inspetor enviou RST ou FIN ao cliente e quantos
    bytes de resposta chegaram ao cliente;
  - na Parte 2, quanto tempo depois da chegada do ULTIMO segmento do
    ClientHello o inspetor enviou o SYN ao destino (espera_upstream_ms). Valor
    negativo indica decisao tomada antes de o ClientHello estar completo.

O QUE NAO E MEDIDO
  - nada do conteudo cifrado; o destino vem da conexao que o inspetor abriu
    (endereco de destino no pcap) e e conferido com o que o cliente leu
    (resultado_cliente);
  - ClientHello dividido em mais de um registro TLS nao e tratado (nenhum dos
    tres clientes faz isso); se ocorrer, a linha sai sem posicao do SNI.

COMO AS CONEXOES SAO CASADAS
  O cliente registra o instante de inicio e de fim de cada conexao (mesmo
  relogio do ponto de captura, pois os conteineres dividem o kernel). Fluxos
  TCP cujo SYN cai nessa janela pertencem a essa medicao. A conexao analisada
  e o primeiro fluxo da janela em que o cliente enviou um ClientHello.
  n_fluxos conta os SYN do cliente na janela e n_fluxos_ch os fluxos com
  ClientHello; mais de um indica nova tentativa do proprio cliente.
  A conexao que o inspetor abriu para ESTE ClientHello e encontrada pelo campo
  random (32 bytes) do ClientHello: o inspetor repassa os bytes sem alterar, de
  modo que o mesmo random aparece no inicio da conexao ao destino.

RESULTADO (unidade: o PRIMEIRO ClientHello de cada medicao)
  rota_correta | rota_padrao | outra_rota | conexao_reiniciada |
  conexao_encerrada | tempo_esgotado | outro.
  Com inspetor, o resultado vem do pcap, so da primeira conexao:
    - o inspetor repassou o ClientHello a um destino e bytes de resposta
      voltaram ao cliente: rota_correta (destino do nome pedido), rota_padrao
      (destino padrao) ou outra_rota (destino de outro nome);
    - nenhum byte de resposta e o inspetor terminou a conexao antes de o
      cliente enviar FIN ou RST: o primeiro sinal de termino que ele enviou
      decide entre conexao_reiniciada (RST) e conexao_encerrada (FIN). Depois
      de um FIN, os segmentos que o cliente ainda envia recebem RST do kernel
      do inspetor; isso continua sendo conexao_encerrada, porque quem terminou
      foi o programa, com FIN;
    - nenhum byte de resposta, o inspetor nao terminou a conexao primeiro, e
      o cliente desistiu por tempo: tempo_esgotado;
    - qualquer outro caso: outro. Entra aqui a conexao que o proprio cliente
      fechou antes de qualquer resposta (primeiro_termino = cliente), como
      faz o Chromium quando abandona uma conexao e abre outra; o FIN que o
      inspetor devolve depois disso nao e termino pelo inspetor.
  conexao_encerrada foi separada de "outro" porque apareceu como o modo de
  falha de dois inspetores; o cliente a percebe como fim inesperado da
  conexao, ou como reinicio se escrever depois do FIN.
  Uma nova tentativa do proprio cliente nao muda o resultado. O desfecho final
  visto pelo cliente fica em resultado_cliente, e salva_por_nova_tentativa
  vale 1 quando a primeira conexao nao teve rota_correta mas o cliente
  terminou com a resposta do destino pedido.
  Sem inspetor (Parte 1) nao ha conexao repassada: o resultado vem do que o
  cliente leu.

CONFERENCIA
  O ClientHello e interpretado aqui, byte a byte. O dissector do tshark e
  usado como segunda leitura independente: tamanho remontado, numero de
  segmentos e nome no SNI precisam coincidir (coluna confere_tshark).

Uso:
  extrair.py --cabecalho
  extrair.py --pcap ARQ --conexoes ARQ --parte P --inspetor I --cliente C \
             --grupo G --mtu M --espacamento MS --ponto-captura X \
             [--amostra SAIDA.pcap]
"""
import argparse
import csv
import subprocess
import sys

PORTA = 4433
IP_CLIENTE = "172.29.1.20"
DESTINOS = {"172.29.0.11": "alfa", "172.29.0.12": "beta", "172.29.0.13": "padrao"}
MLKEM = 0x11EC  # X25519MLKEM768
NOME_SEG = {1: "primeiro", 2: "segundo", 3: "terceiro"}

COLUNAS = [
    "parte", "inspetor", "cliente", "grupo", "mtu", "espacamento_ms",
    "repeticao", "nome_pedido", "ponto_captura", "n_fluxos", "n_fluxos_ch",
    "ch_bytes", "n_segmentos", "tam_segmentos", "sni_inicio", "sni_fim",
    "sni_segmento", "sni_fora_1o_seg", "sni_nome", "key_share_antes_sni",
    "key_share_grupos", "ofereceu_mlkem", "n_extensoes", "ordem_extensoes",
    "intervalo_seg2_ms", "espera_upstream_ms", "destino_1a_conexao",
    "destino_upstream", "rst_do_inspetor", "fin_do_inspetor",
    "primeiro_termino", "bytes_resposta",
    "resultado_cliente", "detalhe_cliente", "salva_por_nova_tentativa",
    "resultado", "confere_tshark",
]


def grease(v):
    return (v & 0x0F0F) == 0x0A0A and (v >> 8) == (v & 0xFF)


def ler_pacotes(pcap):
    """Campos TCP de cada pacote, via tshark, sem dissecar TLS."""
    cmd = ["tshark", "-r", pcap, "--disable-protocol", "tls", "-Y", "tcp",
           "-T", "fields", "-E", "separator=\t", "-E", "occurrence=f",
           "-e", "frame.time_epoch", "-e", "tcp.stream", "-e", "ip.src",
           "-e", "ip.dst", "-e", "tcp.dstport", "-e", "tcp.seq_raw",
           "-e", "tcp.len", "-e", "tcp.flags", "-e", "tcp.payload"]
    saida = subprocess.run(cmd, capture_output=True, text=True).stdout
    fluxos = {}
    for linha in saida.splitlines():
        c = linha.split("\t")
        if len(c) < 8:
            continue
        pac = {"t": float(c[0]), "src": c[2], "dst": c[3], "dport": int(c[4]),
               "seq": int(c[5]), "len": int(c[6]), "flags": int(c[7], 16),
               "dados": bytes.fromhex(c[8]) if len(c) > 8 and c[8] else b""}
        fluxos.setdefault(int(c[1]), []).append(pac)
    return fluxos


def resumir_fluxo(pacotes):
    """Identifica quem abriu o fluxo e separa os dados de cada sentido."""
    syn = next((p for p in pacotes if p["flags"] & 0x02 and not p["flags"] & 0x10), None)
    if syn is None:
        return None
    origem, isn = syn["src"], syn["seq"]
    dados = {}   # deslocamento no fluxo -> (instante da 1a chegada, bytes)
    for p in pacotes:
        if p["src"] == origem and p["len"] > 0:
            off = (p["seq"] - isn - 1) & 0xFFFFFFFF
            dados.setdefault(off, (p["t"], p["dados"]))
    volta = [p for p in pacotes if p["src"] != origem]
    ini = dados[0][1] if 0 in dados else b""
    fim = next((p for p in pacotes if p["flags"] & 0x05), None)
    return {
        "origem": origem, "destino": syn["dst"], "t_syn": syn["t"],
        "dados": dados,
        # random do ClientHello, se o fluxo comeca com um (registro 22, tipo 1)
        "random": (ini[11:43] if len(ini) >= 43 and ini[0] == 22 and ini[5] == 1
                   else None),
        "rst_volta": any(p["flags"] & 0x04 for p in volta),
        "fin_volta": any(p["flags"] & 0x01 for p in volta),
        # primeiro FIN ou RST do fluxo: "fin" ou "rst" quando vem do outro
        # lado, "cliente" quando quem abriu o fluxo terminou primeiro, "" se
        # nao houve termino na captura
        "termino": ("" if fim is None else "cliente" if fim["src"] == origem
                    else "rst" if fim["flags"] & 0x04 else "fin"),
        "bytes_volta": sum(p["len"] for p in volta),
    }


def analisar_clienthello(dados):
    """Interpreta o ClientHello a partir dos segmentos do cliente.
    Devolve um dicionario com os campos de posicao, ou {} se nao ha ClientHello."""
    if 0 not in dados or len(dados[0][1]) < 6:
        return {}
    ini = dados[0][1]
    if ini[0] != 22 or ini[5] != 1:
        return {}
    total = 5 + int.from_bytes(ini[3:5], "big")
    segs = sorted((off, t, b) for off, (t, b) in dados.items() if off < total)
    # Fluxo remontado; lacunas (segmento nao capturado) encerram a leitura.
    buf = bytearray()
    for off, _, b in segs:
        if off > len(buf):
            break
        buf[off:off + len(b)] = b
    buf = bytes(buf[:total])
    limites = [(off, min(off + len(b), total)) for off, _, b in segs]
    r = {
        "ch_bytes": total,
        "n_segmentos": len(segs),
        "tam_segmentos": "+".join(str(f - i) for i, f in limites),
        "intervalo_seg2_ms": (f"{(segs[1][1] - segs[0][1]) * 1000:.3f}"
                              if len(segs) > 1 else ""),
        "_t_ultimo_seg": max(t for _, t, _ in segs),
    }
    if int.from_bytes(buf[6:9], "big") + 9 > total:
        return r   # ClientHello continua em outro registro: nao tratado
    try:
        p = 9 + 2 + 32                         # cabecalhos, versao, random
        p += 1 + buf[p]                        # session_id
        p += 2 + int.from_bytes(buf[p:p + 2], "big")   # cipher_suites
        p += 1 + buf[p]                        # compression_methods
        fim_ext = p + 2 + int.from_bytes(buf[p:p + 2], "big")
        p += 2
    except IndexError:
        return r
    ordem, pos = [], {}
    while p + 4 <= min(fim_ext, len(buf)):
        tipo = int.from_bytes(buf[p:p + 2], "big")
        tam = int.from_bytes(buf[p + 2:p + 4], "big")
        ordem.append("GREASE" if grease(tipo) else str(tipo))
        pos.setdefault(tipo, (p, p + 4 + tam, len(ordem)))
        p += 4 + tam
    r["n_extensoes"] = len(ordem)
    r["ordem_extensoes"] = "-".join(ordem)

    def segmento_de(byte):
        for n, (i, f) in enumerate(limites, 1):
            if i <= byte < f:
                return n
        return 0

    if 0 in pos:
        ini_sni, fim_sni, _ = pos[0]
        s_ini, s_fim = segmento_de(ini_sni), segmento_de(fim_sni - 1)
        r["sni_inicio"], r["sni_fim"] = ini_sni, fim_sni
        if s_ini and s_ini == s_fim:
            r["sni_segmento"] = NOME_SEG.get(s_ini, str(s_ini))
        elif s_ini and s_fim:
            r["sni_segmento"] = "atravessa"
        r["sni_fora_1o_seg"] = 0 if (s_ini == 1 and s_fim == 1) else 1
        # server_name: lista(2) tipo(1) tamanho(2) nome
        nome = buf[ini_sni + 9:fim_sni]
        r["sni_nome"] = nome.decode("ascii", "replace")
    if 51 in pos:
        ini_ks, fim_ks, _ = pos[51]
        grupos, q = [], ini_ks + 6
        while q + 4 <= min(fim_ks, len(buf)):
            g = int.from_bytes(buf[q:q + 2], "big")
            grupos.append("GREASE" if grease(g) else str(g))
            q += 4 + int.from_bytes(buf[q + 2:q + 4], "big")
        r["key_share_grupos"] = "+".join(grupos)
        r["ofereceu_mlkem"] = 1 if str(MLKEM) in grupos else 0
        if 0 in pos:
            r["key_share_antes_sni"] = 1 if pos[51][2] < pos[0][2] else 0
    return r


def leitura_tshark(pcap):
    """Segunda leitura: fluxo -> (bytes, segmentos, nome) pelo dissector TLS."""
    cmd = ["tshark", "-r", pcap, "-Y", "tls.handshake.type == 1",
           "-T", "fields", "-E", "separator=\t", "-E", "occurrence=f",
           "-e", "tcp.stream", "-e", "tcp.reassembled.length",
           "-e", "tcp.segment.count", "-e", "tls.record.length",
           "-e", "tls.handshake.extensions_server_name"]
    saida = subprocess.run(cmd, capture_output=True, text=True).stdout
    r = {}
    for linha in saida.splitlines():
        c = (linha.split("\t") + [""] * 5)[:5]
        if not c[0]:
            continue
        if c[1]:
            tam, seg = int(c[1]), int(c[2] or 1)
        else:
            tam, seg = int(c[3] or 0) + 5, 1
        r.setdefault(int(c[0]), (tam, seg, c[4]))
    return r


def classificar(res_cliente, nome):
    """Resultado a partir do que o cliente observou (usado sem inspetor e
    como conferencia nas conexoes unicas)."""
    if res_cliente.startswith("destino:"):
        d = res_cliente.split(":", 1)[1]
        if d == nome:
            return "rota_correta"
        return "rota_padrao" if d == "padrao" else "outra_rota"
    return {"resposta_sem_destino": "rota_padrao",
            "certificado_inesperado": "rota_padrao",
            "reiniciada": "conexao_reiniciada",
            "tempo_esgotado": "tempo_esgotado"}.get(res_cliente, "outro")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cabecalho", action="store_true")
    for a in ("pcap", "conexoes", "parte", "inspetor", "cliente", "grupo",
              "mtu", "espacamento", "ponto-captura", "amostra"):
        ap.add_argument("--" + a)
    args = ap.parse_args()
    w = csv.writer(sys.stdout, lineterminator="\n")
    if args.cabecalho:
        w.writerow(COLUNAS)
        return

    fluxos = {n: resumir_fluxo(p) for n, p in ler_pacotes(args.pcap).items()}
    fluxos = {n: f for n, f in fluxos.items() if f}
    tshark = leitura_tshark(args.pcap)
    amostra, amostra_falha = [], []

    with open(args.conexoes, newline="") as fh:
        medicoes = [l for l in csv.reader(fh) if len(l) >= 6]
    for rep, nome, t_ini, t_fim, res_cli, det in medicoes:
        t0, t1 = float(t_ini), float(t_fim)
        na_janela = sorted((f["t_syn"], n) for n, f in fluxos.items()
                           if t0 <= f["t_syn"] <= t1)
        do_cliente = [n for _, n in na_janela if fluxos[n]["origem"] == IP_CLIENTE]
        upstream = [n for _, n in na_janela if fluxos[n]["origem"] != IP_CLIENTE]
        com_ch = [(n, analisar_clienthello(fluxos[n]["dados"])) for n in do_cliente]
        com_ch = [(n, ch) for n, ch in com_ch if ch]
        linha = dict.fromkeys(COLUNAS, "")
        linha.update({
            "parte": args.parte, "inspetor": args.inspetor,
            "cliente": args.cliente, "grupo": args.grupo, "mtu": args.mtu,
            "espacamento_ms": args.espacamento, "repeticao": rep,
            "nome_pedido": nome, "ponto_captura": args.ponto_captura,
            "n_fluxos": len(do_cliente), "n_fluxos_ch": len(com_ch),
            "resultado_cliente": res_cli, "detalhe_cliente": det,
            "resultado": classificar(res_cli, nome),
            "destino_upstream": "+".join(
                DESTINOS.get(fluxos[n]["destino"], fluxos[n]["destino"])
                for n in upstream),
        })
        if com_ch:
            n, ch = com_ch[0]
            f = fluxos[n]
            linha.update(ch)
            linha["rst_do_inspetor"] = 1 if f["rst_volta"] else 0
            linha["fin_do_inspetor"] = 1 if f["fin_volta"] else 0
            linha["primeiro_termino"] = f["termino"]
            linha["bytes_resposta"] = f["bytes_volta"]
            if args.inspetor != "nenhum":
                # conexao aberta pelo inspetor para ESTE ClientHello
                par = next((u for u in upstream
                            if fluxos[u]["random"] == f["random"]), None)
                destino = ""
                if par is not None:
                    destino = DESTINOS.get(fluxos[par]["destino"],
                                           fluxos[par]["destino"])
                    linha["destino_1a_conexao"] = destino
                    linha["espera_upstream_ms"] = (
                        f"{(fluxos[par]['t_syn'] - ch['_t_ultimo_seg']) * 1000:.3f}")
                if destino and f["bytes_volta"] > 0:
                    linha["resultado"] = ("rota_correta" if destino == nome else
                                          "rota_padrao" if destino == "padrao"
                                          else "outra_rota")
                elif f["termino"] == "rst":
                    linha["resultado"] = "conexao_reiniciada"
                elif f["termino"] == "fin":
                    linha["resultado"] = "conexao_encerrada"
                elif res_cli == "tempo_esgotado":
                    linha["resultado"] = "tempo_esgotado"
                else:
                    linha["resultado"] = "outro"
        elif args.inspetor != "nenhum":
            linha["resultado"] = ("tempo_esgotado" if res_cli == "tempo_esgotado"
                                  else "outro")
        linha["salva_por_nova_tentativa"] = (
            1 if linha["resultado"] != "rota_correta"
            and res_cli == "destino:" + nome else 0)
        if com_ch:
            if n in tshark:
                esperado = (ch.get("ch_bytes"), ch.get("n_segmentos"),
                            ch.get("sni_nome", ""))
                linha["confere_tshark"] = 1 if tshark[n] == esperado else 0
            else:
                linha["confere_tshark"] = "NA"
        if rep == "0":
            amostra = do_cliente + upstream
        if (not amostra_falha and args.inspetor != "nenhum"
                and linha["resultado"] != "rota_correta"):
            amostra_falha = do_cliente + upstream
        w.writerow([linha[c] for c in COLUNAS])

    # Amostras guardadas como evidencia: todos os fluxos da primeira medicao da
    # condicao e, se houver, os da primeira medicao cujo resultado nao foi
    # rota_correta (arquivo com o sufixo -falha).
    if args.amostra:
        for fl, arq in ((amostra, args.amostra),
                        (amostra_falha, args.amostra.replace(".pcap", "-falha.pcap"))):
            if fl:
                filtro = "tcp.stream in {" + ", ".join(str(n) for n in fl) + "}"
                subprocess.run(["tshark", "-r", args.pcap, "-Y", filtro, "-F", "pcap",
                                "-w", arq], capture_output=True)


if __name__ == "__main__":
    main()
