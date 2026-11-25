---
tipo: relatorio-execucao
projeto: Justice League Evolution
task: T04
responsavel: Théo
atualizado_em: 2026-11-25
estado: integrada-pendente-limpeza-combo-legado-som-animacao
tags: [roblox, justice-league-evolution, combate, t04, sistema-solar/lua, orbita/p7]
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
---

# T04 — Execução do combate (25/11/2026, Claude)

Hub: [[Projeto - Justice League Evolution]] · Prompt vigente: [[T04 - Prompt Mestre de Combate v2]] · Estudo: [[T04 - Prompt Mestre de Combate]] · [[Tasks - Théo]] · [[Contrato de Integração - Back x Front]]

> **Atualização (25/11, 2ª execução):** o combate foi **ligado ao jogo** depois da T05. Ver a seção **10** no fim desta nota. O resumo abaixo é da 1ª execução e fica como histórico.
>
> **Resumo (1ª execução):** a T04 está **parcial**. A lógica pura do combate foi feita e testada (31/31). Ela **não foi ligada ao jogo**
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

---

## 10. 2ª execução — integração com a T05 (25/11/2026, Claude)
Prompt: "PROMPT MESTRE T04 — COMBATE PvE AUTO + MANUAL" (Théo, 25/11), com os valores provisórios aprovados.
Place: "+1 Evolução da Liga da Justiça" (placeId 119550478220837), salvo no Team Create **versão 27**, **sem publicar**,
DataStore simulado.

### 10.1 Dependências conferidas no place antes de editar
`StageService.getCombatSnapshot` / `applyEnemyDamage` (T05), `Shared.CombatRules`, DataService/PlayerState e
TrainingServer: todos presentes. Nenhuma `Animation` e nenhum `Sound` no place.

### 10.2 O que mudou
| Instância | Mudança |
|---|---|
| `Shared.Config` → `Combat` | **provisórios aprovados:** `AttackRadius = 2`, `ManualAttackMinIntervalSeconds = 0.25`, `StrengthGainPerHitEvent = 0.625`, `ComboAffectsGameplay = false`. O intervalo do auto continua sendo o campo existente `AttackIntervalSeconds = 0.65` (o prompt o chama de `AutoAttackIntervalSeconds`; não dupliquei) |
| `Shared.RemoteNames` + `Remotes.Atacar` / `Remotes.AtaqueAcerto` | novos (nomes em português, no padrão do projeto) |
| `Server.CombatService` + `CombatBootstrap` | **novo**: auto-ataque (um Heartbeat para todos), manual pelo remote, evento AoE, ganho único, combo visual, `CombatDebug` só no Studio |
| `Server.PlayerState` | `stationMultiplier` + `setStation` (esteira válida, só no servidor) |
| `Server.TrainingServer` | informa a esteira válida ao PlayerState ao trocar de estação (1 linha) |
| `StarterPlayerScripts.CombatClient` | **novo**: input discreto (mouse, toque, controle) e feedback |
| `StageService`, `CombatRules` | **sem mudança** (o HP continua só na T05) |

### 10.3 Como funciona
- **Evento:** perfil confiável + personagem vivo + corrida ativa → **um snapshot da Força** → `CombatRules.planEvent`
  com a posição do personagem no servidor → `StageService.applyEnemyDamage` para cada alvo → se ao menos um dano foi
  aplicado, **um** `PlayerState.addForca(0,625 × esteira)` → combo visual +1 → `AtaqueAcerto` só para o dono. Tudo
  síncrono: o Heartbeat e os remotes rodam um de cada vez, e não há yield no evento.
- **Auto:** `CombatRules.autoTick` ataca na hora em que um inimigo entra no alcance e depois a cada 0,65 s; sem alvo,
  para e esquece o tempo.
- **Manual:** `Atacar` sem argumentos; `CombatRules.manualRequest` com 0,25 s; não mexe no auto. Teto total de
  segurança: 7 eventos por segundo (as duas cadências somam ~5,5).
- **Esteira:** o `TrainingServer` informa a estação **validada no servidor**; fora dela, ×1. O atributo `EstacaoAtual` não é usado.
- **Combo:** contador por corrida (zera em corrida nova, morte e respawn); **não mexe em dano, Força nem cadência**. Não
  há janela de reset no Design/Config, então ficou só como apresentação (o texto some 1,5 s depois do último acerto, mas
  o contador do servidor continua).
