---
tipo: execucao
projeto: Justice League Evolution
tarefa: T12
atualizado_em: 2026-11-28
tags: [roblox, justice-league-evolution, T12, analytics, funnel, execucao, sistema-solar/lua, orbita/p6]
---

# T12 — Analytics e funil: execução (28/11/2026)

Fontes: [[T12 - Prompt Mestre Claude]] · [[T12 - Analytics e funil - Pesquisa]] · [[00 - Conhecimento Consolidado]] (Sol e planetas 1, 2, 4, 6) · [[07 - TikTok - Jay - Core loop, D1 e habilidade de game design]] · [[09 - TikTok - Jaymeal - Bounce rate e playtime]] · [[11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer)]] · guia oficial de AnalyticsService (skill rbx-instrument-analytics) · decisões do Théo ([[Design - Core Loop e Sistemas]], metas de duração).

## 1. Estado das subtarefas
| Subtarefa | Estado | Evidência |
|---|---|---|
| T12.1 eventos e nomes | ✅ PASSOU | Contrato abaixo e no [[Contrato de Integração - Back x Front#Analytics (T12, 28/11)]] |
| T12.2 primeiro evento sem dados pessoais | ✅ PASSOU (Studio) | `ExperienceJoined` é sempre o 1º do rastro; campos só com IDs do Config |
| T12.3 progressão e abandono por etapa | ✅ PASSOU (Studio) | Entrada, limpeza, coleta e abandono separados; recusas não emitem |
| T12.4 conferir em sessão de teste | ⛔ **BLOQUEADO** | Precisa de um place **publicado** e privado/de teste + *Creator Hub → Analytics → View Events*. Studio não envia eventos |

**T12 não está pronta** até o T12.4 ter a captura do View Events.

## 2. Decisão do Théo (28/11): ordem do funil
O prompt mestre punha o treino como passo 2, mas o tutorial do Design manda o jogador à etapa primeiro. Como o Roblox marca passos anteriores como feitos quando um posterior chega, o Théo escolheu a **ordem do tutorial**:

`1 ExperienceJoined → 2 FirstStageEntered → 3 FirstStageCleared → 4 FirstVictoryClaimed → 5 FirstTrainingGranted`

- O passo 5 só é enviado depois do 4, nesta sessão ou deduzido do perfil (quem volta com `EtapaMax ≥ 1` e Vitórias, heróis além do Robin ou pets).
- **Números dos passos são fixos:** nunca renumerar; passo novo entra no fim.

## 3. Além do prompt: perguntas do vault que os eventos respondem
O prompt cobre "onde o jogador desiste". O vault pede mais (Théo: "use TUDO"):

| Pergunta (fonte) | Como medir |
|---|---|
| A escada 60 s → 5 min → 30 min → D1 está acontecendo? Os primeiros 15 min estão dopaminérgicos? Gotham ~40 min e Metrópolis ~60 min? (Jay #07, metas de duração (Gotham ~40, Metrópolis ~60 min), [[Auras - Sistema e Rebalance 28-11]]) | **value = segundos de jogo da conta** em `StageFirstCleared`, `HeroAcquired`, `AuraUnlocked`, `RebirthCompleted`, `World2Unlocked`. Compara direto com o simulador (`auras_fortes.txt`) |
| Existe parede no mid game, e onde? (Tap #02) | `StageCleared` value = **segundos de luta** por etapa; `StageAbandoned` por etapa e motivo |
| O "pegar agora ou arriscar" funciona? (#11) | `VictoryClaimed` value = etapas limpas antes de coletar; `StageAbandoned` value = etapas limpas que o jogador perdeu ao desistir/morrer |
| As ofertas de Robux convertem? (Tap #02: conversion rate pesa no algoritmo) | Funil recorrente **`RobuxOffer`**: Prompted → Purchased, com a oferta (pad 2x, cada ovo Robux, ampliação) e o mundo. O painel de produtos conta vendas, não a conversão do prompt |
| "Sempre um presente a minutos de distância" funciona? A comunidade cresce? (#11, Tap #04) | `RewardClaimed`: presente por tempo, diária, grupo e código (qual código veio de qual vídeo/live) |
| Qual herói o público prefere? Serve para a thumbnail e o TikTok (fantasia/PTR, Tap #01, momentumcash #05) | `HeroEquipped` com Source - Manual (reequipar um herói mais fraco = preferência), `AuraEquipped` |
| Para onde vão as Vitórias? (heróis vs. ovos, pesquisa T09) | Economia `Wins`: fontes (pad, pad 2x, diária) e gastos (heróis, ovos), com saldo depois |

Não duplicado de propósito (já está nos painéis do Roblox): DAU, sessão, retenção D1/D7, 5/10 min da 1ª sessão, receita e vendas por produto, aquisição.

## 4. Contrato final
**Módulo:** `ServerScriptService.Server.Analytics` (+ `AnalyticsBootstrap`). É o único que chama o `AnalyticsService`:
- tudo em `pcall`, sem yield e sem mexer no perfil;
- um aviso por tipo de falha, sem dados do jogador;
- sem remote novo e sem histórico em DataStore;
- no Studio guarda um rastro local, lido pelo `Analytics.AnalyticsDebug` (`trace`, `clear`, `reached`).

**Campos:** `CustomField01..03`, sempre no formato "Dimensão - valor" e com baixa cardinalidade:
- World 1–2, Stage 01–30, Hero (24), Aura (12), Egg (8), Pet (48);
- Rarity, Reason, Source, Offer, Reward, Id (código/dia/presente), Type.
- Nunca nome, UserId, chat ou GUID.

| Tipo | Nome | Quando (commit real) | Campos | value |
|---|---|---|---|---|
| Funil 1ª jornada | passos 1–5 | ver seção 2 | — | — |
| Funil recorrente | `RobuxOffer` 1 Prompted / 2 Purchased | janela aberta / recibo concedido pelo ProductService | Offer, World | — |
| Custom | `StageEntered` | `tryEnter` aceitou | World, Stage | — |
| Custom | `StageCleared` | todas as waves/chefe derrotados | World, Stage, Type | s de luta |
| Custom | `StageFirstCleared` | 1ª vez que a conta limpa a etapa (`EtapaMax` sobe) | World, Stage, Type | s de jogo da conta |
| Custom | `StageAbandoned` | visita acabou **com luta ativa**: Leave, Death, Reset, Travel, Disconnect | World, Stage, Reason | etapas limpas perdidas |
| Custom | `VictoryClaimed` | pad pagou (Normal) ou recibo do pad 2x (Robux2x) | World, Stage, Pad | etapas limpas na corrida |
| Custom | `HeroAcquired` | compra nova aceita | Hero, World | s de jogo |
| Custom | `HeroEquipped` | herói ativo mudou | Hero, World, Source (Purchase/Manual) | — |
| Custom | `AuraUnlocked` | aura liberada por compra de herói (não na releitura ao entrar) | Aura, Hero | s de jogo |
| Custom | `AuraEquipped` | troca manual de aura | Aura, Source | — |
| Custom | `RebirthCompleted` | `RebirthRules.apply` deu certo | Rebirth - n, World | s de jogo |
| Custom | `World2Unlocked` | acesso a Metrópolis passou de falso para verdadeiro | World | s de jogo |
| Custom | `WorldEntered` | `data.Mundo` mudou de verdade | World | — |
| Custom | `PetHatched` | um por pet, depois de cobrado/concedido | Egg, Rarity, Source (Wins/Robux/Gift) | — |
| Custom | `PetEquipped` | pet entrou no loadout (manual ou "equipar melhores") | Pet, Rarity, Source | — |
| Custom | `RewardClaimed` | presente/diária/grupo/código concedido | Reward, Id, Type | — |
| Economia `Wins` | Source Gameplay / IAP / TimedReward | pad (sku = etapa), pad 2x (DoubleWinsPad), diária (DailyDayN) | — | quantia e saldo depois |
| Economia `Wins` | Sink Shop | herói (sku = herói, só com preço > 0), ovo de Vitórias (sku = ovo) | — | quantia e saldo depois |

**Orçamento usado:**
- 15 de 100 nomes custom;
- 2 de 10 funis (onboarding + RobuxOffer);
- 1 de 10 moedas;
- 3 tipos de transação do enum.
- Rate limit: são eventos por mudança de estado (≈ 2–3 por etapa), nunca por tick ou clique. O treino só envia uma vez.

**Arquivos alterados:**
- **Novos:** `Server.Analytics` e `Server.AnalyticsBootstrap`.
- **Ligados ao Analytics:** `StageService`, `TrainingServer`, `HeroService`, `RebirthService`, `WorldService`, `PetService`, `RewardService` e `AuraService`.

## 5. Prova no Studio (rastro local + "AnalyticsService: … event fired" no Output, sem erros)
**Primeira jornada:**
- Treinar **antes** da 1ª Vitória não envia o passo 5.
- A ordem saiu 1 → 2 → 3 → 4 → 5.
- Coletar não gera abandono.

**Etapas:**
- 15 clears seguidos registraram cada `StageEntered`/`StageCleared` uma vez.
- Sair da zona depois de limpar não é abandono.
- Abandono com luta ativa: Leave, Death e Travel, um evento cada. Morrer não duplica com o respawn.
- Morrer na etapa 3 depois de limpar 2 → `StageAbandoned` com value 2.

**Recusas que não emitem nada:**
- herói fora de ordem;
- herói já equipado;
- rebirth sem Força;
- Metrópolis bloqueada;
- ovo inválido;
- ovo Robux com política restrita;
- pet já equipado;
- "equipar melhores" sem mudança;
- recibo repetido (pad 2x e ovo);
- diária repetida.

**Sucessos:**
- Robin (grátis, sem economia) e Batgirl (Sink 3, saldo 1998 certo).
- Ovo de 10 V (Sink + PetHatched), pet equipado.
- Rebirth, `World2Unlocked` ao limpar a etapa 15, `WorldEntered` 2.
- Pad 2x (VictoryClaimed Robux2x + Source IAP).
- Ovo Robux 3x (3× PetHatched, Source Robux).
- Funil RobuxOffer Prompted → Purchased.
- Diária (TimedReward + RewardClaimed), código UPDATE1.
- AuraUnlocked na Batgirl.

**Valores conferidos:** os segundos de jogo crescem (8 → 19 → 28 → 45 s), luta de 2,7 s, etapas arriscadas 1 e 2.

**NÃO TESTADO:**
- abandono por **desconexão** (o rastro morre junto com o Play);
- dedução de passos numa **reconexão real**;
- ovo **de presente** (o mesmo helper do ovo Robux);
- `AuraEquipped` manual com duas auras;
- **recepção real** no Creator Hub (T12.4).

## 6. Como fechar o T12.4 (Théo)
1. Publicar num place de **teste** privado (não na produção) ou num servidor privado da versão publicada.
2. Jogar a jornada: etapa 1 → pad → treino → Robin → Batgirl → abrir ovo → morrer numa etapa → rebirth.
3. Creator Hub → Analytics → **Funnel / Custom / Economy → View Events**. Os eventos aparecem em ~1 min; os gráficos em até 24 h.
4. Guardar o print aqui e marcar o T12.4.

## 7. Painéis para olhar primeiro depois do lançamento
1. **Onboarding:** queda entre os passos 1 → 2 → 4. Se o 2 cair, o problema é fantasia, PTR ou tutorial (Jay #03); se o 4 cair, é o pad.
2. **`StageFirstCleared` por etapa, mediana do value:** compare com o simulado (Gotham ~41 min na etapa 15, Metrópolis ~57 min depois disso) e com os 15 min dopaminérgicos (8 heróis e 4 auras).
3. **`StageAbandoned` por etapa + `StageCleared` value:** onde a luta fica longa e o jogador desiste. É a parede do mid game.
4. **Economia Wins:** ovos vs. heróis. Se os ovos dominam, a sequência de heróis está cara.
5. **RobuxOffer:** conversão do pad 2x; serve de base para o starter pack de 72 h da T11.

## 8. Extensão 28/11: funis de progresso por conquista
O Théo pediu um rastreador de cada conquista. Entraram 4 funis por trilha (StageProgress, HeroesGotham, HeroesMetropolis, Rebirths) e o evento `PlayerLeft` (onde estava ao sair e há quanto tempo sem progredir). Orçamento: 16 de 100 nomes custom, 6 de 10 funis. Leitura, valores esperados e alavancas de conserto: [[Funil de Progresso - Guia de leitura e conserto]].
