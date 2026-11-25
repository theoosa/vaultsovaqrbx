---
tipo: relatorio-execucao
projeto: Justice League Evolution
task: T05
responsavel: Théo
atualizado_em: 2026-11-25
estado: subtarefas-ok-falta-combate-do-jogador
tags: [roblox, justice-league-evolution, etapas, inimigos, vitorias, t05, sistema-solar/lua, orbita/p7]
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
---

# T05 — Execução das etapas (25/11/2026, Claude)

Hub: [[Projeto - Justice League Evolution]] · Prompt: [[T05 - Prompt Mestre de Etapas e Recompensas]] · [[Tasks - Théo]] ·
[[Contrato de Integração - Back x Front]] · Combate: [[T04 - Combate - Execução 25-11]]

> **Resumo:** as 30 etapas funcionam no place: entrar pelo muro, 2 waves de 4 (ou chefe sozinho), limpar, pad que paga
> só a maior etapa da corrida, morte/abandono sem prêmio, EtapaMax e liberação de Metrópolis. **Isolamento provado com
> 2 jogadores reais** (servidor + 2 clientes no Studio). A API de sessão/HP para a T04 existe e foi testada.
> **Falta uma coisa para a T05 fechar:** o jogador ainda não luta (a T04 não está ligada; nos testes o dano foi aplicado
> pela mesma API que a T04 vai usar). Place salvo no Team Create **versão 25**, **sem publicar**. DataStore simulado.

## 1. Dependências conferidas antes de começar (regra de ordem)
T01 (DataService/ProfileSchema), T02 (PlayerState/TrainingServer), T03 (RebirthService/RebirthRules) existem e
funcionam no place. P03 (mapa) e P06 (modelos) não existem → graybox e rig R15 placeholder seguindo o Contrato.

## 2. Matriz de fontes e decisões
| Regra / valor | Fonte | Estado |
|---|---|---|
| 30 etapas, IDs `Etapa01`–`Etapa30`, 15 por mundo, Força recomendada e prêmio | `Config.Stages` (List/ByNumber) | confirmado |
| 2 waves × 4; chefe sozinho nas locais 5/10/15 | `Config.Stages.NormalStage`, `BossLocalStages`, Design §2 | confirmado |
| Chefes por mundo (Penguin, Riddler, Joker / LexLuthorArmor, Metallo, Brainiac) | `Config.Bosses` | confirmado |
| HP: comum 0,3× e chefe 3× a Força recomendada | `Config.Combat` via `CombatRules.enemyMaxHealth` | confirmado (v0) |
| Força recomendada não bloqueia | `Config.Combat.RecommendedStrengthIsEntryGate = false`, Design §2 | confirmado |
| Paga só a maior etapa da corrida; morte paga 0 | `Config.Stages.RewardRules`, Design §3 | confirmado |
| Morrer não tira nada e não dá nada | Design §3 (✅ 22/11) | confirmado |
| EtapaMax = maior etapa global concluída; sobe ao limpar | ProfileSchema T01 + prompt T05 §2 | confirmado |
| Metrópolis = R1 + etapa 15 | `Config.Worlds.ByNumber[2].Unlock` via `RebirthService.canAccessWorld` | confirmado |
| **Corrida sequencial:** começa na 1ª etapa do mundo; a próxima só depois de limpar a atual nesta corrida | Design §3 ("seguir para o próximo muro" arrisca) | **proposta** (`Config.Stages.Run.EntryPolicy = "Sequential"`) |
| Intervalos/tolerâncias da corrida (checagem 0,1 s, folga 1 stud, abandono 3 s, claim 0,5 s) | — | **proposta** (`Config.Stages.Run`, não é economia) |
| Inimigos desenhados só no cliente do dono | arquitetura (o Roblox não tem replicação por jogador de Instances no Workspace) | decisão técnica |

