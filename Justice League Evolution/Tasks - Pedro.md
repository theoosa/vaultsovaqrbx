---
tipo: tasks
projeto: Justice League Evolution
responsavel: Pedro
papel: front-end, interface, mapa, modelos de personagem
atualizado_em: 2026-11-22
tags: [roblox, justice-league-evolution, tasks, sistema-solar/lua, orbita/p6]
orbita: lua
planeta: ["[[Planeta 6 - Métricas e Processo]]", "[[Planeta 7 - Produção - Arte e Técnica]]"]
---

# Tasks — Pedro (interface, mapa, modelos)

Hub: [[Projeto - Justice League Evolution]] · Design: [[Design - Core Loop e Sistemas]] ·
Contrato: [[Contrato de Integração - Back x Front]] · Parceiro: [[Tasks - Théo]] · Agenda: [[Cronograma - Testers 25-11 e Lançamento 26-11]]

**Prioridade:** P0 = sem isso não lança · P1 = lança melhor com isso · P2 = vira update se não couber.
**Como usar:** marque `[x]` ao terminar e escreva a data. Se travar, anote embaixo da task com ⚠️.
**Regra de ouro:** use **os nomes do contrato** em tudo (pastas, partes, telas), senão o código do Théo não acha.

## Domingo 22/11 (noite)
- [ ] **P01 · Fechar o contrato com o Théo** — P0 · ~1h
  - Ler juntos o [[Contrato de Integração - Back x Front]].
- [ ] **P02 · Guia de estilo** — P0 · ~2h
  - Paleta, fontes e ícones com a identidade da DC (licença comprada, sem aprovação prévia). Referência: a UI dos jogos
    de 100k+ CCU do gênero (Venom Evolution) e a de jogos grandes em geral (adamdoesroblox, @phoxik #10).
  - Teste "isso é IA?": UI, modelos e mapa no **mesmo estilo** (#05).

## Segunda 23/11
- [ ] **P03 · Lobby do Mundo 1** — P0 · ~5h
  - Spawn, **7 estações de treino com visual por tier** (a estação melhor tem que *parecer* melhor), loja de heróis,
    loja de pets, ranking, portal do Mundo 2 (fechado), placas de "Grupo 2x" e "VIP".
  - ✅ **Gotham City:** noturna, becos, telhados, docas, **Asilo Arkham ao fundo**. Estações de treino com cara de
    Gotham (ex.: ringue no beco, telhado com o Bat-sinal nos tiers altos).
- [ ] **P04 · HUD + notificações + barra de chefe** — P0 · ~3h
  - Força, Vitórias, Rebirth e Mult sempre visíveis; toast grande em vitória, etapa limpa e herói novo; **botões com
    hover, clique e partículas** (@phoxik #10). **Pensar no celular primeiro.**
- [ ] **P05 · Pista do Mundo 1 (15 etapas)** — P0 · ~5h (começa seg, termina ter de manhã)
  - Para cada etapa: **muro opaco com o número e a Força recomendada** (SurfaceGui lendo do Config), arena, 4 spawns,
    pad de vitórias. Etapas **5, 10 e 15 = arenas de chefe** maiores e mais dramáticas.
  - Entregar a etapa 1 **primeiro** (segunda à tarde) para o Théo testar o sistema.

## Terça 24/11
- [ ] **P06 · Modelos dos heróis** — P0 · ~9h · usa os prompts do Théo (T02)
  - Lista ✅ no [[Design - Core Loop e Sistemas#5. Personagens da DC ✅|Design, seção 5]]: **19 personagens distintos**
    (os 12 de Gotham + os 7 primeiros de Metrópolis). As 5 versões evoluídas do Mundo 2 (Green Arrow, Flash,
    Mulher-Maravilha, Superman de regeneração e The Darkest Knight; o Flash do Mundo 2 é o Wally West na Cadeira de Mobius) ficam com o Théo (T21), para equilibrar as horas.
  - Ordem: os 12 de Gotham primeiro (o Mundo 1 tem que estar jogável na terça). **Fiéis ao canon** (wiki + arte oficial).
  - Rig R15 padrão, nome igual ao do Config.
- [ ] **P07 · Inimigos e chefes** — P0 · ~4h
  - **Gotham:** capangas e gangues (2 tipos) + **Pinguim, Charada e Coringa** (etapas 5/10/15).
  - **Metrópolis:** capanga da LexCorp, robô e alienígena + **Lex Luthor com armadura, Metallo e Brainiac** (etapas 20/25/30).
  - Rig R15 com Humanoid para as animações do Théo. Os mesmos modelos voltam no Abismo.
- [ ] **P08 · Lojas + Rebirth + abertura de ovo** — P0 · ~5h
  - Loja de heróis em sequência (o próximo herói em destaque, os bloqueados com cadeado e o preço); loja de pets;
    **abertura de ovo com suspense** (tremer → rachar → revelar, efeito especial nos raros, Tap #02); tela de rebirth
    mostrando "antes → depois" do multiplicador.
  - Loja estilo cardápio: o que faz, preço e por que vale (#05).

## Quarta 25/11 (manhã → testers à tarde)
- [ ] **P09 · Mundo 2 (lobby + 15 etapas)** — P0 · ~5h
  - ✅ **Metrópolis:** clara e moderna, arranha-céus, avenidas, **prédio da LexCorp** e tecnologia alienígena.
    Reaproveitar o layout de Gotham com o tema novo e estações mais fortes.
- ~~P10 · Pets~~ → passou para o Théo (T10), para equilibrar as horas. Os modelos saem por IA a partir dos prompts dele.
- [ ] **P11 · Telas de presentes, códigos, diária e loja de Robux** — P1 · ~3h
  - O presente por tempo **mostra o contador** do próximo ("Próximo presente em 2:14"): é o gancho que segura o
    jogador (#11).
- [ ] **P12 · Playtest geral com o Théo** — P0 · ~3h · celular + PC.

## Abismo (modo cooperativo, estilo Genshin) — ✅ no lançamento · terça à noite + quarta de manhã
Spec: [[Design - Core Loop e Sistemas#10. Abismo — modo cooperativo (estilo Genshin) ✅ lançamento]].
- [ ] **P15 · Mapa e UI do Abismo** — P0 · ~7h
  - Portal no lobby (com cara de "lugar perigoso"), andares e câmaras com tema próprio, arena de chefe.
  - **Sem modelos novos:** os inimigos e chefes são os mesmos das etapas (P07).
  - UI: criar/entrar em party, fila, cronômetro grande, estrelas ao fim da câmara, modificador da semana, ranking
    semanal e loja da moeda do Abismo.

## Quinta 26/11 — lançamento
- [ ] **P13 · Página do jogo** — P0 · ~3h
  - O Théo gera as **10+ thumbnails** com IA (T19). O Pedro escolhe as melhores, ajusta para o estilo do jogo, faz o
    **ícone** e o **vídeo de gameplay** da página (Tap #01). Depois, testar as thumbs com ads. Herói da DC em destaque e o número subindo (a fantasia da evolução).
- [ ] **P14 · Correções visuais dos testers** — P0
