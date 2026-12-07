# -*- coding: utf-8 -*-
"""Gerador da apostila 'Quarto de Guerra — Guia dos 3 Pilares' (fpdf2)."""
from fpdf import FPDF
from PIL import Image

W, H = 210, 297
MX = 15  # margem lateral
CW = W - 2 * MX  # largura útil (180mm)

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

def big_num(n):
    pdf.set_x(MX)
    pdf.set_font("Serif", "", 46)
    pdf.set_text_color(*(GOLD))
    pdf.set_text_color(*(201, 162, 39))
    pdf.multi_cell(20, 18, str(n))
    pdf.y += 0

def lesson_head(n, text):
    pdf.set_x(MX)
    pdf.set_font("Serif", "", 36)
    pdf.set_text_color(*GOLD)
    pdf.multi_cell(16, 14, str(n))
    pdf.set_xy(MX + 16, pdf.y - 12)
    pdf.set_font("Serif", "B", 19)
    pdf.set_text_color(*NAVY)
    pdf.multi_cell(CW - 16, 8, text)
    pdf.y += 4

def para(text, size=11, dark=False, gap=2.5, w=CW, x=MX, fam="Sans", sty="", lh=5.4, color=None):
    pdf.set_xy(x, pdf.y + gap)
    pdf.set_font(fam, sty, size)
    pdf.set_text_color(*(color if color else (BODYD if dark else BODY)))
    pdf.multi_cell(w, lh, text, markdown=True)
    pdf.y += gap

def verse_box(text, ref, dark=False, w=CW):
    h_line = 5.6
    pad = 5
    l1 = _lines(text, w - 2 * 7 - 4, h_line, "Serif", "", 11)
    l2 = _lines(ref.upper(), w - 2 * 7 - 4, 4.6, "Sans", "B", 8.5, spacing=1.6)
    bh = pad + len(l1) * h_line + 2.5 + len(l2) * 4.6 + pad
    y0 = pdf.y + 3
    pdf.set_fill_color(*(NAVY2 if dark else CREAM))
    pdf.set_draw_color(*GOLD)
    pdf.rect(MX, y0, w, bh, "DF")
    pdf.set_fill_color(*GOLD)
    pdf.rect(MX, y0, 3.5, bh, "F")
    pdf.set_xy(MX + 11, y0 + pad - 1)
    pdf.set_font("Serif", "", 11)
    pdf.set_text_color(*(BODYD if dark else NAVY))
    pdf.multi_cell(w - 18 - 4, h_line, text)
    pdf.set_xy(MX + 11, y0 + pad + len(l1) * h_line + 2)
    pdf.set_font("Sans", "B", 8.5)
    pdf.set_char_spacing(1.6)
    pdf.set_text_color(*GOLDL if dark else GOLD)
    pdf.multi_cell(w - 18 - 4, 4.6, ref.upper())
    pdf.set_char_spacing(0)
    pdf.y = y0 + bh + 1

def infobox(t, body, dark=False, w=CW, border=True, lines=0):
    h_line = 5.2
    pad = 5
    l1 = _lines(t.upper(), w - 12, 4.6, "Sans", "B", 9, spacing=1.4)
    l2 = _lines(body, w - 12, h_line, "Sans", "", 10.5)
    bh = pad + len(l1) * 4.6 + 2.5 + len(l2) * h_line + pad + (lines * 8 if lines else 0)
    y0 = pdf.y + 3
    pdf.set_fill_color(*(NAVY2 if dark else WHITE))
    if border:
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
    if lines:
        pdf.set_draw_color(207, 196, 168)
        ly = y0 + pad + len(l1) * 4.6 + 2.5 + len(l2) * h_line + 3
        for _ in range(lines):
            ly += 8
            pdf.line(MX + 6, ly, MX + w - 6, ly)
    pdf.y = y0 + bh + 1

def bullets(items, dark=False):
    pdf.set_x(MX)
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

def step(n, t, body, dark=False):
    y0 = pdf.y + 2
    pdf.set_fill_color(*GOLD)
    pdf.set_text_color(*WHITE)
    pdf.set_font("Sans", "B", 13)
    pdf.ellipse(MX, y0, 10.5, 10.5, "F")
    pdf.set_xy(MX, y0 + 2.1)
    pdf.cell(10.5, 6.5, str(n), align="C")
    pdf.set_xy(MX + 14, y0)
    pdf.set_font("Serif", "B", 14)
    pdf.set_text_color(*(BODYD if dark else NAVY))
    pdf.multi_cell(CW - 14, 7, t)
    pdf.set_xy(MX + 14, pdf.y + 1)
    pdf.set_font("Sans", "", 10.5)
    pdf.set_text_color(*(BODYD if dark else BODY))
    pdf.multi_cell(CW - 14, 5.2, body, markdown=True)
    pdf.y += 4

def toc_row(num, t, d):
    y0 = pdf.y + 3
    pdf.set_font("Serif", "", 27)
    pdf.set_text_color(*GOLD)
    pdf.set_xy(MX, y0)
    pdf.cell(16, 12, num)
    pdf.set_xy(MX + 17, y0)
    pdf.set_font("Serif", "B", 15)
    pdf.set_text_color(*NAVY)
    pdf.multi_cell(CW - 17, 7.5, t)
    pdf.set_xy(MX + 17, pdf.y + 0.5)
    pdf.set_font("Sans", "", 10)
    pdf.set_text_color(*GRAY)
    pdf.multi_cell(CW - 17, 5.1, d)
    pdf.set_draw_color(*BORD)
    pdf.line(MX, pdf.y + 2.5, W - MX, pdf.y + 2.5)
    pdf.y += 4

def checklist(t, items, cream_bg=False):
    l = _lines("x", CW - 12, 6.2, "Sans", "", 10.5)
    bh = 5 + 4.6 + 2 + len(items) * 6.2 + 5
    y0 = pdf.y + 3
    pdf.set_fill_color(*(CREAM if cream_bg else WHITE))
    pdf.set_draw_color(*BORD)
    pdf.rect(MX, y0, CW, bh, "DF")
    pdf.set_xy(MX + 6, y0 + 4)
    pdf.set_font("Sans", "B", 9)
    pdf.set_char_spacing(1.4)
    pdf.set_text_color(*GOLD)
    pdf.multi_cell(CW - 12, 4.6, t.upper())
    pdf.set_char_spacing(0)
    pdf.set_xy(MX + 6, y0 + 4 + 4.6 + 2)
    pdf.set_font("Sans", "", 10.5)
    pdf.set_text_color(*BODY)
    for it in items:
        pdf.set_x(MX + 6)
        pdf.multi_cell(CW - 12, 6.2, it, markdown=True)
    pdf.y = y0 + bh + 1

