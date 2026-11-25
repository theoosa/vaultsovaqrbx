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

## Atualização T07.1 (25/11, Claude)
Fórmula `1.08 ^ GlobalOrder` aplicada no Config (place versão 37) e verificada em [[T07.1 - Catálogo de Heróis]]. Durante a
verificação, o `HeroService` foi exercitado em Play: a compra de Robin e Batgirl pelo `ComprarHeroi` descontou 3 + 9 Vitórias,
equipou e mudou o treino (2,70 e 2,916/s); re-equipar Robin voltou a 2,70/s. Isso é evidência parcial para T07.2/T07.4, mas
os playtests completos delas (saldo insuficiente, ordem, spam, duplicidade, reconexão) **não** foram feitos e as caixas
continuam abertas.

## Galeria provisória de heróis (25/11, Claude)
Pedido do Théo: estação funcional de heróis, sem skin (boneco cinza padrão), só com o que cada um dá, como no print de
Avengers. O Pedro depois faz o front e embeleza. Pets ficaram de fora (o Théo disse que não precisa agora).
Place salvo no Team Create **versão 39**, sem publicar; DataStore simulado.

**No place:**
| Instância | O que é |
|---|---|
| `Workspace.Mundos.Mundo1.Lobby.Herois` (12) e `Mundo2.Lobby.Herois` (12), `Placeholder = true` | Um Model por herói, **nome = HeroId**: `Pedestal` (com `ProximityPrompt` "Prompt", tecla E / Y no controle), `Boneco` (R15 cinza, sem scripts) e `Placa` (BillboardGui: `Mult`, `Preco`, `Status`). Gotham em x = −70 e Metrópolis em x = +70, z de −30 a +58, longe da pista e das estações |
| `ServerScriptService.Server.HeroGalleryServer` | Preenche a placa pelo Config (`×1.08 Treino`, `🏆 3 · Etapa 1`) e liga o prompt a `HeroService.request` |
| `StarterPlayerScripts.HeroGalleryClient` | Status de cada jogador na placa e no prompt: Disponível / Compre o anterior / 🔒 Etapa N / Faltam Vitórias / Comprado (Equipar) / ✔ Equipado |
| `Server.HeroService` | **só** ganhou `HeroService.request(player, heroId)`, que chama o mesmo tratamento do remote `ComprarHeroi` (mesmas validações, limite e avisos). Nenhuma regra mudou |

**Teste no Play (input real, tecla E):** 24 pedestais; placas certas (Robin ×1.08 · 🏆 3 · Etapa 1; Batman clássico ×2.52 ·
1.5M · Etapa 15; Supergirl ×2.72 · 3.7M · Etapa 16; Darkest Knight ×6.34 · 1.4T · Etapa 30). Com 10 Vitórias: Robin
"Disponível!", os outros "Compre o anterior" → E no Robin → 7 Vitórias, Robin "✔ EQUIPADO", `HeroiMultiplicador` 1,08,
Batgirl (9) passou a "Faltam Vitórias". Console sem erros (um bug de nome "Status" no Humanoid foi achado e corrigido).

**Observação para o Pedro (não mexi):** o HUD dele mostrou "Multiplicador: x1" com Robin equipado (o `MultTotal` é 1,08);
provavelmente arredonda sem casas. A loja `LojaHerois` também usa `%.1f`.
