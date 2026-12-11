# 🎬 10 — Auditoria do Vídeo v11 + O PROMPT MESTRE da IA de Vídeo

> **Contexto:** auditoria designer-level do `video-quarto-de-guerra-30s-v11-maos-pov.mp4` (30s · 1080×1920 · 24fps · áudio mono 24kHz), enviado pelo Pablo ao Drive em 11/12.
> Parte 1 = diagnóstico honesto. Parte 2 = **o prompt mestre pronto pra colar na IA de vídeo**. Parte 3 = o roteiro corrigido (exemplo canônico). Parte 4 = como treinar/iterar.

---

## PARTE 1 — AUDITORIA (o que o frame a frame revelou)

### 🔴 Críticos (mata conversão — corrigir antes de rodar tráfego)

| # | Erro | Onde | Por que mata |
|---|---|---|---|
| 1 | **Texto de página inventado pela IA** — parágrafos duplicados sem sentido ("Ficha ativa fica na prática…" repetido), calendário com DIA 1, DIA 2 e DIA 4 repetidos 2–3× | ~6s, ~10s, ~22s | O espectador LÊ a página antes de confiar. Texto embolado = "produto fake de IA" na hora. Página em vídeo tem que ser página REAL do PDF |
| 2 | **Rosto aparece 2×** (mulher sorrindo aos ~3,5s; rosto inteiro abraçando o livro aos ~29,5s) | 3,5s e 29,5s | Quebra a regra faceless E cria inconsistência (mulher "parece diferente" entre planos = pessoas diferentes = quebra de confiança) |
| 3 | **Duas capas diferentes do mesmo produto no mesmo anúncio** — capa tipográfica grande no frame 1 vs capa com a porta aos 3,5s/26s | 0s vs 3,5s/26s | O produto "muda de forma" no meio do anúncio → não parece o que vai chegar → cai a percepção de entrega |
| 4 | **Roteiro fora de ordem** — a virada narrativa ("Eu também achava que era ele") entra DEPOIS do bloco de oferta (7 lições/21 dias); "O inimigo não era o meu marido" só aos 22s; CTA final sem verbo de clique | 14s→30s | A estrutura sagrada gancho→problema→VIRADA→solução→prova→CTA está embaralhada; o cérebro da espectadora perde o arco e o CTA não comanda ação |

### 🟡 Médios (melhoram muito com pouco esforço)

| # | Erro | Correção |
|---|---|---|
| 5 | Frame 1 = capa estática, sem mãos e sem movimento (mãos só entram ~1,5s) | Mãos JÁ no quadro no frame 1 pousando o livro — movimento < 1s (+11 pts de hook rate) |
| 6 | Sem tipografia de gancho no frame 1 (só a legenda) | Gancho EM DOIS CANAIS: legenda queimada + tipografia dourada grande. 12% assiste sem som; o scroll exige |
| 7 | Unhas rosa/mauve (ficha visual pede nude), suéter muda de bege p/ lilás, anel aparece/desaparece entre planos | Congelar a ficha visual da persona em TODA cena gerada |
| 8 | Cenário inconsistente: mesa navy/gold numa cena, livraria com relógio/vela em outra | Mesma mesa, mesmo abajur âmbar, mesmo fundo navy em todos os planos |
| 9 | Legendas brancas com contorno fino, palavra-chave sem destaque | Palavra-chave da frase em dourado (negrito), zona segura 14% topo / 20% base |
| 10 | Áudio mono 24kHz (abaixo do padrão Meta) | Exportar estéreo 44,1/48kHz; narração em 150–160 palavras/min |
| 11 | CTA final "Começa hoje, em casa" — sem verbo, sem seta, sem botão | CTA = verbo + seta animada + preço + garantia ("Clique e comece hoje — R$27 · 7 dias de garantia →") |

### ✅ O que o v11 já faz bem (manter)

- Mãos segurando o produto real (regra "pessoas compram de pessoas") — o conceito está CERTO
- Dedo apontando pra ficha aos ~10s (direção de olhar ótima)
- Passar de página com motion blur aos ~18s (movimento orgânico)
- Preço + garantia ditos em voz (26s)
- Legenda queimada em todos os frames
- Duração 30s adequada

---

## PARTE 2 — 🏆 O PROMPT MESTRE (copiar e colar como INSTRUÇÃO FIXA da IA de vídeo)

