#!/usr/bin/env python3
"""Monta o v13 'A prova de Efésios' (roteiro no 11-roteiro-v13.md) reusando
o pipeline provado de monta_videos.py (build_segment / build_tour_segment).
Estrutura: gancho(cena IA) -> problema(cena IA) -> virada(pag 31 marcada)
-> solução(tour capa+lições+método+fichas+cena ficha) -> plano(pag 29 marcada) -> CTA(capa).
Uso: .venv/bin/python monta_v13.py
"""
import os
import sys

from monta_videos import (build_segment, build_tour_segment, probe_dur, run, FF, LEAD, TAIL)

SEGS = [
    # 1 GANCHO — cena IA: mãos pousam a capa, abajur acende
    dict(bg="imagens/v13-c1-gancho.png", audio="audio/v13-seg1.mp3", style="in",
         gancho="A sua guerra não é contra o seu marido.",
         gancho_text="A sua guerra não é contra o seu marido.",
         caption="A sua guerra não é contra o seu marido."),
    # 2 PROBLEMA — cena IA: Bíblia fechada, pedido amassado
    dict(bg="imagens/v13-c2-problema.png", audio="audio/v13-seg2.mp3", style="out",
         caption="Você ora. Ele esfria. E a culpa parece ser sua."),
    # 3 VIRADA — página real 31 com Ef 6:12 marcado em gold
    dict(audio="audio/v13-seg3.mp3",
         pages=["imagens/v13-pagina-efesios.png"],
         pill="EFÉSIOS 6:12 · A PROVA",
         caption="Eu também achava que era ele. Até reabrir Efésios seis, versículo doze: a luta não é contra carne e sangue."),
    # 4 SOLUÇÃO — tour: capa oficial + páginas reais + ficha sendo escrita
    dict(audio="audio/v13-seg4.mp3",
         pages=["imagens/capa-quarto-de-guerra.png", "imagens/paginas/apo-12.png",
                "imagens/paginas/apo-21.png", "imagens/paginas/apo-24.png",
                "imagens/v13-c4-ficha.png"],
         pill="7 LIÇÕES · MÉTODO 5 PASSOS · FICHAS",
         caption="Esse guia organiza essa guerra: sete lições, o método de cinco passos — Mateus seis em ações — e fichas pra cada pedido da sua casa."),
    # 5 PLANO — página real 29 com moldura no Dia 1
    dict(audio="audio/v13-seg5.mp3",
         pages=["imagens/v13-pagina-plano.png"],
         pill="PLANO DOS 21 DIAS",
         caption="Quinze minutos por dia. Vinte e um dias. Um pedido por vez."),
    # 6 OFERTA+CTA — capa oficial + painel CTA com botão
    dict(bg="imagens/capa-quarto-de-guerra.png", audio="audio/v13-seg6.mp3", style="in",
         cta=True,
         caption="Clique no botão e comece hoje: vinte e sete reais, garantia de sete dias."),
]

OUT = "criativos/video-v13-efesios.mp4"


def main():
    tmp = "tmp_v13"
    os.makedirs(tmp, exist_ok=True)
    parts = []
    for i, seg in enumerate(SEGS, 1):
        print(f"  seg {i}/{len(SEGS)} ...", flush=True)
        if "pages" in seg:
            parts.append(build_tour_segment(seg, tmp, i))
        else:
            parts.append(build_segment(seg, tmp, i, 13))
    lst = f"{tmp}/list.txt"
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{os.path.abspath(p)}'\n")
    run([FF, "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
         "-movflags", "+faststart", OUT])
    d = probe_dur(OUT)
    print(f"OK {OUT}  {d:.1f}s")


if __name__ == "__main__":
    main()
