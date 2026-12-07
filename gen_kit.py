# -*- coding: utf-8 -*-
"""Gerador do 'Kit de Fichas de Oração' (order bump R$13 — fpdf2)."""
from fpdf import FPDF
from PIL import Image

W, H = 210, 297
MX = 15
CW = W - 2 * MX

NAVY   = (27, 42, 74)
NAVY2  = (36, 54, 92)
GOLD   = (201, 162, 39)
GOLDL  = (229, 197, 88)
CREAM  = (250, 246, 238)
INK    = (43, 43, 43)
BODY   = (61, 61, 61)
BODYD  = (232, 226, 210)
GRAY   = (109, 100, 85)
TERRA  = (176, 90, 58)
BORD   = (227, 217, 194)
MUT    = (154, 167, 194)
GDARK  = (138, 109, 31)
WHITE  = (255, 255, 255)
LINHA  = (207, 196, 168)

FT = "/usr/share/fonts/truetype/dejavu/"
OVERFLOW = []

class PDF(FPDF):
    def __init__(self):
        super().__init__(unit="mm", format="A4")
        self.set_margins(0, 0, 0)
        self.set_auto_page_break(False)
        self.add_font("Sans", "", FT + "DejaVuSans.ttf")
        self.add_font("Sans", "B", FT + "DejaVuSans-Bold.ttf")
        self.add_font("Serif", "", FT + "DejaVuSerif.ttf")
        self.add_font("Serif", "B", FT + "DejaVuSerif-Bold.ttf")

pdf = PDF()

def page(dark=False, cream=False):
    pdf.add_page()
    bg = NAVY if dark else (CREAM if cream else WHITE)
    pdf.set_fill_color(*bg)
    pdf.rect(0, 0, W, H, "F")
    pdf.set_text_color(*(BODYD if dark else BODY))
    pdf.y = 16

def _lines(text, w, h, fam, sty, size, spacing=0):
    pdf.set_font(fam, sty, size)
    if spacing:
        pdf.set_char_spacing(spacing)
    out = pdf.multi_cell(w, h, text, align="L", dry_run=True, output="LINES", markdown=True)
    if spacing:
        pdf.set_char_spacing(0)
    return out

def kicker(text, dark=False):
    pdf.set_xy(MX, pdf.y)
    pdf.set_font("Sans", "B", 9)
    pdf.set_char_spacing(2.2)
    pdf.set_text_color(*(GOLDL if dark else GOLD))
    pdf.multi_cell(CW, 5, text.upper())
    pdf.set_char_spacing(0)
    pdf.y += 3

def title(text, dark=False, size=23):
    pdf.set_x(MX)
    pdf.set_font("Serif", "B", size)
    pdf.set_text_color(*(BODYD if dark else NAVY))
    pdf.multi_cell(CW, size * 0.45, text)
    pdf.y += 3

def para(text, size=11, dark=False, gap=2.5, w=CW, x=MX, fam="Sans", sty="", lh=5.4, color=None):
    pdf.set_xy(x, pdf.y + gap)
    pdf.set_font(fam, sty, size)
    pdf.set_text_color(*(color if color else (BODYD if dark else BODY)))
    pdf.multi_cell(w, lh, text, markdown=True)
    pdf.y += gap

def bullets(items, dark=False):
    for it in items:
        pdf.set_x(MX)
        pdf.set_font("Sans", "", 10.5)
        pdf.set_text_color(*GOLD)
        pdf.cell(6, 5.6, "•")
        pdf.set_font("Sans", "", 10.5)
        pdf.set_text_color(*(BODYD if dark else BODY))
        pdf.multi_cell(CW - 6, 5.6, it, markdown=True)
        pdf.y += 1.2
    pdf.y += 1

def infobox(t, body, dark=False, w=CW):
    h_line = 5.2
    pad = 5
    l1 = _lines(t.upper(), w - 12, 4.6, "Sans", "B", 9, spacing=1.4)
    l2 = _lines(body, w - 12, h_line, "Sans", "", 10.5)
    bh = pad + len(l1) * 4.6 + 2.5 + len(l2) * h_line + pad
    y0 = pdf.y + 3
    pdf.set_fill_color(*(NAVY2 if dark else WHITE))
    pdf.set_draw_color(*(NAVY if dark else BORD))
    pdf.rect(MX, y0, w, bh, "DF")
    pdf.set_xy(MX + 6, y0 + pad - 1)
    pdf.set_font("Sans", "B", 9)
    pdf.set_char_spacing(1.4)
    pdf.set_text_color(*(GOLDL if dark else TERRA))
    pdf.multi_cell(w - 12, 4.6, t.upper())
    pdf.set_char_spacing(0)
    pdf.set_xy(MX + 6, y0 + pad + len(l1) * 4.6 + 2)
    pdf.set_font("Sans", "", 10.5)
    pdf.set_text_color(*(BODYD if dark else BODY))
    pdf.multi_cell(w - 12, h_line, body, markdown=True)
    pdf.y = y0 + bh + 1

