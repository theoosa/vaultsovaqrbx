---
tipo: prompt-mestre
projeto: Justice League Evolution
task: T04
versao: 2
status: vigente
atualizado_em: 2026-11-25
tags: [roblox, justice-league-evolution, combate, t04, prompt]
aliases: [T04 Combate v2, Prompt Mestre T04 v2]
---

# T04 — Prompt Mestre de Combate v2

> **Versão vigente para execução por Claude.** Criada a pedido do Théo em 25/11/2026. A nota [[T04 - Prompt Mestre de Combate]] mantém o estudo e a versão anterior como histórico. Use a regra [[Regra de trabalho - Obsidian como segundo cérebro]] em qualquer continuação.

> **Execução (25/11):** resultado, testes, bloqueio pela T05 e decisões pendentes em [[T04 - Combate - Execução 25-11]].

## Prompt completo

~~~textPROMPT MESTRE T04 V2 — EXECUÇÃO DE COMBATE
Projeto: Justice League Evolution
Responsabilidade: implementar somente T04 no place existente de Roblox Studio

Você é Claude. Implemente T04 com base neste contrato, no vault do projeto e no estado real do place. O objetivo é um combate PvE responsivo em que os ataques automáticos por proximidade e os ataques manuais por input funcionam juntos, em PC, celular e controle. Não complete lacunas com lembranças do modelo, fórmulas presumidas ou dados de outros jogos.

REGRA ATUAL DO THÉO (25/11/2026; substitui qualquer referência a combo abaixo): não há combo. Uma animação de ataque por personagem é repetida a cada golpe. Não criar sequência, animação multi-hit, índice/contador de combo, pitch progressivo ou variação de dano. Remover os campos e indicadores de combo legados. Consulte a seção 14 de [[T04 - Combate - Execução 25-11]].
## 1. Regra obrigatória: Obsidian como segundo cérebro

Esta regra vale para você, para o Théo e para qualquer agente que continue o trabalho. Leia e siga [[Regra de trabalho - Obsidian como segundo cérebro]] antes de criar tarefas, planos, prompts ou código.

Antes de editar:
- Leia o hub do Justice League Evolution, as tarefas, o Design, as notas T01/T02, o Contrato de Integração e o estudo T04 indicado abaixo.
- Consulte decisões e correções anteriores acessíveis no vault. A conversa ajuda a entender o pedido, mas não substitui o código, Config, Contrato ou fontes atuais.
- Separe decisões do Théo, fatos observados no place, valores históricos, hipóteses e perguntas abertas.

Depois de estudar ou implementar:
- Atualize a nota de T04 e o Contrato se criar ou alterar uma integração.
- Registre fontes, decisões, arquivos, estado do place, valores usados, verificações, limitações e o que ficou sem testar.
- Linke o resultado no hub do projeto. Preserve versões antigas como histórico; não as apresente como a versão vigente.
- Nunca diga que consultou ou atualizou o Obsidian se não teve acesso ao arquivo.

## 2. Escopo e ordem das fontes

Trabalhe apenas em Justice League Evolution. Não use GoblinLord, Fight a Goblin, nem outro jogo ou place como destino. Não publique.

Use as fontes nesta ordem:

1. As decisões explícitas do Théo neste prompt.
2. O place correto aberto no Roblox Studio: hierarquia, scripts atuais, Config real, estado de salvamento, modelos e comportamento observado.
3. Os documentos atuais do vault, sobretudo:
   - Projeto - Justice League Evolution;
   - Tasks - Théo, seções T04, T05, T06 e T08;
   - Design - Core Loop e Sistemas;
   - Economia e Fórmulas - Config v0;
   - T01.2 - Config v0 e Handoff para Claude;
   - T01.3-T01.6 - Save e Dados do Jogador;
   - T02 - Fórmula de Treino e Handoff para Claude;
   - Contrato de Integração - Back x Front;
   - Tasks - Pedro;
   - T04 - Prompt Mestre de Combate, apenas para estudo, decisões e histórico;
   - T04 - Prompt Mestre de Combate v2;
   - Vídeos Úteis/00 - Conhecimento Consolidado;
   - Vídeos Úteis/02 - Tap - Psicologia Nintendo aplicada ao Roblox;
   - Vídeos Úteis/11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer).
