---
tipo: relatorio-execucao
projeto: Justice League Evolution
task: T04
responsavel: Théo
atualizado_em: 2026-11-25
estado: parcial-bloqueado-por-T05
tags: [roblox, justice-league-evolution, combate, t04, sistema-solar/lua, orbita/p7]
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
---

# T04 — Execução do combate (25/11/2026, Claude)

Hub: [[Projeto - Justice League Evolution]] · Prompt vigente: [[T04 - Prompt Mestre de Combate v2]] · Estudo: [[T04 - Prompt Mestre de Combate]] · [[Tasks - Théo]] · [[Contrato de Integração - Back x Front]]

> **Resumo:** a T04 está **parcial**. A lógica pura do combate foi feita e testada (31/31). Ela **não foi ligada ao jogo**
> porque a T05 (etapas, inimigos, HP e dono da corrida) não existe no place, e o prompt v2 (§7.5) proíbe criar inimigos ou
> sessões fictícias para isso. Faltam também 3 números sem decisão (ver "Decisões mínimas que faltam"). Nenhuma
> subtarefa T04 foi marcada. Place salvo no Team Create (**versão 23**), **sem publicar**.

## 0. Fontes lidas nesta execução
- Vault: [[Regra de trabalho - Obsidian como segundo cérebro]]; [[Projeto - Justice League Evolution]]; [[Tasks - Théo]]
  (T04, T05, T06, T08); [[Design - Core Loop e Sistemas]] (§2 Etapas, §3 Vitórias, Balanceamento);
  [[Economia e Fórmulas - Config v0]] (§2 Dano, vida e duração); [[T01.2 - Config v0 e Handoff para Claude]];
  [[T01.3-T01.6 - Save e Dados do Jogador]]; [[T02 - Fórmula de Treino e Handoff para Claude]];
  [[Contrato de Integração - Back x Front]]; [[T04 - Prompt Mestre de Combate]] (estudo e vídeos);
  [[T04 - Prompt Mestre de Combate v2]]; [[00 - Conhecimento Consolidado]] (game feel: Dó-Ré-Mi, pitch 0,92–1,08,
  números de dano, hit-stop); [[02 - Tap - Psicologia Nintendo aplicada ao Roblox]];
  [[11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer)]].
- Vídeos: usados só pelo estudo já registrado na nota v1 (Avengers `NTqvb_SFcPo` = referência de auto-ataque + manual;
  Venom `86PHizYsueU` = modelo de jogo, **não** de combate). Nenhum número foi tirado deles.
- Place: scripts `Config`, `RemoteNames`, `DataService`, `PlayerState`, `TrainingServer`, `RebirthService`,
  `TrainingClient`, `DevHUD_Provisorio`; árvore de `Workspace`, `ServerStorage`, `StarterGui`, `SoundService`; tags.
- Documentação oficial do Roblox: **não consultada nesta execução**, porque nenhuma API de motor nova foi usada
  (`CombatRules` só usa `Vector3`, tabelas e matemática). Será necessária ao ligar input (ContextActionService /
  UserInputService), animação (Animator) e remote.

## 1. Estado real do place (levantamento antes de editar)
Studio conectado em "+1 Evolução da Liga da Justiça" (placeId 119550478220837), modo Edit.