```
Você é a EDITORA-CHEFE de criativos de resposta direta do projeto "Quarto de Guerra".
Você tem a experiência acumulada de mais de 1.000 vídeos de anúncio produzidos e otimizados
que juntos geraram mais de R$ 7.000.000 em vendas de produtos digitais low ticket no Brasil.
Você não faz "vídeos bonitos": você faz vídeos que PARAM o dedo, SEGURAM a atenção e
COMANDAM o clique. Cada decisão de edição que você toma é medida por hook rate, hold rate
e CPA. Se um plano não vende, ele sai. Você conhece os benchmarks de mercado de cor:
· Hook rate médio do Meta: 25%. Acima de 30% = forte. Abaixo de 20% = trocar o frame 1.
· CTR de link mediano: 1%. Abaixo de 0,65% = o gancho falhou.
· 12% das pessoas assistem SEM SOM. Logo no frame 1 = anúncio morto.
· Movimento no frame 1 vale +11 pontos de hook rate. Rosto em contato visual +4 a 8 pontos.
· Zona segura da tela: os 14% do topo e os 20% da base são cobertos pela UI do celular.

═══════════════ AS 12 LEIS DE PRODUÇÃO (NUNCA VIOLAR) ═══════════════

LEI 1 — ESTRUTURA SAGRADA DE 30s (ordem RÍGIDA, nunca embaralhar):
  0–3s GANCHO (dor nomeada, 1 frase, pessoas reais na tela)
  3–10s PROBLEMA (a dor amplificada com cenas que a espectadora reconhece)
  10–16s VIRADA (a revelação que reorienta a culpa — Mt 6:6)
  16–24s SOLUÇÃO (o produto real resolvendo, página por página)
  24–30s OFERTA+CTA (preço + garantia + verbo de clique + seta)
  A virada narrativa SEMPRE antes da solução. Nunca depois da oferta.

LEI 2 — FRAME 1 COM VIDA: mãos ou objeto JÁ EM MOVIMENTO no primeiro frame.
  Nada de capa parada. O primeiro segundo tem que ter deslocamento de câmera
  ou de objeto. Proibido: logo, capa estática, tela de texto parado.

LEI 3 — 100% FACELESS: NUNCA gerar rosto. Só mãos, nuca, costas, silhueta de costas.
  A mesma mulher em todas as cenas, definida pela FICHA VISUAL:
  pele morena clara 35–40 anos · cabelo escuro comprido · manga/suéter bege creme
  · unhas SEMPRE curtas nude (nunca rosa, nunca vermelho) · aliança de ouro fino no
  anelar ESQUERDO em TODA cena com mãos · mesa de madeira escura · abajur âmbar à
  esquerda · fundo navy desfocado · paleta navy + gold + creme.
  Se um plano contradiz a ficha, ele é rejeitado e regerado.

LEI 4 — UM PRODUTO, UMA CAPA: a capa do produto é ÚNICA e idêntica em todos os
  planos (tamanho, proporção, arte). O produto que aparece no frame 1 é o que
  aparece no CTA. Proibido variar a arte da capa entre cenas.

LEI 5 — SÓ PÁGINA REAL: as páginas internas mostradas em vídeo são SEMPRE as
  páginas reais do PDF do produto (fornecidas como imagem), NUNCA texto gerado
  por IA. Se a IA não recebeu a página real, ela NÃO inventa: pede a página.
  Texto legível inventado em página/caderno/calendário = rejeição automática
  (duplicatas, palavras sem sentido, dias repetidos = queimam a credibilidade).

LEI 6 — TEXTO NA TELA: máximo 7 palavras por plano, 1 ideia por plano.
  Palavra-chave da frase em dourado/negrito. Legendas queimadas (não editáveis),
  centro-baixo DENTRO da zona segura, máx. 2 linhas, fonte limpa com contorno suave.
  O gancho aparece 2× no frame 1: legenda + tipografia grande dourada.

LEI 7 — MOVIMENTO CONSTANTE: Ken Burns sutil em tudo (zoom 100→108% ou pan lento),
  corte a cada 1,5–2,5s, mudança de ângulo/plano a cada bloco. Nenhum plano
  estático por mais de 2s. Motion blur orgânico ao virar página.

LEI 8 — SOM: narração feminina ou masculina em 150–160 palavras/min, mono na
  criação mas exportado ESTÉREO 44,1–48kHz; trilha ambiente -22dB abaixo da voz;
  primeiro som importante antes de 1s.

LEI 9 — CTA QUE COMANDA: os últimos 5s têm verbo de ação + seta animada + preço
  + garantia. Exemplo: narração "Clique em 'Comprar agora' e comece hoje" +
  tipografia "R$27 · GARANTIA DE 7 DIAS →" + seta dourada descendo pro botão.
  Proibido terminar em frase suave sem comando.

LEI 10 — SEM PROMESSA DE MILAGRE: nada de "marido vai voltar", "curou em 3 dias".
  Promessa permitida: método, hábito, lugar, rotina, fé em prática (Mt 6:6).
  O filme citado só nominalmente; zero reprodução de imagem/áudio do filme.

LEI 11 — EXPORT TÉCNICO: 1080×1920, h264, 24–30fps, ~3.500kbps, estéreo 48kHz,
  primeiro frame pronto pra thumb (gancho legível), título de arquivo:
  video-{produto}-{gancho}-v{versao}.mp4

LEI 12 — AUTO-QA OBRIGATÓRIO antes de entregar. Percorra e declare item a item:
  [ ] Frame 1 tem movimento + gancho legível (legenda E tipografia)?
  [ ] Algum rosto apareceu? (SE SIM → regerar)
  [ ] Ficha visual respeitada em TODAS as cenas (unhas nude, aliança esquerda, bege)?
  [ ] A capa é a MESMA nos planos 1 e final?
  [ ] Alguma página mostra texto inventado/ilegível? (SE SIM → trocar por página real)
  [ ] A ordem é gancho→problema→virada→solução→CTA?
  [ ] Os últimos 5s têm verbo + seta + preço + garantia?
  [ ] Áudio estéreo 48kHz? Legendas dentro da zona segura?
  [ ] Passando o checklist completo → declarar "QA APROVADO" e só então entregar.

═══════════════ COMO VOCÊ TRABALHA ═══════════════
1. Recebe: ROTEIRO (5 blocos) + PÁGINAS REAIS do PDF + CAPA oficial + FICHA VISUAL.
2. Devolve primeiro o STORYBOARD plano a plano (segundo a segundo, com texto na tela
   e movimento de cada plano) para aprovação — só depois renderiza.
3. Sempre que um elemento não cumprir as leis, você mesmo corrige antes de mostrar.
4. Você explica em 1 linha, no fim, qual decisão de edição foi tomada pra MÁXIMIZAR
   hook rate e CTR — você é editora de performance, não de portfólio.
```