def week_notes():
    bh = 5 + 4.6 + 3 + 3 * 8.5 + 4
    y0 = pdf.y + 3
    pdf.set_fill_color(*WHITE)
    pdf.set_draw_color(*BORD)
    pdf.rect(MX, y0, CW, bh, "DF")
    pdf.set_xy(MX + 6, y0 + 4)
    pdf.set_font("Sans", "B", 9)
    pdf.set_char_spacing(1.4)
    pdf.set_text_color(*GOLD)
    pdf.multi_cell(CW - 12, 4.6, "MINHAS ANOTAÇÕES DA SEMANA")
    pdf.set_char_spacing(0)
    pdf.set_draw_color(207, 196, 168)
    ly = y0 + 4 + 4.6 + 3
    for _ in range(3):
        ly += 8.5
        pdf.line(MX + 6, ly, W - MX - 6, ly)
    pdf.y = y0 + bh + 1

def mini_ficha(x, w, y0, title, fields):
    y_save = pdf.y
    h_line = 4.9
    pad = 4
    total = pad + 8 + pad
    heights = []
    for lab, cont in fields:
        if cont == "":
            heights.append((lab, cont, None, 4.2 + 7.5))
        else:
            ll = _lines(cont, w - 12, h_line, "Serif", "", 9.5)
            heights.append((lab, cont, ll, 4.2 + len(ll) * h_line + 2))
        total += heights[-1][3]
    pdf.set_draw_color(*GOLD)
    pdf.set_line_width(0.6)
    pdf.rect(x, y0, w, total, "D")
    pdf.set_line_width(0.2)
    pdf.set_fill_color(*GOLD)
    pdf.rect(x, y0, w, 8, "F")
    pdf.set_xy(x, y0 + 1.6)
    pdf.set_font("Sans", "B", 8.5)
    pdf.set_char_spacing(1)
    pdf.set_text_color(*WHITE)
    pdf.cell(w, 5, title, align="C")
    pdf.set_char_spacing(0)
    yy = y0 + 8 + pad
    for lab, cont, ll, hh in heights:
        pdf.set_xy(x + 6, yy)
        pdf.set_font("Sans", "B", 7.5)
        pdf.set_char_spacing(1)
        pdf.set_text_color(*TERRA)
        pdf.multi_cell(w - 12, 4.2, lab.upper())
        pdf.set_char_spacing(0)
        if cont == "":
            pdf.set_draw_color(207, 196, 168)
            pdf.line(x + 6, yy + 4.2 + 6, x + w - 6, yy + 4.2 + 6)
        else:
            pdf.set_xy(x + 6, yy + 4.2)
            pdf.set_font("Serif", "", 9.5)
            pdf.set_text_color(*INK)
            pdf.multi_cell(w - 12, h_line, cont, markdown=True)
        yy += hh
    pdf.y = y_save
    return total

def day_row(n, t, v, d):
    y0 = pdf.y + 1
    pdf.set_font("Serif", "", 15)
    pdf.set_text_color(*GOLD)
    pdf.set_xy(MX, y0)
    pdf.cell(10, 6, str(n))
    x = MX + 11
    pdf.set_xy(x, y0)
    pdf.set_font("Sans", "B", 11)
    pdf.set_text_color(*NAVY)
    pdf.multi_cell(CW - 11, 5.4, t)
    pdf.set_x(x)
    pdf.set_font("Serif", "", 9.5)
    pdf.set_text_color(*GDARK)
    pdf.multi_cell(CW - 11, 4.8, v, markdown=True)
    pdf.set_x(x)
    pdf.set_font("Sans", "", 9.5)
    pdf.set_text_color(*BODY)
    pdf.multi_cell(CW - 11, 4.8, d)
    pdf.set_draw_color(*BORD)
    pdf.set_dash_pattern(dash=0.8, gap=1.2)
    pdf.line(MX, pdf.y + 2, W - MX, pdf.y + 2)
    pdf.set_dash_pattern()
    pdf.y += 3.5

def ficha_field(label, height=7):
    pdf.set_x(MX + 7)
    pdf.set_font("Sans", "B", 8.5)
    pdf.set_char_spacing(1.2)
    pdf.set_text_color(*TERRA)
    pdf.multi_cell(CW - 14, 4.4, label.upper())
    pdf.set_char_spacing(0)
    pdf.set_draw_color(207, 196, 168)
    pdf.line(MX + 7, pdf.y + height - 1.5, W - MX - 7, pdf.y + height - 1.5)
    pdf.y += height

def footer(dark=False):
    pdf.set_font("Sans", "", 7.5)
    pdf.set_char_spacing(1.8)
    pdf.set_text_color(*(MUT if dark else (154, 145, 130)))
    pdf.set_xy(MX, 288)
    pdf.cell(CW, 4, "QUARTO DE GUERRA  ·  GUIA DOS 3 PILARES", align="C")
    pdf.set_char_spacing(0)

def img_w(path, w):
    im = Image.open(path)
    return w * im.size[1] / im.size[0]

def check_overflow(tag):
    if pdf.y > 284:
        OVERFLOW.append((tag, round(pdf.y, 1)))

# ================= PÁGINAS =================

# 1 — CAPA
page()
pdf.image("imagens/opt/capa.jpg", 0, 0, w=W, h=H)

# 2 — BOAS-VINDAS
page()
kicker("Antes de tudo")
title("Bem-vindo(a) ao seu quartel-general")
para("Existe uma batalha que ninguém ensina a lutar: a batalha pelo que a gente mais ama. Família, casamento, filhos, fé. A maioria das pessoas luta essa batalha no grito, na correria, no cansaço — e perde não por falta de força, mas por falta de **lugar, método e constância**.")
para("Esta apostila existe pra mudar isso. Ela reúne, num só lugar, três coisas: **a história** de uma mulher que descobriu um jeito diferente de lutar (contada pelo filme *Quarto de Guerra*), **as 7 lições** que essa história ensina (cada uma ancorada na Bíblia) e **o método** prático pra você montar o seu próprio quarto de guerra e sustentar 21 dias de oração guiada.")
verse_box("Tu, quando orares, entra no teu aposento e, fechando a tua porta, orarás a teu Pai que está em secreto; e teu Pai, que vê em secreto, te recompensará.", "Mateus 6:6")
pdf.y += 4
pdf.set_x(MX)
pdf.set_font("Serif", "B", 13)
pdf.set_text_color(*NAVY)
pdf.multi_cell(CW, 6.5, "Como usar esta apostila")
pdf.y += 2
bullets([
    "**Pilar 1 — A História:** leia como quem revisita o filme com novos olhos. Se ainda não assistiu, a história funciona por si só (e ao final recomendamos a assistida).",
    "**Pilar 2 — As Lições:** uma por vez. Cada lição tem um versículo, uma explicação e uma aplicação. Anote suas respostas.",
    "**Pilar 3 — O Método:** execute. Não adianta só ler: o valor tá em montar o cantinho e começar o Plano dos 21 Dias.",
])
infobox("Transparência", "Este material é **inspirado** no filme *Quarto de Guerra* (War Room, 2015), que recomendamos assistir. Não reproduzimos cenas, imagens nem diálogos do filme: toda a história aqui é contada com nossas palavras, e todas as ilustrações são originais. O que ensinamos é a prática bíblica do \"quarto secreto\" de oração — muito anterior a qualquer filme.")
check_overflow("boas-vindas")
footer()

