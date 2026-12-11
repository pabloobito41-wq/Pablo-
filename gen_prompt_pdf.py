# -*- coding: utf-8 -*-
"""Prompt Mestre da IA de Video em PDF (fpdf2) - le parte do 10-prompt-mestre-ia-video.md."""
import os, re
from fpdf import FPDF

W, H = 210, 297
MX = 15
CW = W - 2 * MX

NAVY  = (27, 42, 74)
NAVY2 = (36, 54, 92)
GOLD  = (201, 162, 39)
GOLDL = (229, 197, 88)
CREAM = (250, 246, 238)
BODY  = (61, 61, 61)
GRAY  = (109, 100, 85)
WHITE = (255, 255, 255)
FT = "/usr/share/fonts/truetype/dejavu/"

class PDF(FPDF):
    def __init__(self):
        super().__init__(unit="mm", format="A4")
        self.set_margins(MX, 16, MX)
        self.set_auto_page_break(True, margin=20)
        self.add_font("Sans", "", FT + "DejaVuSans.ttf")
        self.add_font("Sans", "B", FT + "DejaVuSans-Bold.ttf")
        self.add_font("Mono", "", FT + "DejaVuSansMono.ttf")
        self.add_font("Mono", "B", FT + "DejaVuSansMono-Bold.ttf")

    def footer(self):
        self.set_y(-14)
        self.set_font("Sans", "", 8)
        self.set_text_color(*GRAY)
        self.cell(0, 5, "Prompt Mestre da IA de Video · Quarto de Guerra · colar como instrucao fixa", 0, 0, "C")
        self.set_y(-9)
        self.cell(0, 5, str(self.page_no()), 0, 0, "C")

pdf = PDF()

def cover():
    pdf.add_page()
    pdf.set_fill_color(*NAVY)
    pdf.rect(0, 0, W, 58, "F")
    pdf.set_fill_color(*GOLD)
    pdf.rect(0, 58, W, 1.6, "F")
    pdf.set_xy(MX, 14)
    pdf.set_font("Sans", "B", 20)
    pdf.set_text_color(*GOLDL)
    pdf.cell(CW, 10, "PROMPT MESTRE", 0, 0, "L")
    pdf.set_xy(MX, 26)
    pdf.set_font("Sans", "B", 12)
    pdf.set_text_color(*WHITE)
    pdf.cell(CW, 8, "Manual da Editora-Chefe de criativos de vídeo", 0, 0, "L")
    pdf.set_xy(MX, 36)
    pdf.set_font("Sans", "", 9)
    pdf.set_text_color(154, 167, 194)
    pdf.multi_cell(CW, 5, "Projeto Quarto de Guerra · para colar como instrução fixa da IA de vídeo\nPerfil: editora sênior de performance · 1.000+ anúncios · R$ 7M em vendas low ticket", 0, "L")
    pdf.set_y(68)

def h2(t):
    if pdf.get_y() > 258:
        pdf.add_page()
    y = pdf.get_y() + 2
    pdf.set_fill_color(*GOLD)
    pdf.rect(MX, y, 4.5, 4.5, "F")
    pdf.set_xy(MX + 7, y - 1.2)
    pdf.set_font("Sans", "B", 13)
    pdf.set_text_color(*NAVY)
    pdf.cell(CW - 7, 7, t, 0, 0, "L")
    y2 = pdf.get_y() + 6.5
    pdf.set_draw_color(*GOLD)
    pdf.set_line_width(0.4)
    pdf.line(MX, y2, MX + CW, y2)
    pdf.set_y(y2 + 4)

def para(t, size=9.8, style="", color=BODY, lh=5.2, extra=1.5, x=None, w=None):
    pdf.set_font("Sans", style, size)
    pdf.set_text_color(*color)
    pdf.set_x(x if x is not None else MX)
    pdf.multi_cell(w if w is not None else CW, lh, t, align="L")
    pdf.ln(extra)

def rule_gold():
    y = pdf.get_y() + 1
    pdf.set_draw_color(*GOLD)
    pdf.set_line_width(0.5)
    pdf.line(MX, y, MX + 30, y)
    pdf.set_y(y + 2.5)

def prompt_line(line):
    """Renderiza 1 linha do prompt com hierarquia visual."""
    line = line.rstrip()
    if not line.strip():
        pdf.ln(1.2)
        return
    if line.startswith("═"):
        rule_gold()
        rest = line.replace("═", "").strip()
        if rest:
            para(rest, 9.5, "B", NAVY, 5, 1)
        return
    m = re.match(r"^LEI (\d+) — (.*)$", line)
    if m:
        if pdf.get_y() > 262:
            pdf.add_page()
        y = pdf.get_y()
        pdf.set_fill_color(*NAVY)
        pdf.set_xy(MX, y)
        pdf.set_font("Sans", "B", 9.2)
        n = pdf.multi_cell(CW, 5.6, "LEI %s — %s" % (m.group(1), m.group(2)), align="L", dry_run=True, output="HEIGHT")
        pdf.rect(MX, y - 1, CW, n + 3.4, "F")
        pdf.set_xy(MX + 2.5, y + 0.7)
        pdf.set_text_color(*GOLDL)
        pdf.multi_cell(CW - 5, 5.6, "LEI %s — %s" % (m.group(1), m.group(2)), align="L")
        pdf.set_y(y + n + 4.2)
        return
    if line.startswith("COMO VOCÊ TRABALHA") or line.startswith("AS 12 LEIS"):
        para(line, 10.5, "B", NAVY, 5.6, 1.5)
        return
    mono = line.startswith(("  ", "1.", "2.", "3.", "4.", "[ ]", "·", "Você", "Você ")).__bool__()
    if line.startswith("  ") or line.startswith("[ ]") or line.startswith("·"):
        pdf.set_font("Mono", "", 7.8)
        pdf.set_text_color(*BODY)
        pdf.set_x(MX + 2)
        pdf.multi_cell(CW - 2, 4.3, line.strip(), align="L")
        return
    pdf.set_font("Mono", "", 8.2)
    pdf.set_text_color(*BODY)
    pdf.set_x(MX)
    pdf.multi_cell(CW, 4.6, line, align="L")