def footer(dark=False):
    pdf.set_font("Sans", "", 7.5)
    pdf.set_char_spacing(1.8)
    pdf.set_text_color(*(MUT if dark else (154, 145, 130)))
    pdf.set_xy(MX, 288)
    pdf.cell(CW, 4, "QUARTO DE GUERRA  ·  KIT DE FICHAS DE ORAÇÃO", align="C")
    pdf.set_char_spacing(0)

def check_overflow(tag):
    if pdf.y > 284:
        OVERFLOW.append((tag, round(pdf.y, 1)))

# ---------- fichas ----------
SITUACOES = [
    ("Casamento", "\"o cordão de três dobras não se quebra facilmente\" — Eclesiastes 4:12",
     "Ore 1 bênção, 1 cura e 1 proteção sobre o relacionamento. Especificidade vence generalidade.",
     [("o cordão de três dobras não se quebra facilmente", "Eclesiastes 4:12"),
      ("Sobre tudo isto: revesti-vos de amor, que é o vínculo da perfeição.", "Colossenses 3:14"),
      ("Sede benignos, compassivos, perdoando-vos uns aos outros.", "Efésios 4:32"),
      ("o que Deus uniu, não o separe o homem", "Mateus 19:6"),
      ("tudo sofre, tudo crê, tudo espera, tudo suporta", "1 Coríntios 13:7")]),
    ("Filhos e jovens", "\"todos os teus filhos serão ensinados pelo Senhor\" — Isaías 54:13",
     "Uma ficha por nome: destino, amizades, proteção e fé. Ore pela futura história de cada um.",
     [("todos os teus filhos serão ensinados pelo Senhor", "Isaías 54:13"),
      ("Ensina a criança no caminho em que deve andar", "Provérbios 22:6"),
      ("eis que os filhos são herança do Senhor", "Salmo 127:3"),
      ("Não tenho maior alegria do que esta: ouvir que meus filhos andam na verdade", "3 João 1:4"),
      ("salvarei os teus filhos", "Isaías 49:25")]),
    ("Trabalho e sustento", "\"fazei-o de coração, como ao Senhor\" — Colossenses 3:23",
     "Entregue o dia de trabalho antes de começá-lo. Ore por portas abertas e por um colega difícil.",
     [("Confia ao Senhor as tuas obras, e teus planos terão bom êxito.", "Provérbios 16:3"),
      ("confirma a obra das nossas mãos", "Salmo 90:17"),
      ("o meu Deus suprirá todas as vossas necessidades", "Filipenses 4:19"),
      ("Comerás do trabalho das tuas mãos; feliz serás, e te irá bem.", "Salmo 128:2"),
      ("a força para adquirir riquezas vem do Senhor", "Deuteronômio 8:18")]),
    ("Saúde", "\"Cura-me, Senhor, e serei curado\" — Jeremias 17:14",
     "Corpo, mente e sono na ficha. Inclua uma ação prática de cuidado — oração e responsabilidade andam juntas.",
     [("Cura-me, Senhor, e serei curado", "Jeremias 17:14"),
      ("é ele que sara todas as tuas enfermidades", "Salmo 103:3"),
      ("Eu sou o Senhor, que te sara", "Êxodo 15:26"),
      ("que prospereis e gozeis de saúde", "3 João 1:2"),
      ("pelas suas feridas fomos sarados", "Isaías 53:5")]),
    ("Família", "\"eu e a minha casa serviremos ao Senhor\" — Josué 24:15",
     "Inclua a família extensa: pais, irmãos, avós. Uma ficha por nome, um pedido específico por pessoa.",
     [("eu e a minha casa serviremos ao Senhor", "Josué 24:15"),
      ("Crê no Senhor Jesus e serás salvo, tu e tua casa.", "Atos 16:31"),
      ("Quão bom e quão suave é que os irmãos vivam em união!", "Salmo 133:1"),
      ("nenhum mal te sucederá, nem praga alguma chegará à tua tenda", "Salmo 91:10"),
      ("um dirá: Eu sou do Senhor; e outro escreverá: Eu sou do Senhor", "Isaías 44:5")]),
    ("Proteção e batalha", "\"resisti ao diabo, e ele fugirá de vós\" — Tiago 4:7",
     "Nomeie a guerra (não a pessoa) e declare o versículo em voz alta. Aqui o mural vira espada.",
     [("Tome sobretudo o escudo da fé", "Efésios 6:16"),
      ("Aquele que habita no esconderijo do Altíssimo", "Salmo 91:1"),
      ("aos seus anjos ordenará acerca de ti", "Salmo 91:11"),
      ("o Senhor é fiel: vos confortará e guardará do Maligno", "2 Tessalonicenses 3:3"),
      ("Resisti, porém, ao diabo, e ele fugirá de vós.", "Tiago 4:7")]),
    ("Gratidão", "\"entrai pelas suas portas com louvor\" — Salmo 100:4",
     "Ficha de gratidão não tem pedido: só registro. Sem pedido hoje — agradecer É a oração.",
     [("entrai pelas suas portas com louvor", "Salmo 100:4"),
      ("Em tudo dai graças", "1 Tessalonicenses 5:18"),
      ("não esqueças nenhum de seus benefícios", "Salmo 103:2"),
      ("Dai graças ao Senhor, porque ele é bom", "Salmo 107:1"),
      ("Bendize, ó minha alma, ao Senhor", "Salmo 103:1")]),
    ("Igreja e líderes", "\"Irmãos, orai por nós\" — 1 Tessalonicenses 5:25",
     "Ore pelos pastores, obreiros e pelas pessoas que servirão com você. Igreja se constrói de joelhos.",
     [("Alegrei-me quando me disseram: Vamos à casa do Senhor!", "Salmo 122:1"),
      ("orai por mim, para que me seja dada a palavra com ousadia", "Efésios 6:19"),
      ("Irmãos, orai por nós.", "1 Tessalonicenses 5:25"),
      ("perseveravam na doutrina, na comunhão e nas orações", "Atos 2:42"),
      ("eu plantei, Apolo regou; mas o crescimento veio de Deus", "1 Coríntios 3:6")]),
    ("Pessoas difíceis", "\"amai os vossos inimigos... orai pelos que vos perseguem\" — Mateus 5:44",
     "A ficha mais difícil e a mais transformadora: ore por quem te machucou, mesmo sem sentir ainda.",
     [("amai os vossos inimigos e orai pelos que vos perseguem", "Mateus 5:44"),
      ("Abençoai os que vos perseguem", "Romanos 12:14"),
      ("A resposta branda desvia o furor", "Provérbios 15:1"),
      ("suportai-vos uns aos outros e perdoai-vos", "Colossenses 3:13"),
      ("Não se ponha o sol sobre a vossa ira", "Efésios 4:26")]),
    ("Decisões", "\"ele endireitará as tuas veredas\" — Provérbios 3:6",
     "Escreva a decisão em uma frase e peça sabedoria com prazo. Depois, ouça — decisão guiada é escuta + coragem.",
     [("Confia no Senhor de todo o teu coração, e ele endireitará as tuas veredas.", "Provérbios 3:5-6"),
      ("se algum tem falta de sabedoria, peça-a a Deus", "Tiago 1:5"),
      ("Lâmpada para os meus pés é a tua palavra", "Salmo 119:105"),
      ("este é o caminho, andai por ele", "Isaías 30:21"),
      ("o Senhor lhe ordena os passos", "Provérbios 16:9")]),
]

