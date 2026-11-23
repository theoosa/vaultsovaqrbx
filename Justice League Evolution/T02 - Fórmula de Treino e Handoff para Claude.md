---
tipo: handoff-tecnico
projeto: Justice League Evolution
task: T02
responsavel: Théo
atualizado_em: 2026-11-22
tags: [roblox, justice-league-evolution, treino, config, t02]
---

# T02 — Treino: fórmula fechada para implementar e testar

Hub: [[Projeto - Justice League Evolution]] · [[Tasks - Théo]] · [[Design - Core Loop e Sistemas]] · [[Economia e Fórmulas - Config v0]]

> **Escopo desta entrega:** sistema de treino da T02. Esta nota não fecha todos os preços, etapas, heróis e pets do jogo; T02 precisa ler seus multiplicadores como parâmetros de Config com padrão neutro `1.0`, enquanto T03/T07/T09/T10 os fornecem.

## Decisões para o teste de T02

### Ganho passivo

```text
GanhoPorSegundo = 1.5
                 × MultiplicadorDoMundo
                 × MultiplicadorDaEstacao
                 × MultiplicadorDeRebirth
                 × MultiplicadorDoHeroi
                 × MultiplicadorDosPets
                 × MultiplicadorDeBoost
```

Defaults no jogador novo do Mundo 1: mundo `1.0`, estação inicial `1.0`, rebirth `1.0`, herói `1.0`, pets `1.0`, boost `1.0`. Resultado esperado: **+1.5 Força/s passivamente**.

### Treino por clique

```text
GanhoPorClique = GanhoPorSegundo × 0.25
LimiteServidor = 4 cliques aceitos por segundo por jogador
```

Cada clique aceito vale 0,25 s de treino da estação atual. No limite de 4 cliques/s, o clique acrescenta no máximo mais uma taxa passiva: na estação inicial sem bônus, **até +3 Força/s no total** (1,5 passiva + 1,5 por clique). O servidor decide o valor; o cliente manda somente o pedido de treino, nunca a quantidade de Força.

### Estações e mundos

| Estação | Mult. | Requisito inicial para teste |
|---|---:|---|
| Inicial | 1× | 0 rebirths |
| Grupo | 2× | associação ao grupo verificada no servidor; ID configurável |
| Tier 2 | 4× | 1 rebirth |
| Tier 3 | 10× | 2 rebirths |
| Tier 4 | 20× | 3 rebirths |
| Tier 5 | 35× | 5 rebirths |
| Tier 6 | 50× | 7 rebirths |

O **Mundo 2 aplica multiplicador de treino 2.5×** sobre a mesma estação. Isso acompanha a curva experimental de Força recomendada por etapa (2.5×) proposta na nota de economia. A progressão do Mundo 2 continua bloqueada pelas regras do jogo; T02 apenas lê `MundoMult`.

As estações pagas de 100×/250× do Design ficam declaradas como futuras; não ativar nem conceder acesso sem o ID/benefício implementado na tarefa de monetização.

### Rebirth, herói, pets e boosts como fatores

- Rebirth consome `1 + totalRebirths` como multiplicador de treino, igual à hipótese já escrita no Design. T03 é dono de validar/conceder o rebirth.
- Herói equipado lê `TrainingMultiplier` do catálogo; enquanto T07 não integrar heróis, ausência equivale a `1.0`.
- Pets equipados leem `TrainingMultiplier` do catálogo; enquanto T09 não integrar pets, ausência equivale a `1.0`.
- Boost ativo lê `TrainingMultiplier`; sem boost, `1.0`. Não inventar bônus para bônus ainda não configurados.
- Aplicar cada categoria exatamente uma vez. O dano deriva da Força; T02 não multiplica dano diretamente por herói/pet/boost.

## Bloco sugerido para `ReplicatedStorage.Shared.Config`