src = open("10-prompt-mestre-ia-video.md", encoding="utf-8").read()
lines = src.splitlines()

# --- localizar blocos ---
i_p2 = next(i for i, l in enumerate(lines) if l.startswith("## PARTE 2"))
i_code0 = next(i for i in range(i_p2, len(lines)) if lines[i].startswith("```"))
i_code1 = next(i for i in range(i_code0 + 1, len(lines)) if lines[i].startswith("```"))
prompt_lines = lines[i_code0 + 1:i_code1]

i_p3 = next(i for i, l in enumerate(lines) if l.startswith("## PARTE 3"))
i_p4 = next(i for i, l in enumerate(lines) if l.startswith("## PARTE 4"))
v12_rows = [l for l in lines[i_p3:i_p4] if l.startswith("| ") and not l.startswith("| Tempo")]
protocolo = [l for l in lines[i_p4:] if re.match(r"^\d+\. ", l)]

cover()

h2("Como usar em 30 segundos")
for t in [
    "1. Copie o PROMPT COMPLETO (páginas 2–3) e cole como instrução de sistema / personalidade fixa da IA de vídeo. Uma vez só — ele é permanente.",
    "2. Em cada vídeo novo, envie junto: o roteiro de 5 blocos + as páginas REAIS do PDF (fotos) + a capa oficial. Nunca deixe a IA inventar páginas.",
    "3. Exija o storyboard antes do render e o auto-QA impresso no fim (Lei 12). Item faltando = regerar, sem discussão.",
    "4. Erro novo que ela cometer = uma LEI nova numerada no manual. O prompt cresce e ela nunca repete erro.",
]:
    para(t, 9.6, "", BODY, 5.2, 1.5)

pdf.add_page()
h2("O PROMPT COMPLETO (copiar daqui)")
for l in prompt_lines:
    prompt_line(l)

pdf.add_page() if pdf.get_y() > 250 else pdf.ln(2)
h2("Roteiro v12 — exemplo canônico (a IA aprende por modelo)")
heads = {"0–3": "GANCHO", "3–10": "PROBLEMA", "10–16": "VIRADA", "16–24": "SOLUÇÃO", "24–27": "PLANO", "27–30": "OFERTA+CTA"}
for r in v12_rows:
    c = [x.strip().replace("**", "") for x in r.strip().strip("|").split("|")]
    if len(c) < 6:
        continue
    if pdf.get_y() > 250:
        pdf.add_page()
    y = pdf.get_y()
    tempo, bloco, visual, narr, texto = c[0], c[1], c[2], c[3], c[5]
    etiqueta = heads.get(tempo, bloco)
    pdf.set_fill_color(*CREAM)
    pdf.set_draw_color(*GOLD)
    pdf.set_line_width(0.3)
    hh = 6.2
    pdf.set_font("Sans", "B", 9)
    nh = pdf.multi_cell(CW, 5, "", dry_run=True, output="HEIGHT")
    # medir altura total do bloco
    pdf.set_font("Sans", "", 9)
    h1 = pdf.multi_cell(CW, 4.8, "VISUAL: " + visual, dry_run=True, output="HEIGHT")
    h2_ = pdf.multi_cell(CW, 4.8, "VOZ: " + narr, dry_run=True, output="HEIGHT")
    h3 = pdf.multi_cell(CW, 4.8, "TELA: " + texto, dry_run=True, output="HEIGHT")
    total = hh + h1 + h2_ + h3 + 3
    pdf.rect(MX, y, CW, total, "DF")
    pdf.set_xy(MX + 3, y + 1.6)
    pdf.set_font("Sans", "B", 9.4)
    pdf.set_text_color(*NAVY)
    pdf.cell(CW - 6, 5, "%s  ·  %s  (%ss)" % (etiqueta, tempo, tempo), 0, 0, "L")
    yy = y + hh
    pdf.set_x(MX + 3)
    pdf.set_font("Sans", "", 8.8)
    pdf.set_text_color(*BODY)
    pdf.multi_cell(CW - 6, 4.8, "VISUAL: " + visual, align="L")
    pdf.set_x(MX + 3)
    pdf.multi_cell(CW - 6, 4.8, "VOZ: " + narr, align="L")
    pdf.set_x(MX + 3)
    pdf.set_text_color(*GOLD)
    pdf.multi_cell(CW - 6, 4.8, "TELA: " + texto, align="L")
    pdf.set_y(y + total + 2.5)

pdf.ln(2)
h2("Protocolo de treino (rotina do Pablo)")
for p in protocolo:
    txt = re.sub(r"\*\*", "", p)
    txt = re.sub(r"^\d+\. ", "", txt).strip()
    para("→  " + txt, 9.4, "", BODY, 5, 1.8)

os.makedirs("saida", exist_ok=True)
out = "Prompt-Mestre-IA-de-Video.pdf"
pdf.output(out)
print("OK:", out, os.path.getsize(out), "bytes")