def card(x, y, w, h, tag, verse, ref, fields, dark_verse=False):
    pdf.set_draw_color(*GOLD)
    pdf.set_line_width(0.5)
    if dark_verse:
        pdf.set_fill_color(*CREAM)
        pdf.rect(x, y, w, h, "DF")
    else:
        pdf.rect(x, y, w, h, "D")
    pdf.set_line_width(0.2)
    pdf.set_fill_color(*GOLD)
    pdf.rect(x, y, w, 6.5, "F")
    pdf.set_xy(x, y + 1.3)
    pdf.set_font("Sans", "B", 7.5)
    pdf.set_char_spacing(1)
    pdf.set_text_color(*WHITE)
    pdf.cell(w, 4, tag, align="C")
    pdf.set_char_spacing(0)
    yy = y + 6.5 + 2.5
    if verse:
        vl = _lines('"' + verse + '"', w - 12, 4.2, "Serif", "", 8.5)
        pdf.set_xy(x + 6, yy)
        pdf.set_font("Serif", "", 8.5)
        pdf.set_text_color(*GDARK)
        pdf.multi_cell(w - 12, 4.2, '"' + verse + '"')
        yy += len(vl) * 4.2 + 1.5
        pdf.set_xy(x + 6, yy)
        pdf.set_font("Sans", "B", 6.5)
        pdf.set_text_color(*GOLD)
        pdf.cell(w - 12, 3.6, ref.upper(), align="R")
        yy += 4.2
    else:
        pdf.set_xy(x + 6, yy)
        pdf.set_font("Sans", "B", 6.5)
        pdf.set_char_spacing(0.8)
        pdf.set_text_color(*TERRA)
        pdf.cell(w - 12, 3.6, "VERSÍCULO DE GUERRA (ESCREVA O SEU)")
        pdf.set_char_spacing(0)
        yy += 3.6
        pdf.set_draw_color(*LINHA)
        yy += 6
        pdf.line(x + 6, yy, x + w - 6, yy)
        yy += 1
    for lab, nl in fields:
        pdf.set_xy(x + 6, yy)
        pdf.set_font("Sans", "B", 6.5)
        pdf.set_char_spacing(0.8)
        pdf.set_text_color(*TERRA)
        pdf.cell(w - 12, 3.6, lab.upper())
        pdf.set_char_spacing(0)
        yy += 3.6
        pdf.set_draw_color(*LINHA)
        for _ in range(nl):
            yy += 5.8
            pdf.line(x + 6, yy, x + w - 6, yy)
        yy += 1.2
    if yy - y > h + 0.5:
        OVERFLOW.append((f"card {tag}", round(yy - y, 1), round(h, 1)))

