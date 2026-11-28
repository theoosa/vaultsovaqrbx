---
tipo: prompt-mestre
projeto: Justice League Evolution
tarefa: T08
atualizado_em: 2026-11-28
status: pronto-para-execucao
tags: [roblox, justice-league-evolution, T08, abismo, prompt-mestre]
---

# T08 — Prompt mestre para realizar o Abismo co-op

> Prompt de implementação integral baseado no pedido explícito do Théo em 28/11/2026. Imagem anexada: portal azul/ciano dimensional como referência de direção visual. Não use a imagem para inferir regras de jogo.

## Prompt para o agente de implementação

Você vai projetar, integrar e fechar **T08 — Abismo** em *Justice League Evolution* no Roblox. Estude o Abismo Espiral de Genshin Impact em fontes oficiais, wiki, análises e vídeos; adapte profundamente a estrutura de progressão e desafio para o loop do JLE. Preserve a identidade própria do jogo. O Abismo do JLE é cooperativo: vários jogadores podem entrar na mesma sessão (o quadro antigo registra 1–4 participantes, a confirmar no Design/Config), mas cada jogador controla **um único boneco/herói**. Não há equipe de quatro personagens por jogador, reserva ou troca de personagem durante a câmara.

### A. Fonte de verdade e leitura obrigatória

Antes de editar, confirme o place/projeto e leia:

1. `[[Regra de trabalho - Obsidian como segundo cérebro]]`, `[[Projeto - Justice League Evolution]]`, `[[Tasks - Théo]]` e `[[Tasks - Pedro]]`.
2. `[[Design - Core Loop e Sistemas]]` §10, `[[Contrato de Integração - Back x Front]]`, Config atual e save/schema T01.
3. `[[T08-Abismo-Pesquisa|T08 Abismo — Pesquisa e adaptação]]`, `research/T08-Abismo-Pesquisa.md`.
4. `research/progressao-sim/RELATORIO-DECISAO.md`, especialmente “Abismo: bloqueio de design” e a seção de aplicação de 26/11. Trate propostas e números não aprovados como lacunas, não como decisão.
5. Código atual de T04/T05/T03/T07/T09: `CombatService`, `StageService`, Rebirth/PlayerState/DataService, catálogo e Config de NPCs, heróis, moedas e multiplicadores. Mapeie APIs antes de adicionar serviços ou remotes.
6. Assets P06/P08 existentes: spawns/mapa, arena de chefe, portal, HUD/câmara, resultado, ranking e loja. Verifique o que realmente existe no Studio.