4. Documentação oficial atual do Roblox Creator Hub, somente para conferir comportamento de APIs e segurança do motor.

Não use memória interna do modelo, fóruns, wikis, guias de fãs, vídeos de terceiros ou respostas de outra IA como fonte de APIs do Roblox, valores de dano, cooldown, hitbox, persistência ou regras de JLE. Os vídeos abaixo são referências visuais qualitativas com escopo limitado, não documentos técnicos.

Para cada valor, regra não óbvia, nome de API ou decisão de arquitetura, registre uma fonte verificável: caminho do arquivo e seção/campo, caminho do objeto no Studio, ou página oficial e trecho aplicável. Se não achar fonte, escreva “não confirmado”; não invente uma resposta para fazer o relatório parecer completo.

Quando as fontes discordarem:
- Uma decisão explícita do Théo prevalece sobre o estilo observado em outro jogo.
- O Config/código atual do place prevalece sobre números de notas antigas para descrever o que está implementado.
- A fonte mais recente e confirmada prevalece sobre uma nota histórica, mas registre a divergência.
- Não altere um valor de balanceamento em silêncio. Se a decisão necessária não estiver resolvida no place nem no vault, faça o trabalho independente possível, mostre a divergência e peça apenas a decisão mínima que realmente falta.

## 3. Identidade, experiência e decisões confirmadas

- O jogo é Justice League Evolution.
- O combate T04 é PvE. Nas etapas normais, cada jogador tem uma corrida própria: inimigos e dano são privados do dono da corrida. O servidor deve comprovar essa propriedade no código, não presumir que uma pasta ou atributo de cliente a garante.
- O Abismo também é PvE e terá cooperação de 1 a 4 jogadores conforme o Design/T08. T04 não cria fila, convite, grupo, câmara, escala de HP, modificador, cronômetro, estrelas ou recompensas do Abismo. Só deixe a autorização de combate integrável à sessão cooperativa quando T08 fornecer um contrato server-side real.
- PC, celular e controle/console estão no escopo.
- Todos os ataques do jogador são em área. Não há mira, seleção, lock-on ou escolha de um alvo individual.
- Um ataque automático começa quando o jogador está perto da hitbox/área de combate de ao menos um inimigo válido. Enquanto houver inimigo elegível próximo, o auto-ataque se repete no intervalo configurado. Sem inimigo elegível, ele para.
- Um clique de mouse, toque, ou pressionamento de controle gera um ataque manual adicional por input discreto. Segurar o botão não repete ataques. O ataque manual não desativa, cancela nem reinicia o agendamento automático; os dois canais podem gerar eventos separados e ambos contam para DPS.
- Cada evento automático ou manual que acertar ao menos um inimigo elegível causa dano usando a Força que o jogador tinha antes daquele evento e concede Força para ataques futuros.
- O ganho de Força ocorre uma única vez por evento de ataque que acertou, mesmo se o AoE acertar vários inimigos. Não conceda uma unidade de ganho por alvo. Para um evento AoE, todos os danos usam o mesmo snapshot de Força pré-evento; aplique o ganho uma vez depois de processar o evento.
- O ganho-base de combate existe em qualquer lugar, inclusive fora de uma esteira. A esteira válida multiplica esse ganho-base. Essa regra é diferente do treino passivo/parado de T02: não crie treino passivo fora da estação e não exija esteira para ganhar Força ao acertar inimigos.
- Não acrescente ao ganho de combate multiplicadores de herói, pet, rebirth, mundo ou boost sem decisão explícita e fonte atual que o autorize. A regra confirmada pelo Théo é ganho-base de hit em qualquer lugar e multiplicação pela esteira válida. Registre qualquer conflito com código preexistente.
- Um pedido de ataque rejeitado, um jogador sem dados prontos, um alvo inválido ou um evento que não acertou inimigo válido não muta HP, combo, Força, Vitória ou recompensa.

