---
tipo: tasks
projeto: Justice League Evolution
responsavel: Théo
papel: back-end, mecânicas, animação, sistema inovador, prompts
atualizado_em: 2026-11-22
tags: [roblox, justice-league-evolution, tasks, sistema-solar/lua, orbita/p6]
orbita: lua
planeta: ["[[Planeta 6 - Métricas e Processo]]", "[[Planeta 7 - Produção - Arte e Técnica]]"]
---

# Tasks — Théo (back-end, mecânicas, animação, prompts)

Hub: [[Projeto - Justice League Evolution]] · Design: [[Design - Core Loop e Sistemas]] ·
Contrato: [[Contrato de Integração - Back x Front]] · Parceiro: [[Tasks - Pedro]] · Agenda: [[Cronograma - Testers 25-11 e Lançamento 26-11]]

**Prioridade:** P0 = sem isso não lança · P1 = lança melhor com isso · P2 = vira o primeiro update se não couber.
**Como usar:** marque `[x]` ao terminar e escreva a data. Se travar, anote embaixo da task com ⚠️.

## Domingo 22/11 (noite)
- [ ] **T01 · Fechar o contrato com o Pedro** — P0 · ~1h
  - Ler juntos o [[Contrato de Integração - Back x Front]] e fechar os nomes de atributos, remotes e pastas.
  - Pronto quando: os dois concordarem e a nota estiver marcada como `status: fechado`.