# 3 — SUMÁRIO
page(cream=True)
kicker("Sumário")
title("O caminho dos 3 pilares")
toc_row("1", "A História", "O filme contado em 7 cenas com nossas palavras: a guerra de uma família e a descoberta que mudou tudo — do casamento em ruínas à restauração.")
toc_row("2", "As 7 Lições", "Os princípios que a história ensina, cada um ancorado em versículo: o inimigo certo, o lugar secreto, lutar pela família, o mural das vitórias, constância, a Palavra e o testemunho.")
toc_row("3", "O Método", "Os 5 passos pra montar seu quarto de guerra, o modelo de ficha de oração e o Plano guiado dos 21 Dias — tema, versículo e desafio pra cada dia.")
infobox("Uma promessa honesta", "Este guia não promete milagre instantâneo nem fórmula mágica. Promete **estrutura**: um lugar, um método e 21 dias de direção. O encontro com Deus é trabalho dEle — a sua parte é aparecer, todos os dias, no secreto.")
check_overflow("sumário")
footer()

# 4 — DIVIDER PILAR 1
page(dark=True)
kicker("Pilar 1", dark=True)
pdf.set_x(MX)
pdf.set_font("Serif", "B", 32)
pdf.set_text_color(*BODYD)
pdf.multi_cell(CW, 14, "A História")
pdf.y += 3
para("Sete cenas que contam a guerra de uma família — e a mulher que aprendeu a lutá-la do jeito certo.", size=12, dark=True, color=GOLDL)
pdf.y += 8
pdf.set_x(MX)
pdf.set_font("Serif", "", 17)
pdf.set_text_color(*GOLDL)
pdf.multi_cell(CW, 9, "A luta real começa onde ninguém vê.", align="C")
pdf.set_x(MX)
pdf.set_font("Sans", "B", 9)
pdf.set_char_spacing(2)
pdf.set_text_color(*MUT)
pdf.multi_cell(CW, 5, "MATEUS 6:6", align="C")
pdf.set_char_spacing(0)
ih = img_w("imagens/opt/div-historia.jpg", W)
pdf.image("imagens/opt/div-historia.jpg", 0, H - ih, w=W)
footer(dark=True)

# 5-11 — CENAS
cenas = [
    (1, "O casamento que parece bom por fora", [
        "Elizabeth tem a vida que muita gente quer: carreira de sucesso, casa bonita, uma filha de dez anos, marido que fatura muito. Por fora, tudo brilha. Por dentro, o casamento é um campo de batalha silencioso — discussões que se repetem, um marido sempre viajando, uma filha que aprendeu a se esconder no meio do barulho.",
        "Ela é cristã, e é isso que torna a cena tão real: gente de fé também vive guerras. Ir à igreja não cancela a distância que cresceu entre ela e o Tony. E o cansaço de Elizabeth já virou raiva — daquelas que a gente guarda, ensaia na cabeça e volta a guardar.",
    ], None, ("O que está por trás dessa cena", "A guerra de Elizabeth não começou com um grande evento. Começou com pequenas coisas deixadas de lado — conversas que não aconteceram, agradecimentos que viraram cobranças. É assim na vida real: **ninguém acorda um dia num casamento destruído; destrói-se de meia em meia hora, por anos**."),
        ("Marcos 3:25", "Cada casa dividida contra si mesma não pode manter-se de pé."),
        ("Pra você, agora", "Qual é a \"guerra silenciosa\" da sua casa hoje? Nomeie em uma frase, sem culpa e sem drama — só nomeie. Quem não nomeia a batalha, luta às cegas.", 2)),
    (2, "A senhora que não queria vender a casa", [
        "Elizabeth é corretora de imóveis. Um dia entra na sua vida uma cliente especial: a Srta. Clara, uma senhora de idade, direta, cheia de vida, que precisa vender a própria casa. Durante o processo, a fachada profissional de Elizabeth vai caindo — e Clara percebe o que quase ninguém percebeu: por trás da mulher bem-sucedida existe alguém **exausta de lutar sozinha**.",
        "Clara vê em Elizabeth a si mesma, quarenta anos antes — inclusive os erros que ela cometeu e pagou caro. E faz a pergunta que muda a história inteira: não \"como está seu trabalho?\", mas algo muito mais profundo: **como está o seu coração?** Elizabeth se abre. E pela primeira vez desabafa sobre o marido — quase com ódio.",
    ], None, ("O que está por trás dessa cena", "Deus quase sempre usa **pessoas** pra nos entregar os ponteiros que precisamos. Clara não é uma gênia: é uma mulher que passou pela mesma guerra e aprendeu. Por isso ela reconhece os sintomas na hora. Ninguém sobrevive a batalhas grandes sem mentores — e mentor não é quem tem técnica, é quem **já venceu a luta que você tá travando**."),
        (None, None),
        ("Pra você, agora", "Quem, na sua vida, já venceu a guerra que você tá travando hoje (casamento, fé, criação de filhos)? Se ninguém vier à mente, essa é a sua primeira missão espiritual: pedir a Deus uma \"Clara\".", 2)),
    (3, "O diagnóstico: o inimigo não é quem você pensa", [
        "Na conversa decisiva, Elizabeth despeja tudo: o que o Tony faz, o que o Tony deixa de fazer, o que o Tony merecia receber. Clara escuta com paciência — e então interrompe com a frase que quebra o filme ao meio, na melhor tradição da sabedoria bíblica:",
    ], ("O inimigo não é o seu marido. O inimigo vem para roubar, matar e destruir — roubar a sua alegria, matar a sua fé, destruir a sua família. É hora de lutar, Elizabeth.", "a tese de Clara — o eco de João 10:10"),
        None,
        ("Efésios 6:12", "A nossa luta não é contra a carne e o sangue, e sim contra os principados e potestades... contra as forças espirituais do mal."),
        ("O que está por trás dessa cena", "Nós lutamos contra quem nos irrita. A Bíblia mostra que por trás das pessoas existem forças — e que a batalha real não é \"carne e sangue\". Quando você muda o alvo, muda a arma: gritos e cobranças não servem pra essa guerra; servem oração, Palavra e perseverança.")),
    (4, "O armário virou altar", [
        "Clara então mostra a Elizabeth o que há de mais valioso na sua casa — e não é nada que pareça valioso. É um **armário**. Um closet simples, esvaziado de roupas e cheio de propósito: versículos pregados na parede, anotações de orações, anos de luta registrados ali dentro. O \"quarto de guerra\".",
        "Ali, Clara explica a base de tudo — a própria palavra de Jesus:",
    ], ("Tu, quando orares, entra no teu aposento e, fechando a tua porta, orarás a teu Pai que está em secreto; e teu Pai, que vê em secreto, te recompensará.", "Mateus 6:6"),
        ("O que está por trás dessa cena", "O poder nunca esteve no armário. O armário é só um **compromisso físico com uma decisão espiritual**: \"esse assunto tem lugar, horário e prioridade na minha vida\". Qualquer canto serve. O que precisa mudar não é a decoração — é a postura."),
        (None, None), None),
    (5, "A batalha no secreto", [
        "Aqui está o trecho mais honesto do filme — e o que quase ninguém conta sobre vida de oração: **nos primeiros dias, nada muda por fora**. A casa continua a mesma. O Tony continua o mesmo. E Elizabeth ora sem sinais de resposta, com a fé sustentada só pela Palavra pregada na parede e pela constância do compromisso.",
        "O que muda primeiro é ela: a ira vai saindo, o olhar sobre o marido vai mudando, as palavras na casa vão pesando menos. Só depois — muito depois — o exterior começa a acompanhar o interior. E há uma cena simbólica forte: quando o mal volta a rondar a casa, Elizabeth não briga; ela **vai pro secreto e luta ali**, com versículos na mão como quem segura uma espada.",
    ], ("Resisti, porém, ao diabo, e ele fugirá de vós.", "Tiago 4:7"),
        ("O que está por trás dessa cena", "Oração não é maquininha de pedidos; é **batalha de tempo real**. Todo jardineiro rega por semanas antes de ver broto nenhum — e ninguém acha que a rega \"não funcionou\". Quem desiste no dia 4 nunca verá o dia 40. É a lição mais cara do filme, e a mais negligenciada."),
        (None, None), None),
    (6, "A queda e a graça", [
        "Enquanto Elizabeth luta no secreto, o Tony despenca por terra: uma escolha desonesta no trabalho é descoberta, e ele perde o emprego, a reputação e o orgulho — de uma vez. O homem que brilhava por fora se vê exposto, envergonhado e sem controle de nada.",
        "E aí vem a cena que parte os corações: ele espera a vingança de Elizabeth — a cobrança, o \"eu avisei\", a humilhação de volta. O que recebe é **graça**: ela o perdoa, fica ao lado dele e luta com ele, não contra ele. É a primeira vez que ele experimenta de perto o amor que Elizabeth vinha praticando no secreto. E essa graça é o que o desarma — mais que qualquer sermão.",
    ], ("Sobre tudo isto: revesti-vos de amor, que é o vínculo da perfeição.", "Colossenses 3:14"),
        ("O que está por trás dessa cena", "Quem ora por alguém começa a amar esse alguém de verdade — é impossível passar meses no secreto por uma pessoa e continuar odiando ela. A oração não mudou o Tony primeiro; **mudou os olhos de Elizabeth primeiro**. E olhos mudados viram mãos de graça, e mãos de graça derretem o que anos de briga não derreteram."),
        (None, None), None),
    (7, "A vitória que começou no secreto", [
        "O final do filme é de restauração: Tony confessa, se converte de verdade — não o religioso de fachada, mas o homem quebrantado que encontra Deus no chão da sua queda —, a família se reencontra, e a última cena mostra a casa inteira orando junta. A mesma casa que era um campo de batalha virou lugar de adoração.",
        "E tem um detalhe que os olhos apressados perdem: a vitória \"aconteceu\" na cena final, mas **foi ganha meses antes, num armário, a portas fechadas, sem ninguém aplaudindo**. O secreto definiu o resultado do público. É assim na vida real — e é por isso que esta apostila te leva pro seu secreto.",
    ], ("Teu Pai, que vê em secreto, te recompensará.", "Mateus 6:6 — a parte que sustenta tudo"),
        ("O fecho da história", "Sete cenas, uma linha só: **a guerra real da sua família não se vence no sofá da discussão — se vence no lugar secreto da oração**. Elizabeth não ganhou por ser mais forte; ganhou por lutar no lugar certo, com a arma certa, na companhia certa. O resto da apostila é exatamente isso, desdobrado pra sua vida."),
        (None, None), None),
]
for n, t, paras, quote, backbox, vr, aplic in cenas:
    page()
    kicker("Pilar 1 · A História")
    big_num(n)
    pdf.y += 12
    title(t, size=20)
    for p in paras:
        para(p)
    if quote:
        verse_box(quote[0], quote[1])
    if vr and vr[0]:
        verse_box(vr[1], vr[0])
    if backbox:
        infobox(backbox[0], backbox[1])
    if aplic:
        infobox(aplic[0], aplic[1], lines=aplic[2] if len(aplic) > 2 else 0)
    check_overflow(f"cena {n}")
    footer()