## 4. Referências de jogos: uso delimitado

### Avengers Evolution — referência de combate
Vídeo indicado pelo Théo: https://www.youtube.com/watch?v=NTqvb_SFcPo
O vídeo abre como “Noob VS Max Level in Roblox Avengers Evolution”. O estudo registrado descreve auto-ataque durante a aproximação/entrada no combate em 4:28–4:36, diferença entre M1 e habilidade acionada em 0:59–1:10, e menção a clique/composição em 3:55–4:04. Use somente como referência qualitativa do loop de combate que o Théo escolheu: ataque automático próximo + input manual/habilidade adicional. A regra precisa do JLE continua sendo a deste prompt. Não copie personagens, movimentos, UI, efeitos, fórmulas, valores ou assets.

### Venom Evolution — referência do modelo de jogo, não de combate
Vídeo corrigido pelo Théo: https://www.youtube.com/watch?v=86PHizYsueU&t=3s
Título observado: “GASTEI 999 MIL ROBUX ATÉ ZERAR O VENOM EVOLUTION!”, Canal Clash War, cerca de 21 minutos, legenda automática em português. Use apenas para entender modelo de jogo e progressão: etapas/mundos, evolução visual, recompensas, chefes e treino na esteira. O Théo esclareceu que Venom não tem combate automático e que seu estilo de combate não é o desejado para JLE. Não derive dele a mecânica de combate T04. A cena de uma habilidade ativada não deve ser confundida com auto-ataque por proximidade. Autoclique mostrado na parte de treino não prova a lógica do combate.
A URL antiga anotada sem o “e” final no ID era um erro de digitação; não use a conclusão histórica de que o vídeo estava indisponível.

### Imagem enviada pelo Théo
A imagem mostra Power, 2X, progresso/XP, indicador +1.2K e Auto Clicker, junto de multiplicadores visuais. Ela ajuda a entender apresentação de progressão/treino e multiplicador de esteira. O valor +1.2K é daquele momento e não é fórmula nem ganho universal do JLE.

## 5. Valores: baselines históricos e como decidir

O Design e a nota T04 registram um baseline v0 de combate:
- Dano-base anotado: Força × 0,1 × multiplicadores de combate configurados.
- Vida de inimigo comum anotada: 0,3 × Força recomendada da etapa, equivalente a 3 golpes na Força recomendada.
- Vida de chefe anotada: 3 × Força recomendada, equivalente a 30 golpes na Força recomendada.
- Intervalo-base anotado: 0,65 s.
- Para oito inimigos comuns em sequência, a conta histórica dá cerca de 15,6 s; para o chefe, 19,5 s. O alvo de Design é aproximadamente 15–20 s por encontro na Força recomendada. Com 10× a Força recomendada, o baseline prevê inimigo comum derrotado em um golpe.
- Força recomendada informa dificuldade, mas não bloqueia entrada.

Esses valores são um baseline v0 documentado no vault, não fórmulas comprovadas de Avengers/Venom nem prova do Config que está aberto. Antes de usar, confira Config, código e fluxo de T05 no place. Se não houver configuração de combate ainda, use o baseline v0 como valores provisórios centralizados no Config, identifique-os como provisórios no relatório e não faça rebalanceamento adicional sem medição/decisão. Nunca espalhe cópias de constantes em scripts.

### Ganho de Força e divergência conhecida de T02
T02 registra ClickEquivalentSeconds = 0,25. O handoff final de T02 registra BaseStrengthPerSecond = 2,5, o que deriva 0,625 de base por ação equivalente antes da esteira; outra seção antiga da mesma nota ainda menciona 1,5. Trate 1,5 como valor histórico e confira o Config/código atual: o conteúdo real do place é a autoridade para a taxa de treino atual.