## 3. O que foi feito no place
| Instância | O que é |
|---|---|
| `Workspace.Mundos.Mundo1.Etapas.Etapa01–15` e `Mundo2.Etapas.Etapa16–30` (Model, `Placeholder = true`) | Pista graybox: `Chao`, `Area` (invisível; região da etapa), `Muro` (placa com número/Força do Config), `Entrada` (invisível), `Spawns.S1–S4`, `SpawnChefe` (5/10/15), `PadVitorias` (invisível no servidor). Mundo 1 em x = 0, Mundo 2 em x = 220, a partir de z = 30, 64 studs por etapa |
| `ReplicatedStorage.Assets.Inimigos.Mundo1.CapangaPlaceholder`, `Mundo2.RoboPlaceholder` | Rig R15 padrão (sem scripts), roxo/cinza |
| `ReplicatedStorage.Assets.Chefes.Mundo1/Mundo2.ChefePlaceholder` | Rig R15 em escala 2 |
| `ServerScriptService.Server.StageService` + `StageBootstrap` | Servidor das corridas (sessão, waves, chefe, HP, clear, pad, morte, abandono, API da T04, `StageDebug` só no Studio) |
| `StarterPlayerScripts.StageClient` | Desenha os inimigos da própria corrida, barras de vida, muros sólidos só à frente, pad visível |
| `Shared.Config` | `Stages.Run` (proposta acima). Nenhum valor econômico mudou |
| `Shared.RemoteNames` + `Remotes.EtapaEstado` | Remote novo S → C, só para o dono |

### Fluxo
lobby → pisa na `Entrada` da etapa permitida → `active`, wave 1 → derrotar os 4 → wave 2 (uma vez) → derrotar os 4
(ou o chefe) → `claimable`: `EtapaMax` sobe na hora, `refreshProgression`, toast, pad aparece → **(a)** pisar no pad
(ou `PegarVitorias`) paga `Config.Stages.ByNumber[maior].WinsReward`, encerra e leva ao lobby; **(b)** entrar na
próxima `Entrada` continua a mesma corrida (o pendente passa a ser só a etapa nova); **(c)** morte, respawn, sair do
servidor ou ficar fora da pista por 3 s encerra sem pagar.

### Privacidade
O servidor **não cria** inimigos no Workspace. Cada inimigo é dado da sessão do dono (posição, hitbox, HP), e só o
dono recebe `EtapaEstado`. O `StageClient` do dono cria os modelos numa pasta local (`Workspace.EtapaLocal`, que não
replica). Muro e pad são peças compartilhadas, mas a entrada e o pagamento são conferidos no servidor pela posição do
personagem e pelo estado da sessão do próprio jogador.

## 4. API para a T04 (implementada)
- `StageService.getCombatSnapshot(player)` → `nil` ou `{ sessionId, world, stage, wave, candidates }`. Cada candidato
  vem no formato do `CombatRules`: `{ id, position, hitRadius, health, maxHealth, authorized, invulnerable }`.
  `authorized` é calculado pelo servidor (dono da sessão); só entram inimigos vivos da sessão **ativa** do próprio jogador.
- `StageService.applyEnemyDamage(player, sessionId, enemyId, amount)` → `(ok, vidaDepois, derrotado)`. Síncrona, sem
  yield. Recusa sessão de outro jogador, `sessionId` errado, inimigo morto/inexistente, dano NaN/negativo/infinito e
  etapa já limpa. Derrotar o último da wave avança a wave ou limpa a etapa **uma vez**.
- **Como a T04 vai usar:** no evento de ataque, pega o snapshot, roda `CombatRules.planEvent` com a posição do
  personagem e aplica cada golpe com `applyEnemyDamage`; o ganho de Força vai para o perfil uma vez.
- **Medidas para decidir o raio da T04** (não escolhi o valor): inimigos placeholder têm `hitRadius` 2,0 (chefe 4,0);
  os 4 spawns ficam em linha a x = −12, −4, 4, 12. Parado no centro, um raio de ~2 alcança os 2 do meio e ~10 alcança
  os 4. Isso decide se a etapa fica perto da meta de 15–20 s ou cai para ~3 s (ver nota da T04).

