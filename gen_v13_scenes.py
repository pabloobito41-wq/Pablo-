# -*- coding: utf-8 -*-
"""Cenas de página do v13 com marcações reais (render das págs 31 e 29 do PDF):
- pag 31: marca-texto dourado no versículo 'nossa luta não é contra a carne e o sangue' — Ef 6:12
- pag 29: moldura dourada no card do Dia 1 ('O lugar' — Mt 6:6)
"""
import os
import pymupdf
from PIL import Image, ImageDraw

from monta_videos import prep_page, SW, SH

PDF = "Apostila-Quarto-de-Guerra.pdf"
doc = pymupdf.open(PDF)

os.makedirs("imagens/paginas", exist_ok=True)


def render(page_no, out, dpi=200):
    pg = doc[page_no - 1]
    pm = pg.get_pixmap(dpi=dpi)
    pm.save(out)
    return pg, out


def u(rects):
    x0 = min(r.x0 for r in rects); y0 = min(r.y0 for r in rects)
    x1 = max(r.x1 for r in rects); y1 = max(r.y1 for r in rects)
    import pymupdf as m
    return m.Rect(x0, y0, x1, y1)


def map_to_canvas(rect, png_size, page_rect):
    pw, ph = png_size
    tw = SW - 80
    th = int(ph * tw / pw)
    x0c = (SW - tw) // 2
    y0c = (SH - th) // 2
    fx = tw / pw
    fy = th / ph
    x = x0c + rect.x0 * fx
    y = y0c + rect.y0 * fy
    w = (rect.x1 - rect.x0) * fx
    h = (rect.y1 - rect.y0) * fy
    return (x, y, x + w, y + h)


# ---------- pag 31: versículo Ef 6:12 ----------
pg31 = doc[30]
png31 = "imagens/paginas/apo-31.png"
render(31, png31)
q1 = pg31.search_for("nossa luta não é contra a carne e o sangue")
q2 = pg31.search_for("Efésios 6:12")
print("q1:", q1, "q2:", q2)
prep_page(png31, "imagens/v13-pagina-efesios.png")
if q1:
    rects = q1 + q2
    band = u(rects)
    im = Image.open("imagens/v13-pagina-efesios.png").convert("RGBA")
    box = map_to_canvas(band, Image.open(png31).size, pg31.rect)
    pad = 16
    box = (box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad)
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rounded_rectangle(box, 20, fill=(201, 162, 39, 125))
    d.rounded_rectangle(box, 20, outline=(229, 197, 88, 255), width=6)
    im.alpha_composite(ov)
    im.convert("RGB").save("imagens/v13-pagina-efesios.png")
    print("highlight efesios:", box)

# ---------- pag 29: card do Dia 1 ----------
pg29 = doc[28]
png29 = "imagens/paginas/apo-29.png"
render(29, png29)
t1 = pg29.search_for("O lugar")
t2 = pg29.search_for('"entra no teu aposento"')
print("t1:", t1[:3], "t2:", t2[:3])
prep_page(png29, "imagens/v13-pagina-plano.png")
if t1 and t2:
    band = u([t1[0], t2[0]])
    im = Image.open("imagens/v13-pagina-plano.png").convert("RGBA")
    box = map_to_canvas(band, Image.open(png29).size, pg29.rect)
    pw, ph = Image.open(png29).size
    tw = SW - 80
    fx = tw / pw
    x0c = (SW - tw) // 2
    pad_x = int(46 * fx)
    pad_y = 34
    box = (x0c + int(40 * fx), box[1] - pad_y, box[2] + pad_x, box[3] + pad_y)
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rounded_rectangle(box, 26, outline=(229, 197, 88, 255), width=10)
    d.rounded_rectangle(box, 26, outline=(201, 162, 39, 90), width=22)
    im.alpha_composite(ov)
    im.convert("RGB").save("imagens/v13-pagina-plano.png")
    print("frame dia1:", box)

print("cenas de pagina prontas")