A nota não basta para afirmar que um hit de combate foi aprovado como exatamente um clique de treino. Reutilize a equivalência de clique de T02 como ganho de combate somente se o código/Config atual ou decisão explícita no vault confirmar essa ligação. Se não confirmar, deixe o ganho como parâmetro único no Config, proponha a relação e o cálculo com fontes, não finja que 0,625 foi decisão do Théo e não escolha outro número por intuição. Peça esclarecimento só se o valor impedir um teste ou a ativação segura do ganho. Não transforme esse tema numa taxa por inimigo: o evento aceito que acerta concede uma vez.

## 6. Escopo exato de T04

Implemente os critérios já listados em Tasks - Théo:
- T04.1: receber intenção manual e validar estado, sessão/alvos, alcance e intervalo no servidor; executar também auto-ataque server-side por proximidade.
- T04.2: calcular e aplicar dano exclusivamente no servidor.
- T04.3: remover o estado, contador e payload de combo legado; não existe combo nem variação de dano.
- T04.4: números de dano e feedback de impacto/hit-stop, sem interromper a simulação global.
- T04.5: áudio para o golpe repetido, se houver SFX aprovado; sem pitch progressivo de combo.
- T04.6: integrar a animação disponível ao estado do personagem.
- Conceder Força uma vez por ataque aceito que acerte pelo menos um alvo válido, conforme seção 3.
- Atualizar o Contrato para as interfaces que T04 realmente criar.

Não implemente ondas, spawn, entrada/conclusão/recompensa das etapas ou um StageService paralelo: pertencem a T05. Não implemente pacote novo de animações, reações/morte de NPC, ataques telegrafados ou assets novos: pertencem a T06. Não implemente Abismo, matchmaking ou recompensa cooperativa: pertencem a T08. Não implemente PvP, heróis, pets, loja, rebirth, monetização ou analytics. Não marque tarefas T05/T06/T08 como prontas.

## 7. Levantamento obrigatório antes de editar

1. Confirme o nome, ID/universe/place se visível, modo, estado de salvamento e que o Studio está no place de Justice League Evolution. Se estiver em outro place, não edite.
2. Leia o Contrato e a árvore real. Inspecione pelo menos:
   - ReplicatedStorage.Shared.Config e RemoteNames;
   - ReplicatedStorage.Remotes;
   - ServerScriptService e qualquer framework de serviços usado;
   - LocalScripts/controllers de input e HUD;
   - DataService/perfil/autosave e publicação do atributo Forca;
   - serviços/módulos T05 de sessão de etapa, inimigos e dono;
   - modelos, hitboxes, atributos/tags, HP, chefes, animações e SFX já disponíveis.
3. Para cada caminho, registre se existe, sua responsabilidade e chamadas atuais. Não presuma nomes de serviços, módulos, tags, atributos, remotes ou APIs. Não crie um segundo sistema que duplique um existente.
4. Faça uma matriz de fontes antes de codificar: regra/valor, fonte exata, estado (confirmado, histórico, hipótese ou ausente), efeito se estiver errado.
5. Confirme se T05 está realmente implementada no place. Checkboxes do vault são pista, não prova. Se o provedor de sessão/alvos não existir, não crie inimigos fictícios nem simule a conclusão: trabalhe apenas em módulos puros/configuração/contrato sem ligar combate a um sistema inventado; reporte essa dependência e deixe T04 parcial.

## 8. Contrato técnico do ataque

O Contrato atual registra que não há remote de ataque. Confirme no place. Se nenhum remote existente servir:
- Crie um único remote C→S para intenção de ataque manual, com nome segundo o padrão atual do projeto; sugestão provisória: CombatAttackRequest.
- Não envie Força, dano, alvo, posição, combo, cooldown, ganho, recompensa ou Instance do cliente. Preferir payload vazio.
- Auto-ataque é iniciado e temporizado no servidor; não requer remote por repetição.
- Use a resposta/remotes de feedback existentes se forem adequados. Se precisar adicionar resposta, use o padrão atual e proponha CombatAttackFeedback, enviado apenas ao jogador dono, com dados mínimos aceitos pelo servidor.
- Registre direção, payload, validação, resposta e proprietário dos dados em RemoteNames e no Contrato. Alinhe emissor, servidor e receptor.
- Não use RemoteFunction síncrono para polling nem crie segundo transporte.
- Se T05 ou T08 não oferecerem autorização de sessão, documente a assinatura mínima esperada; não invente uma API e não declare integração completa.

