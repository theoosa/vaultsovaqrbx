---
tipo: prompt-mestre
projeto: Justice League Evolution
task: T04
versao: 3
status: vigente
atualizado_em: 2026-11-25
tags: [roblox, justice-league-evolution, combate, t04, prompt]
---

# T04 — Prompt Mestre de Combate (pós-T05)

~~~text
PROMPT MESTRE T04 — COMBATE PvE AUTO + MANUAL
Projeto: Justice League Evolution
Objetivo: ligar o combate do jogador aos inimigos e HP reais da T05, com autoridade do servidor, em PC, celular e controle.

Você é Claude. Execute somente T04 no place existente de Justice League Evolution. T05 já foi implementada e testada no place salvo como versão 25 no Team Create, sem publicar, usando DataStore simulado. A T04 já tem CombatRules puro e testes de lógica anteriores. Seu trabalho agora é integrar, implementar os ataques automáticos e manuais, usar os parâmetros provisórios definidos neste prompt, testar no place e atualizar o Obsidian com evidências.

Não edite GoblinLord ou outro place. Antes de qualquer alteração, confirme que o Studio está no place correto. Se o place aberto, versão ou estado não corresponder ao projeto, pare as alterações naquele place e registre a divergência.

## 1. Obsidian obrigatório e fontes

Use o Obsidian como segundo cérebro antes, durante e depois da tarefa. Leia a regra de trabalho do vault, o hub Justice League Evolution, Tasks - Théo, Design - Core Loop e Sistemas, Config/T01, T02 e seu handoff de treino, Contrato de Integração, T04 - Combate - Execução 25-11, T04 Prompt v2 e T05 - Etapas - Execução 25-11. Consulte o estudo dos vídeos e conversas acessíveis. Não use memória do modelo como fonte de valores ou regras do projeto.

Ordem de autoridade:
1. Decisões explícitas do Théo neste prompt.
2. Place aberto e código/Config atuais.
3. Estado salvo da T05 e seus contratos de API.
4. Notas atuais do vault; preservar e registrar conflitos históricos.
5. Documentação oficial do Roblox Creator Hub para APIs do motor.
6. Vídeos apenas como referências qualitativas nos limites descritos abaixo.

Não use wikis, fóruns, guias de fãs ou respostas de outras IAs para completar lacunas. Identifique cada valor como confirmado, provisório, histórico, hipótese ou ausente. Não transforme hipótese em decisão silenciosamente. Depois da implementação, atualize a nota de execução T04, o Contrato, Tasks - Théo e o hub/link do projeto; preserve o histórico, não apague notas anteriores e marque critérios apenas com evidência real.

### Avengers Evolution — referência escolhida para o loop de combate

Vídeo indicado: https://www.youtube.com/watch?v=NTqvb_SFcPo

Use como referência qualitativa para auto-ataque por proximidade combinado com ataques manuais adicionais. Não copie números, personagens, movimentos, UI, áudio, VFX, assets ou fórmulas. As regras exatas de JLE são as deste prompt.

### Venom Evolution — referência de progressão, nunca de combate

Vídeo corrigido: https://www.youtube.com/watch?v=86PHizYsueU&t=3s

Use apenas para compreender o modelo de jogo/progressão, etapas, mundos, recompensas e treino. O Théo esclareceu que Venom não tem combate automático e que o estilo de combate não é o desejado. Não use o vídeo para definir input, auto-ataque, alcance, dano ou cadência de combate. A cena de habilidade ou autoclick de treino não prova mecânica de combate.

## 2. Estado confirmado da T05 e place

O relatório de execução T05 informa que o place está salvo no Team Create como versão 25, sem publicação, e que os testes usaram DataStore simulado. Confirme isso novamente no Studio e leia a nota completa de execução antes de editar.

