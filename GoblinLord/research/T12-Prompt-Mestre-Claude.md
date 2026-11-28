---
tipo: prompt-mestre
projeto: Justice League Evolution
tarefa: T12
atualizado_em: 2026-11-28
status: pronto-para-execucao
tags: [roblox, justice-league-evolution, T12, analytics, funnel, prompt-claude]
---

# T12 — Prompt mestre para Analytics e funil

> Copie o bloco abaixo para Claude/Codex com acesso ao Roblox Studio e ao vault. Estado auditado em 28/11/2026; releia as fontes e o place antes de editar.

## Prompt

Conclua **T12 — Analytics/funil** do jogo *Justice League Evolution*. Instrumente os marcos autorizados abaixo usando `AnalyticsService` atual, no servidor, junto aos serviços autoritativos existentes. Preserve o jogo e o saldo se a telemetria falhar. Não publique em produção. Mantenha o Obsidian como memória durável.

### 1. Antes de editar

Leia e confronte:

1. Regra do vault `[[Regra de trabalho - Obsidian como segundo cérebro]]` e `[[Projeto - Justice League Evolution]]`.
2. `[[Tasks - Théo]]`, `[[Design - Core Loop e Sistemas]]`, `[[Contrato de Integração - Back x Front]]`.
3. Notas de execução/decisão vigentes de T02, T03, T05, T07, T09 e T01 (dados/save). Confirme no código e Config; notas antigas são pista, não estado atual.
4. `[[T12-Analytics-Pesquisa|T12 - Analytics e funil - Pesquisa]]` ou a cópia de pesquisa `research/T12-Analytics-Pesquisa.md` se o link ainda não existir.
5. Estudos de `[[I Went From Noob to MASTER in Roblox +1 Avengers Evolution - Codex]]`, `[[Noob to Master in +1 Anime Eyes - Codex]]`, `[[Noob to Master in Avengers Evolution - Codex]]` e `[[Noob to Max Stage In +1 Anime Eyes - Codex]]`, se estiverem acessíveis. Use timestamps como evidência qualitativa, não como métricas do nosso jogo.

O vault completo pode não estar montado. Se uma nota wikilinkada estiver inacessível, registre isso e use apenas as cópias disponíveis; não invente que a leu. Workspace atual chama-se GoblinLord, mas o place aberto e as notas identificam **Justice League Evolution**; confirme o place antes de editar.

O place auditado foi `+1 Evolução da Liga da Justiça` (`placeId=119550478220837`), Studio Edit. A API expõe `LogEconomyEvent`, `LogOnboardingFunnelStepEvent`, `LogFunnelStepEvent` e `LogCustomEvent`; a busca inicial não achou chamadas de analytics. Hooks reais foram localizados em `TrainingServer`, `StageService`, `HeroService`, `RebirthService`, `PetService` e `WorldService`. Confirme os trechos atuais e não duplique hooks se já foram alterados.

### 2. Contrato de eventos

Centralize strings e funções de registro num módulo server-side mínimo. O restante dos serviços chama esse módulo depois que a operação autoritativa conclui com sucesso.

**Funil único de entrada**, ordem fixa e primeiro progresso do jogador:

1. `ExperienceJoined` — `Players.PlayerAdded` no servidor.
2. `FirstTrainingGranted` — primeira concessão real de Força, não entrar numa esteira nem tentar clicar.
3. `FirstStageEntered` — entrada de etapa validada em `StageService`.
4. `FirstStageCleared` — clear completo validado, após a última wave/chefe.
5. `FirstVictoryClaimed` — depois da soma confirmada de Vitórias no pad.

Use `LogOnboardingFunnelStepEvent`. Os passos 1–5 são apenas primeira jornada e em ordem. Não faça os pontos 6–9 parte desse mesmo funil: compras de herói/pet podem ser opcionais e o jogador pode progredir em ordens distintas. O Roblox marca passos anteriores como completos quando um posterior é enviado, o que falsearia o drop-off. Use eventos customizados para marcos independentes/repetíveis.

**Eventos de etapa** (custom, após confirmação server-side):

- `StageEntered` com `World`, `StageId`.
- `StageCleared` com `World`, `StageId`, `StageType`.
- `StageAbandoned` na saída/reset/desconexão/morte/viagem enquanto a luta estiver ativa, com `World`, `StageId`, `Reason` de enumeração pequena. Não chamar no encerramento normal de uma corrida já limpa/coletada.
- `VictoryClaimed` somente no commit de `claim`: `StageCleared` não concede Vitórias por si só.

Se usar o funil recorrente `StageAttempt` para `StageEntered` → `StageCleared`, gere ID único por tentativa e emita abandono como custom event fora do funil. Considere que o Analytics retém os 10 IDs mais recentes por usuário/funil; mantenha custom events como fonte para a contagem integral de tentativas e abandonos.

**Progressão independente**:

