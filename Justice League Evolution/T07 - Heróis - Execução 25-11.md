---
tipo: execucao-task
projeto: Justice League Evolution
task: T07
atualizado_em: 2026-11-25
status: em andamento
tags: [roblox, justice-league-evolution, T07, herois, sistema-solar/lua, orbita/p6]
---

# T07 — Heróis jogáveis — execução 25/11

## Estado encontrado
- Place aberto de Justice League Evolution em Edit; nenhum modelo de herói foi encontrado em `ReplicatedStorage.Assets` (há apenas placeholders de inimigos/chefes).
- `Config.Heroes` já possui os 24 IDs, ordem, mundo, etapa exigida, preço em Vitórias e `StrengthMultiplier` calculado por ranking.
- `ProfileSchema` já persiste `Herois` e `HeroiAtual`; `DataService.replicate` já publica `HeroiAtual` e `Player.Inventario.Herois`; `ComprarHeroi` já existe em `RemoteNames` e `ReplicatedStorage.Remotes`.
- Não havia `HeroService` nem `HeroBootstrap`.

## Implementado no place
- Criados `ServerScriptService.Server.HeroService` e `HeroBootstrap`.
- O remote recebe somente `heroId`. O servidor valida ID, estado persistente carregado, mundo, etapa, sequência dentro do mundo e saldo. Herói possuído pode ser reequipado sem custo.
- Compra usa `DataService.claimOnce` com chave por herói, desconta Vitórias uma única vez e equipa o item. Pedidos são limitados pelo `Config.Heroes.RequestCooldownSeconds = 0.35`.
- Multiplicador deriva do Config, é publicado em `HeroiMultiplicador` e ligado ao `PlayerState`; `PlayerState.changed` atualiza os atributos de taxa e total do treino. Compra/equipamento chamam `DataService.replicate` e `saveNow`.
- Place não foi publicado. O Studio perdeu a conexão durante a conferência final; o salvamento no Team Create não foi confirmado nesta execução. Não rodou Play, reconexão ou testes automatizados; não se declara a T07 pronta.

## Pendências
- Integrar troca visual do avatar depois que os modelos P05 forem entregues e confirmar formato/rig dos assets.
- Rodar Play para compra válida, saldo insuficiente, etapa/mundo bloqueados, sequência, payload inválido, spam, compra duplicada, reequipping, multiplicador no treino e persistência após reconexão.
- Integrar UI da loja quando o front-end P04 estiver disponível.

## Próxima ordem
T07 continua em andamento; concluir validação e avatar quando P05 estiver no place. Depois, avançar para T09 conforme a ordem do quadro. T17 está alinhada por decisão de Théo e não deve voltar à fila imediata. T05 está concluída e T04 v29 permanece com os valores registrados no relatório próprio.