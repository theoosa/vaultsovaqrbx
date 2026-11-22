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

## Implementação (Claude, 22/11/2026)

Place: `11222026_1` (placeId 119550478220837, grupo 777088137). O place estava vazio, então a T02 foi feita sem a
T01: o progresso **ainda não é salvo**. O módulo `PlayerState` é o ponto onde a T01 vai ligar o save.

| Onde | O que é |
|---|---|
| `ReplicatedStorage.Shared.Config` | `Config.Training` com todos os valores desta nota (`GroupId = 0` = estação de grupo bloqueada) |
| `ReplicatedStorage.Shared.TrainingFormula` | Fórmula pura: `ratePerSecond` e `clickGain` |
| `ServerScriptService.Server.PlayerState` | Estado no servidor (força com fração, rebirths, mundo, mult. de herói/pets/boost = 1). Os atributos do `Player` são só cópia para a UI |
| `ServerScriptService.Server.TrainingServer` | Confere a zona a cada 0,2 s, soma `taxa × dt`, recebe `Remotes.Treinar` com limite de 4 aceitos/s (token bucket) e ignora qualquer argumento do cliente |
| `StarterPlayerScripts.TrainingClient` | Clique/toque → `Treinar:FireServer()` sem dados, só quando `EstacaoAtual` não está vazia |
| `Workspace.Mundos.Mundo1/2.Lobby.Estacoes.Estacao01..07` | **Zonas placeholder** para teste (o mapa de verdade é do Pedro). Regras da zona no [[Contrato de Integração - Back x Front]] |

O `TrainingDebug` (BindableFunction, só no Studio) serve para os testes: lê o estado e simula rebirth, mundo e
grupo. Ele não existe no jogo publicado.

## Resultados medidos no Studio (22/11/2026)

| # | Teste | Esperado | Medido | OK |
|---|---|---|---|---|
| 1 | Estação 1×, parado 10 s | +15 | **+15,003** (1,500/s) | ✅ |
| 2 | Estação 1×, clicando 10 s | ~+30 | **+29,63** | ✅ |
| 3 | Spam de ~20 cliques/s com valores forjados | ≤ 4 aceitos/s | **3,90 aceitos/s**, 150 rejeitados, argumentos ignorados | ✅ |
| 4 | Fora da zona, 3 s | +0 | **+0** | ✅ |
| 5 | Estação de grupo | bloqueada sem membro | `GroupId = 0` → **bloqueada**; membro verificado (simulado) → **3,0/s** | ✅* |
| 6 | 1 rebirth, estação 4× | 12/s | **12,000/s** (+60,05 em 5 s); com 0 rebirth a 4× fica **bloqueada** | ✅ |
| 7 | Mundo 2, estação 4×, 1 rebirth | 30/s | **30,000/s**; jogador do Mundo 2 numa zona do Mundo 1 → bloqueado | ✅ |
| 8 | Cliente forja `Forca = 1e9` e `Rebirths = 99` | servidor não muda | servidor seguiu com **49,49 de Força e 0 rebirths** | ✅ |

\* O teste 5 com membro foi simulado: não dá para verificar um grupo real enquanto o `GroupId` for 0. Preencher o ID
no Config e testar com uma conta do grupo.

**Ritmo (clicando no limite, estação 1×, sem bônus):**
- 100 de Força em **32,9 s** (previsto 33,3 s). Somado a um clear de ~18 s, a 1ª vitória fica em ~51 s: **dentro
  da meta de < 60 s**.
- 1.000 de Força em **332,9 s (5 min 33 s)** (previsto 5 min 33 s): **dentro da janela de 5–8 min** para o
  1º rebirth. Só parado, sem clicar, levaria o dobro (~11 min 6 s), calculado a partir da taxa medida de 1,5/s.

`BaseStrengthPerSecond` **não foi ajustado**.

## Estado da tarefa

**Implementada e testada no Studio: 8 testes e as duas medições de ritmo OK.** A T02 só fica 100% fechada quando a
T01 (save) existir; antes disso, a Força zera ao sair do jogo.