## 9. Autoridade, sessão e processamento de um evento

Cliente expressa intenção; servidor decide e muta estado. Nunca confie em argumentos de dano ou estado de cliente.

Para cada ataque:
1. Confirme no servidor perfil carregado e mutável, personagem atual vivo, estado permitido, sessão válida e dono/cooperativa autorizada.
2. Obtenha posição/origem e alcance do personagem e dos inimigos no servidor. Use a hitbox e limites atuais do jogo. Não aceite um alvo escolhido pelo cliente.
3. Monte o conjunto de todos os inimigos elegíveis dentro do AoE configurado. Ataque é em área: não reduza para alvo mais próximo. Cada inimigo no conjunto sofre no máximo uma aplicação daquele evento.
4. Confirme inimigo vivo, não removido, não invulnerável e pertencente à mesma corrida privada ou à sessão cooperativa autorizada. Se o projeto atual usa teste de linha de visão, preserve-o; não invente uma regra de colisão diferente sem fonte.
5. Serialize alterações concorrentes. Tire um snapshot da Força do perfil antes do evento; use o mesmo snapshot para todos os alvos do AoE.
6. Calcule dano com a fórmula/config atuais e aplique apenas no servidor pelo sistema de HP que já existe.
7. Se ao menos um alvo válido recebeu dano, conceda exatamente um ganho de Força ao perfil do jogador para eventos futuros, usando o mutador/DataService já existente. A esteira válida multiplica o ganho-base. Fora dela, conceda só o ganho-base.
8. Envie feedback de acerto após confirmação do servidor. Não faça DataStore write por golpe; use mutação de perfil e autosave.
9. Se não houver alvos válidos, não aplique dano nem ganho de Força. Rejeição não altera combo nem progresso, salvo regra de combo já documentada.

Valide dados finitos e limites: rejeite NaN, infinito, payload malformado, argumentos extras, spam acima do rate limit, estado morto, perfil carregando, personagem antigo, sessão encerrada, inimigo removido, dono errado ou alvo fora da área. Limpe timers, debounce, tabelas de jogador e conexões ao morrer, respawn, sair do servidor ou encerrar sessão. Distância de cliente, cooldown de cliente e atributos replicados não são autoridade.

## 10. Auto-ataque, input adicional e limites

- Crie/alimente um único loop de auto-ataque por jogador/character, usando o mecanismo temporal existente no projeto. Evite loop por frame, loop duplicado a cada respawn ou trabalho contínuo sem inimigo elegível.
- O loop revalida proximidade, estado e sessão no servidor a cada tentativa aceita. Ao sair do alcance, ficar sem alvo elegível, morrer, trocar de corrida ou encerrar sessão, pare o loop/timer.
- Input manual é um canal adicional independente do timer automático. Um clique válido enquanto o auto está ativo pode produzir outro evento e somar DPS/ganho, respeitando o intervalo de segurança configurado para input manual. Um canal não deve apagar o outro.
- Use rate limit por origem e um limite total server-side coerente com a taxa autorizada. Não deixe spam do cliente decidir frequência. Registre o limite usado e a fonte.
- No PC, use um acionamento discreto. No celular, reutilize botão/action de combate existente ou crie apenas o necessário. No controle, use o padrão de input já adotado pelo projeto. Conte só a transição de início do input; ignorar hold, repetição do sistema operacional e eventos duplicados entre mouse/toque. Cada input físico discreto pode originar no máximo uma tentativa manual.
- Se o input já tiver responsável em outro controller, integre-o em vez de criar outro.