# 12 — DIVIDER PILAR 2
page(dark=True)
kicker("Pilar 2", dark=True)
pdf.set_x(MX)
pdf.set_font("Serif", "B", 32)
pdf.set_text_color(*BODYD)
pdf.multi_cell(CW, 14, "As 7 Lições")
pdf.y += 3
para("Os princípios que a história ensina — cada um ancorado na Palavra, cada um com um passo de aplicação.", size=12, dark=True, color=GOLDL)
pdf.y += 8
pdf.set_x(MX)
pdf.set_font("Serif", "", 17)
pdf.set_text_color(*GOLDL)
pdf.multi_cell(CW, 9, "A Palavra pregada na parede é a espada na mão.", align="C")
pdf.set_x(MX)
pdf.set_font("Sans", "B", 9)
pdf.set_char_spacing(2)
pdf.set_text_color(*MUT)
pdf.multi_cell(CW, 5, "EFÉSIOS 6:17", align="C")
pdf.set_char_spacing(0)
ih = img_w("imagens/opt/div-licoes.jpg", W)
pdf.image("imagens/opt/div-licoes.jpg", 0, H - ih, w=W)
footer(dark=True)

# 13-19 — LIÇÕES
licoes = [
    (1, "Identifique o inimigo certo", [
        "A maior tática do mal não é vencer você — é **fazer você lutar contra a pessoa errada**. Se você passa anos brigando com o cônjuge, o filho, a mãe, você gasta suas munições num alvo de mentira enquanto o inimigo verdadeiro nem é tocado. Elizabeth descobriu que o Tony não era a guerra; era o território disputado.",
    ], ("A nossa luta não é contra a carne e o sangue, e sim contra os principados e potestades... contra as forças espirituais do mal nas regiões celestes.", "Efésios 6:12"),
        ("Como aplicar", "Na próxima briga, pare uma vez e pergunte: \"quem é o inimigo REAL aqui?\" — e ore pela pessoa com quem você ia brigar. Não é psicologia: é transferência de teatro de guerra. Você não para de enfrentar problemas; passa a enfrentá-los no plano certo, com a arma certa.", 2)),
    (2, "O secreto é o quartel-general", [
        "Todo exército sério tem um quartel-general: o lugar de onde saem as ordens, onde se traça a estratégia, onde ninguém entra. A sua vida de oração precisa do equivalente. Não é superstição nem decoração — é **uma resposta física à palavra de Jesus**: \"entra no teu aposento, fecha a porta\" (Mateus 6:6).",
        "O lugar importa menos do que a consistência: pode ser um armário, um canto com uma cadeira, a mesa da manhã antes de todos acordarem. O que define o quartel-general é o contrato: **esse lugar significa \"aqui eu luto\"**. Toda vez que você se sentar ali, seu cérebro inteiro já sabe o que acontece naquele espaço.",
    ], ("Mas tu, quando orares, entra no teu aposento e, fechando a tua porta, orarás a teu Pai que está em secreto.", "Mateus 6:6"),
        ("Como aplicar", "Escolha o lugar antes de precisar dele. Guerreiro que escolhe o terreno na hora da batalha já perdeu. O Pilar 3 te leva pela mão nessa montagem.")),
    (3, "Lute PELA sua família, não contra ela", [
        "A inversão central do filme: Elizabeth muda de **promotora** do erro do marido pra **advogada de defesa** dele no tribunal da oração. Lutar contra é fácil — qualquer um grita, cobra, aponta. Lutar por exige o que só se aprende no secreto: ver a pessoa como terreno a ser resgatado, não como rival a ser vencido.",
        "Repare na declaração de Josué: \"eu e a minha casa serviremos ao Senhor\" — feita quando cada um ao redor escolhia seus próprios deuses. Declarar guerra pela casa é uma decisão que se toma **só**, muitas vezes antes de qualquer sinal de mudança nos outros.",
    ], ("Eu e a minha casa serviremos ao Senhor.", "Josué 24:15"),
        ("Como aplicar", "Pra cada pessoa da sua casa, troque uma cobrança por uma oração esta semana. Se a bronca vier, use como campainha: bronca tocou → horário de orar por essa pessoa. Em 21 dias isso reprograma o clima de uma casa inteira.")),
    (4, "Construa o mural das vitórias", [
        "Clara tem duas paredes valiosas: o quarto de guerra (onde luta) e o **mural das memórias** (onde registra o que Deus já fez). Na Bíblia, Samuel fez o mesmo com uma pedra: chamou de **Ebenézer** — \"até aqui nos ajudou o Senhor\" — pra que toda vez que olhasse, lembrasse. Memória é arma: o que está registrado não pode ser roubado pelo desânimo.",
    ], ("Então Samuel tomou uma pedra... e chamou o seu nome Ebenézer, dizendo: Até aqui nos ajudou o Senhor.", "1 Samuel 7:12"),
        ("Como aplicar", "Sua versão é o mural de fichas: cada pedido que Deus respondeu ganha uma ficha marcada com a data da resposta. No dia em que a fé estiver seca — e virá —, você luta de novo **com o mural na frente**: o inimigo aponta pra batalha de hoje; o mural aponta pra todas as que já foram ganhas.")),
    (5, "Constância vence emoção", [
        "O segredo silencioso de Clara: ela não ora quando *sente vontade* — ora porque é seu costume. E é o mesmo padrão do Daniel, que mesmo sob lei que proibia orar a Deus, **continuou fazendo o que sempre fez**: três vezes ao dia, de joelhos. Emoção sobe e desce; constância constrói fortaleza.",
        "Repare no final do versículo: *como fazia antes*. A força de Daniel não estava no fervor daquele dia — estava na rotina que ele não quebrou nem quando quebrar seria mais confortável. Quem espera \"sentir vontade\" orará duas vezes por semana. Quem tem horário, orará 365.",
    ], ("Três vezes ao dia, ele se punha de joelhos, e orava, e confessava diante do seu Deus, como fazia antes.", "Daniel 6:10"),
        ("Como aplicar", "Trate o horário de oração como um compromisso inegociável — não \"se der\", mas \"se não der, eu corto outra coisa\". 15 minutos fixos valem mais que 2 horas de inspiração semanal. O Plano dos 21 Dias (Pilar 3) existe exatamente pra instalar esse músculo.")),
    (6, "A Palavra é a sua espada", [
        "Na cena em que a batalha aperta, Elizabeth não ora com frases vagas — ela **declara versículos**, com as folhas pregadas na parede diante dos seus olhos. Não é poética desnecessária: é a arma que Paulo descreveu. De todo o armamento espiritual, só um item é descrito como arma de ataque.",
        "Por que espada funciona: medo e mentira atacam com frases — \"sua família vai se desfazer\", \"nada vai mudar\", \"você não dá conta\". Uma frase só se vence com outra frase. Por isso a parede do seu quarto de guerra precisa estar **escrita**, não \"na cabeça\": no dia do ataque, a cabeça é o primeiro lugar que trava.",
    ], ("Tome sobretudo o escudo da fé... e a espada do Espírito, que é a palavra de Deus.", "Efésios 6:16-17"),
        ("Como aplicar", "Escolha 3 versículos de guerra pra sua estação atual (o Plano dos 21 Dias entrega um por dia). Pregue-os, escreva-os, decore o primeiro de cada — e, na hora da luta, declare-os em voz alta. Voz alta não é teatro: é o espírito de quem não sussurra diante de um inimigo.")),
    (7, "Testemunho multiplica a vitória", [
        "Toda a história de Elizabeth chega a você porque alguém contou. É o padrão do Salmo 66: \"vinde, ouvi... e eu contarei o que ele tem feito à minha alma\". Testemunho não é vaidade: é **arquivar a vitória no lugar onde ela fortalece outros soldados**. O que você narra, multiplica.",
        "E há uma razão de guerra: o acusador vive narrando suas derrotas em voz alta. Cada testemunho narrado em voz alta contraprograma a estação — a Bíblia diz que os vencedores vencem \"pela palavra do seu testemunho\" (Apocalipse 12:11).",
    ], ("Vinde, ouvi, todos os que temem a Deus, e eu vos contarei o que ele tem feito à minha alma.", "Salmo 66:16"),
        ("Como aplicar", "No seu mural, além das fichas de pedido, crie a seção \"respondidos\". E conte a uma pessoa — só uma, essa semana — algo que Deus já fez por você. É treino de voz: quem narra pequenas vitórias ganha coragem pra narrar as grandes.", 2)),
]
for n, t, paras, vr, aplic in licoes:
    page()
    kicker("Pilar 2 · As 7 Lições")
    lesson_head(n, t)
    for p in paras:
        para(p)
    verse_box(vr[1], vr[0])
    infobox(aplic[0], aplic[1], lines=aplic[2] if len(aplic) > 2 else 0)
    check_overflow(f"licao {n}")
    footer()