## 5. Testes (Studio, DataStore simulado)
| # | Critério | Resultado | Evidência |
|---|---|---|---|
| 1 | Estrutura | **PASSOU** | 30 etapas indexadas sem peça faltando; 6 chefes e 24 normais; placas com número e Força do Config |
| 2 | Entrada | **PASSOU** | do lobby só a Etapa 1 (e a 16 com Metrópolis liberada); Entrada da 3 recusada; Força 0 < 100 entra; entrada repetida não cria 2ª sessão |
| 3 | Waves | **PASSOU** | 3 de 4 mortos → continua; 4º → wave 2 uma vez; dano em morto recusado; wave não repete |
| 4 | Chefe | **PASSOU** | Etapa 5: só o chefe, HP 11.718 (3 × 3.906); com 1 de vida não limpa; derrotado limpa uma vez |
| 5 | Conclusão | **PASSOU** | só HP 0 pela API limpa; prêmio do Config (etapa 1 = 1, 2 = 3, 5 = 39, 15 = 372.529) |
| 6 | Recompensa | **PASSOU** | limpou 1 e 2 → pad pagou 3 (não 1+3); fora do pad recusado; claim repetido não duplica; voltou ao lobby |
| 7 | Morte | **PASSOU** | encerrou sem prêmio; Força, Vitórias e EtapaMax iguais. EtapaMax sobe ao limpar e não cai ao morrer |
| 8 | Privacidade (2 clientes) | **PASSOU** | os dois na Etapa 1 juntos: Player1 renderiza só `33db2780-…` e Player2 só `ca4f7136-…` (4 cada, nenhum outro no Workspace); B não acerta inimigo de A nem com o `sessionId` de A; B no pad da etapa que A limpou não recebe nada e não paga A; pad visível só para A; `PegarVitorias` de B → `notClaimable` |
| 9 | Integração T04 | **PARCIAL** | snapshot e dano real testados (HP cai, mata, avança wave); ataque do jogador **NÃO TESTADO** (T04 não ligada) |
| 10 | Regressão | **PASSOU** | treino 7,51/s com R1 (esperado 7,5); rebirth OK; `saveNow` OK; store com Vitórias/EtapaMax certos; Metrópolis libera nas duas ordens com aviso 1× |
| 11 | Limpeza | **PASSOU** | morte, respawn, abandono (3 s fora da pista), coleta e saída encerram a sessão e removem os modelos locais; console sem erros |
| 12 | Placeholder substituível | **PASSOU** | um modelo novo colocado na pasta entrou na rotação sem mudar código (raio 3,0 acompanhou o tamanho); `Chefes.Mundo1.Penguin` foi usado automaticamente na Etapa 5 |

Segurança (cliente): `PegarVitorias` com argumentos → recusado (3); spam de 20 → 19 barrados pelo limite; longe do pad →
`notOnPad`; atributo `Vitorias` forjado no cliente não muda o servidor.

## 6. Pendências e lacunas (sem dono ou fora do escopo)
1. **Combate do jogador (T04):** precisa das 4 decisões (ganho de Força por golpe, raio, intervalo do clique, combo).
2. **Ataque dos inimigos contra o jogador:** nenhuma task tem isso hoje (T04 = jogador ataca; T06 = animações e
   telegrafia dos chefes). Sem isso, só se morre por queda/reset. **Decisão do Théo: em qual task entra.**
3. **Viagem entre mundos:** o portal (P02), a troca do `Mundo` do perfil e o spawn do lobby de Metrópolis não têm dono.
   Hoje, ao coletar numa etapa do Mundo 2, o jogador volta ao spawn do Mundo 1.
4. **Boost "2x Vitórias"** (presente T10 / passe T11) não é aplicado no pad; é um ponto de integração dessas tasks.
5. **Contrato mudou:** modelos de inimigo/chefe passam de `ServerStorage.Assets` para **`ReplicatedStorage.Assets`**
   (o cliente precisa deles para desenhar os inimigos privados). Quando o Pedro entregar o P06, os placeholders saem
   da pasta (senão eles continuam na rotação).
6. **Apresentação:** sumiço/efeito de derrota, intro e barra do chefe ficam com T06/P04 (`ChefeVida` já é enviado).

## 7. Caixas
T05.1–T05.9 marcadas: cada critério passou acima. O **"Pronto quando"** da T05 (um jogador completa do começo ao fim
lutando) só fecha quando a T04 estiver ligada; isso está anotado no quadro.