```lua
Config.Training = {
    BaseStrengthPerSecond = 1.5,
    ClickEquivalentSeconds = 0.25,
    MaxAcceptedClicksPerSecond = 4,
    WorldMultipliers = {
        [1] = 1.0,
        [2] = 2.5,
    },
    RebirthMultiplier = {
        Base = 1.0,
        PerRebirth = 1.0, -- total = Base + rebirths * PerRebirth
    },
    NeutralMultiplier = 1.0,
    Stations = {
        { Id = "Station01", Multiplier = 1, MinRebirths = 0 },
        { Id = "Station02", Multiplier = 2, RequiresGroup = true, GroupId = 0 },
        { Id = "Station03", Multiplier = 4, MinRebirths = 1 },
        { Id = "Station04", Multiplier = 10, MinRebirths = 2 },
        { Id = "Station05", Multiplier = 20, MinRebirths = 3 },
        { Id = "Station06", Multiplier = 35, MinRebirths = 5 },
        { Id = "Station07", Multiplier = 50, MinRebirths = 7 },
    },
}
```

`GroupId = 0` é placeholder: tornar estação de grupo indisponível até preencher o ID verdadeiro; nunca confiar num atributo/boolean enviado pelo cliente. Heróis, pets e boosts devem expor o multiplicador em seus próprios catálogos no Config; os sistemas entregam o valor efetivo a uma função pura de cálculo.

### Precisão e segurança

- Progresso contínuo pode resultar em fração de Força. Manter o resto fracionário no servidor e exibir arredondamento na UI; não arredondar cada tick para baixo, pois isso perde ganho.
- Somar por `dt` do servidor enquanto o jogador está dentro de uma zona válida. Não aceitar estação ou taxa informada pelo cliente sem validar zona, mundo, rebirth mínimo e distância.
- Remotes de clique usam token bucket/rate limit de **4 eventos aceitos/s**. O cliente não escolhe valor, estação, mundo nem multiplicadores.
- Atualizar atributo/HUD em intervalos razoáveis, não necessariamente a cada frame. Salvar a Força pelo sistema de dados T01.

## Checagem esperada em teste

1. Conta nova no Mundo 1, estação inicial, sem herói/pet/boost: 10 s parado → **+15 Força** (tolerância de arredondamento da exibição; valor salvo preserva fração).
2. Mesma conta clicando continuamente: 10 s → até **+30 Força total**; comparar servidor, HUD e valor salvo.
3. Enviar spam acima de 4 cliques/s: ganho de clique fica limitado; nunca aceitar a quantidade enviada pelo cliente.
4. Fora da zona válida: sem ganho passivo nem clique de treino.
5. Estação de grupo: 2× apenas após verificação de associação; sem associação fica bloqueada.
6. Com 1 rebirth, estação 4× libera e o ganho passivo esperado é `1.5 × 4 × 2 = 12/s` no Mundo 1, sem outros bônus.
7. Mundo 2 multiplica a taxa correspondente por 2.5×, sem alterar os demais fatores.
8. Forçar/alterar atributos no cliente não aumenta o valor validado pelo servidor.

## Marcos de ritmo que esta calibração deve respeitar

Com a proposta experimental externa à T02: etapa 1 recomendada em 100 Força e alvo de clear em 15–20 s. Treino inicial clicando ao limite leva cerca de 33,3 s; somado ao clear de 18 s, a primeira vitória fica perto de **51 s**. O primeiro rebirth a 1.000 Força leva ~5 min 33 s de treino ativo sem estação de grupo, antes do tempo de combate; isso fica dentro da meta de 5–8 min. Esses tempos são previsões da fórmula, não resultados medidos: Claude deve reportar os tempos reais e ajustar `BaseStrengthPerSecond` se necessário.

## Handoff para Claude — copiar e enviar