## 11. Fórmulas, Força, combo e persistência

- Use fórmula de dano registrada no Design e confirmada pelo Config/código. O v0 do vault é Força atual × coeficiente de golpe (0,1 anotado) × multiplicadores autorizados no Config. Combo pode alterar o dano apenas por uma tabela/config server-side aprovada.
- HP de inimigo deve vir da tabela de etapa/serviço dono do inimigo, não de valor enviado ou escolhido pelo cliente. O v0 registrado usa 0,3× Força recomendada para comum e 3× para chefe; compare com o Config de verdade.
- Cada golpe reproduz a animação única do personagem; auto e manual não formam sequência ou estado de combo.
- Não há número documentado confiável neste prompt para comprimento exato da sequência, multiplicadores por estágio, janela de reset ou quanto cada estágio varia. Busque isso no Config/Design atual. Se não existir, conclua as partes sem essa decisão, proponha uma configuração numérica com justificativa e peça aprovação antes de ativar mudança de balanceamento. Não invente valores de combo.
- Defina reset por regra explícita do Config/Design para intervalo, morte, respawn e mudança de corrida. Nunca dê dano ou Força extra por evento repetido fora do cooldown.
- O ganho de Força não é multiplicado pelo número de inimigos. Não aplique o bônus de combo duas vezes ao ganho. Não multiplique Força do dano por hero/pet se estes já só afetam treino/perfil.
- Persistência usa o caminho existente de DataService. Não escreva DataStore direto por golpe. Confirme que salvar/respawn/reentrada preservam Força sem ganho duplicado.

## 12. Feedback, animação e acessibilidade

- Um acerto deve ficar compreensível mesmo sem som: número curto de dano, reação já disponível e feedback local discreto. Evite cobrir inimigos, barra de chefe, botões ou tela pequena.
- Qualquer hit-stop é local e breve. Não pause física, heartbeat ou simulação compartilhada do servidor.
- Use somente SFX aprovado para o ataque repetido. Não usar pitch progressivo de combo nem escolher asset sem referência aprovada.
- Use Animator/AnimationTrack conforme API oficial e arquitetura já existente. Não use Humanoid:LoadAnimation legado. Carregue/reutilize tracks; animação não determina dano e não pode travar movimento, pulo, morte ou respawn. Sem ID/asset válido, o combate deve continuar funcionando.
- O feedback de dano/combinação é apenas para o dono da corrida, salvo regra explícita para entidade cooperativa compartilhada. Não exponha estado privado dos inimigos de outro jogador.
- Consulte os controles atuais antes de escolher teclas/botões ou desenhar botão móvel. Não crie UI redundante nem captura de input global que impeça navegação.

## 13. Processo de implementação

A. Antes de codificar, entregue para si e registre uma fotografia do estado real: place, Config atual, caminhos e responsabilidades de combate/etapa/dados/input, remotes existentes e vazios confirmados.
B. Escreva o fluxo completo e as decisões confirmadas versus lacunas. Um fluxo esperado é:
   auto timer do servidor ou input manual → autorização do perfil/sessão → lista de alvos AoE no servidor → dano pelo HP existente usando Força pré-evento → ganho único de Força se houve hit → feedback confirmado do servidor.
C. Planeje a menor mudança compatível com a arquitetura atual. Centralize valores em Config. Módulos puros ficam sem dependência de Studio quando a arquitetura atual permitir.
D. Implemente apenas quando o place correto e os donos de sessão/HP estiverem identificados. Não invente “placeholder” que pareça sistema real. Não faça mudanças em outras tasks para esconder dependências.
E. Salve no place existente sem publicar. Registre versão/ID ou diga que não ficou disponível.
F. Execute as verificações da seção 14. Nunca relate um teste como aprovado sem realmente executá-lo e observar o resultado.

## 14. Critérios de verificação e aceite

Marque T04 pronto somente se o critério relevante foi testado no place correto e aprovado. Registre “NÃO TESTADO” quando não for possível.