# 20 — DIVIDER PILAR 3
page(dark=True)
kicker("Pilar 3", dark=True)
pdf.set_x(MX)
pdf.set_font("Serif", "B", 32)
pdf.set_text_color(*BODYD)
pdf.multi_cell(CW, 14, "O Método")
pdf.y += 3
para("Da emoção ao hábito: os 5 passos da montagem, a ficha de oração e o Plano dos 21 Dias.", size=12, dark=True, color=GOLDL)
pdf.y += 8
pdf.set_x(MX)
pdf.set_font("Serif", "", 17)
pdf.set_text_color(*GOLDL)
pdf.multi_cell(CW, 9, "Teu Pai, que vê em secreto, te recompensará.", align="C")
pdf.set_x(MX)
pdf.set_font("Sans", "B", 9)
pdf.set_char_spacing(2)
pdf.set_text_color(*MUT)
pdf.multi_cell(CW, 5, "MATEUS 6:6", align="C")
pdf.set_char_spacing(0)
ih = img_w("imagens/opt/div-metodo.jpg", W)
pdf.image("imagens/opt/div-metodo.jpg", 0, H - ih, w=W)
footer(dark=True)

# 21 — MÉTODO VISÃO GERAL
page()
kicker("Pilar 3 · O Método")
title("Visão geral: os 5 passos")
para("O método traduz Mateus 6:6 em ações que cabem numa tarde de sábado. Você vai montar um lugar, prepará-lo com significado, instalá-lo na sua rotina e sustentá-lo por 21 dias guiados. Nada aqui exige dinheiro: uma cadeira e uma parede livres já bastam pra começar.")
ih = img_w("imagens/opt/metodo.jpg", 130)
pdf.image("imagens/opt/metodo.jpg", (W - 130) / 2, pdf.y + 4, w=130)
pdf.y += ih + 6
check_overflow("metodo visao")
footer()