- **Cliente:** PC = clique esquerdo no mundo (clique em UI não conta); celular = botão "ATACAR" (ContextActionService) e
  toque rápido no mundo; controle = R2 ou X. Uma pressão = um pedido; segurar não repete. Só envia durante uma corrida ativa.
- **Feedback:** número de dano sobre o inimigo, flash branco de 0,08 s (impacto local; nada pausa a simulação) e
  "COMBO xN" no alto à direita (fora da faixa das barras de vida). Sem som (nenhum SFX aprovado) e sem animação de
  ataque (nenhuma animação aprovada; T06).

### 10.4 Achado de geometria (medido, não presumido)
A raiz do jogador fica em y ≈ 3,69 e o centro do inimigo placeholder em y ≈ 2,59 (1,1 stud de diferença). Como o alcance
é uma esfera, **raio 2 + hitbox 2 = 4 studs em 3D ≈ 3,85 studs no chão**. Os inimigos estão a 8 studs uns dos outros, então
**com raio 2 cada golpe pega 1 inimigo** (parado exatamente no meio de dois, não pega nenhum). Com **raio 10**, o máximo
é 3 por golpe (os das pontas ficam a 24 studs um do outro), com média medida de **2,0 alvos por golpe**. A conta da T05
("~2 pega os 2 do meio, ~10 pega os 4") era no plano e não vale na altura real.

### 10.5 Ritmo medido (Força = recomendada; o bot vai para a melhor posição na hora, sem tempo de caminhada)
| Encontro | Raio | Só auto | Auto + manual a 4/s |
|---|---|---|---|
| Etapa 1 (8 comuns, HP 30) | 2 | **13,0 s** (21 golpes, 1,0 alvo/golpe) | **3,8 s** |
| Etapa 1 | 10 (comparação, não aplicado) | **7,2 s** (12 golpes, 2,0 alvos/golpe) | **1,8 s** |
| Etapa 5, chefe (HP 11.718) | 2 | **18,9 s** (30 golpes) | **5,2 s** |

Meta histórica de 15–20 s: o **chefe só no auto bate**; a etapa normal no auto com raio 2 fica um pouco abaixo (13 s,
sem contar a caminhada entre inimigos); **clicando no limite, tudo cai para 2–5 s**, porque o manual a 4/s dá ~2,6× a
cadência do auto. Não rebalanceei: é decisão do Théo (ex.: intervalo do manual, HP, ou aceitar etapas rápidas).

### 10.6 Testes (Studio)
| # | Critério | Resultado | Evidência |
|---|---|---|---|
| 1 | Auto-ataque | **PASSOU** | longe: 0 golpes; entrou no alcance: 1º golpe em 0,005 s; +2 golpes em 1,304 s; alvo morto e nada perto: parou; morte: parou |
| 2 | Manual | **PASSOU** (PC e controle) | mouse real (input do Studio): 3 cliques + 1 segurado por 2 s = **4 pedidos** e 4 golpes no servidor. Controle (teclas simuladas): R2 ×2 + X segurado = **3**. Spam de 60 em 2,15 s: **8 aceitos**, 52 barrados |
| 3 | Canais | **PASSOU** | no mesmo spam, 3 golpes auto no ritmo de 0,65 s (o manual não reiniciou o auto); ganho = 0,625 × 11 eventos, exato |
| 4 | Área | **PASSOU** | raio 2: só o inimigo em x=−4 (30→20), os outros intactos; raio 10 comparado (2,0 alvos/golpe); nenhum alvo vem do cliente |
| 5 | Dano | **PASSOU** | Força 100 → 10 por golpe (×0,1); chefe 11.718 em 30 golpes na Força recomendada; Força 1000 mata comum com 1 golpe; HP só pela `applyEnemyDamage` |
| 6 | Ganho | **PASSOU** | +0,625 por evento; `ganho` enviado pelo servidor: 0,625 fora → **1,25 na estação 2×** validada → 0,625 de novo |
| 7 | Sem acerto / recusas | **PASSOU** | sem corrida → `noSession`; fora do alcance → `noHit` sem mudar Força, HP nem combo; 3 payloads forjados recusados; morto → recusado |
| 8 | Combo | **PASSOU** (visual) | só sobe com acerto; dano ×1; sem som/animação aprovados → registrado |
| 9 | Privacidade, 2 jogadores | **PASSOU** | servidor + 2 clientes: A (Força 1000) e B (Força 1) **no mesmo ponto** → A matou o próprio inimigo com 1 golpe; o inimigo de B ali tomou só o dano de B (30→29,512). Feedback: cada cliente só recebeu ids da própria corrida. Pedido forjado de B com id de inimigo de A → recusado; inimigos de A intactos |
| 10 | Persistência / ciclo | **PASSOU** | `saveNow` gravou a Força do combate; morte: auto parado, combo 0, Força igual; respawn limpo |
| 11 | Plataformas | **PARCIAL** | PC ✅; controle ✅ (teclas simuladas pelo Studio, sem controle físico); **toque NÃO TESTADO** (precisa do emulador de dispositivo). Feedback legível sem som ✅ (captura de tela: barra 6/30, "COMBO x6") |
| 12 | Regressão | **PASSOU** | treino 2,502/s; rebirth OK; **etapa 1 limpa só lutando (auto) e o pad pagou**; console sem erros |

