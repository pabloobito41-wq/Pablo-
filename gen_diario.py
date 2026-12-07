# -*- coding: utf-8 -*-
"""Gerador do 'Diário de Guerra — 21 Dias' (upsell R$47 — fpdf2)."""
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

def infobox(t, body, dark=False, w=CW, bg=None):
    h_line = 5.2
    pad = 5
    l1 = _lines(t.upper(), w - 12, 4.6, "Sans", "B", 9, spacing=1.4)
    l2 = _lines(body, w - 12, h_line, "Sans", "", 10)
    bh = pad + len(l1) * 4.6 + 2.5 + len(l2) * h_line + pad
    y0 = pdf.y + 3
    pdf.set_fill_color(*(bg if bg else (NAVY2 if dark else WHITE)))
    pdf.set_draw_color(*(NAVY if dark else BORD))
    pdf.rect(MX, y0, w, bh, "DF")
    pdf.set_xy(MX + 6, y0 + pad - 1)
    pdf.set_font("Sans", "B", 9)
    pdf.set_char_spacing(1.4)
    pdf.set_text_color(*(GOLDL if dark else TERRA))
    pdf.multi_cell(w - 12, 4.6, t.upper())
    pdf.set_char_spacing(0)
    pdf.set_xy(MX + 6, y0 + pad + len(l1) * 4.6 + 2)
    pdf.set_font("Sans", "", 10)
    pdf.set_text_color(*(BODYD if dark else BODY))
    pdf.multi_cell(w - 12, h_line, body, markdown=True)
    pdf.y = y0 + bh + 1

def verse_box(text, ref, dark=False, w=CW, size=10.5):
    h_line = 5.3
    pad = 4.5
    l1 = _lines(text, w - 2 * 7 - 4, h_line, "Serif", "", size)
    l2 = _lines(ref.upper(), w - 2 * 7 - 4, 4.4, "Sans", "B", 8, spacing=1.5)
    bh = pad + len(l1) * h_line + 2.2 + len(l2) * 4.4 + pad
    y0 = pdf.y + 3
    pdf.set_fill_color(*(NAVY2 if dark else CREAM))
    pdf.set_draw_color(*GOLD)
    pdf.rect(MX, y0, w, bh, "DF")
    pdf.set_fill_color(*GOLD)
    pdf.rect(MX, y0, 3.5, bh, "F")
    pdf.set_xy(MX + 11, y0 + pad - 1)
    pdf.set_font("Serif", "", size)
    pdf.set_text_color(*(BODYD if dark else NAVY))
    pdf.multi_cell(w - 18 - 4, h_line, text)
    pdf.set_xy(MX + 11, y0 + pad + len(l1) * h_line + 1.8)
    pdf.set_font("Sans", "B", 8)
    pdf.set_char_spacing(1.5)
    pdf.set_text_color(*GOLDL if dark else GOLD)
    pdf.multi_cell(w - 18 - 4, 4.4, ref.upper())
    pdf.set_char_spacing(0)
    pdf.y = y0 + bh + 1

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

def field(label, nl, w=CW, x=MX, lh=7.0):
    pdf.set_xy(x, pdf.y + 2)
    pdf.set_font("Sans", "B", 8)
    pdf.set_char_spacing(1.1)
    pdf.set_text_color(*TERRA)
    pdf.multi_cell(w, 4.2, label.upper())
    pdf.set_char_spacing(0)
    pdf.set_draw_color(*LINHA)
    for _ in range(nl):
        pdf.set_x(x)
        pdf.y += lh
        pdf.line(x, pdf.y, x + w, pdf.y)
    pdf.y += 1

def footer(dark=False):
    pdf.set_font("Sans", "", 7.5)
    pdf.set_char_spacing(1.8)
    pdf.set_text_color(*(MUT if dark else (154, 145, 130)))
    pdf.set_xy(MX, 288)
    pdf.cell(CW, 4, "QUARTO DE GUERRA  ·  DIÁRIO DOS 21 DIAS", align="C")
    pdf.set_char_spacing(0)

def check_overflow(tag):
    if pdf.y > 284:
        OVERFLOW.append((tag, round(pdf.y, 1)))