1. Proximidade: auto-ataque começa dentro da área configurada com alvo válido; repete no intervalo do Config; para quando o inimigo sai, morre, some, perde autorização ou o jogador sai da corrida.
2. Área: um evento atinge todos e somente os inimigos elegíveis do AoE. Cada alvo recebe no máximo uma aplicação por evento. Não há alvo individual enviado pelo cliente.
3. Força: com 1 alvo e depois com vários alvos, um evento dá uma única concessão de Força. Dois eventos separados (auto + manual) dão duas concessões se ambos acertarem. Teste dentro e fora da esteira; fora é base e dentro aplica somente o multiplicador válido.
4. Input: um clique/toque/pressão discreta dá no máximo uma tentativa manual. Segurar não repete. Clique manual durante auto-ataque adiciona ataque se aceito, sem parar/resetar o timer automático.
5. Dano: usa valor de Força pré-evento, Config real e HP de servidor. Rejeições, ataques vazios e alvos já mortos não geram dano nem Força.
6. Segurança: falsificar dano, Força, posição, frequência, alvo, combo, payload ou sessão não dá resultado. Verifique spam, chamadas simultâneas e cooldown sem mutação parcial.
7. Privacidade: dois jogadores em corridas individuais não veem nem danificam entidades um do outro. Teste autorização cooperativa só se T08/provider real existir; não crie Abyss para esse teste.
8. Animação: uma animação de ataque por personagem se repete a cada golpe; sem sequência, contador ou variação de dano.
9. Perfil: dados carregados antes de atacar; mutação/autosave não duplica Force; morte, respawn, desconexão e troca de corrida limpam o estado temporário.
10. Plataforma: teste mouse/teclado, emulador de toque e controle/gamepad se disponível. No modo sem som, hit, dano e combo continuam legíveis.
11. Ritmo: compare duração medida com a meta v0 de 15–20 s no poder recomendado, incluindo cenário auto-only e auto+manual. Se diferir, primeiro confira Config, movimento, animação e spawn. Não rebalanceie sem registrar causa, cálculo e autorização.
12. Regressão: confirme que treino T02, perfil/save, input existente e a UI usada continuam funcionando. Veja Output/logs, não aprove apenas por screenshot.

Se T05 não fornece alvos reais, os checks dependentes ficam NÃO TESTADO e T04 não pode ser marcada pronta. Não fabrique NPCs ou sessões paralelas para passar aceitação.

## 15. Documentação, arquivos e relatório final

Atualize o Contrato apenas com interfaces realmente implementadas, a nota T04 com estudo/decisões/resultados e o checkbox de cada subtarefa somente após seu aceite. Não reescreva ou apague notas antigas; crie errata/versão nova quando corrigir conhecimento. Preserve a regra do Obsidian.

Entregue um relatório com:
- place e estado de salvamento;
- arquivos/serviços realmente alterados;
- fontes lidas e matriz fato/histórico/hipótese/lacuna;
- nome/direção/payload dos remotes e a autorização de sessão;
- fórmula, campos de Config e ganhos usados, distinguindo valor atual, baseline v0 e derivação;
- resultado de cada um dos 12 critérios: PASSOU, FALHOU ou NÃO TESTADO, com evidência curta;
- limitações reais de T05, T06 e T08;
- subtarefas T04 que podem ou não ser marcadas prontas.
Não publique o jogo. Não diga “completo”, “seguro” ou “testado” sem evidência observada.

## Referências oficiais do Roblox para consulta de API

Use páginas oficiais e confirme a API atual antes de escrever chamadas:
- Segurança e fronteira cliente-servidor: https://create.roblox.com/docs/scripting/security/client-server-boundary
- Táticas de segurança: https://create.roblox.com/docs/scripting/security/security-tactics
- Animator: https://create.roblox.com/docs/reference/engine/classes/Animator
- ContextActionService: https://create.roblox.com/docs/reference/engine/classes/ContextActionService
~~~