T05 reporta como implementado e testado:
- 30 etapas globais: Gotham 1–15 e Metrópolis 16–30, com Config como fonte dos dados.
- Corrida individual por jogador; privacidade visual e de dano demonstrada com dois jogadores simultâneos.
- Etapas normais: duas waves de quatro. Etapas locais 5, 10 e 15 de cada mundo: apenas o chefe.
- Pad de Vitórias, prêmio somente da maior etapa concluída na corrida, morte/abandono sem receber prêmio, EtapaMax e liberação de Metrópolis.
- Placeholders R15 em `ReplicatedStorage.Assets`; modelos reais são substituíveis sem mudar a lógica da etapa.
- Para cada jogador, `ServerScriptService.Server.StageService.getCombatSnapshot(player)` retorna `nil` ou `{ sessionId, world, stage, wave, candidates }`.
- Cada candidato possui `{ id, position, hitRadius, health, maxHealth, authorized, invulnerable }`. `authorized` é definido pelo servidor; apenas inimigos vivos da corrida ativa daquele jogador são retornados.
- `StageService.applyEnemyDamage(player, sessionId, enemyId, amount)` é síncrona, sem yield, e retorna `(ok, vidaDepois, derrotado)`. Valida dono/sessão/entidade/dano e faz avanço ou clear uma única vez.
- Não crie outro StageService, outro HP store, nem uma sessão paralela. Confirme nomes, caminhos, contratos e comportamento no place atual; se houver divergência, registre antes de adaptar.

T05 deixou itens fora de escopo: ataques dos inimigos contra o jogador e viagem/portal/troca de mundo/spawn de lobby entre Gotham e Metrópolis. Não implemente isso como parte de T04; registre como lacunas separadas. A T08/Abismo cooperativo também não existe como parte desta entrega: não invente matchmaking nem teste coop inexistente.

### Geometria real reportada pela T05

Os quatro spawns da etapa normal ficam alinhados em X = −12, −4, 4, 12 em relação ao centro. Inimigos comuns têm `hitRadius = 2.0`; chefes têm `hitRadius = 4.0`. Pelo cálculo registrado na T05, parado no centro um alcance de golpe de aproximadamente 2 studs alcança os dois inimigos do meio; aproximadamente 10 studs alcança os quatro. Confirme coordenadas, hitRadius e regra geométrica reais no place antes de confiar nesses números.

## 3. Regras de combate confirmadas pelo Théo

- O jogo é PvE; todos os ataques do jogador são em área. Não há mira, seleção de alvo, lock-on ou alvo individual escolhido pelo cliente.
- Auto-ataque começa quando o personagem está perto o suficiente da hitbox/área de combate de pelo menos um inimigo elegível da corrida do próprio jogador. Enquanto a condição persistir, repete no intervalo configurado. Sem inimigo elegível, para.
- Um clique discreto, toque ou pressão discreta de controle gera uma tentativa de ataque manual adicional. Segurar input não repete. Input manual não cancela, pausa ou reinicia o timer automático.
- Auto e manual são canais independentes. Se ambos produzirem eventos válidos que acertem, ambos causam dano e cada um concede seu próprio ganho de Força uma vez.
- Cada evento de ataque AoE usa um snapshot único da Força anterior ao evento para calcular o dano em todos os alvos daquele evento. Conceda o ganho de Força uma única vez depois do processamento do evento se ao menos um inimigo elegível recebeu dano. Nunca multiplique o ganho pelo número de inimigos atingidos.
- Força é o atributo persistente que influencia o dano. Um hit válido aumenta Força para ataques futuros. O ganho-base de combate ocorre em qualquer lugar, inclusive fora de esteiras. Uma esteira válida apenas multiplica esse ganho-base; fora dela o multiplicador é 1×. Isso não cria treino passivo fora de uma estação.
- Um input rejeitado, sem alvo válido, fora de alcance, com perfil não carregado, ou que não aplique dano não altera HP, Força, recompensa ou estado de combo.
- Não adicione multiplicadores de herói, pet, rebirth, mundo ou boost ao ganho/dano se o código e Config atuais não os autorizarem.

## 4. Valores provisórios para a primeira integração

Use estes baselines temporários centralizados em Config. Eles são decisões provisórias para permitir implementação e playtest; não os espalhe em scripts e não os apresente como valores finais de balanceamento.

