---
tipo: prompt-mestre
projeto: Justice League Evolution
task: T05
versao: 1
status: vigente
atualizado_em: 2026-11-25
tags: [roblox, justice-league-evolution, etapas, inimigos, vitorias, t05, prompt]
aliases: [T05 Etapas, Prompt Mestre T05]
---

# T05 — Prompt Mestre de Etapas, Inimigos e Vitórias

> Versão vigente para Claude. Consulte [[Regra de trabalho - Obsidian como segundo cérebro]]. Este prompt cria as sessões reais de etapa necessárias para ligar e testar T04.

> **Execução (25/11):** resultado, testes e lacunas em [[T05 - Etapas - Execução 25-11]].

## Prompt completo

~~~text
PROMPT MESTRE T05 — ETAPAS INDIVIDUAIS, INIMIGOS E VITÓRIAS
Projeto: Justice League Evolution
Objetivo: implementar T05 no place existente e fornecer a integração real necessária para ligar/testar T04

Você é Claude. Execute somente T05 usando este contrato, as fontes atuais do vault e o place real. Esta task vem agora porque T04 já tem CombatRules puro testado, mas não pôde ser ligado: no place da versão 23 não havia sessão, inimigo, HP ou dono de corrida. T05 deve fornecer esses objetos reais, não fixtures temporárias.

## 1. Obsidian obrigatório e regra contra suposições

Leia [[Regra de trabalho - Obsidian como segundo cérebro]], o hub, Tasks - Théo, Design - Core Loop e Sistemas, T01.2, Save T01, Config, Contrato, T04 - Combate - Execução 25-11, T04 Prompt v2, Tasks - Pedro e o estudo [[11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer)]] antes de editar. Consulte conversas acessíveis, sem usar memória do modelo como fonte.

Ordem de autoridade:
1. Decisões explícitas do Théo neste prompt.
2. Place atual: árvore, código, Config, estado e comportamento observado.
3. Contrato e notas atuais do projeto; preserve e registre conflitos históricos.
4. Documentação oficial do Roblox Creator Hub para APIs do motor.
5. Vídeos somente como observações qualitativas: Avengers é referência de combate; Venom é apenas referência de progressão/modelo de jogo e não tem combate automático.

Não use memória, fóruns, wikis, guias de fãs ou respostas de outras IAs para inventar APIs, economia ou comportamento. Para cada valor, nome ou regra não óbvia, anote a fonte verificável. Classifique como confirmado, histórico, hipótese, proposta ou ausente. Não transforme uma hipótese em decisão silenciosamente.

Depois, atualize esta nota, o Contrato e o hub. Não marque checkbox como pronto sem critério aprovado. Preserve material anterior; registre erratas e versões novas sem apagar histórico.

## 2. Fatos de projeto

- Jogo: Justice League Evolution; não editar GoblinLord ou outro place.
- T05 é PvE e mantém uma corrida individual por jogador. Cada jogador tem estado, wave, inimigos, HP, progresso de clear e prêmio pendente próprios. Um jogador não pode ver nem causar dano nos inimigos de outro.
- Há 30 etapas globais: Gotham 1–15 e Metrópolis 16–30. Use os IDs Etapa01–Etapa30 e os dados de Config.Stages; não duplique curvas nem prêmios em scripts.
- Etapas normais têm duas waves de quatro inimigos. Só depois de derrotar os quatro inimigos da wave atual começa a próxima.
- Etapas locais 5, 10 e 15 de cada mundo são encontro de chefe: somente o chefe, sem waves ou capangas.
- A Força recomendada é informativa e não bloqueia entrada. A entrada deve validar mundo desbloqueado e progressão/etapa permitida usando as regras atuais; não use Força recomendada como portão.
- Vitórias por etapa vêm do Config. Na corrida, a recompensa pendente é apenas a da etapa mais alta concluída; etapas anteriores não somam. Ao coletar, soma uma vez ao saldo persistente existente, encerra a corrida e retorna ao lobby.
- EtapaMax no schema T01 é a maior etapa global concluída. Ao limpar uma etapa, atualize EtapaMax imediatamente se ela for maior e chame RebirthService.refreshProgression conforme o Contrato; isso não depende de coletar Vitórias. Morte não aumenta nem reduz EtapaMax: clears já concluídos permanecem, a corrida termina e o prêmio ainda pendente não é pago. Essa leitura combina schema T01, gate do Mundo 2 e T05.8; se o place real contradisser, registre a divergência antes de escolher.
- O Abismo é outro modo PvE, de 1–4 jogadores, da T08. Não o implemente nesta task; deixe a identidade da sessão extensível sem criar matchmaking/grupo/escala de HP.
- Mapa P03 e modelos finais P06 não bloqueiam o código: use geometria graybox e inimigo placeholder de rig padrão válido conforme o Contrato. Marque placeholders claramente e permita troca dos modelos sem mudar a lógica.

