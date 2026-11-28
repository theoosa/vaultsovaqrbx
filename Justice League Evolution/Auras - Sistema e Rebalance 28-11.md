---
tipo: execucao
projeto: Justice League Evolution
atualizado_em: 2026-11-28
tags: [roblox, justice-league-evolution, auras, progressao, rebalance, ui-provisoria]
---

# Auras — sistema e rebalance (28/11/2026)

> [!warning] Estado: implementado e testado no Play do Studio, **place NÃO salvo** (pedido do Théo, para revisar e ajustar antes).
> Se o Studio fechar sem salvar, tudo isto se perde. As mudanças estão listadas abaixo para refazer, se preciso.

## 1. Pedido do Théo
- Sistema de auras no modelo do **+1 Slayer Evolution** e do **+1 Anime Eyes**, mas **grátis** (como no Eyes: liberada pelo avanço).
- **1 aura a cada 2 personagens desbloqueados**, com nome ligado ao 2º herói do par, em sequência.
- Cor livre, a meu critério.
- UI digna, provisória, para o Pedro terminar.
- Rebalancear a progressão, porque as auras facilitam.
- Primeiros 15 min bem dopaminérgicos: muitos buffs, heróis, auras e pets.

## 2. O que os jogos de referência fazem (pesquisa 28/11)
- **+1 Anime Eyes** ([lista de auras, Sportskeeda](https://www.sportskeeda.com/roblox-news/all-auras-1-anime-eyes)):
  - 20 auras normais **liberadas por total de Vitórias acumuladas**: Spark 50 → Event Horizon. Na prática são grátis, pelo avanço.
  - Multiplicam o Chakra: 1,5× · 2× · 3× · 4× · 5,5× · 7× · 9× · 11× · 13× · 16× · 19× · 22× … até 68×.
  - Existem ainda auras de recompensa diária, de Robux e de moeda de evento ("+X% sobre a sua melhor aura").
  - Só uma fica equipada.
- **+1 Slayer Evolution** ([vídeo "LVL 1 Noob to MAX GOD", 2:48–3:00](https://www.youtube.com/watch?v=tUMmP6cRXcQ&t=168)):
  - Cada aura é **de um personagem**: Murata → "Polished S…", Sabito → **Fox Fires** 2×, Tanjiro → **Water and Sun** 3×, Zenitsu → **Crackling Thunder** 4×.
  - Cada uma é **comprada com Vitórias**.
  - A lista em cards mostra tarja de raridade (COMMON/RARE…), nome, personagem + preço, selo de multiplicador, ícone e botão Buy/EQUIPPED.
  - Ao comprar, aparece o popup **"NEW AURA!"** com "Sabito · 2x Power".
  - A [página do jogo](https://www.roblox.com/games/74393633879893/1-Slayer-Evolution) diz "Equip auras to multiply your Power!".
- Já registrado antes no vault: [[14 - YouTube - Eyes e Avengers Evolution - Rebirths, esteiras e progressão]] (auras como camada extra de multiplicador) e [[11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer)]].

## 3. Como ficou no JLE
- **Regra:** a aura é liberada quando o jogador **possui o herói dela** (o 2º de cada par). Como a compra é em ordem dentro do mundo, isso equivale a "a cada 2 heróis".
  - **Grátis.**
  - Só a **equipada** conta.
  - Ao liberar uma melhor, ela é **equipada sozinha**.
  - Multiplica **só o treino**, como herói e pets, e entra no `MultTotal`.
- **Aparência:** partículas em volta do personagem, visíveis para todos, com luz da cor da aura. Usam texturas nativas do Roblox; são provisórias até um VFX final.

| # | Aura | Herói (par) | Raridade | Mult. | Cor | Efeito |
|---|---|---|---|---|---|---|
| 1 | Sinal do Oráculo | Batgirl (Robin + Batgirl) | Comum | **2×** | roxo/amarelo | faíscas |
| 2 | Chama Escarlate | Batwoman | Comum | **3×** | vermelho/laranja | chama |
| 3 | Sombra Felina | Catwoman | Rara | **5×** | violeta/escuro | fumaça |
| 4 | Vento Esmeralda | Green Arrow | Rara | **8×** | verde | vento |
| 5 | Laço da Verdade | Wonder Woman | Épica | **12×** | dourado/laranja | anel |
| 6 | Cavaleiro das Trevas | Batman (clássico) | Épica | **18×** | grafite/amarelo | fumaça |
| 7 | Relâmpago de Shazam | Shazam | Lendária | **25×** | amarelo/vermelho | raio |
| 8 | Maré de Atlântida | Aquaman | Lendária | **35×** | turquesa/azul | bolhas |
| 9 | Mente Marciana | Caçador de Marte | Mítica | **50×** | verde-limão/azul | anel |
| 10 | Flecha da Aurora | Green Arrow (Dawn of DC) | Mítica | **70×** | laranja/rosa | vento |
| 11 | Asas da Águia Dourada | Wonder Woman (Águia Dourada) | Secreta | **85×** | branco/dourado | faíscas |
| 12 | Noite Sem Fim | Batman (The Darkest Knight) | Secreta | **100×** | carmesim/preto | chama |

**Multiplicadores "mais fortes" (escolha do Théo, 28/11):** Gotham ×2 · 3 · 5 · 8 · 12 · 18 e Metrópolis ×25 · 35 · 50 · 70 · 85 · 100. A 1ª versão usava a escala do Anime Eyes (×1,5 → ×22). Nomes e cores escolhidos por mim (💡): o Théo pode trocar qualquer um em `Config.Auras`.

## 4. Rebalance (simulado)
Simulador: `GoblinLord/research/progressao-sim/` (`aura_sim.js`, `auras_final.js`, resultado em `auras_final.txt`). Mesmo robô calibrado de 26/11.

| Cenário | Gotham | Metrópolis | Aos 15 min |
|---|---|---|---|
| v63 (antes, sem auras) | 46:13 | 58:52 | 5 heróis · 0 auras · 3 ovos · 7 rebirths |
| v63 + auras, sem ajuste | 42:41 | **41:27** | 5 heróis · 2 auras · 3 ovos · 7 rebirths |
| **Final** | **41:36** | **58:26** | **8 heróis · 4 auras · 5 ovos · 8 rebirths · 3 estações** |
| Final sem pets | 42:05 | 60:23 | 6 · 3 · 0 · 7 |
| Final sem clicar | 42:56 | 59:41 | 6 · 3 · 5 · 7 |
| Final com boost 2× | 40:27 | 57:18 | 8 · 4 · 9 · 8 |

**Com as auras "mais fortes" (versão aplicada, `auras_fortes.txt`):**

| Perfil | Gotham | Metrópolis | Aos 15 min |
|---|---|---|---|
| Base | **41:04** | **57:18** | 8 heróis · 4 auras · 5 ovos · 8 rebirths · 3 estações |
| Sem pets | 41:20 | 57:57 | 8 · 4 · 0 · 8 |
| Sorte alta | 40:50 | 57:09 | 8 · 4 · 5 · 8 |
| Sem clicar | 41:60 | 57:44 | 6 · 3 · 5 · 7 |
| Boost 2× | 40:14 | 56:55 | 8 · 4 · 9 · 8 |

- **Por que quase não mudou:** os dois mundos já estão no piso de refazer as etapas, então multiplicador maior só tira treino. A mesma rampa ×1 → ×2 segura Metrópolis.
- **Rampa testada:** de 1→2 até 3→8, Metrópolis fica entre 51 e 67 min. 1→2 foi a mais estável entre os perfis.
- **Momentos das auras (simulado):** 2:22 · 7:18 · 11:50 · 14:34 · 28:02 · 41:10 em Gotham; em Metrópolis 45:46 · 49:44 · 60:35 · 70:27 · 93:57; a última (×100) fica para depois da etapa 30.
- **Testado no Play:** aura ×2 com Batgirl; ×12 com Wonder Woman, `MultTotal` 216 (herói 18 × aura 12); equipar a de ×2 cai para 36; sem erros no console.

**A tabela acima desta (×1,5 → ×22) é da 1ª versão, mantida como histórico.**

**Mudanças no Config:**
1. **Preços de Gotham** (Vitórias). Os 8 primeiros ficaram baratos para a chuva de recompensas dos 15 min; depois, o grind:

   | Herói | Robin | Batgirl | Nightwing | Batwoman | Red Hood | Catwoman | Harley | Green Arrow | Flash | WW | Superman | Batman |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|
   | Antes (painel 25/11) | 0 | 9 | 18 | 45 | 290 | 730 | 1.800 | 4.500 | 38.000 | 95.000 | 238.000 | 1.490.000 |
   | Agora | 0 | 3 | 8 | 20 | 50 | 120 | 300 | 450 | 3.000 | 12.000 | 40.000 | 250.000 |

   Com os preços antigos, o simulador **nunca comprava o Batman** dentro de Gotham. Agora ele chega junto com a etapa 15.
2. **Metrópolis mais exigente:** a Força recomendada (e o HP dos inimigos) é multiplicada por uma rampa **×1 na etapa 16 → ×2 na etapa 30** (`Config.Stages.WorldRecommendedRamp`).
   - Sem isso, as auras derrubavam Metrópolis para 41 min.
   - As Vitórias pagas não mudam.
3. Multiplicadores de heróis, estações, rebirth e pets: **não mudaram**.

**Limites honestos:**
- Gotham continua no piso de ~42 min da corrida sequencial (refazer as etapas). As auras quase não mudam esse tempo; elas tiram treino.
- O treino em Gotham cai para ~8% do tempo (era 17%). Se o Théo quiser mais grind de treino depois dos 15 min, o caminho é mexer na corrida (ex.: Patrulha Rápida) ou nas Força recomendadas, não nas auras.
- Em Metrópolis o tempo anda em degraus: com a rampa constante ×1,5 dava 42 min; com ×1,6, 67 min. A rampa 1 → 2 caiu entre os dois e ficou estável nos perfis.
- O maior intervalo sem nenhuma recompensa nos 15 min continua ~2:40: é o tempo de uma corrida.
- Os presentes por tempo (5/10/20 min) não estão no simulador e somam mais recompensas.

## 5. Testado no Play do Studio (DataStore simulado)
- Comprar Robin → nada. Batgirl → **Sinal do Oráculo** liberada e equipada, popup "NOVA AURA!" e `MultTotal` 1,5 → 3.
- Batwoman → **Chama Escarlate** equipada sozinha (×2), `MultTotal` 6.
- Até a Wonder Woman → 5 auras; Laço da Verdade ×5,5; `MultTotal` 99 (herói 18 × aura 5,5).
- Equipar uma aura mais fraca funciona. Aura bloqueada e payload inválido são recusados. Trocar de volta funciona.
- Renascer mantém o visual. O perfil grava `AuraAtual` (`saveNow` ok).
- `reconcile` corrige aura de herói não possuído e tipo errado.
- Rampa conferida: etapa 16 = 93,1 M (×1); etapa 30 = 6,94 × 10¹³ (×2).
- Seis estilos de efeito criados sem erro no console.
- **Não testado:** DataStore real, celular/toque, estilos raio/bolhas no personagem (só em Metrópolis), vários jogadores ao mesmo tempo.

## 6. Arquivos no place (não salvos)
- `Shared.Config`: `Config.Auras` (12 auras), preços de Gotham e `Stages.WorldRecommendedRamp`.
- `Shared.TrainingFormula`: `auraMultiplier` no ganho e no `playerMultiplier`.
- `Shared.RemoteNames` + `Remotes.EquiparAura` / `Remotes.NovaAura`.
- `Server.PlayerState`: campo `auraMultiplier`.
- `Server.TrainingServer`: passa a aura para a fórmula.
- `Server.ProfileSchema`: campo `AuraAtual`.
- **Novos:** `Server.AuraService` + `AuraBootstrap`.
- `Server.HeroService`: chama `AuraService.refresh` depois da compra.
- `StarterPlayerScripts.AuraClient`: UI provisória (botão "✨ AURAS", tela de lista, popup "NOVA AURA!"), feita com o `UIKit` do Pedro.

Contrato para a UI final: [[Contrato de Integração - Back x Front#Auras (28/11, provisório)]].
