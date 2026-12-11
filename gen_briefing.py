# -*- coding: utf-8 -*-
"""Briefing Geral do Projeto 'Quarto de Guerra' (fpdf2) - documento de trabalho."""
import os
from fpdf import FPDF

W, H = 210, 297
MX = 15
CW = W - 2 * MX  # 180mm

NAVY  = (27, 42, 74)
GOLD  = (201, 162, 39)
GOLDL = (229, 197, 88)
CREAM = (250, 246, 238)
BODY  = (61, 61, 61)
GRAY  = (109, 100, 85)
BORD  = (227, 217, 194)
WHITE = (255, 255, 255)

FT = "/usr/share/fonts/truetype/dejavu/"

class PDF(FPDF):
    def __init__(self):
        super().__init__(unit="mm", format="A4")
        self.set_margins(MX, 16, MX)
        self.set_auto_page_break(True, margin=20)
        self.add_font("Sans", "", FT + "DejaVuSans.ttf")
        self.add_font("Sans", "B", FT + "DejaVuSans-Bold.ttf")
        self.add_font("Serif", "", FT + "DejaVuSerif.ttf")
        self.add_font("Serif", "B", FT + "DejaVuSerif-Bold.ttf")

    def footer(self):
        self.set_y(-14)
        self.set_font("Sans", "", 8)
        self.set_text_color(*GRAY)
        self.cell(0, 5, "Briefing do projeto · Quarto de Guerra · documento de trabalho", 0, 0, "C")
        self.set_y(-9)
        self.cell(0, 5, str(self.page_no()), 0, 0, "C")

pdf = PDF()

# ---------- helpers ----------

def cover_band():
    pdf.set_fill_color(*NAVY)
    pdf.rect(0, 0, W, 52, "F")
    pdf.set_fill_color(*GOLD)
    pdf.rect(0, 52, W, 1.6, "F")
    pdf.set_xy(MX, 12)
    pdf.set_font("Serif", "B", 21)
    pdf.set_text_color(*GOLDL)
    pdf.cell(CW, 10, "BRIEFING GERAL DO PROJETO", 0, 0, "L")
    pdf.set_xy(MX, 24)
    pdf.set_font("Sans", "", 11)
    pdf.set_text_color(*WHITE)
    pdf.cell(CW, 7, "Quarto de Guerra — negócio digital low ticket de fé e oração", 0, 0, "L")
    pdf.set_xy(MX, 34)
    pdf.set_font("Sans", "", 8.5)
    pdf.set_text_color(154, 167, 194)
    pdf.cell(CW, 6, "Documento de trabalho · 27/11/2026 · uso interno do projeto", 0, 0, "L")
    pdf.set_y(62)

def sec(num, title):
    if pdf.get_y() > 250:
        pdf.add_page()
    y = pdf.get_y() + 2
    pdf.set_fill_color(*GOLD)
    pdf.rect(MX, y, 4.5, 4.5, "F")
    pdf.set_xy(MX + 7, y - 1.2)
    pdf.set_font("Sans", "B", 12.5)
    pdf.set_text_color(*NAVY)
    pdf.cell(CW - 7, 7, "%s — %s" % (num, title), 0, 0, "L")
    y2 = pdf.get_y() + 6.5
    pdf.set_draw_color(*GOLD)
    pdf.set_line_width(0.4)
    pdf.line(MX, y2, MX + CW, y2)
    pdf.set_y(y2 + 4)

def para(text, size=10, style="", color=BODY, lh=5.4, extra=0):
    pdf.set_font("Sans", style, size)
    pdf.set_text_color(*color)
    pdf.set_x(MX)
    pdf.multi_cell(CW, lh, text, align="L")
    pdf.ln(extra)

def bullet(text, head=None):
    if pdf.get_y() > 272:
        pdf.add_page()
    y = pdf.get_y()
    pdf.set_font("Sans", "", 10)
    if head:
        pdf.set_xy(MX + 1.5, y)
        pdf.set_text_color(*GOLD)
        pdf.set_font("Sans", "B", 10)
        pdf.cell(4, 5.2, "•", 0, 0, "L")
        pdf.set_xy(MX + 6, y)
        pdf.set_text_color(*NAVY)
        pdf.multi_cell(CW - 6, 5.2, head, align="L")
        pdf.set_font("Sans", "", 10)
        pdf.set_text_color(*BODY)
        pdf.set_x(MX + 6)
        pdf.multi_cell(CW - 6, 5.2, text, align="L")
    else:
        pdf.set_xy(MX + 1.5, y)
        pdf.set_text_color(*GOLD)
        pdf.cell(4, 5.2, "•", 0, 0, "L")
        pdf.set_xy(MX + 6, y)
        pdf.set_text_color(*BODY)
        pdf.multi_cell(CW - 6, 5.2, text, align="L")
    pdf.ln(0.8)