## 3. Escopo T05

Implemente somente:
1. Entrada por muro, estado permitido, mundo desbloqueado e sessão server-side.
2. Estado individual por jogador: mundo, etapa, wave, entidades vivas, maior clear/recompensa pendente e status da corrida.
3. Duas waves × quatro inimigos em etapa normal; avançar quando a wave atual for limpa.
4. Chefe isolado nas etapas locais 5/10/15.
5. Privacidade/autoridade do dono da corrida.
6. Conclusão e pad de Vitórias; pagamento único da maior etapa concluída.
7. Morte: retorno ao lobby sem prêmio da corrida, mantendo o perfil anterior.
8. 30 etapas configuradas globalmente e integração de liberação do Mundo 2.

Não implemente combate do jogador (T04), IA/ataques telegrafados, morte/reação animada ou novos assets (T06), Abismo (T08), loja/heróis/pets, rebirth novo, monetização ou analytics.

## 4. Hierarquia visual e placeholders

Antes de construir, compare o place real com o Contrato. A estrutura prevista é:
Workspace.Mundos.Mundo1.Lobby e Etapas.Etapa01–Etapa15;
Workspace.Mundos.Mundo2.Lobby e Etapas.Etapa16–Etapa30.
Cada etapa tem Muro, Entrada, Spawns.S1–S4, SpawnChefe nas etapas de chefe e PadVitorias. Preserve nomes e convenções atuais se o place já tiver estrutura equivalente.

Se estiver faltando mapa/modelos:
- Construa somente uma pista graybox legível, muros com número/Força recomendada, entradas, pontos de spawn e pad; não espere Pedro para começar.
- Crie placeholder de inimigo/chefe claramente identificável, com root/rig/HP server-side suficientes para teste. Não use um dummy de teste solto: cada entidade deve nascer de uma etapa real, pertencer a uma sessão real e participar do clear/recompensa.
- Não invente IDs de asset, animação ou som. Deixe apresentação inerte onde T06/asset ainda não existe.
- Registre caminho de cada placeholder e o contrato de substituição para os assets P03/P06.

## 5. Corrida, ondas e clear

- Entrada deve ser iniciada pelo servidor após validar o muro/trigger; cliente só comunica intenção. Evite iniciar várias sessões por Touched repetido.
- Uma sessão ativa por jogador, com identificador único, owner, mundo, etapa global, wave, entidades, maior etapa limpa, prêmio pendente e estado explícito (lobby, active, cleared/claimable, ended).
- A sessão não é autoridade do cliente. Validar personagem/perfil carregado, mundo, desbloqueio via regra atual, etapa permitida, sessão concorrente e distância/trigger real no servidor.
- Criar wave com quatro spawns da etapa; criar o chefe sem waves nos pontos de chefe. Ler ID, tipo, HP, posição, reward e Força recomendada do Config/serviço atual. Não derivar HP ou Vitória por fórmula própria se Config já os lista.
- Só avanço de HP para zero por aplicação server-side válida conta como derrota. Duplicatas, entidade removida e callback concorrente não podem limpar duas vezes.
- Limpar wave 1 gera wave 2 da mesma etapa. Limpar wave 2 ou chefe marca etapa limpa, atualiza o clear persistente aprovado, define a recompensa pendente da maior etapa concluída e mostra PadVitorias. Não pagar automaticamente.
- O jogador pode seguir para etapa permitida sem coletar. A recompensa pendente é substituída pela maior etapa limpa; nunca soma as recompensas desta corrida.
- Pad valida no servidor estado claimable e prêmio pendente do dono da corrida. O pagamento é repetível em corridas diferentes: não use claimOnce com chave permanente por etapa, pois isso impediria futuras recompensas legítimas e pode crescer o registro de resgates. Use o mutador de perfil server-side real do DataService e um estado de claim idempotente da sessão; serializar duplicatas sem yield entre validação, incremento de Vitorias e marcação de claim. Só feche a corrida e retorne ao lobby depois do incremento confirmado. Não escreva direto no DataStore. Se o DataService atual não oferecer um caminho seguro de mutação, documente a menor extensão necessária antes de codificar.
- Morte/abandono/respawn encerra estado temporário e remove entidades/timers. Morte não paga prêmio e não altera saldo prévio. Desconexão limpa memória; não criar prêmio offline.

