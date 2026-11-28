---
tipo: execucao
projeto: Justice League Evolution
tarefa: T08
atualizado_em: 2026-11-28
tags: [roblox, justice-league-evolution, T08, abismo, coop, execucao, sistema-solar/lua, orbita/p2]
---

# T08 — Abismo: execução (28/11/2026)

**Fontes:**
- [[T08 - Prompt Mestre Abismo]] e [[T08 - Abismo - Pesquisa]];
- [[Design - Core Loop e Sistemas]] §10;
- [[00 - Conhecimento Consolidado]] (síntese do Abismo);
- [[Auditoria de fontes dos Vídeos Úteis - 2026-11-28]];
- [[15 - YouTube - Tizzy - 4 jogos virais e o fracasso de Boats Go Boom]];
- Jay #03/#07, Tap #02, Jaymeal #09 e #11–#14;
- `research/progressao-sim/RELATORIO-DECISAO.md` (bloqueio do Abismo);
- [[T12 - Analytics - Execução 28-11]].

> [!warning] Estado: testado solo **e co-op com 2 jogadores** (sessão "Clientes e Servidores", DataStore simulado). Um bug (botão NEXT) apareceu no co-op, foi corrigido e **rejogado com os 2 clientes reais: PASSOU**. Place **não salvo**.

## 1. Decisões
**✅ do Théo (28/11):**
- Estrutura forte do Abismo Espiral; cada jogador controla **um único herói**.
- Grupo de 1–4 **só por convite**, **sem matchmaking**.
- **O tamanho do grupo não muda nada:** vida, cronômetro, estrelas e recompensas são iguais com 1 ou 4. O T08.4 "vida escalada por grupo" foi **substituído** por esta regra.
- Entrada visual: **portal em estilo stud** (modelagem de blocos com pino) com um **vórtice espiral no estilo Kamui**. Referências: o portal do Abismo do Genshin, a casa stud e o redemoinho do Kamui (imagens enviadas). Só a forma; nada de nome, logo ou asset de terceiros.

**💡 Claude (padrões adotados, ajustar no playtest):**

| Item | Valor |
|---|---|
| Estrutura | 8 andares × 3 câmaras = 24 (Fenda de Gotham 1–4, Fenda de Metrópolis 5–8) |
| Câmaras | 1 e 2: 3 ondas × 4 inimigos · 3: 1 onda + chefe (andar 1 Pinguim, 2 Charada, 3 Coringa, 4 Pinguim + Charada; 5 Lex, 6 Metallo, 7 Brainiac, 8 Lex + Brainiac) |
| Dificuldade | Força recomendada de uma etapa real (andar 1 ≈ etapa 10 … câmara 24 = etapa 30). Nada cresce além do fim de Metrópolis, então a Força não estoura número (risco que o relatório de progressão apontava) |
| Entrada | Etapa 10 limpa (Design §10). Andares 5+ exigem Metrópolis liberada. Cada câmara abre com a anterior limpa |
| Cronômetro | 90 s · ★★★ com ≥ 45 s sobrando · ★★ com ≥ 20 s · ★ ao limpar · sem tempo = falha |
| Prêmio | Por estrela **nova no ciclo**: 1× o prêmio em Vitórias da etapa de referência + Abyss Shards (1 por estrela em Gotham, 2 em Metrópolis) |
| Loja | 2x Wins 15 min (15), 2x Power 15 min (15), ovo premium do mundo (40). Usa só sistemas que já existem |
| Ciclo | Semanal (vira segunda 00:00 UTC). Zera as estrelas premiadas, os tempos e o ranking. **Clears e melhor estrela são permanentes** |
| Modificadores (um por semana, iguais para todos) | Kryptonite Fog (−25% vida, −15% tempo) · Speed Force Surge (+30% dano) · Apokolips Armor (+30% vida, +50% Shards) · Lantern's Will (+25% tempo) |
| Ranking | Semanal: estrelas do ciclo, desempate pelo menor tempo somado (OrderedDataStore por ciclo) |
| "Abismo completo" (proposta) | As 24 câmaras com ≥ 1★, permanente |

**Ritmo vs. meta de ~3 h (aberto, sem simulação dedicada):**
- O Abismo fica preso à progressão principal: a última câmara pede a Força do fim de Metrópolis.
- Estimativa: a conclusão sai **≈ 1h30–2h depois da entrada** (entrada na etapa 10, ~21 min; final só depois de Metrópolis, ~98 min, mais ~40 min de câmaras). Fica **abaixo** da meta de ~3 h.
- **Alavanca proposta (não aplicada):** subir o `HealthMultiplier` dos andares 7–8 (ex.: ×2–3). Isso pede grind pós-Metrópolis; ainda cabe até ~R34 sem estourar número. Precisa de simulação antes de virar decisão.