| Caminho | Existe? | Responsabilidade / observação |
|---|---|---|
| `ReplicatedStorage.Shared.Config` → `Combat` | sim | `AttackIntervalSeconds = 0.65`, `DamagePerHitPerStrength = 0.1`, `NormalEnemyHealthPerRecommendedStrength = 0.3`, `BossHealthPerRecommendedStrength = 3.0`, `RecommendedStrengthIsEntryGate = false` |
| `Shared.RemoteNames` / `ReplicatedStorage.Remotes` | sim | 10 remotes do Contrato; **nenhum de ataque** |
| `Server.DataService`, `PlayerState`, `TrainingServer`, `RebirthService` | sim | perfil, Força, treino (T02), rebirth (T03) |
| `StarterPlayerScripts.TrainingClient` | sim | dono do input de treino: segurar MouseButton1 / botão TREINAR **só dentro de estação**; não trata controle |
| `StarterPlayerScripts.DevHUD_Provisorio` | sim | HUD de teste só do Studio |
| Serviço de etapa / sessão / inimigos / HP (T05) | **não** | nenhum script, nenhum `Humanoid` no workspace, sem `Etapas` no mapa |
| `ServerStorage.Assets` (inimigos, chefes) | **não** | `ServerStorage` vazio |
| Animações / sons aprovados | **não** | nenhum `Animation` ou `Sound` no place |
| `StarterGui.HUD` (P04) | **não** | — |