- [ ] **T02 · Prompts para o Pedro** — P0 · ~2h · *destrava o Pedro na segunda*
  - Seguir o pipeline do vault: **spec numérica antes do modelo** (hero shot, turnaround, medidas, hex, o que brilha)
    e o Claude fazendo ~10 perguntas antes de gerar (lihfolk #06, #05).
  - Prompts: os 24 personagens da lista do Design, seção 5 (fiéis ao canon), inimigos (gangues de Gotham; LexCorp, robô e alienígena de Metrópolis),
    6 chefes (Pinguim, Charada, Coringa, Lex Luthor com armadura, Metallo, Brainiac), 10 pets, conceito do lobby
    e da pista de Gotham e de Metrópolis, e 10+ thumbnails.
  - Pronto quando: os prompts estiverem em `Justice League Evolution/Prompts/` e o Pedro tiver começado.
- [ ] **T03 · Projeto base + Config + Save** — P0 · ~3h
  - Place novo, estrutura do contrato, `Shared.Config` com a tabela de balanceamento v0, save de dados (Força,
    Vitórias, Rebirths, EtapaMax, Inventário) com sessão travada e autosave.
  - Pronto quando: entrar, ganhar 100 de Força na mão, sair, voltar e o valor continuar lá.

## Segunda 23/11
- [ ] **T04 · Treino** — P0 · ~3h · depende de T03
  - Estações (zona + `Mult` + `RebirthMin`), tick passivo + clique (`Remotes.Treinar` com limite de taxa no servidor),
    fórmula `base × rebirth × herói × pets × boosts`.
  - Pronto quando: as estações bloqueadas recusam o jogador e o ganho bate com a fórmula.
- [ ] **T05 · Rebirth** — P0 · ~2h
  - Requisito, zera a Força, multiplicador permanente, libera estações e o Mundo 2, slots de pet.
- [ ] **T06 · Combate** — P0 · ~3h
  - Ataque por clique, **dano calculado no servidor** (reaproveitar o `BasicHit` do Fight a Goblin: alcance e
    intervalo mínimo conferidos no servidor), números de dano, hit-stop curto, **pitch subindo no combo +
    aleatório 0,92–1,08** (Tap #02, #05).

## Terça 24/11
- [ ] **T07 · Etapas** — P0 · ~6h · depende de T06 e do mapa do Pedro (P03)
  - Toque na `Entrada` → fecha o muro → **2 waves de 4 inimigos** (Spawns S1–S4) → chefe sozinho nas etapas 5/10/15 →
    `PadVitorias`.
  - Regra ✅ **só vale a maior**: o pad entrega as vitórias **daquela** etapa e leva ao lobby. Seguir em frente arrisca.
    ✅ Morrer → volta ao lobby **sem perder e sem ganhar nada** daquela corrida.
  - ✅ **Etapas individuais:** os inimigos de cada jogador **só existem para ele**. Sugestão técnica 💡: o servidor
    guarda o estado (vida, wave, etapa) por jogador e valida cada golpe; o cliente desenha os inimigos só para o
    próprio jogador (ou o servidor os cria numa pasta por jogador e esconde dos outros). Ninguém vê, acerta ou rouba o
    inimigo do outro.
  - Pronto quando: as etapas 1–15 do Mundo 1 forem jogáveis de ponta a ponta.
- [ ] **T08 · Animações** — P0/P1 · ~5h
  - Combo de ataque genérico para todos os heróis (3 golpes), loop de treino por tipo de estação, reação a golpe e
    morte dos inimigos, intro e 2–3 ataques telegrafados por chefe.
  - Lição do Fight a Goblin: **verificar no avatar real em Play**, não só no boneco de preview.
- [ ] **T21 · Versões evoluídas do Mundo 2** — P0 · ~3h · terça
  - Green Arrow (traje blindado do Dawn of DC), **Flash Wally West na Cadeira de Mobius**, Mulher-Maravilha (armadura da Águia Dourada),
    Superman com o traje preto de regeneração e **Batman The Darkest Knight** (visual de terror suavizado para todas as idades). Gerar com IA a partir dos prompts e ajustar no estilo dos modelos do Pedro. Conferir o canon
    (wiki + arte oficial) e anotar as fontes.
- [ ] **T09 · Heróis** — P0 · ~2h · depende dos modelos do Pedro (P06) e do T21
  - Compra em sequência com Vitórias, troca de avatar, multiplicador, `HeroiAtual`.

## Quarta 25/11 (manhã → testers à tarde)
- [ ] **T10 · Pets (sistema + modelos)** — P1 · ~5h
  - Modelos: 5 por mundo, gerados com IA a partir dos seus prompts, pequenos, com `PrimaryPart` (veio do Pedro para
    equilibrar as horas).
  - Ovo por mundo, RNG no servidor, `ResultadoOvo` para a animação do Pedro, slots por rebirth, multiplicador.
- [ ] **T11 · Ganchos de retenção** — P1 · ~3h
  - Like + favorito + grupo → boost · presentes por tempo (5/10/20/30/45/60 min) · códigos · diária · ranking.
- [ ] **T12 · Monetização** — P1 · ~2h
  - Passes (2x Vitórias, 2x Força, Auto-treino, +slot de pet, Estação VIP) e produtos (poções, revive, pacotes de
    Força, starter pack 72 h). `ProcessReceipt` à prova de duplicação. **Criar no Roblox só com o OK do Théo.**
- [ ] **T13 · Funil de analytics** — P1 · ~1h
  - entrou → 1º treino → 1ª etapa → 1ª vitória → 1º herói → 1º rebirth → Mundo 2 (Jaymeal #09).
- [ ] **T14 · Playtest geral + build dos testers** — P0 · ~3h (junto com o Pedro)
  - Fazer o caminho todo do zero, cronometrar as metas (1ª vitória < 60 s, 1º rebirth ~5–8 min), ajustar o Config.
  - Teste sem som e teste em celular fraco (#05).

## Quinta 26/11 — lançamento
- [ ] **T15 · Correções dos testers + publicar** — P0
- [ ] **T16 · Admin abuse no lançamento** — P1 · comando de admin para boost global (2x/3x) e evento ao vivo (#10, #11)

- [ ] **T19 · Thumbnails com IA** — P0 · ~2h · quarta à noite
  - 10+ thumbnails a partir dos prompts do T02: herói da DC em destaque, contraste e lacuna de curiosidade (#05),
    duas cenas ou o número evoluindo (lihfolk #06). Entregar ao Pedro (P13), que escolhe e ajusta.

## Sistema inovador (o diferencial)
- [ ] **T17 · Discutir e fechar o sistema inovador** — P0 · com o Pedro, o quanto antes (ele precisa saber o que
  desenhar)
  - Ideias para a discussão em [[Design - Core Loop e Sistemas#7. Sistema inovador ❓ (do Théo)]].
- [ ] **T18 · Implementar o sistema inovador** — P0 · entra no lançamento. As horas saem depois que o desenho fechar
  (anotar aqui e no [[Cronograma - Testers 25-11 e Lançamento 26-11]]).

## Abismo (modo cooperativo, estilo Genshin) — ✅ no lançamento · terça à noite + quarta de manhã
Spec: [[Design - Core Loop e Sistemas#10. Abismo — modo cooperativo (estilo Genshin) ✅ lançamento]].
- [ ] **T20 · Sistema do Abismo** — P0 · ~7h
  - Portal com requisito, party de 1–4 (amigos ou fila), servidor/instância por grupo, andares → câmaras → ondas,
    cronômetro, 1–3 estrelas, vida escalando com o grupo, modificador semanal, recompensas (Vitórias + moeda do
    Abismo, só na primeira vez de cada estrela no ciclo), ranking semanal e reset.
  - Pronto quando: 2 jogadores entrarem juntos, limparem um andar, ganharem as estrelas e o reset semanal limpar tudo.
