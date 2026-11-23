---
tipo: estudo-de-video
canal: "vários (TikTok): @oddblockstudios, @adamdoesroblox, @phoxik.dev, @trixoitdev, @secretlyatk, @santonixs"
formato: 6 clipes curtos; 3 sem fala, analisados pelos frames e pelo texto na tela
estudado_em: 2026-11-21
tags: [roblox, ui, figma, 3d, ia, live-ops, cutscene, vfx, sistema-solar/cometa, orbita/p7]
orbita: cometa
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]", "[[Planeta 5 - Marketing e Lançamento]]"]
---

# Vários criadores — UI, 3D, animação e live ops

## @oddblockstudios — Spec de design antes do modelo 3D (vt.tiktok.com/ZSpEPPhcv, 18 s)
- Peça pro Claude escrever uma **spec de design** antes de modelar: **hero shot, diagrama explodido e turnaround**.
- Anotar **todos os números**: tamanho de cada peça, contagens exatas, hex de cada cor, **o que brilha e o que se mexe**.
- **Construir a partir da spec, não das imagens.** (Igual ao @momentumcash em [[05 - TikTok - momentumcash - Prompts de Claude para Roblox]].)

## @adamdoesroblox — "Método Claude" de UI (vt.tiktok.com/ZSpEPpfhT, 42 s)
- Entrar nos jogos de **100k–1M CCU** (Steal an Egg, Steal a Brainrot...) e **printar toda a UI**, de cada módulo.
- Pedir ao ChatGPT pra deixar as UIs com fundo transparente, depois o Claude estuda e replica via **Figma MCP**.
- Resultado: UI no padrão dos grandes jogos. *(Atenção: usar como referência de padrão, não copiar arte 1:1.)*

## @phoxik.dev — Botão de Settings animado, Figma → Studio (vt.tiktok.com/ZSpEPvvk4, 60 s)
- Receita: 2 retângulos empilhados (o de trás com stroke preto externo), gradiente cinza na frente + stroke interno em
  gradiente, **textura de stud** (tile 9%, overlay), ícone + texto com contorno preto, máscara, highlight branco com
  layer blur.
- Animações: **hover/press suaves, gleam no texto, engrenagem principal inclinando, engrenagens menores girando, stroke
  da borda rotacionando 0→360, burst de partículas no clique**.
- Plugin **Framewisp** exporta do Figma e importa no Studio.
- Lição: **até o botão mais simples ganha feedback** (hover, press, partículas). É game feel na UI.

## @trixoitdev — Painel de admin pra eventos ao vivo (vt.tiktok.com/ZSpE5LFFk, 15 s, sem fala)
- Jogo *Build An Elf Empire* (tema natalino). Mostra um **ADMIN PANEL** colorido no estilo do jogo.
- Texto na tela: **"dando OG de graça e fazendo eventos malucos ao vivo quando o jogo lançar"**.
- Lição: **live ops no lançamento** (itens "OG" exclusivos de quem estava lá + eventos acionados por admin) gera FOMO e
  conteúdo pra TikTok. Combina com o FOMO do [[09 - TikTok - Jaymeal - Bounce rate e playtime]] e com o timing de Natal do Tap #04.

## @secretlyatk — Modelos com Opus 5.5 em menos de 15 min (vt.tiktok.com/ZSpE5UDFH, 9 s, sem fala)
- Vitrine de **pedestais/ovos de gacha estilizados** (branco/dourado com cristais e anéis; azul/gelo com gotas),
  com brilhos flutuando em volta.
- Texto: "todos os modelos feitos com Opus 5.5 em menos de 15 min".
- Lição: dá pra fazer o **objeto de reveal do gacha** (pedestal + ovo + partículas) rápido com IA. Ótimo pra o suspense
  dos spins.

## @santonixs — Cutscene com VFX à venda (vt.tiktok.com/ZSpE5DxTw, 12 s, sem fala)
- "THIS INSANE ANIMATION WITH VFX IS FOR SALE": cutscene cinematográfica (céu, nuvens, câmera voando, VFX azul) no
  estilo Wuthering Waves/Genshin.
- Lição: **cutscenes compradas de animadores são um caminho** pra intro de boss ou de mundo, e esse visual "anime gacha"
  é o que o público procura.

## Insights acionáveis
- [ ] Spec numérica antes de cada modelo (já é o nosso pipeline).
- [ ] UI: estudar o padrão dos jogos top e dar feedback animado em todo botão.
- [ ] Painel de admin + itens OG + eventos ao vivo no dia do lançamento.
- [ ] Pedestal/ovo de reveal estilizado pros spins.
- [ ] Cutscene de entrada de boss (fazer ou comprar).

## Relacionados
- [[05 - TikTok - momentumcash - Prompts de Claude para Roblox]]
- [[00 - Conhecimento Consolidado]]
