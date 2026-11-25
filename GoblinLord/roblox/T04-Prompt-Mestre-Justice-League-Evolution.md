---
tipo: prompt-mestre
projeto: Justice League Evolution
task: T04
atualizado_em: 2026-11-25
tags: [roblox, justice-league-evolution, combate, game-feel, t04]
aliases: [T04 Combate, Combate Justice League Evolution]
---

# T04 — Combate e sensação de impacto

Hub: [[Projeto - Justice League Evolution]] · [[Tasks - Théo]] · [[Design - Core Loop e Sistemas]] · [[Contrato de Integração - Back x Front]]

## Memória de pesquisa e decisões do projeto

### Escopo confirmado

- Esta task é de **Justice League Evolution**. Não misturar com GoblinLord nem com Fight a Goblin.
- Combate PvE nas etapas individuais. Os inimigos e o dano de uma etapa pertencem ao jogador daquela corrida.
- O sistema deve permitir cooperação no Abismo, mas **T04 não implementa fila, grupo, salas, escala de vida ou recompensas do Abismo**; isso pertence a T08. T04 deve deixar uma interface de autorização/alvo que T08 consiga usar sem abrir o combate a jogadores fora do grupo.
- Suporte a PC, celular e controle/console. A entrada do jogador só envia intenção; o servidor valida o ataque e decide o resultado.
- Combate cartunesco, para todas as idades: sem sangue. A morte/sumiço completo e o pacote de reações dos inimigos continuam no escopo de T06.

### Referências estudadas

As referências servem para extrair padrões de loop, clareza e recompensa. Elas **não comprovam fórmulas de balanceamento** e não são para copiar personagens, animações, VFX, UI ou assets.