def day_head(n, semana, tema):
    kicker(semana)
    pdf.set_x(MX)
    pdf.set_font("Serif", "", 34)
    pdf.set_text_color(*GOLD)
    pdf.multi_cell(18, 13, str(n))
    pdf.set_xy(MX + 18, pdf.y - 11)
    pdf.set_font("Serif", "B", 18)
    pdf.set_text_color(*NAVY)
    pdf.multi_cell(CW - 18, 7.5, tema)
    pdf.y += 3
    pdf.set_x(MX)
    pdf.set_font("Sans", "", 8)
    pdf.set_char_spacing(1.1)
    pdf.set_text_color(*GRAY)
    pdf.multi_cell(CW, 4.2, "DATA DE HOJE:  ________________________          SESSÃO FEITA  ☐")
    pdf.set_char_spacing(0)
    pdf.y += 2

def day_page(n, semana, tema, vt, vr, desafio, linhas=(2, 3, 3, 2)):
    page()
    day_head(n, semana, tema)
    verse_box(vt, vr)
    infobox("Desafio do dia", desafio)
    if n == 7:
        # dia de gratidão: sem campo de pedido
        field("Hoje eu agradeço por (5 coisas — uma por linha)", 5)
        field("O que Deus me falou (escuta)", 2)
        field("Resposta de Deus — como e quando (preencha quando vier)", 1)
        para("Dia de gratidão: nenhum pedido hoje — **a gratidão é a oração de hoje.**", size=9.5, color=GRAY)
    else:
        field("Hoje eu agradeço por...", linhas[0])
        field("Meu pedido de hoje", linhas[1])
        field("O que Deus me falou (escuta)", linhas[2])
        field("Resposta de Deus — como e quando (preencha quando vier)", linhas[3])
    check_overflow(f"dia {n}")
    footer()

# ================= PÁGINAS =================

# 1 — CAPA
page(dark=True)
kicker("Quarto de Guerra · Material Complementar", dark=True)
pdf.set_x(MX)
pdf.set_font("Serif", "B", 30)
pdf.set_text_color(*BODYD)
pdf.multi_cell(CW, 13.5, "Diário de Guerra")
pdf.y += 1
pdf.set_x(MX)
pdf.set_font("Serif", "", 17)
pdf.set_text_color(*GOLDL)
pdf.multi_cell(CW, 8.5, "21 dias guiados de oração — 15 minutos por dia")
pdf.y += 3
para("A vida de oração que a apostila ensina, registrada na sua própria letra: gratidão, pedido, escuta e resposta — por 21 dias.", size=10.5, dark=True, color=MUT)

def fit_img(path, maxw, maxh):
    im = Image.open(path)
    ar = im.size[1] / im.size[0]
    w = maxw
    h = w * ar
    if h > maxh:
        h = maxh
        w = h / ar
    return w, h

iw, ih = fit_img("imagens/opt/diario-capa.jpg", 150, 168)
pdf.image("imagens/opt/diario-capa.jpg", (W - iw) / 2, 282 - ih, w=iw)
footer(dark=True)

# 2 — BOAS-VINDAS
page()
kicker("Antes de tudo")
title("Bem-vindo ao Diário de Guerra")
para("Este diário é a segunda metade do contrato que a apostila *Quarto de Guerra* propõe: a apostila ensina o método e monta o quartel; **o diário instala o hábito, dia a dia, na sua própria letra**. Ele também funciona sozinho — se você começou por aqui, as regras abaixo bastam.")
para("A lógica de cada página é a de uma sessão real de guerra: você **agradece antes de pedir**, **declara o versículo do dia**, **ore com nome e data**, **fica em silêncio para escutar** e deixa a resposta de Deus **por escrito**. 15 minutos. Uma página por dia. 21 dias.")
pdf.y += 2
pdf.set_x(MX)
pdf.set_font("Serif", "B", 13)
pdf.set_text_color(*NAVY)
pdf.multi_cell(CW, 6.5, "O ritual dos 15 minutos")
pdf.y += 2
bullets([
    "**1 · Agradeça (2 min):** comece sempre pela gratidão — pedido só depois.",
    "**2 · Leia e declare (2 min):** o versículo do dia, em voz alta, como espada na mão.",
    "**3 · Ore (5 min):** o pedido de hoje, com nome, situação e data específicos.",
    "**4 · Escreva (5 min):** preencha a página — gratidão, pedido, escuta. Papel é mural.",
    "**5 · Olhe o mural (1 min):** releia uma ficha respondida antes de fechar a porta.",
])
infobox("O contrato dos 21 dias", "**Faltou um dia? Não recomece do zero: emende no dia seguinte.** O inimigo do diário não é a falha — é a desistência total depois da falha. Duas páginas em branco seguidas são grave; uma, é guerra normal.")
check_overflow("boas-vindas")
footer()

