#!/usr/bin/env python3
"""Compose dos criativos estáticos de anúncio (1080x1350).
Uso: .venv/bin/python compose_criativos.py
Gera criativos/anuncio-{1,2,3}-*.png a partir de imagens/anuncio-{1,2,3}-bg.png.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
FT = "/usr/share/fonts/truetype/dejavu/"
GOLD = (201, 162, 39)
GOLDL = (229, 197, 88)
CREAM = (250, 246, 238)

serif_b = lambda s: ImageFont.truetype(FT + "DejaVuSerif-Bold.ttf", s)
sans_b = lambda s: ImageFont.truetype(FT + "DejaVuSans-Bold.ttf", s)


def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_selo(d, text, y, maxw):
    """Selo gold uppercase com tracking; reduz fonte até caber em maxw (nunca corta)."""
    text = text.upper()
    size = 27
    while size > 13:
        f = sans_b(size)
        total = sum(d.textlength(c, font=f) + 4 for c in text) - 4
        if total <= maxw:
            break
        size -= 1
    x = 80
    for c in text:
        d.text((x, y), c, font=f, fill=GOLDL)
        x += d.textlength(c, font=f) + 4
    return y + f.size + 8


def compose(src, dst, gancho, selo):
    im = Image.open(src).convert("RGB")
    ar_img, ar_alvo = im.size[0] / im.size[1], W / H
    if ar_img > ar_alvo:
        nh = H
        nw = int(H * ar_img)
    else:
        nw = W
        nh = int(W / ar_img)
    im = im.resize((nw, nh), Image.LANCZOS)
    x0 = (nw - W) // 2
    y0 = (nh - H) // 2
    im = im.crop((x0, y0, x0 + W, y0 + H))
    scrim = Image.new("L", (1, 700), 0)
    for i in range(700):
        scrim.putpixel((0, i), int(200 * (1 - i / 700)))
    scrim = scrim.resize((W, 700))
    navy = Image.new("RGB", (W, 700), (18, 30, 56))
    im.paste(navy, (0, 0), scrim)
    d = ImageDraw.Draw(im)
    f = serif_b(74)
    lines = wrap(d, gancho, f, W - 160)
    if len(lines) > 3:
        f = serif_b(62)
        lines = wrap(d, gancho, f, W - 160)
    y = 110
    for ln in lines:
        d.text((80, y), ln, font=f, fill=CREAM)
        y += f.size + 18
    y += 10
    d.rounded_rectangle((80, y, 300, y + 7), 3, fill=GOLD)
    y += 26
    draw_selo(d, selo, y, W - 160)
    im.save(dst)
    print("ok", dst, len(lines), "linhas")


if __name__ == "__main__":
    compose("imagens/anuncio-1-bg.png", "criativos/anuncio-1-pessoa-errada.png",
            "Você tá brigando com a pessoa errada.", "Guia dos 3 Pilares · Mateus 6:6")
    compose("imagens/anuncio-2-bg.png", "criativos/anuncio-2-guerra-marido.png",
            "A sua guerra não é contra o seu marido.", "Quarto de Guerra · 21 dias guiados")
    compose("imagens/anuncio-3-bg.png", "criativos/anuncio-3-lugar-nunca-montou.png",
            "Tem um lugar que a maioria das cristãs nunca montou.", "Guia dos 3 Pilares · comece hoje")