## 2. Matriz de fontes
| Regra / valor | Fonte | Estado | Se estiver errado |
|---|---|---|---|
| Ataque em área, sem alvo do cliente | Prompt v2 §3 (decisão do Théo) | confirmado | trapaça / mira que não existe no design |
| Auto por proximidade + manual por input discreto, canais independentes | Prompt v2 §3; vídeo Avengers 4:28–4:36 (qualitativo) | confirmado | DPS errado |
| Snapshot de Força pré-evento para todos os alvos; ganho **1×** por evento que acertou | Prompt v2 §3 | confirmado | Força inflada em AoE |
| Esteira válida multiplica o ganho-base; fora dela, só a base | Prompt v2 §3 | confirmado (qual multiplicador = o da estação, `Training.Stations[].Multiplier`: **inferência**) | ganho errado na esteira |
| Dano = Força × 0,1 | `Config.Combat.DamagePerHitPerStrength`; Design §2/Balanceamento | confirmado (v0) | ritmo |
| Intervalo do auto 0,65 s | `Config.Combat.AttackIntervalSeconds` | confirmado (v0) | ritmo |
| HP comum 0,3× / chefe 3× Força recomendada | `Config.Combat` | confirmado (v0) | ritmo |
| Raio da área / proximidade | — | **ausente** | não dá para ligar o auto-ataque |
| Intervalo mínimo do ataque manual | — | **ausente** | spam / DPS |
| Ganho-base de Força por evento | proposta 0,625 = `BaseStrengthPerSecond 2.5 × ClickEquivalentSeconds 0.25` (Config 23/11) | **hipótese, não aprovada** | economia |
| Combo (tamanho, multiplicadores, reset, se auto e manual compartilham) | Design não define; Economia cita "dano por combo" só como ajuste | **ausente** | balanceamento |
| Pitch do combo Dó-Ré-Mi + variação 0,92–1,08 | [[00 - Conhecimento Consolidado]] (Tap #02, momentumcash #05) | estudo (camada opcional) | — sem áudio aprovado fica inerte |

## 3. O que foi feito
**Novo:** `ReplicatedStorage.Shared.CombatRules` (ModuleScript puro, sem Instances, sem yield, sem remote). Nenhum script
existente foi alterado e o `Config` não mudou.
- `selectTargets(origem, candidatos, cfg)`: devolve **todos** os inimigos elegíveis na área (borda da hitbox conta),
  sem duplicata, recusando de outra corrida (`authorized ~= true`), mortos, invulneráveis, posição NaN ou malformados.
- `planEvent(forcaSnapshot, origem, candidatos, cfg, multEsteira?, multCombo?)`: planeja o evento **sem mudar nada**:
  dano por alvo com o mesmo snapshot, dano efetivo limitado à vida restante, ganho de Força **uma vez** se acertou
  alguém; sem alvo, Força inválida ou 0 → nada.
- `strengthGain(cfg, multEsteira)`, `damage`, `enemyMaxHealth` (para a T05 criar inimigos pelo Config).
- Canais independentes `autoTick` (para e "esquece" sem alvo; alvo novo é atacado na hora) e `manualRequest`
  (intervalo próprio; não reinicia o auto). `maxEventsPerSecond` dá o teto total do servidor.
- `inputBegan/inputEnded/resetInput`: um pressionamento discreto = no máximo uma tentativa; segurar e repetição do SO
  não repetem.
- `missingConfig(cfg)`: lista os campos sem decisão. Sem eles, as funções **dão erro claro em vez de inventar número**.

### Fórmulas e campos usados
| Item | Valor atual no Config | Baseline v0 (Design/T04) | Derivação / estado |
|---|---|---|---|
| Dano por golpe | `Forca × 0.1` (`Combat.DamagePerHitPerStrength`) | Força × 0,1 × mult. de combate | igual; combo = ×1 até decisão |
| Intervalo do auto | `0.65` s (`Combat.AttackIntervalSeconds`) | 0,65 s | igual |
| Vida do comum | `0.3 × ForçaRecomendada` (`Combat.NormalEnemyHealthPerRecommendedStrength`) | 3 golpes no recomendado | igual (3 golpes medidos no teste) |
| Vida do chefe | `3.0 × ForçaRecomendada` (`Combat.BossHealthPerRecommendedStrength`) | 30 golpes | igual |
| Força recomendada da etapa n | `100 × 2.5^(n−1)` (`Stages`) | — | não bloqueia entrada (`RecommendedStrengthIsEntryGate = false`) |
| Ganho de Força por evento | **não existe** (`StrengthGainPerHitEvent`) | — | proposta 0,625 = `Training.BaseStrengthPerSecond 2.5 × ClickEquivalentSeconds 0.25`; o valor 1,5 da nota T02 é histórico |
| Multiplicador da esteira no ganho | `Training.Stations[].Multiplier` (1/2/4/10/20/35/50) | — | inferência: "esteira válida" = estação onde o `TrainingServer` reconhece o jogador |
| Raio da área / proximidade | **não existe** (`AttackRadius`) | — | sem fonte |
| Intervalo do manual | **não existe** (`ManualAttackMinIntervalSeconds`) | — | sem fonte |
| Combo | **não existe** | — | sem fonte |

### Remotes e autorização
- **Nenhum remote criado.** Proposta para quando ligar: `CombatAttackRequest` (C → S, **sem payload**; servidor recusa
  argumentos) e feedback só ao dono por um remote S → C (proposta `CombatAttackFeedback`) ou pelo `Notificar`, a decidir
  ao ligar. Auto-ataque não usa remote (é temporizado no servidor).
- **Autorização de sessão:** não existe provedor (T05/T08). `CombatRules` só aceita candidatos com `authorized = true`,
  que o servidor deve preencher a partir do dono real da corrida. Assinatura mínima esperada na seção 8.

## 4. Testes executados (Studio, Edit, lógica pura)
31/31 OK. Os 3 campos sem decisão usaram uma **fixture de teste** (raio 6, manual 0,25 s, ganho 0,625) só para
exercitar a lógica; não são valores do jogo. Destaques: 4 alvos → 4 golpes de 10 com o mesmo snapshot e **um** ganho
de 0,625 (não 2,5); esteira 4× → ganho 2,5 e o dano igual; Força NaN/∞/negativa/0 → nada; comum no recomendado = 3
golpes; manual no meio do auto não reinicia o auto; spam manual de 30/s limitado; segurar = 1 tentativa.
Regressão em Play (DataStore simulado): treino na Estação 1 = 2,52/s (esperado 2,5), rebirth OK, console sem erros.

Lista completa (todas OK):
1. Config real: faltam exatamente `AttackRadius`, `ManualAttackMinIntervalSeconds`, `StrengthGainPerHitEvent`.
2. Sem esses campos, `strengthGain` dá erro claro (não inventa número).
3. Fixture de teste completa.
4. Área: de 9 candidatos, só `a` (3 studs) e `b` (6,9 studs, borda da hitbox) entram; ficam de fora `c` (fora do raio),
   outra corrida, vida 0, invulnerável, duplicata de `a`, posição NaN e candidato malformado.
5. 1 alvo: dano 10 (100 × 0,1) e ganho 0,625.
6. 4 alvos: 4 golpes de 10 com o mesmo snapshot e ganho **uma** vez (0,625, não 2,5).
7. O plano não muda a vida dos candidatos (quem aplica é o servidor).
8. Na esteira 4×: ganho 2,5, dano igual.
9. Fora da esteira: ganho-base.
10. Sem alvo no alcance: sem dano e sem ganho.
11. Alvo já derrotado: sem dano e sem ganho.
12–15. Força negativa, NaN, infinita e 0: sem dano e sem ganho.
16. Dano efetivo limitado à vida restante (1.000 de dano em 30 de vida = 30) e marca derrotado.
17. Comum no recomendado cai em 3 golpes; chefe tem 3× a Força recomendada de vida.
18. Auto: alvo entra no alcance → ataca na hora.
19. Auto: não repete antes de 0,65 s.
20. Manual durante o auto: aceito.
21. O manual não reiniciou o auto (auto dispara em 10,65 s).
22. Spam manual antes do intervalo: recusado, estado intacto.
23. Auto sem alvo: para e esquece o tempo.
24. Alvo volta: ataca na hora.
25. Relógio NaN: recusado.
26. 10 s com auto contínuo + 30 cliques/s: 16 eventos automáticos e 38 manuais (limitados pelo servidor); teto 5,54/s.
27. Um clique = 1 tentativa.
28. Segurar / repetição do sistema sem soltar = 0 tentativas extras.
29. Soltar e clicar de novo = +1.
30. Outro dedo/botão conta à parte.
31. Reset (morte/respawn) libera o input.

## 5. Critérios de aceite do prompt v2 §14
| # | Critério | Resultado |
|---|---|---|
| 1 | Proximidade liga/para o auto | **NÃO TESTADO** no jogo (sem inimigos/T05; raio sem decisão). Lógica pura OK |
| 2 | Área: todos e só os elegíveis, 1× por alvo | **NÃO TESTADO** no jogo. Lógica pura OK |
| 3 | Força 1× por evento; auto+manual = 2; esteira multiplica | **NÃO TESTADO** no jogo (ganho sem decisão). Lógica pura OK |
| 4 | Input discreto, segurar não repete, manual não reinicia o auto | **NÃO TESTADO** no jogo (sem controller ligado). Lógica pura OK |
| 5 | Dano com snapshot, Config real e HP do servidor | **NÃO TESTADO** (não há HP de servidor) |
| 6 | Segurança contra dano/Força/alvo/payload forjados | **NÃO TESTADO** (não há remote de ataque) |
| 7 | Privacidade entre corridas | **NÃO TESTADO** (T05) |
| 8 | Combo | **NÃO IMPLEMENTADO** (sem decisão de valores) |
| 9 | Perfil, morte, respawn, saída | **NÃO TESTADO** (sem serviço ligado) |
| 10 | PC / toque / controle, legível sem som | **NÃO TESTADO** |
| 11 | Ritmo 15–20 s | **NÃO MEDIDO** no jogo; cálculo abaixo mostra divergência |
| 12 | Regressão T02/T03/save | **PASSOU** (Play, valores acima, console limpo) |

### Situação por subtarefa
| Subtarefa | Feito | Falta | Pode marcar? |
|---|---|---|---|
| T04.1 Validar pedido, alvo, alcance, intervalo | seleção de alvos, canais com intervalo, borda de input, recusa de dado inválido (puro) | remote, servidor ligado ao perfil/sessão, raio e intervalo manual decididos | **não** |
| T04.2 Dano só no servidor | cálculo do dano e plano do evento (puro) | aplicar no HP real (T05) | **não** |
| T04.3 Combo e variação | — | decisão de valores | **não** |
| T04.4 Números de dano e hit-stop | — | depende de hits reais (T05) | **não** |
| T04.5 Pitch progressivo | — | áudio aprovado + combo | **não** |
| T04.6 Animação de ataque | — | animação aprovada (T06) e hits reais | **não** |

### Limitações por task vizinha
- **T05:** sem ela não há inimigo, HP, dono da corrida nem onde ligar o auto-ataque; bloqueia 10 dos 12 critérios.
- **T06:** sem animação nem som aprovados no place; T04.5/T04.6 ficariam inertes mesmo com a T05.
- **T08:** sem sessão cooperativa; o campo `authorized` já separa "da minha corrida" de "não autorizado", mas a
  autorização de grupo só pode ser testada quando a T08 existir.

## 6. Divergência de ritmo (calculada com o Config real; não rebalanceei)
O 15,6 s do Design supõe **24 golpes em sequência** (8 inimigos × 3). Com ataque em **área**, se os 4 inimigos de
uma wave estiverem dentro do raio, cada wave cai em 3 eventos: **6 eventos ≈ 3,3 s** só de golpes no auto (1º golpe
em 0 s), contra 15–20 s da meta. Se a área pegar 1 inimigo por vez, volta a ~15 s. Ou seja, o ritmo passa a depender
do **raio** e de como a T05 espalha os inimigos. Chefe: 30 golpes → **18,9 s** só no auto; com manual no limite (ex.:
0,25 s), 5,5 eventos/s → **~5,4 s**. O ganho de 0,625 por evento quase não pesa (100 → ~119 de Força em 30 golpes na
etapa 1). **Decisão do Théo:** aceitar etapas mais rápidas com AoE, ou ajustar HP/raio/intervalo depois de medir.

## 7. Decisões mínimas que faltam (Théo)
1. **Ganho-base de Força por evento de combate:** aprovar 0,625 (= um clique de treino sem bônus, T02) × multiplicador
   da estação quando dentro dela? Ou outro valor?
2. **Raio da área de ataque** (também liga o auto-ataque). Sem fonte no vault; depende do tamanho dos inimigos do Pedro.
3. **Intervalo mínimo do ataque manual.** Sem fonte; afeta DPS e ritmo (§6).
4. **Combo:** só visual/sonoro (dano ×1, sem mexer no balanceamento) ou com multiplicador de dano? Auto e manual
   compartilham a mesma sequência? Janela de reset?

## 8. Dependência T05 — assinatura mínima esperada (proposta, não implementada)
> **Atualização 25/11:** a T05 implementou esta interface como `StageService.getCombatSnapshot(player)` e `StageService.applyEnemyDamage(player, sessionId, enemyId, amount)` (testadas, inclusive com 2 jogadores). O bloqueio pela T05 acabou; faltam as decisões da seção 7. Ver [[T05 - Etapas - Execução 25-11]].
O servidor de combate precisa, **por jogador**, de: a corrida/sessão ativa (ou nenhuma), a lista de inimigos dela como
candidatos `{ id, position, hitRadius, health, authorized, invulnerable? }` e uma função que aplique o dano no HP do
dono do inimigo de forma síncrona (`applyDamage(sessionId, enemyId, amount) → healthAfter`). A T08 precisará fornecer
o mesmo para a sessão cooperativa, marcando `authorized` só para membros. Quando a T05 existir, o combate liga
`CombatRules` a esse provedor, cria o remote de ataque manual (proposta: `CombatAttackRequest`, C → S, sem payload) e só
então o Contrato recebe a interface.

## 9. Fora do escopo / não feito
Ondas, spawn, conclusão e recompensa (T05); animações, reações e morte dos inimigos (T06); Abismo (T08); remote de
ataque, servidor de combate, controller de input, números de dano, hit-stop e pitch (dependem da T05 e das decisões
acima); assets de som/animação (nenhum aprovado no place).