- `HeroAcquired` apenas em aquisição nova aceita; `HeroEquipped` apenas quando o herói ativo efetivamente muda.
- `RebirthCompleted` depois de `RebirthRules.apply` retornar sucesso e antes/depois das atualizações pós-transação sem permitir que telemetria reverta o rebirth.
- Separe `World2Unlocked` (transição de acesso bloqueado para permitido) de `WorldEntered` (mundo realmente alterado no perfil). Não use pedido de portal recusado como evento de sucesso.
- Como T09 é dependência explícita, emita `PetHatched` após ovo ser cobrado/concedido com sucesso e `PetEquipped` apenas na mudança de loadout. Não invente eventos de fluxo indisponível. Se ovos de Robux estiverem ativos, confirme o ponto de recibo bem-sucedido em `ProductService`; não conte o prompt como hatch.

Não envie `Player.Name`, `UserId` em campo customizado, idade, chat, IP, identificador de dispositivo, perfil inteiro, snapshot de save ou payload do cliente. A API recebe o objeto `Player` para atribuir o evento. Campos devem usar IDs de baixa cardinalidade existentes no Config (`StageId`, `HeroId`, `EggId`, `World`, tipo, motivo); nunca inclua GUID de sessão como custom field. Não armazene histórico analítico em DataStore.

### 3. Implementação e segurança

1. Confirme os pontos de commit reais em `TrainingServer` (ganho por clique e tick passivo), `StageService.tryEnter`/`stageCleared`/`claim`/encerramento, `HeroService.handle`, `RebirthService.handle`, `PetService.openEgg`/`equip` e `WorldService.handle`. Inspecione todos os caminhos de sucesso, rejeição, reset, morte, saída e viagens.
2. Faça a chamada de analytics server-side após validação e transação. Não envie eventos quando o pedido foi recusado, perfil não carregado, saldo insuficiente, etapa não concluída ou resultado de ovo ainda não confirmado.
3. Analytics não pode adicionar yield na transação, falhar o gameplay nem mudar save. Proteja falhas com `pcall` e aviso de diagnóstico sem dados pessoais. Evite emitir por tick/ataque/clique repetido: onboarding somente primeira concessão e eventos de etapa somente em mudança de estado.
4. Teste nomes/IDs e campos contra limites atuais e use os enums `AnalyticsCustomFieldKeys` documentados. Não crie RemoteEvent novo só para o Analytics; os serviços server-side já sabem quando seus próprios marcos acontecem.
5. Mantenha eventos de economia apenas quando necessários e ancorados em mutações confirmadas; não duplique o mesmo commit como evento redundante sem uma métrica diferente justificada.

### 4. Verificação

**No Studio Play/Test:** como `AnalyticsService` não envia eventos de sessão Studio, use trace local inofensivo em modo de teste ou prova equivalente para conferir `evento → etapa/mundo → ordem → uma ocorrência por marco esperado`. Exercite:

- entrada com perfil carregando e perfil carregado;
- primeiro treino passivo e clique aceito; clique rejeitado/fora da zona não conta;
- entrada de etapa inválida/rejeitada e entrada válida;
- clear de etapa normal e chefe;
- clear sem claim e claim válido; claim duplicado ou sem saldo não emite;
- sair/reset/morrer/viajar durante luta ativa gera um único `StageAbandoned`; saída após clear/coleta não é abandono;
- compra/equip de herói, tentativa inválida, rebirth rejeitado/sucesso;
- hatch/equip de pet válido e falha; liberação/entrada de Mundo 2 real e portal bloqueado;
- reconexão não recomeça marcos de primeira jornada já registrados no funil.

O trace no Studio prova somente os gatilhos, não a recepção do Analytics.

**Para provar entrega consultável:** rode uma jornada de QA num servidor privado/de teste de uma versão publicada e confira os eventos em `Creator Hub → Analytics → Funnel/Custom → View Events`. Não publique a experiência de produção. Os gráficos agregados podem levar até 24 horas; para fechar T12.4, guarde evidência do View Events ou marque esse aceite como bloqueado até o teste real existir. Não marque T12 pronta usando somente `print` no Studio.

### 5. Critérios de fechamento

- T12.1: nomes, tipos, ordem e campos registrados no contrato e na nota Obsidian.
- T12.2: primeiro evento é `ExperienceJoined`; nenhum dado pessoal desnecessário foi enviado.
- T12.3: entrada, clear, claim e abandono distinguem estados reais, com o ID da etapa/mundo e sem contar tentativa fracassada como sucesso.
- T12.4: a jornada completa produz sequência consultável na Analytics; sessão de Studio pode validar ordem local, mas não substitui View Events publicado.
- Atualize execução T12, quadro `[[Tasks - Théo]]`, contrato e hub conforme necessário; deixe cada subtarefa aberta se sua própria prova faltar. Registre PASSOU/FALHOU/NÃO TESTADO e a evidência.
- Não publique, não altere balanceamento, não implemente nova jornada experimental do Creator Hub e preserve edições de outros sistemas.

### 6. Entrega

Informe arquivos/serviços alterados, nomes e sequência dos eventos, como funcionou a distinção de clear/claim/abandono, prova local, prova no View Events, limites da verificação e estado real de cada subtarefa. Em português. Não declare T12 pronta se a consulta real não foi conferida.

## Referências

[[T12-Analytics-Pesquisa|T12 - Analytics e funil - Pesquisa]] · [[Projeto - Justice League Evolution]] · [[Tasks - Théo]] · [[Contrato de Integração - Back x Front]]