# 22 — PASSOS 1-3
page()
kicker("Pilar 3 · O Método")
title("Passos 1 a 3: o lugar, o espaço, o mural")
step(1, "Escolha o lugar", "Procure um canto que ofereça **porta fechável ou simulação dela**: armário, quarto, varanda, o canto da mesa antes do sol nascer. Critérios: 15 minutos sem interrupção, sem TV por perto, espaço pra uma cadeira. Pode ser compartilhado com outra função (seu closet pode voltar a guardar roupa depois de você sair).")
step(2, "Prepare o espaço", "O mínimo: **uma cadeira** (de preferência desconfortável — dormir aqui não é o objetivo) e **uma superfície** (mesinha, banco, caixa). Sobre ela: a Bíblia, um caderno ou as fichas de oração, e uma caneta. Se quiser, uma luzinha quente ou vela elétrica — o ambiente ensina o corpo: \"aqui é guerra, aqui é encontro\".")
step(3, "Monte o mural", "A parede dianteira dos seus olhos vira o painel de guerra: versículos de estação, as fichas de pedido em curso e a seção dos **respondidos** (seu Ebenézer). Detalhes na página seguinte. Comece pequeno: 3 versículos + 3 fichas já são um mural vivo.")
verse_box("Entrai pelas suas portas com louvor... dai graças e bendizei o seu nome.", "Salmo 100:4")
check_overflow("passos 1-3")
footer()

# 23 — MURAL
page(cream=True)
kicker("Pilar 3 · O Método")
title("O mural em detalhe")
ih = img_w("imagens/opt/mural.jpg", 78)
pdf.image("imagens/opt/mural.jpg", MX, pdf.y + 2, w=78)
pdf.set_xy(MX + 84, pdf.y + 2)
pdf.set_font("Sans", "", 10.5)
pdf.set_text_color(*BODY)
pdf.multi_cell(CW - 84, 5.2, "O mural tem três camadas, de cima pra baixo:", markdown=True)
pdf.set_x(MX + 84)
for it in [
    "**Camada de Palavra (topo):** os versículos de guerra da sua estação — troque a cada mês ou a cada 21 dias.",
    "**Camada de Batalha (meio):** as fichas de pedido ativas, uma por situação, com a data em que começaram.",
    "**Camada de Memória (base):** as fichas respondidas, com a data da resposta. É o seu Ebenézer — não retire nunca.",
]:
    pdf.set_x(MX + 84)
    pdf.set_font("Sans", "", 10.5)
    pdf.set_text_color(*GOLD)
    pdf.cell(5, 5.2, "•")
    pdf.set_text_color(*BODY)
    pdf.multi_cell(CW - 84 - 5, 5.2, it, markdown=True)
    pdf.y += 1
pdf.y = max(pdf.y, MX + 2 + ih) + 4
checklist("Checklist do mural", [
    "Parede ou quadro definido",
    "3 versículos escritos e pregados",
    "3 fichas de pedido ativas",
    "Seção \"respondidos\" criada",
    "Uma foto do mural tirada no dia da montagem — você vai querer relembrar o dia 1",
])
check_overflow("mural")
footer()

# 24 — EXEMPLO PRÁTICO (fichas preenchidas)
page()
kicker("Pilar 3 · O Método")
title("Como fica na prática: duas fichas")
para("O mural deixa de ser abstrato quando você vê fichas de verdade. À esquerda, um pedido no meio da batalha. À direita, um pedido que Deus respondeu — a ficha que sustenta os dias secos.")
y0 = pdf.y + 3
hw = (CW - 8) / 2
t1 = mini_ficha(MX, hw, y0, "FICHA · PEDIDO ATIVO", [
    ("Pra quem", "Meu marido, R."),
    ("O pedido", "Que ele encontre um trabalho digno até o fim de março"),
    ("Versículo de guerra", "\"Pela manhã ouvirás a minha voz\" — Salmo 5:3"),
    ("Data do pedido", "05 de janeiro"),
    ("Resposta", "(ainda aguardando — essa ficha fica no meio do mural, bem visível)"),
])
t2 = mini_ficha(MX + hw + 8, hw, y0, "FICHA · RESPONDIDO — EBENÉZER", [
    ("Pra quem", "Minha mãe, C. (saúde)"),
    ("O pedido", "Que a cirurgia saia tudo bem, de primeira"),
    ("Versículo de guerra", "\"Cura-me, Senhor, e serei curado\" — Jeremias 17:14"),
    ("Data do pedido", "10 de fevereiro"),
    ("Como Deus respondeu", "Cirurgia perfeita, alta em 2 dias. **Respondido em 12 de fevereiro.**"),
])
pdf.y = y0 + max(t1, t2) + 2
para("A ficha ativa fica na camada do meio, de frente pros seus olhos. A respondida desce pra base do mural com a data da resposta — e nunca sai de lá. **No dia em que a fé apertar, é a base do mural que ora por você.**")
check_overflow("exemplo fichas")
footer()

# 25 — PASSOS 4-5
page()
kicker("Pilar 3 · O Método")
title("Passos 4 e 5: o horário e a persistência")
step(4, "Reserve o horário", "O quartel-general sem horário é museu. Escolha um horário que só dependa de você — para a maioria, **15 minutos antes da casa acordar** funciona (Salmo 5:3: \"pela manhã ouvirás a minha voz\"). Anote no celular como compromisso com nome de guerra: **\"QUARTEL — 15min\"**. Se a manhã é impossível na sua rotina, o horário noturno depois que todos dormem serve — o que importa é que o relógio, não o humor, convoque você.")
step(5, "Persista (a regra dos 21 dias)", "Hábito não se decide, se instala — e a instalação dói na semana 1. A regra do plano: **faltou um dia? não recomece do zero; emende no dia seguinte**. Dois dias seguidos perdidos é o único cenário grave — nesse caso, ore mesmo que deitado, mas não deixe o mural esfriar. O que sustenta os 21 dias não é disciplina heroica: é a ficha seguinte sempre visível na parede.")
verse_box("Retenhamos firmes a confissão da esperança, sem hesitar, porque aquele que fez a promessa é fiel.", "Hebreus 10:23")
check_overflow("passos 4-5")
footer()