7. O vault `C:\Users\Théo Soares\Desktop\RBLX\RBLX\Vídeos Úteis`: leia `[[Como estudo os vídeos]]`, `[[00 - Conhecimento Consolidado]]` e as notas-fonte `[[01 - Tap - Jogo de 100 CCU que fez 2M Robux com IA]]` até `[[15 - YouTube - Tizzy - 4 jogos virais e o fracasso de Boats Go Boom]]`. Use `[[Auditoria de fontes dos Vídeos Úteis - 2026-11-28]]` para distinguir transcrição/legenda, inspeção visual e análise arquivada; não afirme que viu um vídeo inteiro se só consultou o resumo. Para T08, dê peso ao loop e à fantasia (Jay #03/#07), feedback e legibilidade (Tap #02), exemplos do gênero +1 e progressão ( #11–14), telemetria de funil (Jaymeal #09) e ao pós-mortem #15. Separe opinião de criador, hipótese causal, observação do vídeo e decisão aprovada pelo Théo.

Se alguma nota não estiver acessível no momento da execução, indique isso e não declare que a consultou. O código e Config do place atual prevalecem sobre handoffs antigos.

### B. Pesquisa comparativa e critérios de adaptação

Use as fontes e timestamps na pesquisa T08 para compreender:

- pisos em sequência, múltiplas câmaras curtas e desbloqueio por clear;
- composição de waves/chefes, posicionamento e prioridade de alvos;
- estrelas por desempenho, geralmente tempo, e casos de objetivo alternativo;
- bônus antes da tentativa e modificador de ciclo;
- retry, retomada, melhor recorde, recompensa de clear e recompensa recorrente;
- como o ciclo mutável atualiza inimigos/condições sem apagar o progresso permanente.

Antes de adicionar sistemas, escreva em uma linha o jogador principal, a emoção que o Abismo entrega e como a câmara reforça o loop de evolução do JLE. Hipótese de produto para validar: “heróis da Liga superam juntos uma prova curta, clara e cada vez mais difícil”; a recompensa principal é domínio/recorde e progressão do jogo, sem uma moeda paralela sem função definida. O pós-mortem de Tizzy (#15) descreve, segundo o autor, mistura de públicos, objetivo pouco claro, excesso de sistemas e UX móvel pesada; trate causalidade e números como autorrelato, não como estudo controlado. Simulação de persona não substitui playtest com jogadores novos.

Use as fontes como princípios de execução, não como autoridade de design: apresentar objetivo, ameaça e primeira ação rapidamente (Jay #03/#07); manter o loop curto e visível; usar feedback audiovisual para comunicar acerto, perigo, wave e recompensa, sem cobrir telegraphs nem exigir som (Tap #02); facilitar entrada e reduzir espera; e instrumentar entrada → prontidão do grupo → início → progresso/clear/falha → recompensa/retry/saída para localizar abandono (Jaymeal #09, T12). Avalie a leitura em celular e com efeitos reduzidos. As notas de +1 Evolution (#11–14) são observações de casos com economia/monetização próprias: aproveite padrões qualitativos de progressão e clareza, nunca copie valores, boosts pagos ou condições sem validar no Config do JLE. Não importe a recomendação de parede de dificuldade, FOMO, oferta agressiva ou conversão paga de vídeos de creator-growth.

Adapte para controle de um avatar. Não copie equipes, troca de personagens, elementos/reactions, nomes ou ativos de Genshin. Converta escolhas de equipe em modificadores claros da tentativa e inimigos de JLE, sem inventar um segundo sistema de dano. Os vídeos mostram estratégias de composição; extraia somente lições de ritmo, legibilidade, ondas, bosses e estrelas.

Não baixe, extraia, decompile ou reutilize assets, áudio, mapa, texto, personagens ou código proprietário do Genshin. A imagem anexada é uma referência de mood para portal circular luminoso azul/ciano; faça a versão JLE com formas, materiais, emblemas e composição originais, usando assets já licenciados/disponíveis no projeto.

### C. Regra de equipe e coop aprovada pelo Théo em 28/11

- Co-op server-authoritative com grupo/party, convite/fila/matchmaking conforme Design e UI P08 existentes.
- Cada participante controla exatamente um personagem/herói equipado. Sem formação de quatro unidades por pessoa, reserva de time ou troca de herói durante a câmara.
- Suportar grupo de uma pessoa e co-op. Confirmar limite atual; o quadro registra 1–4 jogadores.
- Oponentes, vida, fase, timer, clear, estrelas e prêmios pertencem à sessão/grupo. Apenas membros confirmados interagem/recebem resultado; sessões diferentes ficam isoladas.
- Reutilize o combate e a configuração de inimigos existentes sempre que forem compatíveis. Não clone/duplique CombatService ou StageService para contornar a arquitetura atual.

Esta decisão esclarece “time”: remover apenas a formação de vários personagens controlada por um jogador. Não remova coop, party, fila ou escala por grupo; mantenha e revalide autorização por participante.

### D. Fechar lacunas sem adivinhar balanceamento

1. Compare cada conceito de Genshin com o que existe no Config e nas decisões aprovadas do JLE. Separe fatos atuais, decisões do Théo, propostas e perguntas abertas.
2. Crie uma proposta executável e curta para número de pisos/câmaras, unlock, duração, ondas, critério de estrelas, modificadores e recompensas. Não copie automaticamente os 12 pisos de Genshin; dimensione ao conteúdo e à data de lançamento do JLE.
3. Avalie a proposta em rota F2P, sem pet lendário, Robux, herói final ou bônus sazonal obrigatório. A câmara deve ser viável em solo e co-op com progresso legítimo. As estrelas 2–3 medem otimização, não bloqueio de conteúdo.
4. Dimensione HP/inimigos usando Força, combate, stages e bosses atuais. Não escale treino/multiplicador permanente a ponto de desestabilizar os rebirths, Worlds, ranking ou precisão numérica. Favor moeda própria com usos definidos e uma fonte/sumidouro sustentável; qualquer reward deve vir do Config.
5. Resolva separadamente as regras de: melhor resultado por câmara, clear permanente, recorde de ciclo, número de estrelas válidas, recompensa recorrente, prêmio reivindicado e reset. O reset semanal pode renovar modificador, ranking e prêmio de ciclo; não apague clear permanente se o desenho confirmar a conclusão por domínio.
6. A simulação anterior apontou potencial de explosão de Força e exceder a precisão inteira/leaderboard se o Abismo adicionar horas de progressão de treino. Refaça estimativa com o Config real antes de aprovar qualquer bônus de Força/Vitórias.

Não pare o trabalho inteiro diante de uma lacuna pequena: faça a auditoria e avance código/integração independente. Se o valor final de economia, número de câmaras ou reset mudar materialmente a implementação e não houver decisão posterior no vault, apresente a proposta concreta ao Théo antes de gravar valores de balanceamento como aprovados.

### E. Contrato técnico esperado

Após conferir APIs e nomes reais do projeto, implemente na estrutura existente:

- `AbyssConfig`/Config para IDs, layout, waves, inimigos, requisito, tempo, modificador ativo, critérios de estrelas, recompensa e rotação/reset. Não espalhe tuning em UI/serviços.
- serviço server-side de sessão solo/co-op: entrada validada, composição de participantes, início, câmara, wave, timer, clear/fail/abandon, resultado e retry/seguir/sair; uma sessão por grupo, um personagem por participante e nenhum estado confiado ao cliente.
- remotes mínimos com payloads de intenção/IDs apenas. Cliente nunca envia dano, vida, tempo restante, resultado, estrela, recompensa, membro de sala ou autorização.
- instâncias de inimigos isoladas por jogador conforme o padrão de T05/T04. Toda mutação de HP e decisão de clear ocorre no servidor.
- salvamento idempotente por perfil/ciclo. Resgate duplicado, retry, remote repetido, saída, desconexão ou falha de save não duplica moeda/estrela/prêmio nem apaga progresso válido.
- HUD/UX para portal, escolha/visão do desafio, condição e bônus atuais, piso/câmara, cronômetro, ondas, estrelas, retry, saída e resultado. Use a estrutura de P08 que existe; não crie uma tela paralela se houver equivalente.
- UX móvel simples: objetivo, clear, timer, telegraphs e ação principal devem ser entendidos sem tutorial longo. Teste em tela pequena com jogador novo antes de acrescentar texto, botões ou sistemas.
- registro do estado de melhor clear/estrelas e da temporada com chave/versionamento e reset testável. Não limpar dados antigos sem migração segura.
- ranking só se o P08/Config atual e o escopo de lançamento o suportarem; validar privacidade, ordenação e reset. Se ausente, use um ranking de MVP finito e documente o que não será ativado, sem inventar leaderboard funcional só visual.

Para o ciclo de primeira entrega, prefira um modificador simples e legível (por exemplo, um efeito que muda o ritmo do combate e uma escolha individual entre poucos bônus) sobre sistemas de bênçãos gigantes. Os bônus não podem multiplicar o próprio multiplicador nem ultrapassar regras de dano existentes. Use sempre uma tabela de efeitos com limites e duração explícitos.

### F. Testes e prova

Prove fluxo completo no Studio com evidência de estado/Output, não só screenshot:

1. perfil liberado entra sozinho ou com grupo válido, inicia desafio e cada participante recebe um avatar controlável e inimigos corretos;
2. estágio bloqueado, perfil carregando e payload inválido recusam sem mutação;
3. um NPC morre, wave avança uma única vez, última wave encerra câmara e calcula estrelas usando tempo medido pelo servidor;
4. tempo, derrota/reset e saída produzem resultado correto; retry começa estado limpo;
5. câmara seguinte desbloqueia conforme regra; progresso após desconexão/retorno persiste;
6. primeiro prêmio, prêmio repetível da temporada, claim duplicado e erro de save não duplicam saldo;
7. participantes da mesma sessão colaboram; usuários em sessões distintas não compartilham inimigos, timer, clear, estrelas ou recompensa;
8. celular/PC: HUD e controles não cobrem ação nem timer;
9. ranking, loja de moeda e reset semanal/mensal só são aceitos depois de testados com configuração controlada.

Reutilize testes puros/headless das regras onde já houver suporte. Não use fake remoto ou dado de cliente para provar autoridade. Teste solo e co-op reais; dois participantes devem cooperar na mesma sessão, e outro grupo deve permanecer isolado.

### G. Obsidian, tasks e saída

Atualize `[[Tasks - Théo]]`, nota de execução T08, contrato e hub; alinhe P08 para cada participante controlar um boneco e preserve party/fila/co-op. Preserve histórico, datas e autoria. Marque só critérios medidos como prontos. Separe PASSOU/FALHOU/NÃO TESTADO, simulado/real, build/place e versionamento. Não publique o place.

Entregue: mecânica escolhida, fontes usadas, diferenças de Genshin para JLE, regras de reset/recompensa, arquivos/serviços alterados, matriz de testes com evidência, limites e todo débito que ainda impeça a tarefa de fechar. Não declare T08 completa se uma câmara não puder ser jogada do portal ao resultado.

## Referências

[[T08-Abismo-Pesquisa|Pesquisa do Abismo]] · [[15 - YouTube - Tizzy - 4 jogos virais e o fracasso de Boats Go Boom]] · [[00 - Conhecimento Consolidado]] · [[Tasks - Théo]] · [[Tasks - Pedro]] · [[Design - Core Loop e Sistemas]] · [[Contrato de Integração - Back x Front]]