## Pad de Vitórias visível com "+X Vitórias" (25/11/2026, pedido do Théo)
Referência: print do Théo (pad no chão ao fim da etapa com "+1 Vitória!" em cima).
- **No fim de cada uma das 30 etapas** o `PadVitorias` agora fica **visível** (amarelo, fraco) com um BillboardGui
  `Premio` mostrando **"+X Vitórias!"** (singular "+1 Vitória!"). O valor vem do Config (`Config.Stages.ByNumber[n].WinsReward`),
  escrito pelo `StageService` quando o servidor sobe; nada escrito à mão no mapa.
- O pad **acende** (opaco) só para o dono quando a etapa dele está limpa e pronta para coletar (`StageClient`).
- O pagamento não mudou: continua do servidor, só com a etapa limpa, e paga só a maior etapa da corrida.
- **Testado no Play:** textos conferem com o Config (etapa 1 +1, 2 +3, 3 +6, 15 +372.529, 30 +346.944.695.195); depois de
  limpar as etapas 1 e 2, o pad da 2 acendeu (o da 3 ficou fraco) e pisar nele pagou **3** (não 1+3) e levou ao lobby;
  captura de tela com o pad e "+1 Vitória!". Console sem erros.
- **Mudou:** `Server.StageService` (texto e transparência do pad), `StarterPlayerScripts.StageClient` (pad aceso/fraco) e
  a transparência dos 30 pads no mapa. Place salvo no Team Create **versão 46**, sem publicar.
- Apresentação final (cor, efeito, "x2" de passe) fica com o Pedro (P04) e com a T11 (passe de 2x Vitórias).

## Etapas v2: pads funcionais, barreira e visita por jogador (25/11/2026, pedido do Théo)
**Por que o pad não funcionava:** o servidor conferia se o HumanoidRootPart estava *dentro* do pad (1 stud de altura + 1 de
folga), mas andando o root fica ~3 studs acima do chão → nunca pagava (os testes antigos teleportavam). Também a
Entrada (2 studs) era atravessada entre duas checagens (0,1 s) correndo rápido → a luta não começava.

**O que mudou (✅ Théo):**
- Etapas maiores: **64 × 100 studs** (antes 40 × 64), spawns abertos (x = −18, −6, 6, 18), laterais invisíveis.
- **Barreira** antes do pad: amarela translúcida e sólida até o jogador limpar a etapa; vira **verde translúcida e passável**.
  Colisão/cor só no cliente do dono (cada jogador vê a sua).
- **Pad paga NA HORA** o prêmio daquele pad ao pisar; o saldo `Vitorias` atualiza na hora. ~~Cada pad paga o seu, sem
  teleporte~~ — erro meu, corrigido pelo Théo: ver "Correção" abaixo (um pad por corrida, volta ao lobby).
- Ao limpar, o **Muro da etapa seguinte** fica translúcido e passável → segue lutando.
- **Etapas limpas ficam vazias** enquanto o jogador continuar na zona de etapas (pode voltar à 1 sem inimigos). Os inimigos só
  renascem quando ele sai da zona (3 s fora de todas as etapas do mundo, `Config.Stages.Run.AbandonGraceSeconds`) e volta, ou morre.
- Tudo por jogador, sem co-op (mesma arquitetura de inimigos só no cliente do dono).
- Config novo: `Stages.Run.PadTriggerHeight = 8`. Gatilho de início = Entrada **ou** Area da etapa.

**Testado no Play com movimento real (Humanoid:MoveTo):** entrou na Etapa 1 → 4 inimigos; barreira amarela segurou em z≈105
(barreira em 106); limpou 2 waves → barreira verde/passável, Muro 2 aberto, pad aceso; pisou → Vitórias 0→1 em 0,7 s; parado no
pad 2 s → continuou 1 (sem duplicar); voltou à Etapa 1 → 0 inimigos; entrou na 2 → 4 inimigos, barreira 2 e Muro 3 fechados;
limpou e pisou → 1→4 (+3); saiu ao lobby 4 s → tudo resetou; voltou → 4 inimigos na Etapa 1. Console sem erros.
**Não testado de novo:** 2 clientes ao mesmo tempo (a arquitetura por jogador é a mesma do teste 8 acima). Place salvo **v48**, sem publicar.