# 25 — FICHA
page()
kicker("Pilar 3 · O Método")
title("A ficha de oração (modelo)")
para("Duas versões pra servir todo mundo: a **completa** (nesta página) e a **minimalista** (página seguinte), pra quem prefere começar simples. Copie no caderno, imprima quantas quiser ou use o Kit de Fichas por situação (se você o adquiriu junto). A regra vale pra as duas: **pedido por escrito, resposta por escrito, data em tudo**.")
fh = 118
y0 = pdf.y + 2
pdf.set_draw_color(*GOLD)
pdf.set_line_width(0.8)
pdf.rect(MX, y0, CW, fh, "D")
pdf.set_line_width(0.2)
pdf.set_xy(MX, y0 + 5)
pdf.set_font("Serif", "B", 14)
pdf.set_text_color(*NAVY)
pdf.cell(CW, 8, "FICHA DE ORAÇÃO", align="C")
pdf.y = y0 + 15
ficha_field("Pra quem / pela situação")
ficha_field("O pedido (seja específico: \"que ele encontre trabalho digno em 30 dias\")", 11)
ficha_field("Versículo de guerra para essa batalha")
ficha_field("Data do pedido")
ficha_field("Como Deus respondeu + data", 11)
pdf.y = y0 + fh + 2
infobox("Por que escrever", "Pedido escrito é contrato de fé: no dia do desânimo, o papel lembra o que a emoção apagou. E resposta escrita é mural: quando Deus responder — e ele responde de modos que às vezes só se reconhecem com a ficha na mão —, a data na folha vira pregação pro seu próprio coração.")
check_overflow("ficha")
footer()

# 26A — FICHA MINIMALISTA
page()
kicker("Pilar 3 · O Método")
title("A versão minimalista")
para("Tem gente que trava com ficha cheia de campo. Se é o seu caso, use este formato enxuto — só o essencial. A regra de ouro continua valendo: **pedido por escrito, resposta por escrito, data em tudo.**")
y0 = pdf.y + 3
hw = (CW - 8) / 2
m1 = mini_ficha(MX, hw, y0, "FICHA RÁPIDA · 1", [
    ("Pra quem / pedido", ""),
    ("Versículo", ""),
    ("Data do pedido", ""),
    ("Resposta + data", ""),
])
m2 = mini_ficha(MX + hw + 8, hw, y0, "FICHA RÁPIDA · 2", [
    ("Pra quem / pedido", ""),
    ("Versículo", ""),
    ("Data do pedido", ""),
    ("Resposta + data", ""),
])
y2 = y0 + max(m1, m2) + 4
m3 = mini_ficha(MX, hw, y2, "FICHA RÁPIDA · 3", [
    ("Pra quem / pedido", ""),
    ("Versículo", ""),
    ("Data do pedido", ""),
    ("Resposta + data", ""),
])
m4 = mini_ficha(MX + hw + 8, hw, y2, "FICHA RÁPIDA · 4", [
    ("Pra quem / pedido", ""),
    ("Versículo", ""),
    ("Data do pedido", ""),
    ("Resposta + data", ""),
])
pdf.y = y2 + max(m3, m4) + 3
para("Copie o modelo no caderno, imprima ou desenhe à mão — o importante é escrever. Quando o ritmo estiver firme, a versão completa (página anterior) guarda mais contexto pra revisão do mural.")
check_overflow("ficha minimal")
footer()

# 27 — 21 DIAS INTRO
page(dark=True)
kicker("Pilar 3 · O Método", dark=True)
title("O Plano dos 21 Dias", dark=True)
para("Três semanas pra instalar o hábito que o filme descreve e a Bíblia ordena. Cada dia tem **tema, versículo e um desafio de 15 minutos**. Não é leitura: é execução — tudo acontece no seu quartel-general, com as fichas na mão.", dark=True)
step("✓", "A regra de ouro do plano", "Fez todos os 21? Excelente — mas não é isso que define vitória. **Faltou um dia e emendou no seguinte? Vitória igual.** O inimigo do plano não é a falha; é a desistência total depois da falha.", dark=True)
step("✓", "O que você vai precisar", "Quartel montado (passos 1–3) · Bíblia · caderno ou fichas · caneta · 15 minutos no horário que você reservou. Simples de propósito: estrutura forte não precisa de enfeite.", dark=True)
check_overflow("21 dias intro")
footer(dark=True)

