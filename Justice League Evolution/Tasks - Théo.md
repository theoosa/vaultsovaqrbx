---
tipo: tasks
projeto: Justice League Evolution
responsavel: Théo
papel: back-end, mecânicas, animação, sistema inovador
atualizado_em: 2026-11-22
tags: [roblox, justice-league-evolution, tasks, sistema-solar/lua, orbita/p6]
orbita: lua
planeta: ["[[Planeta 6 - Métricas e Processo]]", "[[Planeta 7 - Produção - Arte e Técnica]]"]
---

# Tasks — Théo (back-end, mecânicas, animação, sistema inovador)

Hub: [[Projeto - Justice League Evolution]] · Design: [[Design - Core Loop e Sistemas]] ·
Contrato: [[Contrato de Integração - Back x Front]] · Parceiro: [[Tasks - Pedro]] · Agenda: [[Cronograma - Testers 25-11 e Lançamento 26-11]]

**Como funciona (✅ 22/11):** tudo é feito **pela IA de cada um**. Cada um cuida só da própria parte, sem fazer prompt
para o outro e sem reunião para decidir detalhe. A IA lê o [[Design - Core Loop e Sistemas]] e o
[[Contrato de Integração - Back x Front]] e segue os padrões que estão lá. O Théo só valida o resultado.
**Como usar:** marque `[x]` ao terminar e escreva a data. Se travar, anote embaixo da task com ⚠️.

## Domingo 22/11
- [ ] **T01 · Projeto base + Config + save** — P0
  - Place novo com a estrutura do contrato, `Shared.Config` com o balanceamento v0, save de dados (Força, Vitórias,
    Rebirths, EtapaMax, Inventário) com sessão travada e autosave.
  - Pronto quando: entrar, ganhar Força, sair, voltar e o valor continuar lá.

## Segunda 23/11
- [ ] **T02 · Treino** — P0 · estações (`Mult`, `RebirthMin`), ganho parado + clique, limite de taxa no servidor,
  fórmula `base × rebirth × herói × pets × boosts`.
- [ ] **T03 · Rebirth** — P0 · zera a Força, multiplicador permanente, libera estações, o Mundo 2 e slots de pet.
- [ ] **T04 · Combate** — P0 · ataque por clique, **dano calculado no servidor** (como o `BasicHit` do Fight a
  Goblin), números de dano, hit-stop, pitch subindo no combo + aleatório 0,92–1,08 (Tap #02, #05).

## Terça 24/11
- [ ] **T05 · Etapas** — P0
  - Muro → **2 waves de 4 inimigos** → chefe sozinho nas etapas 5/10/15 → pad de vitórias. **Só vale a maior**:
    pegar as vitórias da etapa leva ao lobby; seguir em frente arrisca. **Morrer não tira nem dá nada.**
  - **Etapas individuais:** o servidor guarda vida, wave e etapa de cada jogador e valida os golpes; os inimigos só
    aparecem para o dono.
  - Pronto quando: as etapas 1–15 de Gotham forem jogáveis de ponta a ponta.
- [ ] **T06 · Animações** — P0 · combo de ataque, treino por estação, reação e morte dos inimigos, intro e ataques
  telegrafados dos 6 chefes. **Conferir no avatar real em Play**, não só no boneco (lição do Fight a Goblin).
- [ ] **T07 · Sistema de heróis** — P0 · compra em sequência com Vitórias, troca de avatar (modelos do Pedro),
  multiplicador, `HeroiAtual`.
- [ ] **T08 · Sistema do Abismo** — P0
  - Portal com requisito, grupo de 1–4 (amigos ou fila), andares → câmaras → ondas com os inimigos reciclados,
    cronômetro, 1–3 estrelas, vida escalando com o grupo, modificador semanal, recompensas, ranking e reset.
  - Pronto quando: 2 jogadores entrarem juntos, limparem um andar e ganharem as estrelas.

## Quarta 25/11 (manhã → testers à tarde)
- [ ] **T09 · Sistema de pets** — P0 · ovo por mundo, sorteio no servidor, `ResultadoOvo` para a animação do Pedro,
  slots por rebirth, multiplicador.
- [ ] **T10 · Ganchos de retenção** — P0 · like + favorito + grupo, presentes por tempo, códigos, diária, ranking.
- [ ] **T11 · Monetização** — P0 · passes e produtos do Design (seção 9), `ProcessReceipt` à prova de duplicação.
  **Criar no Roblox só com o OK do Théo.**
- [ ] **T12 · Funil de analytics** — P0 · entrou → 1º treino → 1ª etapa → 1ª vitória → 1º herói → 1º rebirth → Mundo 2.
- [ ] **T13 · Playtest + build dos testers** — P0 · caminho completo do zero, metas de tempo do Design, celular fraco,
  teste sem som.

## Quinta 26/11 — lançamento
- [ ] **T14 · Correções dos testers + publicar** — P0
- [ ] **T15 · Admin abuse no lançamento** — P0 · comando de boost global (2x/3x) e evento ao vivo (#10, #11)

## Sistema inovador
- [ ] **T16 · Sistema inovador** — P0 · entra no lançamento. O desenho ainda será discutido. Ideias em
  [[Design - Core Loop e Sistemas#7. Sistema inovador ❓ (do Théo)]].
