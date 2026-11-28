---
tipo: pesquisa-design
projeto: Justice League Evolution
tarefa: T08
atualizado_em: 2026-11-28
status: brief-aprovado-pelo-usuario-valores-em-auditoria
tags: [roblox, justice-league-evolution, T08, abismo, genshin, design]
---

# T08 — Abismo: pesquisa e adaptação

## Diretriz explícita do Théo — 28/11/2026

O modo do JLE deve se inspirar fortemente na estrutura e nas mecânicas do Abismo Espiral de Genshin Impact. O co-op continua: vários jogadores podem entrar juntos, mas cada jogador controla **um único boneco/herói**. Não há formação ou troca de quatro personagens por jogador. Esta decisão mantém grupos de 1–4 pessoas do desenho antigo de T08 e esclarece que o limite se refere a participantes, não a unidades controladas por uma pessoa. A referência visual enviada é um portal circular de energia azul/ciano para comunicar uma dimensão de desafio; serve apenas como inspiração visual, não como exigência de cópia de ativos de Genshin.

## Estado interno do JLE

- `research/progressao-sim/RELATORIO-DECISAO.md`, seção “Abismo: bloqueio de design”, registra que a referência interna deixava em aberto o número de andares, estrelas por câmara, cronômetro e vida. A condição proposta naquele relatório (vencer todas as câmaras com ao menos 1 estrela em rota F2P, salvando conclusão permanente e resetando placar/recompensa sazonal) ainda era proposta, não decisão.
- O quadro de Théo enumera grupo/fila/party e escalonamento de HP por tamanho do grupo. Mantê-los, garantindo que cada participante controle apenas um personagem.
- O quadro de Pedro define arte/UI para portal, andares/câmaras, arenas de chefe, modificador, party, fila, resultado, ranking e loja do Abismo. Preservar esses fluxos.
- O código atual do place e o Config são fonte de verdade para T01–T11, heróis, economia, etapas e inimigos. Não foi feita auditoria do DataModel do Studio nesta pesquisa. Números antigos de Config e de simulação não são valores aprovados para HP, timer ou prêmios do Abismo.

## O que faz o Abismo Espiral funcionar

1. **Progressão em camadas:** pisos/andares divididos em câmaras curtas encadeadas; concluir uma câmara abre a próxima. A organização permite tentar um trecho de cada vez e dá metas locais claras.
2. **Domínio de desempenho:** cada câmara dá até três estrelas, normalmente conforme tempo restante; algumas variações usam objetivo de defesa. A recompensa total soma marcos de estrelas, sem tornar o clear simples binário.
3. **Ameaças planejadas:** ondas, composição/inimigos e chefes fazem a decisão de alvo e posicionamento importar. A dificuldade muda por ciclo para evitar que uma única estratégia resolva tudo para sempre.
4. **Bênçãos/modificadores:** ofertas antes do desafio e um efeito de ciclo alteram a prioridade ou recompensa do combate. A escolha dá autoria ao jogador e uma forma legível de adaptar a tentativa.
5. **Progresso/recompensa em camadas:** clear de câmara e estrelas contam separadamente; avanço permanente, melhor marca pessoal, placar da temporada e recompensa recorrente não precisam compartilhar a mesma regra de reset.
6. **Aprendizado e retomada:** falhar/repetir é barato, a regra do modificador fica visível antes da entrada e o jogador pode reiniciar uma tentativa sem perder progresso já salvo.

## O que deve mudar no JLE

- Um personagem controlado por jogador por tentativa; não copiar seleção de duas equipes, troca de personagens, energia elemental ou reações de Genshin. Vários participantes podem cooperar; a sinergia deve vir dos heróis individuais e modificadores de grupo já compatíveis com o JLE.
- Os heróis atuais são registrados primariamente como multiplicadores de treino. Não presumir que escolher um herói aumenta dano; o `Config` e a regra de combate são a autoridade. Se a fantasia visual do Abismo representar o herói, confirmar que a skin/rig está realmente equipada.
- O combate de T04/T05 já tem interfaces e estado privados por jogador. Reutilizar as regras sem criar um segundo sistema paralelo de HP ou combate. Só membros validados da sessão co-op podem interagir com seus inimigos; sessões distintas permanecem isoladas.
- Evitar recompensas que escalem treino de modo explosivo. O relatório da simulação chama atenção para a curva de Força e limite numérico/leaderboard; preferir moeda própria de Abismo para cosméticos/benefícios limitados e recompensa de Vitórias com budget verificado.
- Fazer o primeiro ciclo integral curto e compatível com a sessão de tester. O número de pisos/câmaras deve seguir capacidade real de implementação e reutilização de NPCs, não copiar automaticamente os 12 pisos de Genshin.