## 2. Como funciona
1. **Portal** `Workspace.Mundos.Mundo1.Lobby.AbismoPortal`, em (-92, 0, -48), de frente para o meio do lobby. É um só, porque os lobbies de Gotham e Metrópolis ocupam o mesmo espaço.
   - Prompt **E** → tela "THE ABYSS" com quatro abas: Chambers, Party, Shop, Ranking.
   - Topo da tela: modificador da semana, Shards, estrelas X/72 e tempo até o reset.
2. **Party:** o líder convida jogadores do servidor. O convidado tem 30 s para aceitar. Dá para expulsar e sair. Tamanho máximo 4.
3. **Start (só o líder):** o servidor confere **todos** os membros: perfil carregado, câmara liberada, vivo, fora de luta de etapa e sem compra pendente.
4. **Arena:** o grupo vai para uma arena **própria**, um slot por sessão; grupos nunca se misturam. Arena provisória gerada por código, ou o modelo do Pedro em `ServerStorage.Abismo.Arena`.
5. **Luta:** contagem de 3 s, ondas e cronômetro. Reaproveita:
   - os modelos de inimigos e chefes das etapas;
   - o HP da `CombatRules`;
   - o **mesmo `CombatService`**, que pergunta primeiro ao Abismo e depois às etapas;
   - o desenho no cliente pelo `StageClient` e a barra de chefe.
6. **Resultado igual para todos:**
   - estrelas, tempo e prêmio de cada um (estrelas novas do ciclo);
   - o líder escolhe NEXT ou RETRY; qualquer um pode sair (EXIT);
   - sem escolha em 60 s, todos voltam ao lobby.
7. **Sair no meio:** Leave, reset, viagem ou desconexão tiram só aquela pessoa, e a tentativa continua para quem ficou. **Abandono é diferente de derrota por tempo.**

## 3. Contrato (para o Pedro, P08)
- **Remotes:**
  - `AbismoAcao` (C→S) com `{a = ...}`: `invite`/`kick` (com `userId`), `accept`, `decline`, `leaveParty`, `start` (com `camara`), `next`, `retry`, `exit`, `buy` (com `item`), `state`.
  - `AbismoEstado` (S→C) com `tipo`: `abrir`, `estado` (câmaras, andares, loja, modificador, reset), `party`, `convite`, `run` (fase, tempo restante, onda), `resultado`.
- **Reaproveitados:** `EtapaEstado` (com `mundo = 0`, `abismo = true`), `ChefeVida`, `AtaqueAcerto`, `Notificar`.
- **Atributos:** `AbyssShards`, `AbyssCycleStars`.
- **Ranking:** `ReplicatedStorage.Ranking.Abismo` (JSON `[{r, id, nome, estrelas}]`, atributo `Ciclo`).
- **Arena do Pedro (opcional):** `ServerStorage.Abismo.Arena` com `Chao`, `Spawns.S1..S8`, `SpawnChefe1/2` e `Jogadores.P1..P4`.
- **Portal:** pode trocar o visual mantendo o nome `AbismoPortal` e um `ProximityPrompt` dentro. O vórtice gira pelo `AbismoPortalClient` (Model `Vortex` com PrimaryPart no centro do arco).
- **UI provisória (Claude):** `StarterPlayerScripts.AbyssClient`, com as telas `Abismo`, `AbismoConvite`, `AbismoHUD` e `AbismoResultado`, todas com o atributo `Provisoria`.

## 4. Save
O perfil grava `Abismo = { Clears, BestStars, Cycle, CycleStars, CycleTime, Shards }`. O `ProfileSchema.reconcile` valida IDs, estrelas 1–3, tempos e moeda.

O prêmio sai na mesma passagem síncrona em que grava `CycleStars`, e só paga estrelas acima das já premiadas no ciclo. Repetir, sair, reconectar ou mandar o remote de novo não duplica.

## 5. Analytics (padrão T12)
- **Eventos custom:**
  - `AbyssPortalOpened` (Stage, Eligible);
  - `AbyssStarted` (Chamber, Party, Modifier);
  - `AbyssCleared` (Chamber, Stars, Party; value = segundos);
  - `AbyssFailed` (Chamber, Reason Timeout; value = onda);
  - `AbyssLeft` (Chamber, Reason, Phase; value = onda);
  - `AbyssChoice` (Next/Retry).
- **Funis:**
  - `AbyssAttempt` por tentativa: Started → Wave 2 → Wave 3 → Cleared;
  - `AbyssProgress` por conta: câmaras 1–24.