| Parâmetro | Baseline inicial | Regra |
|---|---:|---|
| `StrengthGainPerHitEvent` | `0.625` | Ganho-base por evento que acertou ao menos um inimigo. Uma vez por evento, mesmo com vários alvos. |
| `ManualAttackMinIntervalSeconds` | `0.25` s | Mínimo entre tentativas manuais aceitas. Cooldown e rate limit são validados no servidor. |
| `AutoAttackIntervalSeconds` | `0.65` s | Cadência automática provisória documentada no baseline v0. Não é reiniciada por input manual. |
| `AttackRadius` | `2` studs | Comece pelo raio menor, que alcança os dois inimigos centrais na geometria T05 reportada. Compare com `10` em playtest controlado; não aumente silenciosamente. |
| Dano por ataque | `ForcaAtual × 0.1` | Baseline v0 do vault; confirme Config/código atuais e centralize coeficiente. Todos os alvos de um evento usam a mesma Força pré-evento. |
| HP comum/chefe | `0.3×` / `3×` Força recomendada | Já reportado pela T05 via Config/CombatRules. A T04 não recalcula nem duplica HP. |
| Combo | apenas visual/sonoro, sem multiplicar dano | Dano do combo = `1×`. Não introduza bonus de Força, dano ou cadência. |

`0.625` aparece nas notas como derivação histórica de T02 (2.5 por segundo × 0.25 s), e a execução anterior usou esse valor apenas em fixture. Neste prompt ele está aprovado para ser o baseline provisório inicial, não como regra definitiva. A esteira usa somente seu multiplicador válido atual do Config. Se Config/código contradisser este prompt, registre o conflito e mantenha valor único configurado; não esconda divergência.

O raio `2` é o ponto de partida recomendado para preservar alvos e ritmo. Faça uma comparação medida com raio `10` porque a T05 indica que esse raio alcançaria os quatro inimigos da wave. Registre quantos inimigos cada evento atingiu, tempo de clear e golpes por alvo. Não troque para raio `10` automaticamente. O alvo histórico de Design é aproximadamente 15–20 s por encontro no poder recomendado; trate-o como referência para medição e explique qualquer resultado muito mais rápido, incluindo clear próximo de 3 s, sem fazer rebalanceamento não autorizado.

Combo visual: progrida apenas em eventos válidos que acertaram, com autoridade do servidor e sem valor de gameplay. Auto e manual podem compor o mesmo contador visual do jogador. Não exija áudio/animação novos para o combate funcionar. Se não houver regra de reset no Config/Design, mantenha combo puramente cosmético, registre a lacuna e não invente uma janela/multiplicador. Use somente SFX/anim assets já aprovados e presentes.

## 5. Escopo T04

Implemente e integre:
1. Ataque manual discreto para mouse/teclado, toque e controle, reaproveitando controllers e padrões existentes.
2. Auto-ataque server-side por proximidade, com no máximo um loop/timer ativo por personagem/sessão.
3. AoE resolvido no servidor, atingindo todos e somente os inimigos vivos autorizados da sessão do atacante dentro do raio.
4. Dano server-side baseado em Força atual e Config, usando HP do StageService; ganho de Força único por evento que acertou.
5. Combo somente cosmético, feedback visual acessível e som/animação apenas se já existirem assets aprovados.
6. Segurança contra payload forjado, spam, concorrência, alvos fora da sessão, perfil não carregado, personagem antigo e corrida encerrada.
7. Atualização do Contrato e documentação Obsidian com interfaces, valores efetivamente usados e evidências.

Não implemente ondas, etapas, HP próprio, spawn, entrada, clear, recompensa, portal/mudança de mundo, inimigos que atacam o jogador, Abismo, PvP, matchmaking, heróis/pets, novos assets de animação/VFX/SFX, monetização ou analytics. Esses itens são outras tasks/dependências.

## 6. Integração server-side obrigatória

Antes de editar, confirme os caminhos reais de `CombatRules`, `Config`, `RemoteNames`, remotes, controllers, DataService/ProfileSchema/PlayerState, TrainingServer, StageService e feedback/UI. Confirme a API T05 diretamente no place v25; o relatório do vault orienta, mas não substitui inspeção do estado atual.