F_PEDIDO = [("O pedido", 2), ("Data do pedido", 1), ("Como Deus respondeu + data", 2)]

# ================= PÁGINAS =================

# 1 — CAPA
page(dark=True)
kicker("Quarto de Guerra · Material Complementar", dark=True)
pdf.set_x(MX)
pdf.set_font("Serif", "B", 30)
pdf.set_text_color(*BODYD)
pdf.multi_cell(CW, 13.5, "Kit de Fichas\nde Oração")
pdf.y += 2
pdf.set_x(MX)
pdf.set_font("Serif", "", 17)
pdf.set_text_color(*GOLDL)
pdf.multi_cell(CW, 8.5, "10 situações · 50 fichas · 50 versículos de guerra")
pdf.y += 3
para("Fichas prontas pra imprimir, preencher e pregar no mural — uma pra cada batalha da vida real.", size=10.5, dark=True, color=MUT)

def fit_img(path, maxw, maxh):
    im = Image.open(path)
    ar = im.size[1] / im.size[0]
    w = maxw
    h = w * ar
    if h > maxh:
        h = maxh
        w = h / ar
    return w, h

iw, ih = fit_img("imagens/opt/kit-capa.jpg", 150, 168)
pdf.image("imagens/opt/kit-capa.jpg", (W - iw) / 2, 282 - ih, w=iw)
footer(dark=True)

# 2 — COMO USAR
page()
kicker("Antes de imprimir")
title("Como usar o Kit de Fichas")
para("Este kit é o complemento \"mão na massa\" do Pilar 3 da apostila *Quarto de Guerra*: são **10 situações da vida real**, com **5 fichas cada — 50 fichas com versículo de guerra já escolhido** pra cada batalha. Você não precisa escolher a Palavra: ela já está na ficha. Sua parte é o pedido, a data e — quando Deus responder — o registro.")
bullets([
    "**Imprima** (A4, 100% de escala) só as páginas das situações que você está vivendo agora — ou o kit inteiro de uma vez.",
    "**Recorte** as fichas e pregue na camada do meio do mural (as ativas) e na base (as respondidas) — ou cole no caderno.",
    "**Preencha a caneta:** pedido específico + data. Sem data não é ficha, é intenção.",
    "**Quando Deus responder, escreva a resposta e a data** — e desça a ficha pra base do mural. Ela nunca sai de lá: é o seu Ebenézer.",
])
infobox("A regra de ouro", "**Pedido por escrito, resposta por escrito, data em tudo.** A ficha escrita é contrato de fé: no dia do desânimo, o papel lembra o que a emoção apagou.")
infobox("As 10 situações do kit", "**1** Casamento · **2** Filhos e jovens · **3** Trabalho e sustento · **4** Saúde · **5** Família · **6** Proteção e batalha · **7** Gratidão · **8** Igreja e líderes · **9** Pessoas difíceis · **10** Decisões — uma situação por página, na ordem. No final: fichas livres pra batalhas com nome próprio.")
infobox("E quando a situação não estiver no kit?", "As últimas fichas do kit são **livres** — você escolhe o versículo (com a Bíblia ou com a apostila), escreve e prega. Sua batalha específica merece nome próprio.")
check_overflow("como usar")
footer()