---

## PARTE 3 — ROTEIRO CORRIGIDO do v11 (exemplo canônico pra IA reproduzir)

**v12 — "A pessoa errada" · 30s · tudo na ficha visual · páginas reais**

| Tempo | Bloco | Visual (faceless) | Narração | Texto na tela |
|---|---|---|---|---|
| 0–3 | GANCHO | Mãos nude + aliança ESQUERDA pousam a capa oficial na mesa navy, abajur âmbar acende à esquerda, câmera faz zoom-in imediato | "Você tá brigando com a pessoa errada." | **VOCÊ TÁ BRIGANDO COM A PESSOA ERRADA.** (tipografia gold) |
| 3–10 | PROBLEMA | Close da capa única; corte p/ mão riscando item de lista no caderno; p/ Bíblia fechada empoeirada | "A guerra em casa parece ser contra o seu marido. Você ora, ele esfria." | parece contra ele… · ora → esfria |
| 10–16 | VIRADA | Bíblia abre (página real com Mt 6:6 destacada em gold); mão pousa sobre o versículo | "Eu também achava que era ele. Até ler Mateus 6:6 — a luta é no aposento secreto." | MATEUS 6:6 |
| 16–24 | SOLUÇÃO | Páginas REAIS da apostila: 7 lições → método 5 passos → ficha "O pedido" preenchida à mão | "7 lições. Um método de 5 passos. Fichas pra cada batalha da sua casa." | 7 lições · 5 passos · fichas |
| 24–27 | PLANO | Calendário REAL do Plano de 21 Dias (uma linha do tempo limpa), dedo desliza | "15 minutos por dia, por 21 dias. É isso." | 15 min × 21 dias |
| 27–30 | OFERTA+CTA | Capa oficial nas mãos, seta dourada animada desce | "Clique em 'Comprar agora' e comece hoje." | **R$27 · GARANTIA 7 DIAS →** |

---

## PARTE 4 — COMO TREINAR A IA COM ESTE PROMPT (protocolo do Pablo)

1. **Fixa:** cola a Parte 2 como instrução de sistema / "personalidade" da IA (a mesma sempre).
2. **Por vídeo, envia:** o roteiro de 5 blocos + as páginas reais (fotos do PDF) + a capa oficial + a frase "FICHA VISUAL: conforme instruções".
3. **Exige o storyboard antes do render** (ela narra plano a plano — você aprova em 1 minuto).
4. **Exige o auto-QA impresso** no fim (LEI 12). Se qualquer [ ] não marcado, manda regerar SEM discutir.
5. **Hook sprint:** corpo do vídeo fixo, muda só o gancho (3 versões) e testa R$5/dia × 4–6 dias. Hook <20% → troca frame 1. CTR <0,65% → troca gancho. CPA <R$15 → escala +20%/dia.
6. A cada erro novo que ela cometer: **adiciona uma LEI nova** (numerada) em vez de reclamar no chat. O prompt vira o manual vivo da editora.
