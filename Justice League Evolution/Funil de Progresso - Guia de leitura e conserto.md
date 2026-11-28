---
tipo: guia
projeto: Justice League Evolution
atualizado_em: 2026-11-28
tags: [roblox, justice-league-evolution, T12, analytics, funnel, balanceamento, retencao, sistema-solar/lua, orbita/p6]
---

# Funil de Progresso — guia de leitura e conserto

> Pedido do Théo (28/11): "pra cada realização do jogo, um tracker perfeito de funil, para ver em que fase os players estão saindo, trackear e consertar/balancear".
> Implementado no Studio em cima do [[T12 - Analytics - Execução 28-11]]. Os dados reais só aparecem com o jogo **publicado** (Creator Hub → Analytics). O Studio não envia.

## 1. Por que vários funis e não um só
Um funil único com todas as conquistas em fila mentiria: cada jogador compra heróis, limpa etapas e faz rebirths em ordens diferentes, e o Roblox **marca como feitos os passos anteriores** quando recebe um passo posterior. Então cada **trilha** tem seu próprio funil, numa ordem que as **regras do jogo garantem**:

| Funil (Creator Hub → Funnels) | Passos | Por que a ordem é garantida |
|---|---|---|
| **Onboarding** | 1 Joined → 2 1ª etapa entrou → 3 1ª etapa limpa → 4 1ª Vitória → 5 1º treino depois da Vitória | Ordem do tutorial (decisão do Théo, 28/11) |
| **StageProgress** | Stage 01 … Stage 30 (1ª vez que a conta limpa cada etapa) | As etapas só abrem em sequência |
| **HeroesGotham** | 01 Robin … 12 Batman | Compra em ordem dentro do mundo |
| **HeroesMetropolis** | 01 Supergirl … 12 The Darkest Knight | Compra em ordem dentro do mundo |
| **Rebirths** | Rebirth 01 … (até 100) | Rebirth n exige o n−1 |
| **RobuxOffer** | Prompted → Purchased (por oferta) | Uma janela de compra = uma tentativa |

**Regras dos funis:**
- Cada conta percorre cada trilha uma vez (id fixo por conta e trilha), como um onboarding longo.
- **Os números dos passos nunca mudam.** Conteúdo novo (Mundo 3, etapas 31+) entra **no fim**.
- **Orçamento:** 6 de 10 funis; sobram 4 (ex.: Abismo).

**E onde a pessoa estava ao sair?** O evento **`PlayerLeft`** (Custom) é enviado quando o jogador sai:
- **Stage:** maior etapa da conta.
- **Activity:** `Fighting` (saiu no meio da luta), `PadPending` (limpou e não pegou o prêmio), `Training` ou `Lobby`.
- **Session:** `New` (conta nova) ou `Returning`.
- **value:** **segundos sem progredir** nesta sessão. Progresso = etapa nova, Vitórias, herói, aura, rebirth, Metrópolis ou pet.

O Roblox já mede duração de sessão e D1; este evento mede **onde** e **travado há quanto tempo**.

**Complementos que já existiam:**
- `StageCleared` (value = segundos de luta);
- `StageAbandoned` (motivo e etapas arriscadas perdidas);
- `StageFirstCleared`, `HeroAcquired`, `AuraUnlocked` e `RebirthCompleted` (value = segundos de jogo da conta);
- economia de Vitórias.

## 2. O esperado (simulador, config salva v79+)
Tabela completa (etapas, 24 heróis, 30 rebirths, auras; perfis base, sem pets e sem clicar):
`GoblinLord/research/progressao-sim/esperado_funis.txt`, gerada por `node esperado_funis.js`.
Compare a **mediana do value** real (segundos de jogo) com estes tempos (base, F2P, 3 cliques/s):

| Marco | Esperado | Marco | Esperado |
|---|---|---|---|
| Stage 01 | 0:24 | Rebirth 01 | 1:11 |
| Stage 05 (Pinguim) | 7:12 | Batgirl / 1ª aura | 2:22 |
| Stage 08 | 14:28 | Green Arrow (8º herói) / 4ª aura | 14:34 |
| Stage 10 (Charada) | 20:40 | Flash | 20:46 |
| Stage 15 (Coringa) | 41:04 | Wonder Woman | 28:02 |
| Stage 20 (Metallo) | 47:32 | Batman (12º) | 41:10 |
| Stage 25 (Lex) | 63:46 | Rebirth 15 | 41:10 |
| Stage 30 (Brainiac) | 98:36 | Rebirth 30 | 98:42 |

**Pontos de risco que o simulador já mostra:**
1. **Gotham, etapas 11–15:** cada etapa nova leva de 3:29 a 4:38, e não há herói entre Wonder Woman (28 min) e Batman (41 min). É o primeiro "vazio" depois dos 15 min dopaminérgicos.
2. **Entre Green Arrow (14:34) e Flash (20:46):** 6 min sem herói, logo depois da chuva de recompensas.
3. **Metrópolis, etapas 24 e 26–29:** de 5:41 a 8:28 por etapa nova (antes ~2 min), por causa da rampa ×1 → ×2. É a parede mais forte do jogo.