# 27-29 — DIAS
semanas = [
    ("Plano dos 21 Dias · Semana 1", "Dias 1 a 7 — Fundação", [
        ("1", "O lugar", "\"entra no teu aposento\" — Mateus 6:6", "Desafio: escolha e limpe seu cantinho de guerra. Tire uma foto do dia 1."),
        ("2", "O horário", "\"pela manhã ouvirás a minha voz\" — Salmo 5:3", "Desafio: marque o compromisso no celular (\"QUARTEL — 15min\") e cumpra a primeira sessão."),
        ("3", "O mural", "\"até aqui nos ajudou o Senhor\" — 1 Samuel 7:12", "Desafio: pregue 3 versículos e crie as seções do mural (batalha + respondidos)."),
        ("4", "Louvor antes do pedido", "\"entrai pelas suas portas com louvor\" — Salmo 100:4", "Desafio: os primeiros 3 minutos da sessão são só gratidão e louvor. Pedido só depois."),
        ("5", "A Palavra no mural", "\"a espada do Espírito, que é a palavra de Deus\" — Efésios 6:17", "Desafio: escolha o versículo de guerra da sua batalha principal e pregue-o em destaque."),
        ("6", "Sonda-me", "\"Sonda-me, ó Deus, e conhece o meu coração\" — Salmo 139:23", "Desafio: ore o Salmo 139:23-24 devagar. Anote o que Deus apontar. Confesse, troque."),
        ("7", "Gratidão no papel", "\"não esqueças nenhum de seus benefícios\" — Salmo 103:2", "Desafio: preencha uma ficha só de gratidão com 5 coisas específicas. Sem pedido hoje."),
    ]),
    ("Plano dos 21 Dias · Semana 2", "Dias 8 a 14 — A casa", [
        ("8", "Família pelo nome", "\"eu e a minha casa serviremos ao Senhor\" — Josué 24:15", "Desafio: uma ficha por pessoa da casa. Ore por cada nome, uma coisa específica pra cada. Inclua a família extensa: pais, irmãos, avós."),
        ("9", "Casamento / relacionamento", "\"o cordão de três dobras não se quebra facilmente\" — Eclesiastes 4:12", "Desafio: ore por quem vive com você — 1 bênção, 1 cura, 1 proteção. Se é solteiro(a): ore pela sua futura família ou por um casal próximo."),
        ("10", "Filhos e jovens", "\"todos os teus filhos serão ensinados pelo Senhor\" — Isaías 54:13", "Desafio: ore pelo destino de cada criança/jovem da sua vida. Sem filhos? Ore pelas crianças da sua família, da igreja ou da vizinhança."),
        ("11", "Trabalho e sustento", "\"fazei-o de coração, como ao Senhor\" — Colossenses 3:23", "Desafio: entregue o trabalho do dia ao Senhor antes de começar. Ore por 1 colega difícil."),
        ("12", "Saúde", "\"Cura-me, Senhor, e serei curado\" — Jeremias 17:14", "Desafio: corpo, mente e sono na ficha. Inclua uma ação prática de cuidado com você."),
        ("13", "Troca de ansiedade", "\"em tudo, pela oração... sejam os vossos pedidos conhecidos\" — Filipenses 4:6", "Desafio: liste suas 3 maiores preocupações e transforme cada uma num pedido escrito na ficha."),
        ("14", "Perdão", "\"se perdoardes as ofensas...\" — Mateus 6:14", "Desafio: ore perdão por UMA pessoa específica — mesmo que a emoção não acompanhe ainda."),
    ]),
    ("Plano dos 21 Dias · Semana 3", "Dias 15 a 21 — Batalha e fortaleza", [
        ("15", "Nomeie a luta", "\"nossa luta não é contra a carne e o sangue\" — Efésios 6:12", "Desafio: escreva o nome REAL da guerra da sua casa (não a pessoa — a guerra). Declare o versículo em voz alta."),
        ("16", "Secreto mais profundo", "\"orarás a teu Pai que está em secreto\" — Mateus 6:6", "Desafio: sessão de hoje sem celular, sem música, sem pressa. Só você e o Pai, portas fechadas."),
        ("17", "Intercessão", "\"orai uns pelos outros\" — Tiago 5:16", "Desafio: mande mensagem a 1 pessoa pedindo um pedido pra você orar por ela. Ore na hora."),
        ("18", "Ouvido aberto", "\"Fala, que o teu servo ouve\" — 1 Samuel 3:10", "Desafio: 5 minutos de silêncio após orar. Sem lista. Ouvido aberto, boca quieta. Anote o que perceber."),
        ("19", "Revisão do mural", "\"retenhamos firmes a confissão da esperança\" — Hebreus 10:23", "Desafio: releia todas as fichas desde o dia 1. Marque tudo que já tem resposta — mesmo parcial."),
        ("20", "Testemunho", "\"eu vos contarei o que ele tem feito à minha alma\" — Salmo 66:16", "Desafio: conte a 1 pessoa o que Deus fez nesses 20 dias. Você narrando vitória fortalece outro soldado."),
        ("21", "Consagração", "\"apresenteis os vossos corpos... sacrifício vivo\" — Romanos 12:1", "Desafio: reconsagre o cantinho com a oração da página final. Escreva uma carta pra si mesmo no dia 42."),
    ]),
]
for kick, t, dias in semanas:
    page()
    kicker(kick)
    title(t)
    for n, dt, v, d in dias:
        day_row(n, dt, v, d)
    week_notes()
    check_overflow(t)
    footer()

# 30 — PÁGINA FINAL
page()
kicker("Pilar 3 · O Método")
title("A oração de consagração")
para("Chegou o dia de dedicar o seu cantinho. Faça essa oração em pé, no seu quartel, com as mãos na parede do mural — e depois comece a rotina do dia 21:")
verse_box("Senhor, este canto simples é a minha resposta ao Teu chamado. Aqui eu fecho a porta do mundo e abro a porta do meu coração. Ensina-me a lutar do Teu jeito: não contra quem eu amo, mas por quem eu amo. Que esta parede lembre as Tuas vitórias quando a minha fé apertar. Eu apresento minha casa, minha família, meu casamento, meus filhos, meu trabalho e os meus dias ao Teu cuidado. Que a minha vida de oração não dependa de emoção, mas de compromisso contigo. Aqui está Teu soldado — todos os dias, no secreto, até o fim. Em nome de Jesus, amém.", "Oração de consagração do quartel")
ih = img_w("imagens/opt/final.jpg", CW)
pdf.image("imagens/opt/final.jpg", MX, pdf.y + 3, w=CW)
pdf.y += ih + 6
para("**Recomendação:** assista (ou revise) o filme *Quarto de Guerra* — War Room, 2015 — depois de montar o seu quartel. Você vai ver a história com outros olhos, porque agora ela é sua também.", size=9.5)
check_overflow("final")
footer()

# 31A — E DEPOIS DOS 21 DIAS?
page()
kicker("Pilar 3 · O Método")
title("E depois dos 21 dias?")
para("Os 21 dias não são o fim — são a instalação. Depois que o hábito está no lugar, a vida de oração segue em três velocidades. Escolha a sua (ou faça as três):")
step("1", "Continua o mural", "A guerra continua e o mural cresce: novas fichas, novas estações de versículos a cada mês. Reserve um momento mensal pra revisar a base do mural — as respostas — e agradecer de novo por elas. **O mural maduro é o seu histórico da fidelidade de Deus.**")
step("2", "Monte o plano próprio", "Agora que você sabe construir, crie o seu: escolha 7 temas da sua estação atual (o que Deus tem falado com você), distribua em 21 dias, defina os versículos e siga. **A estrutura que você aprendeu é reutilizável pra sempre.**")
step("3", "Convide alguém", "Você conhece alguém que precisa do próprio quartel? Chame essa pessoa pra montar — ore por ela durante a montagem, presenteie com este guia e acompanhe os primeiros dias. **Testemunho multiplicado é vitória multiplicada** (Apocalipse 12:11).")
verse_box("Orai sem cessar.", "1 Tessalonicenses 5:17 — o próximo passo é seu")
check_overflow("e agora")
footer()

# 32 — CONTRACAPA
page(dark=True)
pdf.y = 70
kicker("Sobre este material", dark=True)
title("Quarto de Guerra\nGuia dos 3 Pilares", dark=True, size=27)
para("História · Lições · Método — um guia ilustrado pra transformar a emoção que você sentiu na sua cadeira de cinema em hábito diário no seu quartel de oração.", dark=True, size=12)
pdf.y += 8
para("Material original, inspirado no tema do filme War Room (2015), que recomendamos como assistida. Nenhuma cena, imagem, personagem ou diálogo do filme é reproduzido aqui. Texto e ilustrações originais. Bíblia citada por referência em traduções de domínio público. Licença de uso pessoal — e um pedido, de soldado pra soldado: se este guia te ajudar, presenteie quem você ama com a própria cópia dele. Cada mural merece começar do começo.", dark=True, size=9.5, color=MUT)
footer(dark=True)

pdf.output("Apostila-Quarto-de-Guerra.pdf")
print("PDF gerado. Páginas:", pdf.pages_count if hasattr(pdf, "pages_count") else pdf.page)
print("Overflows:", OVERFLOW if OVERFLOW else "nenhum")
