---
tipo: estudo-de-video
canal: "@lihfolk (TikTok)"
formato: 2 vídeos (205 s e 125 s); o link ZSpE5krRn é duplicata do ZSpE5Jsun
estudado_em: 2026-11-21
fonte_transcricao: legendas automáticas do TikTok (ASR, inglês)
tags: [roblox, ia, 3d, vfx, animacao, inimigos, thumbnails, ctr, ads, sistema-solar/cometa, orbita/p7]
orbita: cometa
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]", "[[Planeta 5 - Marketing e Lançamento]]"]
---

# @lihfolk — Modelos com IA e thumbnails de alto CTR

## Vídeo 1 — Geração de modelos, VFX e animações com IA (vt.tiktok.com/ZSpE5Jsun)
- **Blender ou Claude Design?** Na opinião dele, Claude Design: mais simples, e conectar ao Blender gasta muito mais
  tokens pra uma diferença de resultado que ele acha pequena. *(Opinião; nosso pipeline atual é Blender e funciona.)*
- **Prompt de arma:** "espada Roblox-ready com VFX, 4 ataques (1 slash básico, 2 avançados, 1 ultimate), efeitos
  pesados e vibrantes, animações fluidas e ágeis **na mesma cor do raio da arma**, uma lâmina como ninguém viu, efeitos
  compatíveis com o Roblox, importação 1:1". Depois ele separou: **lâmina primeiro, animações à parte**.
- **Inimigos com conjunto completo de animações:** ataques, **block, dodge (de qualquer lado), hit de vários ângulos,
  stagger, stun, knock-up, morte e spawn**. Cada inimigo com **tema** por zona.
- **Deixe o Claude fazer perguntas:** peça pra ele perguntar o máximo possível (~10 perguntas por inimigo) antes de gerar.
- Gerou ~10 inimigos usando ~30% da cota.
- Entrega: um **`installer.lua`** que roda na Command Bar do Studio, rigga o modelo e importa as animações; depois o agente
  conecta tudo.

## Vídeo 2 — Thumbnails de alto CTR (vt.tiktok.com/ZSpEPTaE1)
- **Use IA sem culpa.** Ninguém dá ponto extra por fazer thumbnail no Blender. Ele diz tirar **4–6% de CTR** de forma
  consistente.
- **Processo:**
  1. Pesquisar o próprio nicho no Roblox (ex.: "plus 1").
  2. Pegar **5–7 thumbnails** de sucesso pra adaptar.
  3. **As mais simples performam melhor:** dois painéis, ou uma só representação visual do jogador evoluindo.
  4. Dar a thumbnail ao ChatGPT e pedir a troca pro tema do seu jogo ("jogador segurando uma bola de futebol"). Resultados
     citados: 4,4–4,5% de CTR.
  5. Rodar ads com as ~7 por **1 dia**, cortar as 3–4 piores. **Se todas ficarem abaixo de 3%, refazer do zero.**

## Insights acionáveis
- [ ] Inimigos e bosses com pacote completo: block, dodge, hit direcional, stagger, stun, knock-up, morte e spawn.
- [ ] Animação de ataque da arma combinando com a cor do VFX dela.
- [ ] Thumbnails: adaptar as vencedoras do nicho, manter simples, testar ~7 por 1 dia e cortar abaixo de 3%.

## Relacionados
- [[00 - Conhecimento Consolidado]]
- [[08 - TikTok - skumstudio - Como rodar ads com pouco dinheiro]] (CTR e ads)
- [[01 - Tap - Jogo de 100 CCU que fez 2M Robux com IA]] (100+ thumbnails → top 10)