Para cada ataque aceito:
1. Validar no servidor perfil carregado/mutável, personagem vivo e atual, estado permitido e corrida ativa.
2. Buscar snapshot via `StageService.getCombatSnapshot(player)`. Usar apenas candidatos retornados para aquele jogador; nunca aceitar sessionId, alvo, posição, autorização, Força, dano, HP ou recompensa vindos do cliente.
3. Obter origem/posição atual do personagem e posição/hitRadius de servidor. Determinar alvos com `CombatRules` existente; confirmar que a regra geométrica e inclusividade da borda são reais. Alvo é o conjunto AoE, não uma escolha do cliente.
4. Capturar `ForcaAtual` uma vez no começo do evento; calcular dano para cada alvo válido com o mesmo snapshot.
5. Chamar `StageService.applyEnemyDamage(player, snapshot.sessionId, enemy.id, damage)` no servidor para cada alvo. Respeitar recusas e entidades já derrotadas; não atualizar HP por caminho paralelo.
6. Se ao menos um alvo recebeu dano válido, aplicar exatamente um `StrengthGainPerHitEvent × StationMultiplier` via mutador já existente do DataService. Fora de esteira `StationMultiplier = 1`. Evitar yield entre checagem/serialização do evento e mutações relacionadas; usar a arquitetura de sincronização existente.
7. Atualizar combo visual apenas por eventos válidos com hit, sem multiplicar dano/Força. Só então enviar feedback mínimo ao jogador dono.

Se nenhum remote C→S atual servir para input manual, adicione um único remote no padrão do projeto (nome conceitual `CombatAttackRequest`, confirme convenções reais), payload vazio. O cliente envia somente intenção. O servidor calcula estado, tempo, posição, sessão e dano. Auto-ataque não precisa de remote repetido. Feedback deve ser mínimo e privado ao dono da corrida. Não use RemoteFunction para polling.

O processamento manual e automático pode chegar em sequência ou quase ao mesmo tempo. Serializar por jogador/evento usando o mecanismo do projeto; não perder nem duplicar ganhos. O cooldown manual não deve bloquear o auto-ataque e vice-versa, mas um limite total de segurança server-side pode impedir spam extremo sem invalidar as duas cadências legítimas.

## 7. Segurança, persistência e ciclo de vida

- Cliente só comunica input manual. Não envie dano, Força, alvo, posição, sessão, combo, cooldown, ganho, HP ou recompensa.
- Validar NaN/infinito, payload malformado/extras, jogador/perfil não pronto, character morto/trocado, distância, cadência, sessionId, dono, entidade viva e `authorized` conforme snapshot servidor.
- Uma entidade recebe no máximo uma aplicação por alvo por evento. Evitar duplicata de `Touched`, eventos de input repetidos, remotes simultâneos e retry parcial.
- Se nenhum alvo válido sofrer dano, não conceder Força nem atualizar combo. Um inimigo morto/removido ou de outra corrida nunca recebe dano.
- Persistir Força usando o DataService existente; não escrever direto no DataStore por golpe. Não alterar atributos replicados como autoridade. Confirmar save/autosave sem duplicação de ganho após respawn/reentrada.
- Criar/parar o loop automático corretamente em início/fim de sessão, ausência de alvos, perda de alcance, morte, respawn, saída, character replacement e encerramento da corrida. Não deixar loop por frame ou timer órfão.
- Para multiplayer, inimigos e feedback permanecem privados por corrida individual. A T08 cooperativa não é requisito desta etapa.

## 8. Fluxo de trabalho

1. Confirmar place/universe/placeId, nome, Team Create e estado salvo. O estado de referência T05 é versão 25 sem publicar, com DataStore simulado; não presuma que segue aberto.
2. Ler notas T04/T05 no Obsidian e verificar arquivos/código reais no Studio. Inspecionar T05 API, Config, schema do perfil, input, remotes e quaisquer anim/SFX disponíveis.
3. Criar uma matriz curta: regra/valor, fonte, estado confirmado/provisório/histórico/ausente, caminho real e risco de divergência.
4. Implementar a menor mudança compatível com a arquitetura. Não duplicar serviços ou ownership de HP da T05.
5. Centralizar valores provisórios no Config com comentários/nomes claros. Registrar raio 2 como inicial e raio 10 como comparação de playtest, sem ajuste automático.
6. Testar no Studio e em servidor com pelo menos dois jogadores. Usar DataStore simulado. Não publicar. Salvar no place correto e relatar versão/estado.
7. Atualizar nota de execução T04, Contrato e quadro/hub Obsidian. Distinguir o que passou do que ficou parcial/NÃO TESTADO.