# 3 — REGRAS
page(cream=True)
kicker("Diário de Guerra · Regras")
title("As 4 regras do jogo")
step(1, "Data em tudo", "Pedido sem data é intenção; com data, é ficha de guerra. Escreva a data no topo de cada página e a data de cada resposta que vier.")
step(2, "Especificidade vence", "\"abençoa minha família\" é neblina; \"que meu marido encontre trabalho digno até março\" é alvo. O diário te treina a pedir como quem mira.")
step(3, "Escuta também se registra", "Os 5 minutos de silêncio não são espera vazia: o que você perceber — um pensamento alinhado à Palavra, uma lembrança, uma direção — anote no campo da escuta. Depois confira com a Bíblia.")
step(4, "Resposta escrita desce pro mural", "Quando Deus responder, registre aqui E transcreva na ficha do mural (ou no card Ebenézer do Kit de Fichas). **O que está registrado não pode ser roubado pelo desânimo.**")
verse_box("\"Pela manhã ouvirás a minha voz; pela manhã te apresentarei a minha oração.\"", "Salmo 5:3 — a hora do quartel")
check_overflow("regras")
footer()

# 4 — MAPA DAS 3 SEMANAS
page()
kicker("Diário de Guerra · O mapa")
title("As 3 semanas do diário")
para("O mesmo plano do Pilar 3 da apostila, agora com página própria pra cada dia:")
step("S1", "Fundação · Dias 1 a 7", "O quartel se instala: o lugar, o horário, o mural, o louvor antes do pedido, a Palavra pregada e a gratidão sem pedido.")
step("S2", "A Casa · Dias 8 a 14", "A oração sai do seu umbigo e cobre quem você ama: família, casamento, filhos, trabalho, saúde, ansiedade e perdão — com variantes pra solteiros e pra quem não tem filhos.")
step("S3", "Batalha e Fortaleza · Dias 15 a 21", "Guerra declarada: nomear a luta real, escutar em silêncio, interceder por outros, revisar o mural, testemunhar e consagrar.")
infobox("No fim de cada semana", "Depois dos dias 7 e 14 há uma **página de revisão** — não pule ela: é o checkpoint que mostra a Deus (e a você) o que mudou. No dia 21, o diário fecha com seus **Ebenézers**: a lista das respostas dos 21 dias.")
infobox("Sem a apostila? O quartel em 5 linhas", "1 · Escolha um canto com porta fechável (ou o equivalente) e uma cadeira. 2 · Sobre uma mesinha: Bíblia, este diário (ou fichas) e caneta. 3 · Pregue 3 versículos da sua estação numa parede à frente dos olhos e crie as seções **\"batalha\"** e **\"respondidos\"**. 4 · Reserve **15 minutos fixos** (de manhã é ideal — Salmo 5:3). 5 · Siga este diário por 21 dias: faltou um dia, emende no seguinte. O guia completo com a história, as 7 lições e o método detalhado é a apostila *Quarto de Guerra*.")
check_overflow("mapa")
footer()

# 5 — DIAS 1-7 (SEMANA 1)
S1 = "Semana 1 · Fundação"
S2 = "Semana 2 · A Casa"
S3 = "Semana 3 · Batalha e Fortaleza"