> Implemente **somente a task T02 — Treino** do Justice League Evolution, seguindo esta nota. Coloque os valores em `ReplicatedStorage.Shared.Config`; use ganho passivo de 1.5 Força/s na estação 1× do Mundo 1 e clique aceito valendo 0.25 s do ganho atual, com limite server-side de 4 cliques/s. Fórmula: `BasePerSecond × World × Station × Rebirth × Hero × Pets × Boost`; defaults dos bônus ainda não implementados são 1.0; rebirth usa `1 + totalRebirths`. Use multiplicadores de estação e requisitos da tabela, M2 = 2.5×. Treino só ocorre na zona válida. Servidor valida zona, mundo, rebirth, associação ao grupo, frequência e calcula o ganho; cliente nunca envia quantidade nem multiplicador. Preserve frações no servidor. Não implemente T03/T07/T09 nem monetização; deixe suas entradas neutras/configuráveis. Teste os oito casos listados acima em Studio, reporte Força inicial/final, ganho passivo, ganho por clique, ganho com rebirth/estação e tempo medido até 100 e 1.000 Força. Ajuste `BaseStrengthPerSecond` somente se a primeira vitória projetada fugir da meta de <60 s ou o primeiro rebirth fugir da janela de 5–8 min; explique cada mudança com os tempos observados.

## Implementação (Claude, 22/11/2026 — revisão corretiva)

Place: `11222026_1` (placeId 119550478220837, grupo 777088137). O place estava vazio: a T02 foi feita **sem a T01**,
então a Força **ainda não é salva**. Não foi criado nenhum save paralelo.

### Arquivos no Studio
| Onde | O que é |
|---|---|
| `ReplicatedStorage.Shared.Config` | `Config.Training` (valores abaixo) |
| `ReplicatedStorage.Shared.TrainingFormula` | Fórmula pura: `ratePerSecond` e `clickGain` |
| `ServerScriptService.Server.PlayerState` | Estado do jogador no servidor. **Espera o perfil da T01** antes de existir (ver "Integração com a T01") |
| `ServerScriptService.Server.TrainingServer` | Serviço central de treino (um único Heartbeat), limite de pedidos e validações |
| `StarterPlayerScripts.TrainingClient` | Segurar para treinar (mouse) e botão "TREINAR" no celular |
| `Workspace.Mundos.Mundo1/2.Lobby.Estacoes.Estacao01..07` | **Zonas placeholder** para teste. O lobby de verdade é do Pedro (regras no [[Contrato de Integração - Back x Front]]) |

### Config usado
`BaseStrengthPerSecond = 2.5` (era 1.5; subido em 22/11, ver "Ritmo") · `ClickEquivalentSeconds = 0.25` · `MaxAcceptedClicksPerSecond = 4` ·
`WorldMultipliers = {1.0, 2.5}` · `RebirthMultiplier = 1 + rebirths` · estações 1/2/4/10/20/35/50 com rebirth mínimo
0/—/1/2/3/5/7 · `Station02`: `RequiresGroup = true`, `GroupId = 777088137` (grupo dono do jogo) · estações de 100×/250× não existem
no Config (ficam para a monetização).

### Como funciona agora
- **Limite de pedidos:** janela móvel de 1 s, no máximo 4 pedidos processados em qualquer intervalo de 1 s. O slot é
  gasto **antes** de olhar a zona: pedidos fora da estação também contam, e o excesso é descartado sem varrer as zonas.
- **Payload:** o pedido legítimo não tem argumentos. Pedido com qualquer argumento é **rejeitado** (não dá Força).
- **Zona:** quem está treinando é conferido **todo frame** (só a própria zona). Quem não está é varrido a cada 0,2 s.
  Sair da zona, morrer, respawnar, trocar de estação, mudar de mundo ou perder o requisito para o ganho na hora.
- **Grupo:** `Player:IsInGroupAsync` dentro de `pcall`, pelo `GroupId` da estação de grupo. Com `GroupId = 0`, bloqueada.
- **Cliente:** segurar o botão esquerdo do mouse no mundo manda um pedido a cada 0,25 s; clique em UI não conta. No
  celular, só o botão "TREINAR" (placeholder; se o Pedro criar `StarterGui.HUD.BotaoTreinar`, ele é usado). Para ao
  soltar, sair da estação, morrer, respawnar ou a janela perder o foco.