**Ritmo esperado (antes de ter dados reais):**
- **Primeira sessão:** quem joga ~30 min termina perto da etapa 12 (Jay #07: sessão de 20–30 min).
- **Fim do conteúdo:** termina perto dos 100 min (Gotham ~41 min + Metrópolis ~57 min).

## 3. Como ler no Creator Hub (rotina diária)
1. **Funnels → Onboarding:** qual passo perde mais gente.
2. **Funnels → StageProgress:** a maior queda entre Stage n e n+1 é a **etapa onde o jogo perde gente**.
3. **Custom → PlayerLeft:** filtre por `Stage - NN` dessa etapa e veja:
   - `Activity` (luta? pad? treino? lobby?);
   - `Session` (novos ou veteranos?);
   - a média do value (travado há quanto tempo?).
4. **Custom → StageCleared** naquela etapa: a média do value (segundos de luta) subiu muito?
5. **Custom → StageAbandoned** naquela etapa: o `Reason` (Death = difícil demais; Leave = desistiu andando) e o value (quantas etapas arriscou e perdeu).
6. **Funnels → HeroesGotham/Metropolis:** a queda entre herói n e n+1 aponta preço caro demais.
7. **Economy (Wins):** ovos vs. heróis. Se os ovos comem as Vitórias, o herói seguinte fica longe.
8. Compare a mediana de `StageFirstCleared`/`HeroAcquired` com a seção 2. Mais de 1,5× o esperado = mais lento que o planejado.

Os gráficos levam até 24 h; o *View Events* mostra em ~1 min. Olhe por coorte (dias de lançamento/update) e só mude uma alavanca por vez.

## 4. Sintoma → causa → alavanca (o "conserto")
| Sintoma nos dados | Leitura provável | Alavanca no `Shared.Config` | Base no vault |
|---|---|---|---|
| Onboarding cai em 1 → 2 (entrou e nunca entrou numa etapa) | Fantasia/PTR ou caminho até a etapa não está claro | Não é Config: seta do tutorial, thumbnail, primeiro muro visível (Pedro) | Tap #01, Jay #03, Jaymeal #09 |
| Onboarding cai em 3 → 4 (limpou e não pegou o pad) | O pad não é entendido ou o "arriscar" assusta | UI/placa do pad; `Stages.FirstWinsReward` | #11 "pegar ou arriscar" |
| `PlayerLeft` com `Activity - PadPending` alto | Saiu sem coletar: "pegar ou arriscar" mal explicado ou pad longe | Posição/placa do pad (Pedro); toast após limpar | #11 |
| StageProgress cai numa etapa + `StageAbandoned Reason - Death` alto + `StageCleared` value alto | Etapa difícil demais (parede antes da hora) | `Stages.RecommendedStrengthGrowth`, `Stages.WorldRecommendedRamp`, `Combat.NormalEnemyHealthPerRecommendedStrength` / `BossHealthPerRecommendedStrength` | Tap #02: parede só no mid game |
| Queda num chefe (5/10/15/20/25/30) | Chefe longo demais | `Combat.BossHealthPerRecommendedStrength` | Tap #02 |
| `PlayerLeft` com `Activity - Training` e value alto | Grind de treino longo demais (travado treinando) | `Training.Stations` (mult/rebirths), `Rebirth.TrainingMultiplier.Growth`, multiplicadores de aura/herói | Jay #07: sessão de 20–30 min |
| `PlayerLeft` com `Activity - Lobby`, value alto, `Session - New` | Sem objetivo claro: não sabe o que fazer depois | Presente mais perto (`Rewards.TimePlayed.Milestones`), próximo herói mais barato | #11 "sempre um presente a minutos" |
| HeroesGotham cai entre n e n+1 | Preço do herói n+1 alto demais | `heroRows` (preço) no Config | Jay #07, [[T07.1 - Catálogo de Heróis]] |
| Economia: ovos > heróis em gasto | Pets roubam o progresso de herói | Preço dos ovos (`eggRows`) | pesquisa T09 |
| Rebirths param num número | Requisito cresce mais que o multiplicador | `Rebirth.RequirementGrowth`, `Training.Stations[].MinRebirths` | [[Progressão - Auditoria completa de curva, rebirths e máquinas]] |
| StageProgress cai em 15 → 16 | Não acha Metrópolis ou o mundo assusta | Portal/menu Mundos (Pedro), `Worlds.ByNumber[2].Unlock` | — |
| RobuxOffer: Prompted alto, Purchased baixo | Oferta no momento errado ou cara | `Products.DoubleWins.PriceRobux`, preços dos ovos Robux | Tap #02: produtos baratos e recompráveis |
| Tudo bem até ~100 min e depois cai | Acabou o conteúdo | Mundo 3 / Abismo / update semanal | Jay #07: nunca deixar acabar; #11 update a cada 1–2 semanas |

**Depois de mexer:**
1. Rode o simulador de novo (`node auras_fortes.js` / `node esperado_funis.js`).
2. Atualize a seção 2 deste guia.
3. Publique e compare a coorte nova com a antiga.

Os números do Config só mudam com aprovação do Théo.

## 5. Estado e limites
- **Implementado no Studio:**
  - `Server.Analytics`: funis StageProgress, HeroesGotham, HeroesMetropolis e Rebirths, mais o `PlayerLeft`;
  - chamadas no `StageService`, `HeroService` e `RebirthService`;
  - estado da corrida em `StageService.endSession`.
- **Testado no Play (rastro local, "event fired" sem erro):**
  - Stage 01 → 02 → 03 sem repetir ao limpar de novo;
  - Heroes 01 → 03 sem repetir ao reequipar;
  - Rebirth 01 → 02;
  - `PlayerLeft` certo em Lobby, Fighting, PadPending, Training e Lobby depois de coletar;
  - o tempo sem progresso zera a cada conquista.
- **Não testado:**
  - saída real (desconexão);
  - HeroesMetropolis;
  - rebirths acima de 2;
  - **recepção no Creator Hub** (depende de publicar; mesmo bloqueio do T12.4).
- **Orçamento:** 16 de 100 nomes custom e 6 de 10 funis.