dias = [
    (1, S1, "O lugar", "\"entra no teu aposento e, fechando a tua porta, orarás a teu Pai\"", "Mateus 6:6",
     "Escolha e limpe seu cantinho de guerra. Tire uma foto do dia 1.",
     (3, 2, 2, 2)),
    (2, S1, "O horário", "\"pela manhã ouvirás a minha voz; pela manhã te apresentarei a minha oração\"", "Salmo 5:3",
     "Marque o compromisso no celular (\"QUARTEL — 15min\") e cumpra a primeira sessão.",
     (2, 2, 2, 2)),
    (3, S1, "O mural", "\"até aqui nos ajudou o Senhor\"", "1 Samuel 7:12",
     "Pregue 3 versículos e crie as seções do mural (batalha + respondidos).",
     (2, 2, 2, 2)),
    (4, S1, "Louvor antes do pedido", "\"entrai pelas suas portas com louvor\"", "Salmo 100:4",
     "Os primeiros 3 minutos da sessão são só gratidão e louvor. Pedido só depois.",
     (3, 2, 2, 2)),
    (5, S1, "A Palavra no mural", "\"a espada do Espírito, que é a palavra de Deus\"", "Efésios 6:17",
     "Escolha o versículo de guerra da sua batalha principal e pregue-o em destaque.",
     (2, 2, 3, 2)),
    (6, S1, "Sonda-me", "\"Sonda-me, ó Deus, e conhece o meu coração\"", "Salmo 139:23",
     "Ore o Salmo 139:23-24 devagar. Anote o que Deus apontar. Confesse, troque.",
     (2, 2, 4, 2)),
    (7, S1, "Gratidão no papel", "\"não esqueças nenhum de seus benefícios\"", "Salmo 103:2",
     "Preencha uma ficha só de gratidão com 5 coisas específicas. Sem pedido hoje.",
     (5, 1, 2, 1)),
    (8, S2, "Família pelo nome", "\"eu e a minha casa serviremos ao Senhor\"", "Josué 24:15",
     "Uma ficha por pessoa da casa, uma coisa específica pra cada. Inclua a família extensa.",
     (2, 4, 2, 1)),
    (9, S2, "Casamento / relacionamento", "\"o cordão de três dobras não se quebra facilmente\"", "Eclesiastes 4:12",
     "Ore por quem vive com você — 1 bênção, 1 cura, 1 proteção. Solteiro(a): ore pela sua futura família ou por um casal próximo.",
     (2, 3, 3, 1)),
    (10, S2, "Filhos e jovens", "\"todos os teus filhos serão ensinados pelo Senhor\"", "Isaías 54:13",
     "Ore pelo destino de cada criança/jovem da sua vida. Sem filhos? Ore pelas crianças da sua família, igreja ou vizinhança.",
     (2, 3, 3, 1)),
    (11, S2, "Trabalho e sustento", "\"fazei-o de coração, como ao Senhor\"", "Colossenses 3:23",
     "Entregue o trabalho do dia ao Senhor antes de começar. Ore por 1 colega difícil.",
     (2, 3, 2, 2)),
    (12, S2, "Saúde", "\"Cura-me, Senhor, e serei curado\"", "Jeremias 17:14",
     "Corpo, mente e sono na ficha. Inclua uma ação prática de cuidado com você.",
     (2, 3, 2, 2)),
    (13, S2, "Troca de ansiedade", "\"em tudo, pela oração, com ação de graças\"", "Filipenses 4:6",
     "Liste suas 3 maiores preocupações e transforme cada uma num pedido escrito.",
     (2, 5, 2, 1)),
    (14, S2, "Perdão", "\"se perdoardes as ofensas aos homens...\"", "Mateus 6:14",
     "Ore perdão por UMA pessoa específica — mesmo que a emoção não acompanhe ainda.",
     (2, 2, 4, 1)),
    (15, S3, "Nomeie a luta", "\"a nossa luta não é contra a carne e o sangue\"", "Efésios 6:12",
     "Escreva o nome REAL da guerra da sua casa (não a pessoa — a guerra). Declare em voz alta.",
     (2, 2, 3, 2)),
    (16, S3, "Secreto mais profundo", "\"orarás a teu Pai que está em secreto\"", "Mateus 6:6",
     "Sessão de hoje sem celular, sem música, sem pressa. Só você e o Pai, portas fechadas.",
     (2, 2, 4, 2)),
    (17, S3, "Intercessão", "\"orai uns pelos outros\"", "Tiago 5:16",
     "Mande mensagem a 1 pessoa pedindo um pedido pra você orar por ela. Ore na hora.",
     (2, 3, 2, 1)),
    (18, S3, "Ouvido aberto", "\"Fala, que o teu servo ouve\"", "1 Samuel 3:10",
     "5 minutos de silêncio após orar. Sem lista. Anote o que perceber.",
     (2, 2, 5, 1)),
    (19, S3, "Revisão do mural", "\"retenhamos firmes a confissão da esperança\"", "Hebreus 10:23",
     "Releia todas as fichas desde o dia 1. Marque tudo que já tem resposta — mesmo parcial.",
     (3, 2, 2, 3)),
    (20, S3, "Testemunho", "\"eu vos contarei o que ele tem feito à minha alma\"", "Salmo 66:16",
     "Conte a 1 pessoa o que Deus fez nesses 20 dias. Você narrando vitória fortalece outro soldado.",
     (2, 2, 3, 2)),
    (21, S3, "Consagração", "\"apresenteis os vossos corpos... sacrifício vivo\"", "Romanos 12:1",
     "Reconsagre o cantinho com a oração da apostila (página final). Escreva uma carta pra si mesmo no dia 42.",
     (3, 2, 3, 2)),
]
semana_n = {"1": 1, "2": 2, "3": 3}
for n, sem, tema, vt, vr, desafio, linhas in dias:
    if n == 8:
        # checkpoint semana 1
        page(cream=True)
        kicker("Checkpoint · Depois do dia 7")
        title("Revisão da Semana 1 — Fundação")
        para("Não pule esta página: revisar é parte do método. Responda com sinceridade — esta página também é guerra.")
        field("O que Deus fez esta semana (procure marcar datas)", 3)
        field("O que aprendi / o que Deus me mostrou", 3)
        field("Como está meu quartel e meu mural?", 2)
        field("Ajustes e metas pra Semana 2", 2)
        verse_box("Uma coisa peço ao Senhor, e a procuro: que eu habite na casa do Senhor todos os dias da minha vida.", "Salmo 27:4")
        check_overflow("checkpoint 1")
        footer()
    if n == 15:
        page(cream=True)
        kicker("Checkpoint · Depois do dia 14")
        title("Revisão da Semana 2 — A Casa")
        para("Duas semanas de guerra. Olhe pra trás antes de olhar pra frente — é assim que a fé se fortalece.")
        field("O que Deus fez esta semana (procure marcar datas)", 3)
        field("O que mudou no clima da minha casa / nos meus relacionamentos?", 3)
        field("Como está meu mural? Já há fichas respondidas?", 2)
        field("Ajustes e metas pra Semana 3", 2)
        verse_box("O cordão de três dobras não se quebra facilmente.", "Eclesiastes 4:12")
        check_overflow("checkpoint 2")
        footer()
    day_page(n, sem, tema, vt, vr, desafio, linhas)