### Integração com a T01 (pronta, falta a T01 existir)
- Se existir `ServerScriptService.Server.DataService` (ModuleScript da T01) com
  `DataService.waitForProfile(player) -> tabela de dados do perfil | nil`, o `PlayerState` **espera o perfil carregar**
  e passa a ler e escrever `Forca`, `Rebirths` e `Mundo` **direto nessa tabela**. O ciclo de save da T01 grava o que
  estiver lá. Ele só preenche campos ausentes, nunca sobrescreve dados carregados.
- Antes do perfil carregar, o jogador **não treina** e nada é publicado. Se o carregamento falhar, também não treina.
- Sem a T01, o jogador recebe uma tabela só em memória e o atributo `SemSave = true`. Nada é gravado.

O `TrainingDebug` (BindableFunction, só no Studio) serve para os testes: lê o estado e simula rebirth, mundo e
grupo. Ele não existe no jogo publicado.

## Verificações no Studio (revisão corretiva, 22/11/2026)

| # | Procedimento | Esperado | Observado | OK |
|---|---|---|---|---|
| 1 | Estação 1×, parado 10 s | +15 | **+15,007** (1,500/s) | ✅ |
| 2 | Estação 1×, pedidos a 4/s (ritmo do "segurar") por 10 s | ~+30 | **+30,002**, 4,00 aceitos/s, 0 limitados | ✅ |
| 2b | **Mouse real** segurado ~5 s (entrada do Studio) | ~3/s | **+16,8 em 5,7 s**, 22 aceitos, 0 limitados; **0 pedidos depois de soltar** | ✅ |
| 3 | Spam de 20 pedidos/s por 10 s na estação | ≤ 4/s | **3,90 aceitos/s**, 150 limitados | ✅ |
| 4 | Payload forjado (`1e9, "Station07", 999`) por 5 s | só o passivo | **+7,499** (passivo = 7,50); 19 rejeitados, **0 aceitos** | ✅ |
| 5 | Fora da zona: parado + spam 20/s por 5 s | +0, sem varredura ilimitada | **+0**; 75 limitados, 20 inválidos; **9 varreduras/s** (5 periódicas + no máx. 4 por pedidos) | ✅ |
| 6 | Estação de grupo | 2× só para membro | `GroupId = 0` → **bloqueada**. Com `GroupId = 777088137`: a conta do Théo foi verificada **de verdade** pelo `IsInGroupAsync` (membro = true) → estação liberada a **5,0/s** (2,5 × 2) | ✅ |
| 7 | 1 rebirth, estação 4×, Mundo 1 | 12/s | **12,000/s** (+60,02 em 5 s); com 0 rebirth → bloqueada | ✅ |
| 8 | Mundo 2, estação 4×, 1 rebirth | 30/s | **30,000/s**; trocou para Mundo 2 dentro de zona do Mundo 1 → **parou na hora** | ✅ |
| 9 | Troca de estação / saída da zona / morte / respawn | treino para | troca → 7,5/s (M2, 1×, 1 rebirth); saída → **+0 em 2 s**; morte → **+0 em 2 s**; respawn → sem estação | ✅ |
| 9b | Saída do servidor | estado e conexões liberados | coberto por código (`PlayerRemoving` → `Removed` → desliga); não dá para simular no Play solo | ⚠️ |
| 10 | Sair e voltar preserva a Força | — | **bloqueado: a T01 não existe** | ⏳ |
| 11 | Celular no **Device Emulator (iPhone 17 Pro)**: segurar o botão TREINAR 4 s | ~3/s de clique + passivo | Botão aparece só na estação, acima do pulo e sem sobrepor nada. Toque segurado: **18 aceitos, 0 limitados, +23,4 em 4,9 s**; **0 pedidos depois de soltar**. Toques fora do botão **não treinaram** | ✅ |
| 12 | 2,5/s parado 10 s (config nova) | +25 | **+25,009** | ✅ |