## 6. Integração necessária para T04

T04 executado em 25/11 criou Shared.CombatRules puro e teve 31/31 verificações de lógica pura aprovadas. Ele ainda não está conectado ao jogo. Antes de codificar, leia a nota T04 - Combate - Execução 25-11 para não recriar seu sistema.

O servidor T04 precisa consultar, por jogador:
- sessão ativa real ou nil;
- sessionId, mundo/etapa/wave;
- todos os inimigos elegíveis daquela sessão com o shape aceito por CombatRules: id estável, position server-side, hitRadius, health, authorized e invulnerable (mais maxHealth/alive se a arquitetura atual precisar); authorized=true é preenchido pelo servidor somente após confirmar o dono/sessão;
- autorização calculada no servidor para o dono da sessão;
- método síncrono e server-only que aplique dano limitado ao HP restante e devolva o resultado/HP atual.

Implemente essa capacidade dentro do serviço/arquitetura existente de etapas. Assinatura conceitual proposta para alinhar com T04: getCombatSnapshot(player) e applyEnemyDamage(player, sessionId, enemyId, amount). Use nomes reais do projeto se já existirem; se alterar nomes, atualize Contrato e a nota de execução. T05 nunca aceita do cliente authorized, sessionId, HP, posição de alvo, dano ou resultado.

Retorne/expõe para T04 candidatos da sessão do atacante; não retorne candidatos de outros jogadores. Todas as áreas do ataque são resolvidas no servidor. T05 deve ser a autoridade final de propriedade, HP, alive/defeated e conclusão da wave/etapa. Não crie um segundo serviço de HP em T04.

Os campos de combate ainda sem decisão na execução T04 são AttackRadius, ManualAttackMinIntervalSeconds, StrengthGainPerHitEvent e valores/janela do combo. T05 não deve escolher esses números. T05 deve fornecer posição/hitRadius e etapas reais para medir o raio; registrar medidas e recomendação separadamente. Só Théo/Config autoriza os valores de combate.

## 7. Persistência e integração com sistemas existentes

- Use DataService, PlayerState, Config, RemoteNames e RebirthService atuais. Não escreva direto no DataStore.
- Atributos replicados no Player são leitura para UI; não os trate como fonte de verdade de entrada, Vitória ou dono.
- Verifique os nomes/tipos de Forca, Vitorias, EtapaMax, Mundo e DadosCarregados no schema T01 real. Perfil não carregado ou inválido bloqueia entrada/pagamento sem mutação.
- A World 2 deve usar RebirthService.canAccessWorld e as condições atuais do Config (contrato registra Rebirths e EtapaMax). Ao aumentar EtapaMax, chame refreshProgression quando aplicável. Não duplique regra de portal.
- O remote PegarVitorias já consta no Contrato: confira implementação e payload antes de reutilizar. Remote não envia valor de prêmio; o servidor busca prêmio da etapa maior no Config.
- Documente spawn, sessão, owner, clear, claim e retorno com nomes efetivamente implementados no Contrato. Não crie nomes paralelos.

## 8. Segurança e privacidade

- Cliente envia apenas intenção de entrar/coletar; servidor valida gate, lugar, perfil, sessão e estado.
- Rate limit em entrada e claim, idempotência, proteção a Touched duplicado, chamadas simultâneas e reentrada.
- Rejeite números não finitos, ID global inválido, estágio de outro mundo, entidade não pertencente à sessão, entidade removida e claim repetido.
- Um jogador não pode acertar, coletar ou limpar inimigos de outra sessão, mesmo se conhecer Instance/ID. Cliente não escolhe alvo ou prêmio.
- Escolha a estratégia de apresentação privada compatível com o place. Provar no Studio que jogadores veem somente os inimigos da própria corrida; não declarar privacidade com base apenas em pastas ou nomes. Não expor autoridade/HP por atributos de cliente.
- Limpar conexões, timers, tabelas e entidades ao sair, morrer, coletar, reiniciar ou terminar corrida. Não deixar sessão vazia ativa.

## 9. Fluxo de trabalho obrigatório

1. Confirme placeId/universe, modo, Team Create/salvamento e árvore atual. O place registrado na execução T04 foi “+1 Evolução da Liga da Justiça”, placeId 119550478220837, versão 23; confirme novamente, não presuma que continua aberto.
2. Leia Config.Stages/Worlds, schema T01, Contrato, implementação de T03 e os critérios de T05/T04. Registre nomes e campos reais antes de editar.
3. Faça matriz: regra, fonte, estado, caminho real e consequência se estiver errada. Resolva primeiro diferenças entre Config, Design e Contrato.
4. Implemente T05 com placeholders válidos de gameplay se P03/P06 ainda faltarem; T05 não deve ficar bloqueada pelos assets.
5. Conecte a API de sessão/entidade que T04 necessita. Não substitua CombatRules nem invente campos de T04 ausentes.
6. Teste sem publicar. Salve no place existente; informe versão/estado.
7. Atualize Tasks - Théo só nos subitens que realmente passaram e atualize Contrato/Obsidian.