- **Economia:** Wins Source (sku `Abyss-F1C1`…) e moeda `AbyssShards` (Source Gameplay / Sink Shop).
- **PlayerLeft:** ganha as atividades `Abyss`/`AbyssResult`.
- **Orçamento total:** 22 de 100 nomes custom, 8 de 10 funis, 2 de 10 moedas.

## 6. Provas no Studio (solo, DataStore simulado)
| Critério | Resultado |
|---|---|
| Entrada recusada antes da etapa 10; liberada depois | PASSOU |
| Portal real (tecla E no prompt) abre a tela; conta nova vê tudo trancado | PASSOU |
| Contagem, HUD (1:53 com Lantern's Will), 4 inimigos desenhados | PASSOU |
| **Combate real** no Abismo (auto-ataque pelo CombatService: 2 acertos, vida 114.441 → 114.431, Força +) | PASSOU |
| Limpar 1-1 com ★★★: +11.445 Vitórias (3 × etapa 10) +3 Shards, Clears/CycleStars salvos | PASSOU |
| Repetir com as mesmas estrelas não paga de novo | PASSOU |
| Tempo esgotado = falha (Timeout), sem prêmio | PASSOU |
| Next → 1-2 e 1-3 (chefe); 1-3 com 10 s sobrando = ★, paga só 1 estrela | PASSOU |
| Sair no meio da luta = AbyssLeft (abandono), sessão encerrada | PASSOU |
| Loja: boost (900 s), ovo (pet novo), recusa sem saldo e item falso | PASSOU |
| Analytics: eventos, funis e economia na ordem, sem erro no Output | PASSOU |
| **Dois jogadores entram juntos, limpam, mesmo resultado, prêmio persiste** | **PASSOU**: mesma sessão e arena; os dois com ★★★, +11.445 Vitórias e +3 Shards; lido de volta no DataStore simulado dos dois (Clears, CycleStars, Shards) |
| Convite/aceitar entre jogadores | PASSOU: o Player2 convidou pelo cliente real e o Player3 aceitou (a janela dele não conectou ao MCP, então agiu pelo mesmo handler do remote no servidor); a tela de Party do Player2 mostrou 2/4, coroa e KICK; não-líder tentando começar = recusado |
| Inimigos compartilhados | PASSOU: os 4 golpes manuais do Player3 (CombatService) aparecem na barra de vida do cliente do Player2 (114.441 → 114.309); HUD "2 players" |
| Membro sai no meio da luta | PASSOU: o Player3 saiu e voltou ao lobby; o Player2 continuou sozinho e terminou |
| Botão NEXT do líder no co-op | **FALHOU → corrigido**: o "pode seguir" era calculado antes de pagar o 2º membro (a 1-2 parecia trancada para ele). Agora paga todos primeiro e decide depois. **Rejogado: PASSOU.** Com os 2 clientes reais: convite pelo popup, ACCEPT clicado, NEXT visível só para o líder e clicado, o grupo foi junto para a 1-2 |
| Grupos diferentes isolados (2 sessões ao mesmo tempo) | PASSOU: slots 1 e 2, câmaras 1-2 e 1-1; o Player2 vê só os 4 inimigos da sessão dele; o Player3 limpar a onda dele não mexe na do Player2 |
| Celular (botões, HUD, legibilidade) | NÃO TESTADO |
| Virada de semana e ranking com várias contas | NÃO TESTADO (há `cycleOffset` no AbyssDebug) |
| DataStore real | NÃO TESTADO |

## 7. Arquivos
- **Novos:**
  - `Server.AbyssService`, `Server.AbyssBootstrap`;
  - `StarterPlayerScripts.AbyssClient`, `StarterPlayerScripts.AbismoPortalClient`;
  - o portal stud `Mundos.Mundo1.Lobby.AbismoPortal` (~240 peças);
  - `Remotes.AbismoAcao` / `AbismoEstado`.
- **Alterados:**
  - `Shared.Config` (`Config.Abyss`);
  - `Shared.RemoteNames`;
  - `Server.ProfileSchema` (campos do Abismo);
  - `Server.CombatService` (pergunta ao Abismo primeiro);
  - `Server.Analytics` (eventos, funis e moeda).

## 8. Débitos
- Critério de "pronto" do co-op: **PASSOU** (28/11).
- **Ritmo:** simulação do Abismo e decisão sobre a meta de ~3 h (seção 1).
- **Animações (T06):** os inimigos ainda não atacam, então não há derrota por morte, só por tempo (igual às etapas hoje).
- **Pedro (P08):** UI final, arena temática e o lugar definitivo do portal.
- **Sistema de cartas** (buffs com desvantagem, ideia do Théo para o sistema inovador): **não** entrou, porque fica para depois.