Se o place correto ou a API T05 não estiverem disponíveis, não implemente contra fixture como se fosse jogo real. Faça apenas o trabalho independente, registre o bloqueio e deixe a integração real como NÃO TESTADA.

## 9. Testes de aceite

Registre PASSOU, FALHOU ou NÃO TESTADO com evidência curta. Não marque T04 pronta sem jogador acertar inimigos reais de uma corrida T05 e concluir etapa no place correto.

1. **Auto-ataque:** ativa apenas perto de inimigo elegível; repete no intervalo provisório 0,65 s; para sem inimigos, fora de alcance, após morte/respawn/fim ou troca de sessão.
2. **Manual:** clique/toque/controle discreto gera no máximo uma tentativa; hold não repete; intervalo mínimo provisório 0,25 s validado no servidor.
3. **Canais:** input manual durante auto adiciona evento se aceito sem reiniciar o timer automático. Auto e manual próximos no tempo não duplicam nem perdem ganho.
4. **Área:** raio inicial 2, usando posição real do personagem e hitRadius real, acerta os alvos esperados; compara raio 10 e registra alvos por evento e clear time. Nenhum alvo individual enviado pelo cliente.
5. **Dano:** Config/dano-base confirmado; inimigo comum, chefe, Força baixa e alta; HP alterado somente por `StageService.applyEnemyDamage`; mesmo snapshot de Força para todos os alvos de um evento.
6. **Ganho:** um alvo e múltiplos alvos concedem somente `0,625 × multiplicador válido` por evento que acertou; fora da esteira é 0,625; em esteira usa somente o multiplicador da estação; ataques auto + manual válidos geram dois ganhos distintos.
7. **Sem hit/rejeição:** sem candidato, fora de alcance, perfil não carregado, alvo removido, sessão inválida e spam rejeitado não alteram HP, Força ou combo.
8. **Combo:** apenas visual/sonoro, nenhum multiplicador de dano/Força/cadência; só avança em hits confirmados. Sem assets aprovados, combate funciona e dependência fica registrada.
9. **Privacidade/multiplayer:** dois jogadores em etapas/corridas individuais não veem nem acertam inimigos um do outro; pedidos forjados e feedback cruzado falham.
10. **Persistência/ciclo:** Força salva via DataService sem duplicação; morte, respawn, saída, fim de corrida limpam timers/conexões/estado temporário.
11. **Plataformas:** teclado/mouse, toque/emulador e controle/gamepad se disponível; input não captura UI indevidamente e feedback continua legível sem som.
12. **Regressão:** treino T02/esteiras, save, rebirth T03, T05 waves/HP/pad/EtapaMax/Metrópolis e remotes existentes continuam funcionando.

## 10. Entrega final

Informe:
- place, placeId se visível, estado/versionamento salvo e confirmação de que não publicou;
- caminhos/módulos/remotes alterados e a interface T05 realmente usada;
- valores do Config, identificando os provisórios 0,625, 0,25 s, 0,65 s e raio 2; documente a comparação com raio 10;
- fórmula e snapshot de Força utilizados, comportamento de esteira e confirmação de ganho por evento AoE;
- resultados de cada teste, falhas e NÃO TESTADO, incluindo os dois jogadores;
- ritmo medido por evento/etapa e distância do alvo histórico de 15–20 s, sem rebalanceamento oculto;
- assets ausentes de T06 e lacunas fora do escopo: ataque dos inimigos, viagem/portal de mundos e coop/Abismo.

Não publique. Não diga que T04 fechou se o ataque real não estiver ligado ao `StageService`, se o perfil não receber a Força corretamente ou se a corrida não puder ser concluída lutando.

## Referências

- Obsidian: T04 - Combate - Execução 25-11; T04 Prompt v2; T05 - Etapas - Execução 25-11; Contrato de Integração; Config/T01/T02; Tasks - Théo; Design - Core Loop e Sistemas.
- T05 confirmada: place salvo Team Create v25, sem publicar; `StageService.getCombatSnapshot` e `StageService.applyEnemyDamage`; privacidade reportada testada com dois jogadores.
- Avengers Evolution (combate automático + input adicional): https://www.youtube.com/watch?v=NTqvb_SFcPo
- Venom Evolution (somente modelo/progressão; sem referência de combate): https://www.youtube.com/watch?v=86PHizYsueU&t=3s
~~~