Se o place correto não estiver aberto/acessível, não edite outro jogo. Se uma regra não estiver resolvida no Config/Design, faça as partes independentes, registre a pergunta mínima e não invente.

## 10. Verificação de aceite

Teste no Studio com servidor/clientes, incluindo pelo menos dois jogadores:

1. Estrutura: 30 etapas globais, 15 por mundo, IDs/nome/pontos consistentes com Config e Contrato; chefe local 5/10/15 sozinho; etapas normais com duas waves de quatro.
2. Entrada: Força recomendada abaixo do jogador ainda permite arriscar quando a etapa/mundo estão desbloqueados; perfil carregando, sessão duplicada, mundo bloqueado ou etapa proibida são recusados.
3. Waves: eliminar três de quatro não avança; eliminar o quarto avança uma vez para a wave 2; wave vazia não repete spawn.
4. Chefe: nasce sozinho na etapa correta; chefe derrotado limpa uma vez.
5. Conclusão: só HP zerado por dano autorizado limpa etapa; valores de recompensa vêm do Config.
6. Recompensa: a maior etapa limpa substitui a anterior; não soma dentro da corrida; claim paga exatamente uma vez e retorna lobby; novo pedido/remote repetido não duplica.
7. Morte: termina sessão, remove entidades, não paga pendência nem altera Força/Vitórias anteriores; confirma regra real de EtapaMax e Mundo 2.
8. Privacidade: no teste com dois clientes, sessão A e B têm inimigos distintos; cada cliente vê somente os próprios; ataque/claim cruzado falha sem mutação.
9. T04: CombatRules consulta snapshot da sessão verdadeira; authorized é calculado no servidor; dano atualiza HP real, mata entidade e avança wave; teste auto/manual depois que T04 completar parâmetros.
10. Regressão: save/profile, treino T02, rebirth T03, portal World 2 e remotes preexistentes continuam funcionando.
11. Limpeza: morte, respawn, saída, claim e encerramento removem timers/entidades/conexões; sem erro em Output.
12. Placeholder: modelos placeholder spawnam, recebem HP, morrem e podem ser substituídos por P06 sem mudança de lógica.

Registre PASSOU, FALHOU ou NÃO TESTADO com evidência. Se multiplayer, dispositivos ou integração T04 não puderem ser testados, declare a limitação e não marque T05 pronta. Playtest com R15 placeholder conta como T05 funcional, desde que seja uma etapa real e documentada, não fixture isolada.

## 11. Entrega final

Relate:
- place e estado de salvamento;
- módulos/instâncias realmente alterados;
- estrutura de etapas, IDs, spawns e placeholders;
- estado de sessão e fluxo entrada → wave → clear → claim/morte;
- origem de HP/recompensas/gates e cada valor de Config;
- API server-side fornecida a T04 e como T04 a consumirá;
- resultados dos 12 testes, com falhas e NÃO TESTADO;
- evidência de isolamento com dois jogadores;
- campos de T04 ainda pendentes: raio, intervalo manual, ganho-base numérico e combo;
- itens dependentes de P03, P06, T04, T06 ou T08;
- checkboxes que podem ser marcados com evidência.

Não publique. Não marque T05 pronta se o jogador não puder entrar, lutar contra entidades reais da sessão, concluir, receber o prêmio correto e ficar isolado dos outros jogadores.

## Referências do projeto

- Tasks - Théo: seção T05.
- Design - Core Loop e Sistemas: etapas, Vitórias, morte, progressão, mundos e Abismo.
- T01.2 - Config v0 e Handoff para Claude: Stages, curva global, IDs e invariantes.
- Contrato de Integração - Back x Front: Workspace.Mundos, Spawns, PadVitorias, atributos, PegarVitorias, PlayerState, DataService e RebirthService.
- T04 - Combate - Execução 25-11: CombatRules já testado, assinatura exigida, campos ausentes e limitações.
- T04 - Prompt Mestre de Combate v2: decisões de combate confirmadas e regras de fonte.
- Vídeos: Avengers para referência de combate; Venom somente para modelo/progressão, sem combate automático.
~~~
