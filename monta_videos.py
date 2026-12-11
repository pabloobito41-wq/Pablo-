#!/usr/bin/env python3
"""Monta os 3 vídeos de anúncio faceless (1080x1920, ~33s) a partir de:
- fundos ilustrados (imagens/) com Ken Burns lento
- narração IA (audio/v{n}-seg{s}.mp3, voz aprovada pelo Pablo)
- textos na tela (gancho, pills, prova, CTA) + legendas sincronizadas
Uso: .venv/bin/python monta_videos.py [1|2|3]   (sem arg = todos)
Depende: imageio-ffmpeg (binário ffmpeg), Pillow.
"""
import os
import re
import subprocess
import sys

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FF = imageio_ffmpeg.get_ffmpeg_exe()
FT = "/usr/share/fonts/truetype/dejavu/"
NAVY = (13, 22, 42)
NAVYBox = (13, 22, 42)
GOLD = (201, 162, 39)
GOLDL = (229, 197, 88)
CREAM = (250, 246, 238)
W, H = 1080, 1920
SW, SH = 2160, 3840  # escala p/ zoompan suave

serif_b = lambda s: ImageFont.truetype(FT + "DejaVuSerif-Bold.ttf", s)
sans_b = lambda s: ImageFont.truetype(FT + "DejaVuSans-Bold.ttf", s)
sans = lambda s: ImageFont.truetype(FT + "DejaVuSans.ttf", s)


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def run(args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        print("FALHA:", " ".join(args)[:200])
        print(r.stderr[-1500:])
        sys.exit(1)


def probe_dur(path):
    out = subprocess.run([FF, "-i", path], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", out)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


def prep_bg(src, dst):
    """Cover-crop p/ 2160x3840 + scrims (topo p/ gancho, base p/ legenda)."""
    im = Image.open(src).convert("RGB")
    ar, target = im.size[0] / im.size[1], SW / SH
    if ar > target:
        nh, nw = SH, int(SH * ar)
    else:
        nw, nh = SW, int(SW / ar)
    im = im.resize((nw, nh), Image.LANCZOS)
    x0, y0 = (nw - SW) // 2, (nh - SH) // 2
    im = im.crop((x0, y0, x0 + SW, y0 + SH))
    # scrim topo
    sc = Image.new("L", (1, int(SH * 0.34)), 0)
    for i in range(sc.size[1]):
        sc.putpixel((0, i), int(210 * (1 - i / sc.size[1]) ** 1.3))
    im.paste(Image.new("RGB", (SW, sc.size[1]), NAVY), (0, 0), sc.resize((SW, sc.size[1])))
    # scrim base
    bh = int(SH * 0.24)
    sc2 = Image.new("L", (1, bh), 0)
    for i in range(bh):
        sc2.putpixel((0, i), int(200 * (i / bh) ** 1.3))
    im.paste(Image.new("RGB", (SW, bh), NAVY), (0, SH - bh), sc2.resize((SW, bh)))
    im.save(dst)


def prep_page(src, dst):
    """Página PDF centralizada no canvas 2160x3840, navy, com sombra suave."""
    base = Image.new("RGB", (SW, SH), NAVY)
    pg = Image.open(src).convert("RGB")
    tw = SW - 80
    th = int(pg.size[1] * tw / pg.size[0])
    pg = pg.resize((tw, th), Image.LANCZOS)
    y0 = (SH - th) // 2
    shadow = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((28, y0 + 24, SW - 28, y0 + th + 32), 12,
                                             fill=(0, 0, 0, 255))
    shadow = shadow.filter(ImageFilter.GaussianBlur(28))
    base.paste(Image.new("RGB", (SW, SH), (0, 0, 0)), (0, 0),
               shadow.point(lambda a: a * 45 // 255))
    base.paste(pg, ((SW - tw) // 2, y0))
    base.save(dst)


def ov_top_pill(label):
    """Pill dourada do produto no topo (tour do Vídeo 4)."""
    im = canvas(1080, 180)
    d = ImageDraw.Draw(im)
    f = sans_b(42)
    tw = d.textlength(label, font=f)
    d.rounded_rectangle(((1080 - tw) / 2 - 44, 30, (1080 + tw) / 2 + 44, 116), 43,
                        fill=NAVYBox + (190,), outline=GOLD + (255,), width=3)
    d.text(((1080 - tw) / 2, 55), label, font=f, fill=GOLDL)
    return im


def canvas(w=1080, h=400):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def ov_gancho(text):
    im = canvas(1080, 620)
    d = ImageDraw.Draw(im)
    size = 80
    while size > 56:
        f = serif_b(size)
        lines = wrap(d, text, f, 940)
        if len(lines) <= 3:
            break
        size -= 4
    y = 20
    for ln in lines:
        tw = d.textlength(ln, font=f)
        d.text(((1080 - tw) / 2, y), ln, font=f, fill=CREAM)
        y += f.size + 20
    d.rounded_rectangle(((1080 - 220) / 2, y + 14, (1080 + 220) / 2, y + 20), 3, fill=GOLD)
    return im


def ov_pills(items):
    im = canvas(1080, 460)
    d = ImageDraw.Draw(im)
    f = sans_b(46)
    lines = ["•  " + t for t in items]
    hgt = len(lines) * (f.size + 18) + 56
    y0 = (460 - hgt) / 2
    wmax = max(d.textlength(l, font=f) for l in lines)
    d.rounded_rectangle(((1080 - wmax) / 2 - 56, y0, (1080 + wmax) / 2 + 56, y0 + hgt),
                        30, fill=NAVYBox + (150,))
    y = y0 + 28
    for l in lines:
        # bullet gold + texto cream
        tw = d.textlength(l, font=f)
        x = (1080 - tw) / 2
        d.text((x, y), "•", font=f, fill=GOLDL)
        d.text((x + d.textlength("•  ", font=f), y), l[3:], font=f, fill=CREAM)
        y += f.size + 18
    return im


def ov_proof(l1, l2):
    im = canvas(1080, 280)
    d = ImageDraw.Draw(im)
    f1, f2 = sans_b(44), sans(34)
    w1 = sum(d.textlength(c, font=f1) + 6 for c in l1) - 6
    w2 = d.textlength(l2, font=f2)
    bw = max(w1, w2) + 100
    d.rounded_rectangle(((1080 - bw) / 2, 30, (1080 + bw) / 2, 250), 24,
                        fill=NAVYBox + (165,), outline=GOLD + (255,), width=3)
    x = (1080 - w1) / 2
    for c in l1:
        d.text((x, 62), c, font=f1, fill=GOLDL)
        x += d.textlength(c, font=f1) + 6
    d.text(((1080 - w2) / 2, 140), l2, font=f2, fill=CREAM)
    return im


def ov_covers(kit="imagens/kit-capa.png", diario="imagens/diario-capa.png"):
    im = canvas(1080, 640)
    d = ImageDraw.Draw(im)
    ch = 440
    k = Image.open(kit).convert("RGBA").resize((ch, ch), Image.LANCZOS)
    di = Image.open(diario).convert("RGBA").resize((ch, ch), Image.LANCZOS)
    x0 = (1080 - 2 * ch - 50) // 2
    im.paste(k, (x0, 40), k)
    im.paste(di, (x0 + ch + 50, 40), di)
    d.rectangle((x0, 40, x0 + ch, 40 + ch), outline=GOLD, width=4)
    d.rectangle((x0 + ch + 50, 40, x0 + 2 * ch + 50, 40 + ch), outline=GOLD, width=4)
    f = sans_b(38)
    lab = "Kit de Fichas  +  Diário de 21 Dias"
    d.text(((1080 - d.textlength(lab, font=f)) / 2, 40 + ch + 30), lab, font=f, fill=GOLDL)
    return im


def ov_cta():
    im = canvas(1080, 1010)
    d = ImageDraw.Draw(im)
    # painel navy opaco: isola o CTA do fundo (capa) pra não colidir com o título do produto
    d.rounded_rectangle((70, 20, 1010, 520), 30, fill=NAVYBox + (215,),
                        outline=GOLD + (255,), width=3)
    f = serif_b(76)
    lines = ["Clique e comece seu", "Quarto de Guerra hoje."]
    y = 60
    for ln in lines:
        d.text(((1080 - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=CREAM)
        y += f.size + 22
    d.rounded_rectangle(((1080 - 220) / 2, y + 16, (1080 + 220) / 2, y + 22), 3, fill=GOLD)
    # botão gold
    fb = sans_b(44)
    bt = "COMEÇAR AGORA  →"
    bw = d.textlength(bt, font=fb) + 120
    by = y + 80
    d.rounded_rectangle(((1080 - bw) / 2, by, (1080 + bw) / 2, by + 96), 48, fill=GOLD)
    d.text(((1080 - d.textlength(bt, font=fb)) / 2, by + 26), bt, font=fb, fill=NAVY)
    fs = sans(34)
    sub = "Apostila  ·  Kit de Fichas  ·  Diário de 21 Dias"
    d.text(((1080 - d.textlength(sub, font=fs)) / 2, by + 140), sub, font=fs, fill=CREAM)
    return im


def ov_caption(text):
    """Legenda: caixa navy translúcida, até 2 linhas, texto centrado."""
    im = canvas(1080, 240)
    d = ImageDraw.Draw(im)
    size = 46
    while size > 36:
        f = sans_b(size)
        lines = wrap(d, text, f, 920)
        if len(lines) <= 2:
            break
        size -= 4
    if len(lines) > 2:
        lines = lines[:2]
    bh = len(lines) * (f.size + 12) + 44
    y0 = (240 - bh) / 2
    wmax = max(d.textlength(l, font=f) for l in lines)
    d.rounded_rectangle(((1080 - wmax) / 2 - 44, y0, (1080 + wmax) / 2 + 44, y0 + bh),
                        22, fill=(13, 22, 42, 175))
    y = y0 + 22
    for l in lines:
        d.text(((1080 - d.textlength(l, font=f)) / 2, y), l, font=f, fill=CREAM)
        y += f.size + 12
    return im


def chunk_captions(text, maxchars=56):
    words, out, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if len(t) <= maxchars:
            cur = t
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    if len(out) > 1 and len(out[-1]) < 18:
        merged = out.pop()
        out[-1] += " " + merged
    return out


# ---------------- configuração dos 3 vídeos ----------------
PAGINAS_APO = ["imagens/paginas/apo-01.png", "imagens/paginas/apo-12.png",
               "imagens/paginas/apo-21.png", "imagens/paginas/apo-24.png",
               "imagens/paginas/apo-28.png", "imagens/paginas/apo-32.png"]
PAGINAS_KIT = ["imagens/paginas/kit-01.png", "imagens/paginas/kit-03.png",
               "imagens/paginas/kit-07.png", "imagens/paginas/kit-13.png"]
PAGINAS_DIA = ["imagens/paginas/dia-01.png", "imagens/paginas/dia-05.png",
               "imagens/paginas/dia-12.png", "imagens/paginas/dia-28.png"]

VIDEOS = {
    1: {
        "out": "criativos/video-1-pessoa-errada.mp4",
        "segs": [
            dict(bg="imagens/anuncio-1-bg.png", audio="audio/v1-seg1.mp3", style="in",
                 gancho="Você tá brigando com a pessoa errada.",
                 caption="Você tá brigando com a pessoa errada. A guerra em casa parece ser contra o seu marido. Contra o filho. Contra a mãe. Mas a Bíblia diz que a nossa luta não é contra carne e sangue.",
                 gancho_text="Você tá brigando com a pessoa errada."),
            dict(bg="imagens/anuncio-3-bg.png", audio="audio/v1-seg2.mp3", style="out",
                 pills=["lugar secreto", "mural de orações", "21 dias guiados"],
                 pills_text="Existe um jeito certo de lutar: um lugar secreto, um mural de orações e um plano guiado de 21 dias. É isso que o Guia dos 3 Pilares entrega.",
                 proof=("MATEUS 6:6", "Inspirado no filme Quarto de Guerra"),
                 caption="Existe um jeito certo de lutar: um lugar secreto, um mural de orações e um plano guiado de 21 dias. É isso que o Guia dos 3 Pilares entrega. Baseado na prática do aposento secreto de Mateus 6:6 — e inspirado no filme Quarto de Guerra."),
            dict(bg="imagens/capa-quarto-de-guerra.png", audio="audio/v1-seg3.mp3", style="in",
                 cta=True, caption="Clique e comece o seu Quarto de Guerra hoje."),
        ],
    },
    2: {
        "out": "criativos/video-2-guerra-marido.mp4",
        "segs": [
            dict(bg="imagens/anuncio-2-bg.png", audio="audio/v2-seg1.mp3", style="in",
                 gancho="A sua guerra não é contra o seu marido.",
                 caption="A sua guerra não é contra o seu marido. Quantas conversas viraram briga. Quantas noites de silêncio. E a fé que você tem não está parando o problema — porque guerra espiritual não se vence com cobrança.",
                 gancho_text="A sua guerra não é contra o seu marido."),
            dict(bg="imagens/anuncio-1-bg.png", audio="audio/v2-seg2.mp3", style="out",
                 pills=["lutar POR quem você ama", "método completo", "21 dias guiados"],
                 pills_text="O Guia dos 3 Pilares te ensina a lutar POR quem você ama: o método completo pra montar o seu quarto de guerra, e 21 dias guiados de oração pela sua casa.",
                 proof=("MATEUS 6:6", "Inspirado no filme Quarto de Guerra"),
                 caption="O Guia dos 3 Pilares te ensina a lutar POR quem você ama: o método completo pra montar o seu quarto de guerra, e 21 dias guiados de oração pela sua casa. Baseado na prática bíblica do aposento secreto — e inspirado no filme Quarto de Guerra."),
            dict(bg="imagens/capa-quarto-de-guerra.png", audio="audio/v2-seg3.mp3", style="in",
                 cta=True, caption="Clique e comece o seu Quarto de Guerra hoje."),
        ],
    },
    3: {
        "out": "criativos/video-3-lugar-nunca-montou.mp4",
        "segs": [
            dict(bg="imagens/anuncio-3-bg.png", audio="audio/v3-seg1.mp3", style="in",
                 gancho="Tem um lugar que a maioria das cristãs nunca montou.",
                 caption="Tem um lugar que a maioria das cristãs nunca montou. Não é a igreja. Não é o grupo de oração. É o aposento secreto que Jesus mesmo ensinou.",
                 gancho_text="Tem um lugar que a maioria das cristãs nunca montou."),
            dict(bg="imagens/anuncio-1-bg.png", audio="audio/v3-seg2.mp3", style="out",
                 mateus=("MATEUS 6:6", "A prática que Jesus ensinou"),
                 mateus_text="Mateus 6:6.",
                 pills=["monte o seu em uma tarde", "lugar · mural · horário · plano"],
                 pills_text="E com o Guia dos 3 Pilares, você monta o seu em uma tarde: o lugar, o mural de versículos, o horário e o plano de 21 dias. Sem enrolação — método.",
                 covers=True,
                 covers_text="E se quiser ir além: as fichas prontas por situação e o diário guiado dos 21 dias.",
                 caption="Mateus 6:6. E com o Guia dos 3 Pilares, você monta o seu em uma tarde: o lugar, o mural de versículos, o horário e o plano de 21 dias. Sem enrolação — método. E se quiser ir além: as fichas prontas por situação e o diário guiado dos 21 dias."),
            dict(bg="imagens/capa-quarto-de-guerra.png", audio="audio/v3-seg3.mp3", style="in",
                 cta=True, caption="Clique e comece o seu Quarto de Guerra hoje."),
        ],
    },
    4: {
        "out": "criativos/video-4-mostrando-por-dentro.mp4",
        "segs": [
            dict(bg="imagens/anuncio-3-bg.png", audio="audio/v4-seg1.mp3", style="in",
                 gancho="Deixa eu te mostrar por dentro.",
                 caption="Deixa eu te mostrar por dentro — porque eu quero que você saiba exatamente o que você tá comprando.",
                 gancho_text="Deixa eu te mostrar por dentro."),
            dict(audio="audio/v4-seg2.mp3", pages=PAGINAS_APO,
                 pill="APOSTILA · 34 PÁGINAS",
                 caption="A apostila Quarto de Guerra: as 7 lições que preparam o seu coração, o método com os 5 passos pra montar o seu cantinho do jeito certo — e o plano completo de 21 dias, dia a dia."),
            dict(audio="audio/v4-seg3.mp3", pages=PAGINAS_KIT,
                 pill="KIT DE FICHAS · 10 SITUAÇÕES",
                 caption="O Kit de Fichas de Oração: fichas prontas pra você imprimir e preencher. Pra casamento, pros filhos, pra família — e as fichas de batalha pra quando a luta apertar."),
            dict(audio="audio/v4-seg4.mp3", pages=PAGINAS_DIA,
                 pill="DIÁRIO · 21 DIAS GUIADOS",
                 caption="E o Diário de Guerra: 21 dias guiados, cada dia com versículo, pergunta e espaço pra escrever. Porque é escrevendo que a oração vira hábito."),
            dict(bg="imagens/capa-quarto-de-guerra.png", audio="audio/v4-seg5.mp3", style="in",
                 cta=True, caption="Tudo isso por R$ 27 — e você recebe hoje mesmo."),
        ],
    },
}
LEAD = 0.15   # silêncio antes da narração
TAIL = 0.40   # respiro no fim de cada segmento


def build_segment(seg, tmp, idx, vid):
    audio = seg["audio"]
    da = probe_dur(audio)
    dseg = round(da + LEAD + TAIL, 3)
    nframes = int(round(dseg * 30))

    bg = f"{tmp}/bg{idx}.png"
    prep_bg(seg["bg"], bg)

    # 1) Ken Burns
    zoom = f"{tmp}/seg{idx}_zoom.mp4"
    if seg["style"] == "in":
        z = f"1.0+0.10*on/{nframes}"
    else:
        z = f"1.10-0.10*on/{nframes}"
    run([FF, "-y", "-i", bg,
         "-vf", f"zoompan=z='{z}':x='iw/2-(iw/zoom)/2':y='ih/2-(ih/zoom)/2':d={nframes}:s={W}x{H}:fps=30,format=yuv420p",
         "-frames:v", str(nframes), "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
         zoom])

    # 2) overlays (texto na tela) com janelas proporcionais aos caracteres
    ovls = []  # (png_path, y, t0, t1)
    cap_chunks = chunk_captions(seg["caption"])
    total_chars = sum(len(c) for c in cap_chunks)
    cum = 0.0
    wins = []
    for i, ch in enumerate(cap_chunks):
        t0 = LEAD + da * cum / total_chars
        cum += len(ch)
        t1 = LEAD + da * cum / total_chars
        wins.append([t0, t1])
    # sem sobreposição: cada legenda estende só até o início da próxima
    for i in range(len(wins) - 1):
        wins[i][1] = min(wins[i][1] + 0.25, wins[i + 1][0] - 0.02)
    wins[-1][1] = min(wins[-1][1] + 0.3, dseg)
    for i, ch in enumerate(cap_chunks):
        t0, t1 = wins[i]
        p = f"{tmp}/cap{idx}_{i}.png"
        ov_caption(ch).save(p)
        ovls.append((p, 1610, t0, t1))

    if "gancho" in seg:
        frac = len(seg["gancho_text"]) / max(1, len(seg["caption"]))
        p = f"{tmp}/gancho{idx}.png"
        ov_gancho(seg["gancho"]).save(p)
        ovls.insert(0, (p, 130, 0.0, LEAD + da * frac + 0.3))
    if "mateus" in seg:  # v3: fase 1
        frac = len(seg["mateus_text"]) / max(1, len(seg["caption"]))
        p = f"{tmp}/mateus{idx}.png"
        ov_proof(*seg["mateus"]).save(p)
        ovls.append((p, 700, 0.0, LEAD + da * frac))
    if "pills" in seg:
        frac0 = len(seg.get("mateus_text", "")) / max(1, len(seg["caption"]))
        frac1 = frac0 + len(seg["pills_text"]) / max(1, len(seg["caption"]))
        p = f"{tmp}/pills{idx}.png"
        ov_pills(seg["pills"]).save(p)
        ovls.append((p, 700, LEAD + da * frac0 + 0.05, LEAD + da * frac1 + 0.3))
    if "proof" in seg:
        frac0 = len(seg["pills_text"]) / max(1, len(seg["caption"]))
        p = f"{tmp}/proof{idx}.png"
        ov_proof(*seg["proof"]).save(p)
        ovls.append((p, 700, LEAD + da * frac0 + 0.05, dseg))
    if seg.get("covers"):
        frac0 = (len(seg["mateus_text"]) + len(seg["pills_text"])) / max(1, len(seg["caption"]))
        p = f"{tmp}/covers{idx}.png"
        ov_covers().save(p)
        ovls.append((p, 640, LEAD + da * frac0 + 0.05, dseg))
    if seg.get("cta"):
        p = f"{tmp}/cta{idx}.png"
        ov_cta().save(p)
        ovls.append((p, 500, 0.0, dseg))

    ov_video = f"{tmp}/seg{idx}_ov.mp4"
    inputs, fcl, last = ["-i", zoom], "", "0:v"
    for j, (p, y, t0, t1) in enumerate(ovls):
        inputs += ["-i", p]
        nxt = f"v{j+1}"
        t0s, t1s = f"{t0:.2f}".replace(".", "."), f"{t1:.2f}"
        fcl += f"[{last}][{j+1}:v]overlay=0:{y}:enable='between(t,{t0},{t1})'[{nxt}];"
        last = nxt
    fcl = fcl.rstrip(";")
    run([FF, "-y", *inputs, "-filter_complex", fcl, "-map", f"[{last}]",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
         ov_video])

    # 3) áudio com lead/tail
    aout = f"{tmp}/seg{idx}.m4a"
    run([FF, "-y", "-i", audio,
         "-af", f"aformat=channel_layouts=stereo,adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad=pad_dur={TAIL}",
         "-ar", "44100", "-ac", "2", "-t", str(dseg), "-c:a", "aac", "-b:a", "160k", aout])

    # 4) mux
    out_seg = f"{tmp}/seg{idx}_final.mp4"
    run([FF, "-y", "-i", ov_video, "-i", aout, "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", out_seg])
    return out_seg


def build_tour_segment(seg, tmp, idx):
    """Segmento-tour: sequência de páginas com zoom lento + fade, pill no topo."""
    audio = seg["audio"]
    da = probe_dur(audio)
    dseg = round(da + LEAD + TAIL, 3)
    pages, n, xf = seg["pages"], len(seg["pages"]), 0.4
    T = (dseg + (n - 1) * xf) / n  # visual cobre exatamente dseg
    clips = []
    for k, ppath in enumerate(pages):
        bgp = f"{tmp}/tour{idx}_p{k}.png"
        prep_page(ppath, bgp)
        nfr = max(2, int(round(T * 30)))
        z = (f"1.0+0.08*on/{nfr}" if k % 2 == 0 else f"1.08-0.08*on/{nfr}")
        c = f"{tmp}/tour{idx}_c{k}.mp4"
        run([FF, "-y", "-i", bgp,
             "-vf", f"zoompan=z='{z}':x='iw/2-(iw/zoom)/2':y='ih/2-(ih/zoom)/2':d={nfr}:s={W}x{H}:fps=30,format=yuv420p",
             "-frames:v", str(nfr), "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", c])
        clips.append(c)

    if n == 1:
        run(["cp", clips[0], f"{tmp}/tour{idx}_xf.mp4"])
    else:
        inputs, fcl, last, off = [], "", "0:v", T - xf
        for k, c in enumerate(clips):
            inputs += ["-i", c]
            if k > 0:
                nxt = f"x{k}"
                fcl += f"[{last}][{k}:v]xfade=transition=fadeblack:duration=0.3:offset={off:.2f}[{nxt}];"
                last, off = nxt, off + T - xf
        fcl = fcl.rstrip(";")
        run([FF, "-y", *inputs, "-filter_complex", fcl, "-map", f"[{last}]",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
             f"{tmp}/tour{idx}_xf.mp4"])

    # overlays: pill do produto no topo + legendas sincronizadas
    ovls = []
    p = f"{tmp}/tourpill{idx}.png"
    ov_top_pill(seg["pill"]).save(p)
    ovls.append((p, 150, 0.0, dseg))
    cap_chunks = chunk_captions(seg["caption"])
    total_chars = sum(len(c) for c in cap_chunks)
    cum = 0.0
    wins = []
    for i, ch in enumerate(cap_chunks):
        t0 = LEAD + da * cum / total_chars
        cum += len(ch)
        t1 = LEAD + da * cum / total_chars
        wins.append([t0, t1])
    for i in range(len(wins) - 1):
        wins[i][1] = min(wins[i][1] + 0.25, wins[i + 1][0] - 0.02)
    wins[-1][1] = min(wins[-1][1] + 0.3, dseg)
    for i, ch in enumerate(cap_chunks):
        t0, t1 = wins[i]
        p = f"{tmp}/cap{idx}_{i}.png"
        ov_caption(ch).save(p)
        ovls.append((p, 1610, t0, t1))

    ov_video = f"{tmp}/seg{idx}_ov.mp4"
    inputs, fcl, last = ["-i", f"{tmp}/tour{idx}_xf.mp4"], "", "0:v"
    for j, (p, y, t0, t1) in enumerate(ovls):
        inputs += ["-i", p]
        nxt = f"v{j+1}"
        fcl += f"[{last}][{j+1}:v]overlay=0:{y}:enable='between(t,{t0},{t1})'[{nxt}];"
        last = nxt
    fcl = fcl.rstrip(";")
    run([FF, "-y", *inputs, "-filter_complex", fcl, "-map", f"[{last}]",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
         ov_video])

    aout = f"{tmp}/seg{idx}.m4a"
    run([FF, "-y", "-i", audio,
         "-af", f"aformat=channel_layouts=stereo,adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad=pad_dur={TAIL}",
         "-ar", "44100", "-ac", "2", "-t", str(dseg), "-c:a", "aac", "-b:a", "160k", aout])
    out_seg = f"{tmp}/seg{idx}_final.mp4"
    run([FF, "-y", "-i", ov_video, "-i", aout, "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", out_seg])
    return out_seg


def build_video(n):
    cfg = VIDEOS[n]
    tmp = f"tmp_video{n}"
    os.makedirs(tmp, exist_ok=True)
    parts = []
    for i, seg in enumerate(cfg["segs"], 1):
        print(f"  seg {i}/{len(cfg['segs'])} ...", flush=True)
        if "pages" in seg:
            parts.append(build_tour_segment(seg, tmp, i))
        else:
            parts.append(build_segment(seg, tmp, i, n))
    lst = f"{tmp}/list.txt"
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{os.path.abspath(p)}'\n")
    out = cfg["out"]
    run([FF, "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
         "-movflags", "+faststart", out])
    d = probe_dur(out)
    print(f"OK {out}  {d:.1f}s")
    return out


if __name__ == "__main__":
    nums = [int(a) for a in sys.argv[1:]] or [1, 2, 3]
    for n in nums:
        print(f"=== VÍDEO {n} ===", flush=True)
        build_video(n)
