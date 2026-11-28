---
tipo: pesquisa-analytics
projeto: Justice League Evolution
tarefa: T12
atualizado_em: 2026-11-28
status: plano-pronto
tags: [roblox, justice-league-evolution, T12, analytics, funnel, pesquisa]
---

# T12 — Pesquisa de Analytics e funil

## Estado observado

- O place aberto é **+1 Evolução da Liga da Justiça**, placeId `119550478220837`, em Edit.
- `AnalyticsService` oferece `LogEconomyEvent`, `LogOnboardingFunnelStepEvent`, `LogFunnelStepEvent` e `LogCustomEvent`.
- A busca de scripts não encontrou nenhuma chamada atual a `AnalyticsService`.
- Há pontos de lógica server-side em `TrainingServer`, `StageService`, `HeroService`, `RebirthService`, `PetService` e `WorldService`. Os marcos devem ser emitidos por esses pontos depois que a operação autoritativa tiver sucesso.
- O rascunho de tarefas do vault no workspace ainda descrevia T12 com somente dois itens. Este registro e o prompt foram alinhados aos quatro itens enviados pelo Théo em 28/11.
- O vault completo não está montado nesta sessão. Consultei a regra Obsidian, o quadro de tarefas e as notas/pesquisas exportadas disponíveis no workspace; as demais notas wikilinkadas não foram presumidas como lidas.

## Proposta de eventos

Use um módulo server-side central com nomes fixos, validação pequena e chamadas protegidas por `pcall`. Os eventos são telemetria; falha no Analytics nunca deve interromper treino, combate, prêmio ou save.

### Funil único de primeira jornada

Use `LogOnboardingFunnelStepEvent` para marcos que realmente formem uma sequência de primeira experiência:

| Passo | Nome estável | Gatilho real |
|---:|---|---|
| 1 | `ExperienceJoined` | `Players.PlayerAdded` no servidor |
| 2 | `FirstTrainingGranted` | Primeiro ganho de Força efetivamente aplicado no servidor |
| 3 | `FirstStageEntered` | `StageService.tryEnter` aceitou e iniciou a luta |
| 4 | `FirstStageCleared` | `stageCleared` depois de derrotar a etapa inteira |
| 5 | `FirstVictoryClaimed` | `claim` concedeu Vitórias e encerrou a corrida |

Não incluir herói, rebirth e Mundo 2 nessa sequência se forem opcionais ou se puderem ocorrer fora de ordem: a documentação oficial avisa que registrar um passo posterior completa automaticamente os anteriores pulados, o que esconderia abandono real. Não envie `UserId`, nome, idade, conteúdo de chat, IP, identificador de dispositivo ou dados de perfil; a API já recebe o `Player` para atribuição. A repetição de passos de um funil único é deduplicada pelo Analytics, mas chamadas repetidas ainda contam para o limite de taxa.

### Marcos de progressão e abandono

Use nomes customizados estáveis e campos de baixa cardinalidade para marcos que se repetem ou não têm ordem obrigatória:

| Evento | Momento | Campos permitidos sugeridos |
|---|---|---|
| `StageEntered` | início validado de uma luta | `World`, `StageId` |
| `StageCleared` | clear confirmado pelo serviço | `World`, `StageId`, `StageType` (`Normal`/`Boss`) |
| `StageAbandoned` | saída/reset/desconexão com luta ativa | `World`, `StageId`, `Reason` (`Leave`/`Reset`/`Death`/`Travel`) |
| `VictoryClaimed` | depois de somar o prêmio validado | `World`, `StageId` |
| `HeroAcquired` | nova aquisição efetivamente confirmada | `HeroId`, `World` |
| `HeroEquipped` | troca real do herói equipado | `HeroId`, `World` |
| `RebirthCompleted` | após `RebirthRules.apply` ter sucesso | `RebirthTier` ou `World` |
| `World2Unlocked` | primeira transição para acesso verdadeiro | `World` |
| `WorldEntered` | mudança confirmada de `data.Mundo` | `World` |
| `PetHatched` | depois da transação do ovo ter gerado e concedido resultado | `EggId`, `Rarity` |
| `PetEquipped` | quando o estado de equipamento realmente muda | `PetId`, `World` |

Os eventos de pets entram porque T09 está explicitamente listado como dependência, mesmo que a lista abreviada da descrição de T12 não os repita. Antes de adicionar cada evento, confirme que o fluxo correspondente está ativo no place; não instrumente sistemas desativados ou placeholders sem significado.

Para medir tentativas de etapa, pode haver um funil recorrente `StageAttempt` com `funnelSessionId` novo por tentativa, passo 1 `StageEntered` e passo 2 `StageCleared`. Não registre abandono como um terceiro passo de sucesso: isso contaria desistência como conclusão. Emita `StageAbandoned` como custom event separado. O Dashboard retém apenas os 10 `funnelSessionId` mais recentes por jogador e funil; por isso, mantenha os custom events como base da análise de todas as tentativas/abandonos e trate o funil recorrente como visão de conversão recente.