# 3-12 — SITUAÇÕES
for idx, (nome, ancora, como, versos) in enumerate(SITUACOES, 1):
    page()
    kicker(f"Kit de Fichas · Situação {idx} de 10")
    title(nome, size=20)
    para('"' + ancora + '"', size=10, color=GDARK, fam="Serif", lh=5)
    para("**Como orar:** " + como, size=10, color=GRAY, lh=5)
    gy = pdf.y + 2
    gh = 284 - gy
    row_h = (gh - 2 * 5) / 3
    cw2 = (CW - 8) / 2
    for i, (vt, vr) in enumerate(versos):
        r, c = divmod(i, 2)
        card(MX + c * (cw2 + 8), gy + r * (row_h + 5), cw2, row_h, f"{nome.upper()} · FICHA {i + 1} DE 5", vt, vr, F_PEDIDO)
    # card Ebenézer (6ª célula)
    ex, ey = MX + cw2 + 8, gy + 2 * (row_h + 5)
    card(ex, ey, cw2, row_h, "EBENÉZER · DEUS RESPONDEU", "", "", [
        ("O pedido que foi respondido", 2), ("Como Deus respondeu", 2), ("Data da resposta", 1)], dark_verse=True)
    check_overflow(f"situacao {idx}")
    footer()

# 13 — FICHAS LIVRES
page()
kicker("Kit de Fichas · Fichas livres")
title("As fichas da sua batalha")
para("As 10 situações cobrem o mapa, mas a sua guerra atual tem nome próprio. Use estas fichas livres: escolha o versículo de guerra (a apostila e a Bíblia te ajudam), escreva-o na ficha e pregue. **Uma situação nova = uma ficha nova.**")
gy = pdf.y + 2
gh = 284 - gy
row_h = (gh - 2 * 5) / 3
cw2 = (CW - 8) / 2
for i in range(5):
    r, c = divmod(i, 2)
    card(MX + c * (cw2 + 8), gy + r * (row_h + 5), cw2, row_h, f"FICHA LIVRE · {i + 1}", "", "", F_PEDIDO)
ex, ey = MX + cw2 + 8, gy + 2 * (row_h + 5)
card(ex, ey, cw2, row_h, "EBENÉZER · DEUS RESPONDEU", "", "", [
    ("O pedido que foi respondido", 2), ("Como Deus respondeu", 2), ("Data da resposta", 1)], dark_verse=True)
check_overflow("livres")
footer()

# 14 — CONTRACAPA
page(dark=True)
pdf.y = 70
kicker("Sobre este material", dark=True)
title("Kit de Fichas de Oração", dark=True, size=27)
para("Material complementar do guia *Quarto de Guerra* — Fichas por situação pra imprimir, preencher e pregar no mural.", dark=True, size=12)
pdf.y += 8
para("Material original, inspirado no tema do filme War Room (2015), que recomendamos como assistida. Nenhuma cena, imagem, personagem ou diálogo do filme é reproduzido aqui. Texto e ilustrações originais. Bíblia citada por referência em traduções de domínio público. Licença de uso pessoal: **imprima quantas cópias quiser para a sua casa e caderno** — mas não revenda nem repasse o arquivo. Se este kit te ajudar, presenteie quem você ama com a própria cópia dele.", dark=True, size=9.5, color=MUT)
footer(dark=True)

pdf.output("Kit-Fichas-de-Orcacao.pdf")
print("Kit gerado. Páginas:", pdf.pages_count if hasattr(pdf, "pages_count") else pdf.page)
print("Overflows:", OVERFLOW if OVERFLOW else "nenhum")