### 10.7 Caixas (status registrado na 2ª execução; decisão posterior na seção 14) (status registrado na 2ª execução; decisão posterior na seção 13)
- **Marcadas:** T04.1, T04.2, T04.4.
- **Abertas:** T04.3 (o combo existe, mas a "variação de dano configurável" está desligada por decisão do Théo,
  `ComboAffectsGameplay = false`; falta decidir se ela vai existir), T04.5 (nenhum som aprovado no place) e T04.6
  (nenhuma animação aprovada; T06).

### 10.8 Lacunas fora da T04
Inimigos atacarem o jogador; viagem entre mundos (portal, `Mundo`, spawn do lobby de Metrópolis); Abismo (T08); toque
no emulador; ajuste de ritmo (seção 10.5).

---

## 11. Ajuste do ataque manual (25/11/2026, decisão do Théo)
**Mudança:** `Config.Combat.ManualAttackMinIntervalSeconds` **0,25 → 0,65 s**. Auto (`AttackIntervalSeconds = 0.65`) e
`AttackRadius = 2` continuam iguais; a vida dos inimigos também.

**Por quê (conta do Théo):** com 0,25 s o manual fazia 4 ataques/s, contra ~1,54/s do auto. Somando os dois canais, o ritmo
total chegava a **~3,6× o auto sozinho** (a seção 10.5 dizia "2,6×", que era só o manual comparado ao auto). Com 0,65 s,
cada canal faz ~1,54/s: **clicar no máximo dobra o ritmo**, e os dois canais continuam dando Força por acerto. O raio 2
fica porque o raio 10 já acelera as etapas mesmo sem clicar (seção 10.4). Teto de segurança do servidor passou a 5 eventos/s.

**Medido no Studio (v28; Força = recomendada; o bot vai à melhor posição na hora, sem caminhada; manual pedido todo frame):**
| Encontro | Só auto | Auto + manual no limite | Estimativa do Théo |
|---|---|---|---|
| Etapa normal, raio 2 | **15,0 s** (24 golpes) | **7,2 s** (12 auto + 12 manual) | ~6,5 s |
| Etapa normal, raio 10 (comparação) | 7,2 s | 3,3 s | ~3,6 s |
| Chefe (etapa 5) | **18,9 s** (30 golpes) | **9,1 s** (15 + 15) | ~9,5 s |

**Errata da 10.5:** "etapa normal só auto = 13,0 s" saiu de uma medição contaminada (21 golpes em vez de 24). A medição
limpa dá **15,0 s**, dentro da meta de 15–20 s.

**Próximo passo, se o playtest ainda achar rápido com clique:** medir `ManualAttackMinIntervalSeconds = 0.85` (decisão do Théo).

---

## 12. Reversão: manual volta a 0,25 s (25/11/2026, decisão do Théo)
**Estado vigente:** `ManualAttackMinIntervalSeconds = 0.25` (**provisório**), `AttackIntervalSeconds = 0.65`, `AttackRadius = 2`,
HP sem mudança. Place salvo no Team Create **versão 29**, sem publicar; conferido no Play (`CombatDebug config`: manual 0,25,
teto 7 eventos/s).

**Por quê:** o Théo registrou no [[Design - Core Loop e Sistemas]] a diretriz de começo fácil, intuitivo e limpo, com a
dificuldade e o grind recompensador subindo aos poucos a partir de ~10 min. Com isso, cooldown, HP e raio passam a ser
ajustados **junto** com a progressão e as recompensas, depois de playtests, e não isoladamente no jogo todo. O 0,65 s da
seção 11 fica como **medição de referência**, não como valor em uso.