`VictoryClaimed` não é sinônimo de `StageCleared`: no código atual, limpar a etapa grava `EtapaMax`, mas Vitórias só são concedidas depois no pad. Registre cada evento no respectivo commit. Para o Mundo 2, não confunda desbloquear acesso (`RebirthService.canAccessWorld`) com efetivamente viajar (`WorldService` alterando `data.Mundo`).

## Decisões baseadas nos estudos internos

- A análise de `+1 Avengers Evolution` documenta tutorial/treino e primeiro morph em 00:14–01:25, os marcos de rebirth e estações em 05:54–11:00, e abertura do Mundo 2 em 12:30. Isso dá bons marcos observáveis para instrumentar; não prova conversão nem causa de abandono, pois o vídeo é editado, acelerado e contém boosts/compras.
- A análise de `+1 Anime Eyes` mostra barra de progresso, recursos, pet e rebirth em 05:00 e 15:00. A lição útil é analisar coortes e distância até o próximo marco; esses frames não revelam fórmulas nem retenção.
- A pesquisa T09 observa que heróis e pets competem pelo saldo de Vitórias. Se houver evento de economia já necessário para o funil, registre apenas transações confirmadas e use o dashboard de Economy; não replique toda mutação de saldo como evento custom.
- Para lançamento, começar com a jornada de entrada e com um número pequeno de eventos de saída claros. Responder primeiro: “o jogador chegou ao primeiro treino?”, “entrou e limpou uma etapa?”, “pegou as Vitórias?”, “voltou a jogar e avançou?”; expandir só quando o dashboard mostrar uma pergunta que os eventos atuais não respondem.

## Vídeos verificados e avaliados

### Como implementar

1. [How to Boost your Game using Roblox Funnel Analytics — GnomeCode](https://www.youtube.com/watch?v=u_8p65Bsm2Y), 08/03/2025, 7:25. Índice conferido: 00:40 explica funis, 02:40 mostra pontos de registro, 04:20 trata espera pelos dados e 04:55 revisa o painel. **Recomendação: assistir primeiro**, sobretudo 02:40–05:30. É o material mais direto para instrumentar e inspecionar o Creator Dashboard. Limite: é tutorial de funil linear; nomes de API, disponibilidade de ambiente e limites devem ser conferidos na documentação atual.

2. [Tracking funnel and economy events on Roblox — Roblox Learn](https://www.youtube.com/watch?v=NFLP-FVv834), 24/07/2024. É fonte oficial e cobre a separação conceitual entre funil e transação de economia. **Útil para escolher o tipo de evento**, mas anterior à chegada de Custom Events (set/2024) e da funcionalidade Journeys (nov/2026); use a documentação atual para implementar.

### Estudos de progressão já no vault exportado

3. [I Went From Noob to MASTER in Roblox +1 Avengers Evolution](https://youtu.be/fzVqdexAAAE), GravyKoalaMan, 20:23. A nota interna marca 00:14–01:25 (tutorial/treino/herói), 05:54–11:00 (rebirth/estações) e 12:30–13:43 (Mundo 2). **Útil como catálogo de marcos**, não para estimar a conversão, retenção ou duração natural da sessão. Há aceleração, ofertas e um valor de Vitórias divergente no trecho final; a nota preserva a divergência.

4. [Noob to Master in +1 Anime Eyes](https://youtu.be/lL1H1mQBn68), JONA G., 21:21. Os frames analisados em 05:00 e 15:00 mostram nível, barra, recursos, pets e rebirths. **Útil para pensar em segmentação e visualização dos marcos**; não demonstra a fórmula nem o fluxo de eventos e a edição impede inferir tempo real.

## Referências atuais

- [Roblox Creator Hub — Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events): eventos apenas server-side em experiências publicadas; degraus pulados contam como completos; funis recorrentes usam `funnelSessionId` e retêm só os 10 IDs mais recentes por usuário.
- [Roblox Creator Hub — Event types](https://create.roblox.com/docs/production/analytics/event-types): validação do evento pode ser feita em View Events; gráficos agregados podem levar até 24 horas.
- [Roblox Creator Hub — Custom events](https://create.roblox.com/docs/production/analytics/custom-events): até 100 nomes de eventos customizados, dados server-side e experiência publicada.
- [Roblox Creator Hub — AnalyticsService](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService): assinaturas atuais.
- [Roblox Developer Forum — Analytics Journeys, 03/11/2026](https://devforum.roblox.com/t/analytics-understand-complex-player-funnels-with-journeys/4973876): capacidade nova para caminhos com alternativas e reconexões; até 10 etapas e 10 nós por etapa. É uma boa evolução se a equipe quiser medir caminhos não lineares após o lançamento, mas T12 mantém o funil linear mínimo e eventos custom para não ampliar a entrega de hoje.

## Limite de verificação

Analytics real não é emitido em Play/Test no Studio. No Studio, um modo de trace deve comprovar que os gatilhos de servidor ocorreram em ordem e sem duplicatas; isso não prova entrega ao Creator Dashboard. Para fechar o aceite de eventos consultáveis, execute a mesma jornada num servidor de um place publicado e privado/de teste e confira **View Events**. Os gráficos agregados podem demorar até 24h. Não publique a versão de produção como parte deste prompt.