### Correção (25/11, Théo): regra "um pad por corrida" continua ✅
Pegar **qualquer** pad paga o prêmio daquele pad, **encerra a corrida e teleporta ao meio do lobby**; inimigos resetam e
todas as portas trancam de novo, menos a da 1ª etapa. Quem limpou as etapas 1 e 2 escolhe **um** pad só. Eu tinha tirado
essa regra sem perguntar — não fazer de novo. O pad fica no meio do corredor: para arriscar a próxima etapa, passe ao lado dele.
**Testado (movimento real):** passar por cima do pad 1 a caminho da 2 → +1, lobby, corrida encerrada; desviando do pad 1 →
limpou 1 e 2, pisou no pad 2 → 1→4 (+3), lobby, Muro 1 aberto, Muros 2/3 trancados, barreira amarela de novo. Console limpo.
Place salvo **v49**, sem publicar.

### Pads menores nas laterais + espaço do pad 2x Robux (25/11, Théo)
- `PadVitorias` agora **7×7** (médio-pequeno), **à direita** de quem anda pela etapa (x = −20 do centro).
- Novo `PadVitoriasRobux` **7×7 à esquerda** (x = +20), verde, "2x VITÓRIAS (Robux)", atributo `Placeholder = true`.
  **Ainda não cobra nem paga** — falta o produto de Robux (T11) e a decisão de como ele funciona.
- **Trilha livre de 33 studs no meio** para seguir para a próxima etapa sem pegar pad sem querer.
- **Testado (movimento real):** reto pelo meio da Etapa 1 até a 2 → nada pago, luta da 2 começou; por cima do pad verde → 0;
  pad da direita da Etapa 2 → +3 e lobby. Console limpo.

### Pad verde 2x Vitórias (Robux) ligado (25/11, Théo: cobra por uso, 19 R$, encerra a corrida)
- `Config.Products.DoubleWins = { ProductId = 0, PriceRobux = 19, Multiplier = 2 }`. **ProductId ainda 0**: o produto não foi
  criado porque o token do MCP não tem a permissão `developer-product:write`. Com ID 0 o pad só avisa e não cobra.
- Pisar no pad verde de uma etapa limpa abre a compra (uma vez por pisada). Comprou → +2× o prêmio daquela etapa, corrida
  acaba, lobby (um pad por corrida). Com a janela aberta o pad amarelo não paga; desistiu → volta a pagar.
- Novo `Server.ProductService`: único `ProcessReceipt` do jogo (`register(productId, apply, after)`), idempotente por
  `DataService.claimOnce("recibo:<PurchaseId>")` e `saveNow` depois da compra. A T11 registra os outros produtos aqui.
- Se o recibo chegar sem a janela registrada (servidor caiu no meio), paga 2× a etapa `EtapaMax` para a compra nunca ficar sem prêmio.
- Placa do pad verde vem do Config: "2x: +N Vitórias (19 R$)".
- **Testado:** pad verde sem produto → 0; recibo simulado → +2, lobby, corrida encerrada; mesmo recibo de novo → não pagou.
  **Não testado:** a janela real de compra do Roblox (precisa do produto criado). Place salvo **v51**, sem publicar.

### Produto 2x Vitórias criado (25/11)
- Developer Product **"2x Vitórias" — ID 3736253355, 19 R$, à venda** (criado via Open Cloud depois que o Théo liberou
  `developer-product:write`; ícone provisório "2x" em `GoblinLord/art/produtos/2x_vitorias.png` — o Pedro pode trocar).
  `Config.Products.DoubleWins.ProductId` atualizado.
- Janela de compra sem resposta expira em 60 s (`Config.Stages.Run.RobuxPromptTimeoutSeconds`), para o pad amarelo não travar.
- **Testado no Play:** pisar no pad verde abriu a compra do Roblox (1 vez); pisar no amarelo com a janela aberta não pagou.
  **Não testado:** clicar em "Comprar" na janela (é do Théo; no Studio a compra é de teste, sem cobrar). Place salvo **v53**.