## Fontes consultadas

- [HoYoverse Help Center — calendário e reset](https://support.hoyoverse.com/hc/en-us/articles/50333950598553-When-does-the-Spiral-Abyss-reset-and-what-are-the-rewards): a página atual consultada informa refresh no dia 16 e alerta que recompensa não reivindicada não passa para o ciclo seguinte. Referência oficial para a separação entre ciclo, reset e prazo de claim.
- [Genshin Impact Wiki — Spiral Abyss](https://genshin-impact.fandom.com/wiki/Spiral_Abyss): estrutura Corridor (1–8) e Moon Spire (9–12), leis/bênçãos e resets. Use como índice de mecânicas; a página é comunitária e Fandom bloqueou a abertura automatizada completa nesta sessão.
- [KeqingMains — Newbie Guide](https://keqingmains.com/misc/newbie-guide/): resume 12 pisos, três câmaras por piso e distinção entre conteúdo único do Corridor e conteúdo recorrente do Spire.
- [HoYoverse oficial — atualização 5.1](https://genshin.hoyoverse.com/m/en/news/detail/126305): documenta a regra de atalhos de recompensa por full clear; exemplo de como recompensa pode reconhecer domínio anterior.
- [KQM Theorycrafting Library — Ley Line Disorders](https://library.keqingmains.com/combat-mechanics/spiral-domains/ley-line-disorders): referência técnica comunitária para efeitos de piso com temporização e sua relação com combate.
- [HoYoLAB — guia 7.0 do piso 12](https://www.hoyolab.com/article/40583130): guia texto/vídeo comunitário recente para observar leitura de modificador, composição de inimigos e estratégia por câmara; a própria nota do autor declara ser um rascunho, então não é fonte única de regras.
- [Vídeo — guia prático do Floor 12 versão 7.0](https://www.youtube.com/watch?v=MI6-pWmffWA): demonstra a leitura de câmara, chefe/inimigos e resposta de build numa versão recente. Bom para estudar telegraph, ritmo e densidade; formação de time é intencionalmente excluída no JLE.
- [Vídeo — guia de Floor 12 setembro/2026](https://www.youtube.com/watch?v=C8Uq3opgJrI): análise recente de câmara e objetivo; útil para comparar dificuldade e alvos, mas continua sendo gameplay de um ciclo específico, não regra permanente.
- [Vídeo — versão 5.6 Floor 12](https://www.youtube.com/watch?v=ozXgqZF0ebU): demonstra uma execução completa com recomendações e composição de equipe; mais antigo, útil para entender estrutura de uma tentativa e condições de estrelas, não para inimigos atuais.
- [Guia Teyvat Almanac, revisto 05/09/2026](https://teyvatalmanac.com/guides/spiral-abyss/): visão moderna de estrelas por clear time/objetivo, pisos 9–12 como loop de fim de jogo e mudanças periódicas. Fonte secundária.

## Riscos de interpretação

- A frequência histórica do reset mudou: guias antigos mencionam dias 1 e 16; o artigo atual de suporte da HoYoverse consultado indica a fase da Moon Spire no dia 16. No JLE, use o próprio `Config`/contador do servidor e uma cadência aprovada — não copie datas nem recompensas de Primogem.
- A proposta não autoriza copiar nomes, personagens, arte, áudio, mapas ou texto de Genshin. Adaptar a estrutura abstrata e produzir visual/identidade do JLE.
- As estrelas do JLE devem avaliar habilidade e força de um herói só; não punir quem não possui pets/monetização ou um herói específico. A condição mínima de conclusão deve ser atingível em perfil F2P com teste de força real.
- Especificar separadamente: clear permanente, melhor número de estrelas por câmara, recorde de temporada, recompensa já reivindicada, moeda do Abismo e o que reseta. Reentrada/retry não pode duplicar prêmio.