# CHECKPOINT FINAL + EBENÉZERS
page(cream=True)
kicker("Checkpoint · Dia 21")
title("Meus Ebenézers dos 21 dias")
para("\"Até aqui nos ajudou o Senhor\" (1 Samuel 7:12). Esta é a página mais valiosa do diário: a lista das respostas. Leve ela pro mural — e releia nos dias secos.")
for i in range(1, 8):
    field(f"Ebenézer {i}", 1, lh=7)
check_overflow("ebenezers")
footer()

page()
kicker("Diário de Guerra · Depois do dia 21")
title("E agora, guerreiro?")
step("1", "Transcreva pro mural", "Toda resposta desta lista vira card Ebenézer na base do mural (ou linha no seu caderno). O mural maduro é o seu histórico da fidelidade de Deus.")
step("2", "Recomece com novo tema", "O ciclo se fecha pra se abrir de novo: escolha os 7 temas da sua próxima estação e monte o próprio plano — você já sabe construir.")
step("3", "Convide alguém", "Chame alguém pra montar o próprio quartel: ore por essa pessoa durante a montagem e acompanhe os primeiros dias. Testemunho multiplicado é vitória multiplicada (Apocalipse 12:11).")
verse_box("Orai sem cessar.", "1 Tessalonicenses 5:17 — o próximo ciclo começa hoje")
check_overflow("e agora")
footer()

# CONTRACAPA
page(dark=True)
pdf.y = 70
kicker("Sobre este material", dark=True)
title("Diário de Guerra\n21 dias", dark=True, size=27)
para("O hábito do quartel, instalado na sua própria letra — 15 minutos por dia, 21 dias guiados, uma lista de Ebenézers no final.", dark=True, size=12)
pdf.y += 8
para("Material original, inspirado no tema do filme War Room (2015), que recomendamos como assistida. Nenhuma cena, imagem, personagem ou diálogo do filme é reproduzido aqui. Texto e ilustrações originais. Bíblia citada por referência em traduções de domínio público. Licença de uso pessoal: **imprima quantas cópias quiser para a sua casa** (um diário por pessoa) — mas não revenda nem repasse o arquivo. Se este diário te ajudar, presenteie quem você ama com a própria cópia dele.", dark=True, size=9.5, color=MUT)
footer(dark=True)

pdf.output("Diario-de-Guerra-21-Dias.pdf")
print("Diário gerado. Páginas:", pdf.pages_count if hasattr(pdf, "pages_count") else pdf.page)
print("Overflows:", OVERFLOW if OVERFLOW else "nenhum")