**Tempos de referência (Força = recomendada, sem caminhada):**
| Encontro | Só auto | Manual 0,25 no limite (em uso) | Manual 0,65 no limite (medido e revertido) |
|---|---|---|---|
| Etapa normal, raio 2 | **15,0 s** | 3,8 s | 7,2 s |
| Etapa normal, raio 10 | 7,2 s | 1,8 s | 3,3 s |
| Chefe (etapa 5) | 18,9 s | 5,2 s | 9,1 s |

O valor "só auto" da etapa normal é **15,0 s** (medição limpa da seção 11); o "13,0 s" da seção 10.5 e da errata do
Design veio de uma medição contaminada. Os tempos "no limite" supõem um jogador clicando no máximo o tempo todo; um
jogador real clica menos, e o playtest é que vai dizer.

---

## 13. Decisão final: combo sem variação de dano (25/11/2026, Théo)
- **Decisão:** variação de dano não existirá no combate de JLE.
- O combo permanece como feedback visual/sonoro quando houver SFX aprovado. Ele não altera dano, Força, cadência, alcance ou vida dos inimigos.
- O dano continua determinado pela Força do jogador e `Config.Combat.DamagePerHitPerStrength`; nenhum estágio do combo muda o multiplicador.
- **T04.3 encerrada**: a sequência visual do combo já foi implementada e passou na verificação registrada na seção 10.6; a variação de dano foi removida do escopo, não está aguardando decisão.
- **T04.5 continua aberta** apenas para feedback sonoro progressivo após aprovação de áudio. T04.6 continua dependente da animação/T06. O toque em dispositivo/emulador permanece não testado.
- `Config.Combat.ComboAffectsGameplay = false` permanece coerente; não foi necessário alterar Config ou código. Place atual segue conforme relatório v29, sem nova edição do jogo nesta atualização.
---

## 14. Correção de escopo: sem combo; ataque único repetido (25/11/2026, Théo)
Esta decisão substitui a seção 13 e as descrições anteriores de “combo visual”.
- **Não haverá combo**: sem sequência de golpes, combo de quatro ataques, índice de combo, contador “COMBO xN”, pitch progressivo ou efeito de dano por combo.
- Cada personagem terá **uma única animação de ataque**, reproduzida novamente a cada golpe. A variação entre personagens vem de cada um ter sua própria animação de golpe, não de sequências combinadas.
- O dano permanece baseado na Força atual e no multiplicador fixo do Config. Não haverá variação de dano.
- **Limpeza pendente no place:** o relatório da v29 registra estado/feedback legado de combo em `CombatService`/`CombatClient` e no payload `AtaqueAcerto`. Remover o contador/estado e o campo `combo` quando o Studio estiver disponível. Esta atualização foi documental; não alterou o place.
- **T04.3 volta a ficar aberta** até essa limpeza do código/UI legado. T06.2 passa a significar uma animação de ataque por personagem, repetida a cada golpe. T04.5 fica sem requisito de pitch de combo e aguarda apenas decisão/aprovação de SFX para o golpe repetido.
- A conexão com o Studio está indisponível nesta atualização; não há confirmação de limpeza ou save no place.
## Jogador novo luta sem herói e com Força 0 (25/11, pedido do Théo)
**Problema:** quem acabou de entrar (sem herói, Força 0) não conseguia dar dano: `CombatRules.planEvent` devolvia
"Força 0 não acerta" (dano = Força × 0,1 = 0), então também não ganhava Força lutando.
**Herói não é requisito em lugar nenhum:** sem herói o multiplicador do servidor é 1 (`HeroService.publish`), e o treino
funciona (testado: Estação 01 sem herói, Força 2,7 → 15,9 em 10 cliques).
**Correção:** `Config.Combat.MinDamagePerHit = 5` e `CombatRules.damage` = máx(Força × 0,1, piso). 5 = metade do dano de
quem tem a Força recomendada da Etapa 1. **Testado (movimento e cliques reais):** sem herói, Força 0 → 1º acerto em 0,4 s,
Etapa 1 limpa em 21 s, Força 0 → 30 lutando. Console limpo. Place salvo **v54**, sem publicar.