- **Grupo:** o caso "membro" foi verificado com uma conta real. O caso "não membro" com conta real ainda não foi
  testado (precisa de uma conta fora do grupo, como a de um tester); a lógica é a mesma, só muda o retorno do Roblox.
- **Toque:** verificado no Device Emulator do Studio. Um teste rápido num celular de verdade, depois de publicar para
  os testers, fecha a dúvida de vez.
- O cliente forjou `Forca = 1e9`, `Rebirths = 99` e `Mundo = 2` nos próprios atributos: o servidor não mudou.

## Ritmo
**Config atual (2,5/s, decidido pelo Claude em 22/11 com o OK do Théo para ajustar):**
- Parado: 100 de Força em **40,0 s medidos** (previsto 40 s). Com ~18 s de luta, a 1ª vitória sai em ~58 s **sem
  precisar segurar**. Segurando: 100 em 20 s.
- Parado: 1.000 em ~6 min 40 s (projeção da taxa medida de 2,5/s, dentro da janela de 5–8 min). Segurando: ~3 min 20 s.
- **A medição oficial até 1.000 é do Théo:** _(Théo registra aqui, com a config de 2,5/s)_

Histórico (config antiga, 1,5/s): medição automática do Claude, pedidos no limite: 100 em 32,9 s e 1.000 em 332,9 s
(5 min 33 s). **Não vale mais para a config atual.**

### Pendente (fora da T02)
- **Mundo 2 a 2,5× vs. curva das etapas:** o Design usa Força recomendada ×3 por etapa. Enquanto a T05 não fechar a
  curva, o equilíbrio entre mundos **não está validado**.

> ⚠️ **23/11 — rebalanceamento:** o multiplicador de rebirth passou de `1 + rebirths` para **×3 por rebirth**
> (1, 3, 9…). Os testes 7 e 8 acima foram medidos com a regra antiga (12/s e 30/s). Com a regra nova, medido em Play:
> **1 rebirth na estação 4× = 30/s** e **Mundo 2 = 75/s**. O 1º rebirth agora exige 110 de Força (**44 s** parado).
> A medição do Théo "até 1.000" perdeu o sentido como marco do 1º rebirth; vale medir o tempo até o 1º rebirth (110).

## Como testar o treino no Studio (HUD provisório, 23/11)
Enquanto o HUD do Pedro (P04) e a animação de treino (T06) não existem, há um **HUD de teste que só aparece no Studio**
(`StarterPlayerScripts.DevHUD_Provisorio`). Ele **não aparece no jogo publicado**.
1. Aperte **Play**. Na frente do spawn há uma fileira de **caixas azuis** com placas ("M1 · Estação 1 · 1× · livre"…).
2. Entre na **Estação 1** (livre) ou na **Estação 2** (grupo). As outras pedem rebirth, que ainda não existe (T03).
3. Fique parado, ou **segure o clique** no mundo para treinar mais rápido.
4. Painel no topo: **Força**, ganho por segundo, estação, Vitórias e Rebirths. Sobre a cabeça sobe **"+X"** com o ganho, e o
   personagem dá um **soco no ar** a cada clique (alternando os braços).
Para conferir os valores crus: Explorer → Players → seu nome → Properties → Attributes (`Forca`, `ForcaPorSegundo`,
`EstacaoAtual`).

> Nota técnica para a T06: nesse avatar as juntas são `AnimationConstraint` (as juntas novas do Roblox), não
> `Motor6D`. O `C0` não pode ser alterado; o soco provisório usa `Transform` a cada frame (`RunService.Stepped`).

## Estado da tarefa
**T02: implementada e verificada.** A integração com o save oficial da T01 foi feita em 23/11: a Força do treino é a
mesma do perfil (7,18 = 7,18) e vai para o save; sair e voltar mantém a Força (testado com DataStore simulado; ver
[[T01.3-T01.6 - Save e Dados do Jogador]]). Para fechar falta só a medição oficial do Théo até 1.000 com 2,5/s.