| Jogo | O que a página pública confirma | Princípio aproveitável em T04 |
|---|---|---|
| [+1 Venom Evolution](https://www.roblox.com/games/116448925875915/1-Venom-Evolution) | Treinar, lutar contra inimigos, limpar etapas, ganhar Wins e desbloquear evoluções. | Um golpe deve deixar claro o impacto; o combate serve ao ciclo curto de etapa → recompensa → evolução. |
| [+1 Avengers Evolution](https://www.roblox.com/games/110268718861848/1-Avengers-Evolution) | Treinar Força, ataques mais fortes com mais poder, derrotar inimigos e desbloquear mundos/heróis. | Relação Força → dano fácil de entender. A página não publica fórmula, HP ou cooldown confiável para copiar. |
| [+1 Slayer Evolution](https://www.roblox.com/games/74393633879893/1-Slayer-Evolution) | Ondas, chefes, ataques especiais por personagem e golpe cinematográfico de finalização. | Um clímax visual em chefes pode comunicar vitória; deixar finalizações únicas para outra task/escopo, sem transformar T04 numa coleção de especiais. |

Estudo interno já guardado em [[Vídeos Úteis/00 - Conhecimento Consolidado]] e [[Vídeos Úteis/11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer)]]: o poder recomendado é uma indicação, não um bloqueio; o jogador deve sentir o “quase”; a etapa no poder recomendado mira 15–20 s. O risco/recompensa de pegar vitórias ou avançar pertence a T05, então T04 só precisa tornar os hits legíveis e responsivos.

[[Vídeos Úteis/02 - Tap - Psicologia Nintendo aplicada ao Roblox]] recomenda feedback visual e sonoro perceptível em cada acerto e tom crescente em ações sequenciais. [[Vídeos Úteis/00 - Conhecimento Consolidado]] agrega pitch crescente de combo, pequena variação de pitch e teste sem som. Aplicar isso com sobriedade: feedback não pode ocultar o alvo, lotar a tela, atrasar a confirmação do servidor ou depender de áudio para comunicar o acerto.

### Balanceamento registrado em 23/11 — confirmar no Config real antes de usar

- `DanoPorGolpe = Forca × CoeficienteDoGolpe × MultCombate`; a hipótese atual é `CoeficienteDoGolpe = 0,1`.
- Inimigo comum: `0,3 × ForcaRecomendada` de vida, equivalente a 3 golpes no poder recomendado.
- Chefe: `3 × ForcaRecomendada` de vida, equivalente a 30 golpes no poder recomendado.
- Intervalo-base: `0,65 s`. Isso dá 15,6 s de golpes para oito inimigos comuns e 19,5 s para um chefe, dentro da meta aproximada de 15–20 s.
- A Força recomendada não bloqueia a entrada. No balanceamento registrado, 10× Força recomendada derrota inimigos comuns com um golpe.
- Heróis multiplicam treino, não dano diretamente. Não multiplicar pets de novo se o efeito deles já está incorporado na Força.
- Esses números são v0 e precisam ser confirmados contra `ReplicatedStorage.Shared.Config` e o place atual. Se divergirem, não rebalancear nem sobrescrever silenciosamente: registrar a divergência e preservar o comportamento configurado até decisão do Théo.

### O que esta sessão ainda não conseguiu confirmar

- Não havia instância do Roblox Studio conectada quando a nota foi preparada.
- Os documentos não fecham se segurar o botão repete ataques nem como selecionar o alvo. Padrão provisório recomendado para o executor: um toque/pressionamento inicia um ataque; segurar só repete se o Théo confirmar. Seleção automática do inimigo válido mais próximo dentro da corrida do jogador é a recomendação para o loop de etapas, salvo se o place já tiver alvo manual implementado.

---

## Prompt mestre — copiar o bloco abaixo para executar T04

```text
Você está implementando T04 — Combate e sensação de impacto — de Justice League Evolution no Roblox.

## Identidade do projeto e autoridade

Trabalhe apenas no projeto Justice League Evolution. Não confunda com GoblinLord ou Fight a Goblin. Use o place existente de Justice League Evolution no Roblox Studio/Team Create; não crie projeto paralelo, não migre para Rojo e não duplique serviços que já existem. Não publique o jogo.

Antes de editar, confirme que o place aberto é Justice League Evolution. Leia na íntegra as fontes abaixo e inspecione o código, a árvore atual do Studio e o Config real. Os valores e contratos atuais do place prevalecem sobre notas históricas; quando uma divergência afetar design ou economia, pare de presumir, preserve o comportamento atual e registre a decisão necessária.

## Fontes de verdade — ler antes de editar

1. `Justice League Evolution/Tasks - Théo.md`, T04 e seus critérios de aceite.
2. `Justice League Evolution/Design - Core Loop e Sistemas.md`, etapas, inimigos, chefes, isolamento por jogador, Abismo e balanceamento.
3. `Justice League Evolution/Economia e Fórmulas - Config v0.md`, relação Força/dano e duração de etapa.
4. `Justice League Evolution/T01.2 - Config v0 e Handoff para Claude.md`, especialmente correções/rebalanceamentos posteriores; não use valores antigos sem conferir o Config.
5. `Justice League Evolution/T02 - Fórmula de Treino e Handoff para Claude.md` e `T01.3-T01.6 - Save e Dados do Jogador.md` para entender os serviços de perfil e as fronteiras existentes.
6. `Justice League Evolution/Contrato de Integração - Back x Front.md` — remotes, pastas, atributos e a lacuna registrada de que combate ainda não tem contrato.
7. `Justice League Evolution/Tasks - Pedro.md` e `Cronograma - Testers 25-11 e Lançamento 26-11.md` para dependências de mapas/inimigos e integração.
8. `Vídeos Úteis/00 - Conhecimento Consolidado.md`, `02 - Tap - Psicologia Nintendo aplicada ao Roblox.md`, `05 - TikTok - momentumcash - Prompts de Claude para Roblox.md`, `07 - TikTok - Jay - Core loop, D1 e habilidade de game design.md`, `09 - TikTok - Jaymeal - Bounce rate e playtime.md` e `11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer).md`.
9. A nota `T04 - Prompt Mestre - Combate` no vault, se já existir, e as conversas anteriores de T01–T03 deste projeto. Use-as para contexto, nunca para substituir o código e o Config atuais.
10. Skills atuais do Roblox conectadas ao Studio e documentação oficial atual do Roblox para RemoteEvents/validação server-side, animação e entradas multiplataforma. Fontes iniciais: https://create.roblox.com/docs/scripting/security/client-server-boundary ; https://create.roblox.com/docs/scripting/security/security-tactics ; https://create.roblox.com/docs/reference/engine/classes/Animator ; https://create.roblox.com/docs/reference/engine/classes/ContextActionService .

## Decisões de design que já estão tomadas

- T04 é PvE. As etapas normais são individuais: cada corrida tem inimigos e dano privados do seu jogador.
- O Abismo será cooperativo (1–4 jogadores, conforme o Design), mas o modo, grupo, matchmaking, escala de HP, timer, estrelas e recompensas são T08. Faça T04 oferecer uma API server-side de validação/dano que possa autorizar um jogador na corrida individual ou membro de uma sessão cooperativa. Não implemente o Abismo nesta task.
- Todas as plataformas: PC, celular e controle/console. A entrada deve usar o padrão que o projeto já tiver. Se não houver, apresente a mesma ação de ataque em todas as plataformas e encaminhe apenas a intenção ao servidor.
- Combate apropriado para todas as idades; sem sangue. A criação do pacote completo de animações/reação/morte dos inimigos é T06. Use assets existentes e deixe faltas visíveis; não invente IDs de animação ou áudio.
- Referências: +1 Venom Evolution e +1 Avengers Evolution para legibilidade da relação poder→ataque→progresso; +1 Slayer Evolution para a ideia de clímax em chefes. Use só princípios gerais; não copie conteúdo protegido nem presuma números internos desses jogos.

## Escopo T04

Implemente somente:

- T04.1 Receber pedido de ataque e validar no servidor estado, alvo, alcance e intervalo.
- T04.2 Calcular e aplicar dano exclusivamente no servidor.
- T04.3 Implementar sequência de combo e variação de dano configurável.
- T04.4 Exibir números de dano e feedback de impacto/hit-stop local.
- T04.5 Ajustar pitch e feedback progressivo do combo conforme o Design.
- T04.6 Integrar animação de ataque ao estado do personagem.

Não implemente geração/ondas/entrada/conclusão/recompensa de etapas (T05), IA ou ataques telegrafados dos chefes, pacote novo de animação/VFX/SFX (T06 e produção de assets), heróis/pets/lojas, Abismo completo (T08), PvP, nem rebalanceamento de treino, rebirth, prêmios ou economia. Não deixe T04 marcado como concluído se alguma subtarefa/critério estiver pendente.

## Levantamento obrigatório do place antes de codificar

1. Registre o nome do place, estado de salvamento e versão/ID disponíveis; confirme que é o place existente de Justice League Evolution.
2. Inspecione `ReplicatedStorage.Shared.Config`, `ReplicatedStorage.Shared.RemoteNames`, `ReplicatedStorage.Remotes`, serviços em `ServerScriptService`, LocalScripts/controllers de input e HUD, `DataService`, sistemas atuais de etapa/combate, modelos de inimigo/chefe, atributos, tags e animações/SFX disponíveis.
3. Desenhe o fluxo atual: input → remote → validação → seleção de alvo → cálculo → vida do alvo → feedback. Identifique em quais pontos T05 ainda não existe e quais APIs reais podem ser chamadas.
4. Não crie um `CombatService`, remote, controller, Config ou módulo se já houver equivalente. Se T05 ainda não fornece uma sessão/alvo, defina a menor interface compartilhada necessária no Contrato e não simule o jogo concluído criando um sistema de etapas paralelo.
5. Se o place correto não estiver aberto ou algum serviço obrigatório não estiver acessível, não edite outro jogo. Documente exatamente o bloqueio e continue apenas o trabalho que possa ser feito com segurança no contexto certo.

## Segurança e autoridade

- Cliente envia intenção de atacar. Nunca aceita do cliente dano, Força, combo/hit index, cooldown, posição final, recompensa ou autoridade sobre alvo.
- O servidor consulta perfil confiável e estado vivo do personagem; valida `DadosCarregados`/estado real do DataService e não usa atributos replicados como fonte de verdade.
- O servidor determina o alvo autorizado da corrida/sessão, valida que está vivo, pertence ao mundo/etapa/sessão certa, está ao alcance e pode receber dano. Bloqueie alvos stale, removidos, de outra corrida, fora de grupo, invulneráveis ou já derrotados.
- Para ataque corpo a corpo, derive origem e alcance do personagem no servidor e respeite obstáculos conforme o método já usado pelo projeto. Não aceite alvo arbitrário ou `Instance` irrestrita enviada pelo cliente. Considere latência sem abrir tolerância explorável.
- Aplique cooldown/rate limit por jogador no servidor, use relógio monotônico apropriado, limpe estado ao jogador/character sair ou renascer e impeça dano duplicado por chamadas simultâneas. Rejeições não podem mutar vida, combo, vitórias ou Força.
- Envie confirmação de acerto e dados mínimos para feedback apenas após o servidor aceitar o hit. Clientes não retransmitem efeitos a outros clientes sem o servidor validar.
- Todo dado/config/coeficiente é validado para número finito, positivo e dentro de limites conhecidos. `NaN`, infinito, argumentos extras ou payload malformado não causam erro nem dano.

## Contrato do remote e integração

O Contrato registra que os remotes atuais não incluem ataque. Defina e documente um único remote novo ou reutilize um existente se a inspeção provar que já serve. Nome, direção, payload e resposta precisam constar em `RemoteNames`, no Contrato e em todos os três pontos (emissor, servidor, receptor). Prefira um payload mínimo (idealmente nenhum alvo/valor do cliente; intenção de ataque apenas). Não crie transporte alternativo.

A API de combate deve receber a identidade da sessão/alvo do serviço dono da etapa, não reconstruir progresso em `CombatService`. Permita que T05 integre o dono de etapa e T08 injete a autorização de membro cooperativo depois. Registre claramente quem aplica redução de HP, quem publica animação/feedback, e como dano atribuído ao jogador fica disponível para T08 sem entregar recompensa nesta task.

## Regras atuais de dano e combo

- Fórmula documentada: `DanoPorGolpe = Forca × CoeficienteDoGolpe × MultCombate`.
- Valores anotados em 23/11: coeficiente-base 0,1; inimigo comum com 0,3× Força recomendada (3 golpes); chefe com 3× (30 golpes); intervalo 0,65 s. Uma etapa normal de 8 inimigos e uma etapa de chefe ficam em aproximadamente 15,6 s e 19,5 s de golpes no poder recomendado.
- Confirme cada valor no Config real. Não escreva um segundo conjunto de constantes em scripts. Combo e variação ficam em Config e devem preservar a meta de 15–20 s; proponha mudanças e justifique com medição antes de aplicar qualquer rebalanceamento.
- A sequência de combo é determinada pelo servidor a partir de ataques válidos e tempo entre eles. O cliente não escolhe o índice nem o multiplicador. Defina e documente reset após interrupção, morte, troca de etapa e intervalo limite. Não conceda dano extra por repetição fora do cooldown.
- `Forca` é usada uma única vez. O bônus de herói é de treino, e pets que já afetaram o perfil não podem multiplicar o dano uma segunda vez.

## Game feel, animação e multiplataforma

- Feedback visual deve indicar hit aceito sem som: número curto de dano, reação existente do alvo e pequeno feedback local (por exemplo, shake leve) se a UI/efeito existente permitir. Não use hit-stop global que pause física ou simulação do servidor; qualquer pausa visual é curta e local ao atacante.
- Projete feedback para não cobrir inimigo, barra de chefe ou controles e para continuar legível em telas pequenas.
- SFX: aplique o padrão Dó–Ré–Mi ao combo se já existirem sons aprovados. A pequena variação de pitch anotada no vault (0,92–1,08) é camada opcional, subordinada à sequência, sem volume agressivo. Se o banco de som não existir, deixe um ponto de integração inerte e registre a dependência de T06/asset; não escolha IDs aleatórios.
- Use `Animator`/`AnimationTrack` e a arquitetura de animação já existente. Carregue tracks uma vez e reutilize. Não use `Humanoid:LoadAnimation` legado, não faça a animação decidir dano e não deixe animação travar movimento, salto, morte ou respawn. Sem asset válido, o combate ainda deve funcionar.
- Use o input/controller já existente. Caso falte suporte, exponha uma ação comum em mouse, toque e controle. A escolha entre clique isolado e repetição ao segurar, e entre alvo automático ou mira manual, deve seguir a resposta do Théo nesta conversa; se ela não estiver disponível, peça somente essa decisão antes de codificar em vez de embutir uma suposição.

## Verificação antes de fechar T04

Teste no place existente sem publicar. Cubra pelo menos:

1. Hit válido aplica exatamente um dano server-side e sincroniza vida, animação e feedback.
2. Valores/argumentos falsificados, `NaN`/infinito, spam, chamadas simultâneas, cooldown, alvo removido, fora de alcance/linha de ataque, jogador morto, perfil carregando e alvo de outra corrida são rejeitados sem mutação.
3. Dois jogadores em etapas individuais não conseguem ver nem causar dano nos alvos um do outro, conforme o Design/T05.
4. A autorização cooperativa fica testável por uma interface de sessão, mas T04 não cria nem concede resultados do Abismo.
5. A sequência aumenta e reinicia conforme configurado; dano máximo não ultrapassa os valores de Config; duração de etapa continua próxima da meta quando Força recomendada = Força do jogador.
6. Teste PC, emulador de celular e controle/gamepad. No modo sem som, acerto, sequência, erro e derrota do alvo continuam legíveis. Observe Output/erros e não se baseie apenas em screenshot.
7. Confirme que T02/T03 continuam funcionando e que salvar/respawn/desconexão não deixam cooldowns, ataques pendentes ou tabelas de jogador presas.

Se não for possível testar algum caso, escreva `NÃO TESTADO` e o motivo; não afirme aprovação. Registre casos, resultado medido, place/versão e qualquer limitação real.

## Fechamento e relatório

Atualize o Contrato com o novo remote/API e a nota de T04 com as decisões e resultados. Atualize os checkboxes de T04 somente para subtarefas que passaram nos critérios. Não publique. Salve o place no projeto existente.

Ao terminar, entregue um relatório curto com: arquivos/serviços alterados; assinatura do remote e fluxo de alvo; valores de Config usados (sem esconder divergências); resultados por critério; testes por plataforma; estado de salvamento; limitações ou dependências de T05/T06/T08; e se T04 pode ou não ser marcada como pronta.
```

## Referências atuais do Roblox

- [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — validação de contexto, alcance, estado vivo e rate limit de ataques.
- [Security and cheat mitigation tactics](https://create.roblox.com/docs/scripting/security/security-tactics) — modelo de ameaça: o cliente pode enviar eventos arbitrários e não deve decidir dano.
- [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator) — reprodução e replicação de animações.
- [ContextActionService](https://create.roblox.com/docs/reference/engine/classes/ContextActionService) — entradas de teclado, gamepad e toque.

## Histórico da pesquisa

- 2026-11-25: conferidas as notas do vault de JLE e as páginas públicas atuais das três referências. As páginas públicas descrevem o loop, não a fórmula interna de combate.
- Nesta sessão não houve acesso a uma instância do Studio; o prompt exige confirmar o place e inspecionar Config/código antes de T04.