def box(text):
    if pdf.get_y() > 255:
        pdf.add_page()
    y = pdf.get_y()
    pdf.set_font("Sans", "", 9.8)
    n = pdf.multi_cell(CW, 5.2, text, align="L", dry_run=True, output="HEIGHT")
    h = n + 7
    pdf.set_fill_color(*CREAM)
    pdf.set_draw_color(*GOLD)
    pdf.set_line_width(0.35)
    pdf.rect(MX, y, CW, h, "DF")
    pdf.set_xy(MX + 4, y + 3.2)
    pdf.set_text_color(*NAVY)
    pdf.multi_cell(CW - 8, 5.2, text, align="L")
    pdf.set_y(y + h + 4)

def kv2(rows):
    """Tabela de 2 colunas: rótulo dourado | texto."""
    for a, b in rows:
        if pdf.get_y() > 272:
            pdf.add_page()
        y = pdf.get_y()
        pdf.set_font("Sans", "B", 9.6)
        pdf.set_text_color(*NAVY)
        pdf.set_x(MX)
        pdf.multi_cell(52, 5.2, a, align="L")
        y2 = max(pdf.get_y(), y)
        pdf.set_xy(MX + 56, y)
        pdf.set_font("Sans", "", 9.6)
        pdf.set_text_color(*BODY)
        pdf.multi_cell(CW - 56, 5.2, b, align="L")
        pdf.set_y(max(pdf.get_y(), y2) + 1.4)

# ---------- documento ----------

pdf.add_page()
cover_band()

sec("1", "O projeto em uma frase")
box("Negócio digital low ticket no nicho de fé e oração, montado do zero e por etapas: uma apostila de entrada de R$ 27 (\u201cQuarto de Guerra — Guia dos 3 Pilares\u201d), com order bump de R$ 13 (Kit de Fichas de Oração) e upsell de R$ 47 (Diário de Guerra — 21 Dias), vendida por anúncios em vídeo 100% faceless. O filme \u201cQuarto de Guerra\u201d é citado apenas nominalmente, como porta de entrada emocional: nada é reproduzido; todo o conteúdo é original e ensina Mateus 6:6 — o aposento secreto.")

sec("2", "O que já está pronto (fases concluídas)")
bullet("", "Fase 1 — Nicho e avatar definidos.")
para("Mulher cristã, 25–45 anos, que sente a casa em desequilíbrio e quer lutar por ela em oração (não quer aparecer; consome conteúdo de fé no celular).", 9.8)
bullet("", "Fase 2 — Pesquisa de dores.")
para("5 dores-núcleo mapeadas na linguagem real do público. Regra: 1 dor = 1 semana de conteúdo. Cada dor aponta para um produto da escada.", 9.8)
bullet("", "Fase 3 — Oferta validada pelo Pablo (\u201cAprovado\u201d).")
para("Escada R$ 27 + R$ 13 + R$ 47. Ticket médio ~R$ 34,50. Meta inicial: 30 vendas. Lucro por venda: R$ 24–32.", 9.8)
bullet("", "Fase 4 — 3 produtos produzidos (PDFs no Drive).")
para("Apostila (34 págs.) · Kit de Fichas (14) · Diário de Guerra (30). QA crítico feito e corrigido.", 9.8)
bullet("", "Marketing — ganchos aprovados e copies prontas.")
para("Estrutura sagrada: gancho (3 s) → problema → solução → prova (Mt 6:6) → UM CTA forte. Os 3 ganchos aprovados:", 9.8)
para("\u201cVocê tá brigando com a pessoa errada.\u201d  ·  \u201cA sua guerra não é contra o seu marido.\u201d  ·  \u201cTem um lugar que a maioria das cristãs nunca montou.\u201d", 9.8, style="B", color=NAVY)
bullet("", "4 vídeos prontos no Drive.")
para("V1–V3: anúncios faceless (~33 s, narração, legendas sincronizadas) · V4: tour \u201cmostrando por dentro\u201d dos 3 PDFs (47 s).", 9.8)
bullet("", "3 linhas de criativo definidas (A produto / B lugar / C rotina-POV).")
para("Mestras visuais geradas + roteiros cena a cena no doc 08. Personagem única (mesma mulher nos 3) para gerar confiança. Produção das cenas em andamento.", 9.8)
bullet("", "Aula \u201cCriativos que convertem\u201d entregue.")
para("A lógica de métricas com benchmarks reais de ~100 mil anúncios — resumo na seção 4.", 9.8)

sec("3", "Regras de ouro (decisões do Pablo — permanentes)")
bullet("Ninguém aparece de rosto. Personagem única consistente: aliança de ouro, manga bege, unhas nude, mesa de madeira escura, abajur âmbar, paleta navy + gold.", "100% faceless.")
bullet("Formatos em PDF (apostila, kit, diário). Nunca propor gravação de curso.", "Sem gravação de curso.")
bullet("Estático só como pin no Pinterest. Frame 1 sempre com movimento (+11 pontos de hook rate).", "Criativos em VÍDEO.")
bullet("Mostrar a personagem (a mesma, sem rosto) manuseando o produto real nos criativos.", "\u201cPessoas compram de pessoas.\u201d")
bullet("Nunca vender \u201ca apostila do filme\u201d. O gancho fala da dor da espectadora; o produto entra no meio; o CTA fecha.", "Vender DOR + VIRADA.")
bullet("Visual navy + gold, luz âmbar, sem stock genérico de \u201cmulher orando\u201d.", "Estética própria.")

sec("4", "Os números que guiam decisões (aula 09 · benchmarks 2025–26)")
kv2([
    ("Hook rate (3 s)", "Média do mercado ~25% · 30%+ é forte · abaixo de 20% = trocar o 1º frame."),
    ("CTR de link", "Mediana 1,03% · abaixo de 0,65% = trocar o gancho."),
    ("CPA (custo por venda)", "Teto R$ 24. Acima disso = pausar. Abaixo de R$ 15 = escalar +20%/dia."),
    ("CPC máximo", "R$ 0,48 (com conversão de página de 2% e lucro-alvo R$ 24)."),
    ("Detalhes que pesam", "~12% assistem sem som → legenda queimada · zona segura da UI: 14% do topo e 20% da base · logo no frame 1 = anúncio morto."),
    ("Protocolo de teste", "3 criativos × R$ 5/dia × 4–6 dias (R$ 60–90). Mesmo corpo, ganchos diferentes; muda 1 variável por vez. Orçamento total: R$ 300/mês."),
])
para("")
para("Regra de ouro da aula: gancho fala da espectadora; produto entra no meio; CTA fecha. Um criativo que converte é a máquina que barateia o clique.", 9.8, style="B", color=NAVY)

sec("5", "Status do funil — o que falta para ligar o tráfego")
para("Criativo pronto → Página de vendas → Checkout → Entrega automática → Anúncio rodando.", 10, style="B", color=NAVY)
para("")
bullet("Em produção: cenas da linha B (regeneração em andamento) → QA → narração → montagem. Linhas A e C na fila. Ordem de postagem: B → A → C.", "Criativos de vídeo:")
bullet("Pendente de escolha. Requisitos: order bump, upsell, pixel do Meta, entrega automática dos PDFs. Taxa por venda no R$ 27 — Greenn R$ 2,35 · Eduzz R$ 3,81 · Hotmart R$ 3,67→5,16 · Kiwify R$ 4,92.", "Plataforma de checkout:")
bullet("Será montada dentro da plataforma escolhida: é o \u201canúncio esticado\u201d — headline de dor → problema (frases reais da pesquisa) → solução (3 pilares + 21 dias) → prova (Mt 6:6) → CTA + garantia de 7 dias.", "Página de vendas:")
bullet("R$ 300/mês (~R$ 10/dia), protocolo de teste da seção 4.", "Tráfego:")

sec("6", "Decisões pendentes do Pablo")
n = 1
def item(t):
    global n
    bullet(t, "%d." % n)
    n += 1
item("Voz dos criativos: sua voz / voz IA nova (candidata já auditionada) / sem narração / mista.")
item("OK das mestras visuais das linhas B e C.")
item("Confirmar a linha C (POV).")
item("Escolher a plataforma de checkout (seção 5).")
item("Handle do perfil: @quarteldeoracao / @cantinhodeguerra / @meuquartodeguerra.")
item("Validar as 5 dores-núcleo e as 5 melhorias de negócio.")
item("Validação dos 3 produtos — junto, no fim (sem validações intermediárias).")

sec("7", "Acervo no Google Drive")
bullet("Apostila-Quarto-de-Guerra.pdf (34 págs.) · Kit-Fichas-de-Orcacao.pdf (14) · Diario-de-Guerra-21-Dias.pdf (30).", "Produtos:")
bullet("video-1-pessoa-errada · video-2-guerra-marido · video-3-lugar-nunca-montou · video-4-mostrando-por-dentro.", "Anúncios em vídeo:")
bullet("anuncio-1/2/3 (1080×1350, pins do Pinterest).", "Estáticos:")
bullet("CRLV Yamaha XTZ250 digitado (documento pessoal, fora do escopo do projeto).", "Particular:")
para("")
para("Aulas e documentos de trabalho (01–09, ROADMAP, roteiros, scripts) ficam no repositório do projeto no GitHub, branch arena/580f61d0-pablo.", 9.5, color=GRAY)

os.makedirs("saida", exist_ok=True)
out = "Briefing-Projeto-Quarto-de-Guerra.pdf"
pdf.output(out)
print("OK:", out, os.path.getsize(out), "bytes")
