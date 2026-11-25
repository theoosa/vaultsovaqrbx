---
tipo: tasks
projeto: Justice League Evolution
responsavel: Théo
papel: back-end, mecânicas, animação, sistema inovador
atualizado_em: 2026-11-23
tags: [roblox, justice-league-evolution, tasks, sistema-solar/lua, orbita/p6]
orbita: lua
planeta: ["[[Planeta 6 - Métricas e Processo]]", "[[Planeta 7 - Produção - Arte e Técnica]]"]
---

# Tasks — Théo

Hub: [[Projeto - Justice League Evolution]] · Design: [[Design - Core Loop e Sistemas]] · Contrato: [[Contrato de Integração - Back x Front]] · [[Tasks - Pedro]] · [[Cronograma - Testers 25-11 e Lançamento 26-11]]

## Como trabalhar neste quadro
- Cada linha numerada é uma entrega verificável. Marque a caixa só quando o critério **Pronto quando** for verdadeiro.
- Registre bloqueios sob a tarefa (`⚠️ bloqueio: ...`) e dependências como `⏳ aguardando Pxx`.
- **Théo define e escreve os prompts de geração**; Pedro produz interface, mapas e modelos usando esses prompts. Théo integra mecânicas e scripts no contrato compartilhado.
- Nenhuma tarefa ou entregável do escopo original foi removida. A divisão em subtarefas serve para tornar progresso, ordem e pendências visíveis.

## Domingo 22/11 — fundação e preparação

### T01 · Fundação, configuração e persistência
- [x] T01.1 Criar o place do jogo e as pastas compartilhadas conforme o Contrato.
- [x] T01.2 Criar ReplicatedStorage.Shared.Config para valores de treino, rebirth, etapas, heróis, pets, preços e recompensas.
  - [x] Centralizar parâmetros de treino, estações, rebirth e liberação de mundos.
  - [x] Configurar as 30 etapas, as duas curvas de progressão, os seis chefes e a regra de prêmio da maior etapa.
  - [x] Catalogar 24 heróis com IDs, desbloqueios, preços e multiplicadores de treino.
  - [x] Definir probabilidades, bônus, slots, ovos, presentes, diária e códigos.
  - [x] Registrar a lista de IDs provisórios dos pets e a dependência P10.1 para os nomes finais.
  - [x] Salvar o módulo e documentar os números e o handoff em [[T01.2 - Config v0 e Handoff para Claude]].
  **Pronto quando:** o módulo central existe no place salvo e seus valores e pendências estão documentados.
- [x] T01.3 Criar os serviços/módulos de servidor e remotes com nomes do Contrato.
- [x] T01.4 Definir esquema de dados versionado: Força, Vitórias, Rebirths, EtapaMax, mundo, inventários, pets equipados, presentes/códigos resgatados e progresso do Abismo.
- [x] T01.5 Implementar carregamento, sessão exclusiva, tratamento de falha, autosave e salvamento no encerramento.
- [x] T01.6 Inicializar atributos replicados e inventários para jogador novo e dados antigos.
✅ 23/11 (Claude): implementado e testado no Studio com DataStore **simulado**. Place salvo no Team Create (versão 14), sem publicar. Detalhes em [[T01.3-T01.6 - Save e Dados do Jogador]].
⏳ Falta só o teste com **DataStore real**, que precisa de um universo de teste separado.
**Pronto quando:** entrar, alterar progresso, sair e voltar mantém os dados; dois servidores não sobrescrevem a mesma sessão.

### T17 · Pacotes de prompts e especificações para produção do Pedro
- [ ] T17.1 Definir guia visual comum: estilo, proporções, materiais, paleta, nível de detalhe e restrições etárias.
- [ ] T17.2 Escrever prompts individuais para os 24 heróis usando a lista aprovada no Design; nomes de saída iguais aos IDs do Config.
- [ ] T17.3 Escrever prompts para famílias de inimigos e os seis chefes, com variações legíveis por mundo/etapa.
- [ ] T17.4 Escrever prompts dos dez pets após Pedro definir e registrar a lista de espécies em P10.1.
- [ ] T17.5 Entregar para Pedro pacote com prompt, referência, nome de arquivo/ID, rig, escala e checklist de importação por ativo.
**Pronto quando:** Pedro consegue gerar cada ativo sem adivinhar estilo, nome, rig ou destino; listas e IDs batem com Config e Contrato.

## Segunda 23/11 — progressão e combate

### T02 · Treino e Força
- [x] T02.1 Configurar estações com multiplicador e requisito mínimo de rebirth (valores/teste: [[T02 - Fórmula de Treino e Handoff para Claude]]).
- [x] T02.2 Implementar treino por clique validado e limitado pelo servidor.
- [x] T02.3 Implementar ganho contínuo/parado previsto no Design, validado no servidor.
- [x] T02.4 Calcular ganho com base, rebirth, herói, pets e boosts definidos no Config.
- [x] T02.5 Atualizar atributo `Forca` e informar a UI quando o valor mudar.
- [x] T02.6 Testar taxa passiva, clique, limites, rebirth/estação e tempo até marcos no Studio; registrar resultados na nota T02.
✅ 22/11 (Claude): implementado e verificado no Studio, place salvo (versão 8). Base 2,5/s; 100 de Força parado em 40,0 s; grupo verificado com conta real; botão de celular testado no emulador. Detalhes na nota T02.
✅ 23/11: o save da T01 já está ligado — a Força do treino vai para o perfil e é salva (testado com DataStore simulado).
⏳ Fechamento final da T02 aguarda só a **medição manual do Théo até 1.000**.
**Pronto quando:** oito verificações do [[T02 - Fórmula de Treino e Handoff para Claude]] passam no Studio, sem ganho forjado ou fora da estação, e os tempos de progressão ficam dentro das metas ou têm ajuste justificado.

### T03 · Rebirth
- [x] T03.1 Validar requisito e pedido no servidor.
- [x] T03.2 Zerar Força e aplicar multiplicador permanente conforme Config.
- [x] T03.3 Liberar estação e slots de pet correspondentes.
- [x] T03.4 Liberar acesso ao Mundo 2 conforme regra aprovada.
- [x] T03.5 Persistir resultado e emitir confirmação para HUD/toast.
✅ 23/11 (Claude): implementado e testado no Studio com DataStore **simulado** (46 testes da lógica pura + 18 casos em Play, todos OK). Place salvo no Team Create (versão 21), sem publicar. Config de 23/11: 1º rebirth em 110 de Força, requisito ×4, treino ×3 por rebirth. Atributos e toasts para a UI em [[Contrato de Integração - Back x Front#Rebirth (T03, implementado em 23/11)]].
⏳ Ficam com outras tasks: portal do Mundo 2 (mapa do Pedro), T05 chamar `RebirthService.refreshProgression` ao vencer etapa, tela de Rebirth (P04) e o significado do "×" do HUD (`MultTotal`).
**Pronto quando:** rebirth válido aplica todas as mudanças uma vez; inválido não altera dados.

### T04 · Combate e sensação de impacto
- [ ] T04.1 Receber pedido de ataque e validar estado, alvo, alcance e intervalo no servidor.
- [ ] T04.2 Calcular e aplicar dano exclusivamente no servidor.
- [ ] T04.3 Implementar sequência de combo e variação de dano configurável.
- [ ] T04.4 Exibir números de dano e feedback de hit-stop/impacto.
- [ ] T04.5 Ajustar pitch/feedback progressivo do combo e variação prevista no Design.
- [ ] T04.6 Integrar animação de ataque ao estado do personagem.
🟡 25/11 (Claude): lógica pura do combate feita e testada (`Shared.CombatRules`, 31/31), **não ligada ao jogo**. Place salvo (versão 23), sem publicar. Detalhes em [[T04 - Combate - Execução 25-11]].
⚠️ bloqueio: a T05 (etapas, inimigos, HP e dono da corrida) não existe no place; o combate não pode ser ligado nem testado sem ela.
⏳ aguardando decisão do Théo: ganho de Força por evento, raio da área, intervalo do ataque manual e regra do combo.
**Pronto quando:** ataque válido causa dano sincronizado; spam, alvo inválido e dano adulterado são rejeitados.

## Terça 24/11 — conteúdo jogável

### T05 · Etapas individuais e recompensa de Vitórias
- [ ] T05.1 Validar entrada na etapa pelo muro e requisito de Força.
- [ ] T05.2 Criar estado individual por jogador: mundo, etapa, wave, inimigos vivos e chefe.
- [ ] T05.3 Gerar duas waves de quatro inimigos e avançar só após limpar a wave.
- [ ] T05.4 Gerar chefe sozinho nas etapas 5, 10 e 15 de cada mundo.
- [ ] T05.5 Manter inimigos e dano privados para o jogador dono; validar ações no servidor.
- [ ] T05.6 Concluir etapa e mostrar pad para coletar Vitórias.
- [ ] T05.7 Aplicar regra de melhor etapa: recompensa da etapa atual substitui a anterior; não somar recompensas de etapas anteriores.
- [ ] T05.8 Ao coletar, retornar ao lobby; ao morrer, retornar sem perder nem ganhar progresso/recompensa.
- [ ] T05.9 Configurar 15 etapas por mundo (Mundo 1 etapas 1–15; Mundo 2 etapas 16–30).
**Pronto quando:** um jogador completa começo ao fim, recolhe a recompensa correta e outro jogador não vê seus inimigos.

### T06 · Animações
- [ ] T06.1 Animação de treino por estação.
- [ ] T06.2 Animação de combo/ataque do jogador.
- [ ] T06.3 Reação de dano e morte/sumiço cartunesco de inimigos.
- [ ] T06.4 Intro do chefe para os seis chefes.
- [ ] T06.5 Ataques telegrafados e reação dos seis chefes.
- [ ] T06.6 Conferir retarget e reprodução em avatar/modelo real em Play.
**Pronto quando:** todas as animações do escopo reproduzem no rig final sem partes desconectadas nem estados presos.

### T07 · Personagens jogáveis
- [ ] T07.1 Configurar catálogo, ordem, custo e multiplicador para os 24 heróis.
- [ ] T07.2 Validar compra com Vitórias no servidor e impedir compra duplicada/custo negativo.
- [ ] T07.3 Implementar equipar herói possuído e troca de avatar com os modelos de Pedro.
- [ ] T07.4 Replicar `HeroiAtual` e multiplicador ao treino.
- [ ] T07.5 Persistir posse e herói equipado.
**Pronto quando:** comprar, equipar, reentrar e treinar mantém posse, avatar e multiplicador corretos.

### T08 · Abismo cooperativo opcional (escopo de lançamento)
- [ ] T08.1 Definir acesso pelo portal e requisito de entrada.
- [ ] T08.2 Criar grupo de 1–4 por convite/amigos e fila de matchmaking.
- [ ] T08.3 Criar ciclo de andar/câmara/ondas reutilizando inimigos e chefes existentes.
- [ ] T08.4 Controlar cronômetro e vida escalada por tamanho do grupo.
- [ ] T08.5 Calcular estrelas (1–3), conclusão e recompensa.
- [ ] T08.6 Implementar modificador semanal, ranking, loja/moeda e reset do ciclo.
- [ ] T08.7 Salvar progresso e validar resultado/recompensas no servidor.
**Pronto quando:** dois jogadores entram juntos, limpam uma câmara, recebem o mesmo resultado válido e a recompensa persiste.

## Quarta 25/11 — sistemas complementares e build de teste

### T09 · Pets
- [ ] T09.1 Configurar ovos por mundo, catálogo, raridade, custo e multiplicador.
- [ ] T09.2 Sortear no servidor com pesos do Config.
- [ ] T09.3 Comprar/abrir ovo e enviar `ResultadoOvo` para animação da UI.
- [ ] T09.4 Implementar inventário, equipar/desequipar, limite de slots por rebirth e multiplicadores.
- [ ] T09.5 Persistir pets, equipamentos e resultados; tratar espaço cheio.
**Pronto quando:** compra, sorteio, resultado, equipar e reentrada preservam o pet sem permitir sorteio pelo cliente.

### T10 · Presentes, códigos, diária e ranking
- [ ] T10.1 Recompensas por tempo de sessão com temporizador e resgate único.
- [ ] T10.2 Recompensa diária com janela/estado persistido.
- [ ] T10.3 Recompensas de like, favorito e grupo conforme verificações disponíveis.
- [ ] T10.4 Resgate de códigos com validação no servidor, expiração e uso único.
- [ ] T10.5 Ranking com fonte de dados definida e atualização segura.
**Pronto quando:** cada recompensa cumpre elegibilidade e não pode ser repetida por reenvio ou reentrada.

### T11 · Monetização
- [ ] T11.1 Configurar passes e produtos aprovados no Design, seção 9.
- [ ] T11.2 Implementar `ProcessReceipt` idempotente com persistência de recibos processados.
- [ ] T11.3 Ligar cada benefício comprado ao sistema correspondente.
- [ ] T11.4 Validar compra concedida, falha, reentrada e recibo repetido.
**Pronto quando:** recibo válido concede uma vez e compra não confirmada não concede benefício.

### T12 · Analytics/funil
- [ ] T12.1 Definir eventos e nomes comuns para entrada, treino, etapa, vitória, herói, rebirth e Mundo 2.
- [ ] T12.2 Registrar primeiro evento por jogador sem enviar dados pessoais desnecessários.
- [ ] T12.3 Registrar progressão e abandono por etapa para análise do funil.
- [ ] T12.4 Conferir eventos em sessão de teste.
**Pronto quando:** uma sessão completa produz sequência consultável dos marcos do funil.

### T13 · Playtest e build para testers
- [ ] T13.1 Percorrer conta nova do primeiro treino ao Mundo 2 e Abismo.
- [ ] T13.2 Verificar metas de tempo e primeiro ganho do Design.
- [ ] T13.3 Testar PC, celular de baixo desempenho e interface sem som.
- [ ] T13.4 Testar persistência, reconexão, dois servidores, remotes inválidos e compras.
- [ ] T13.5 Corrigir bloqueadores e preparar build/envio para testers.
**Pronto quando:** fluxo completo não tem bloqueador conhecido e a build de quarta está acessível aos testers.

## Quinta 26/11 — lançamento

### T14 · Correções e publicação
- [ ] T14.1 Consolidar feedback por severidade e reproduzir bugs.
- [ ] T14.2 Corrigir bugs bloqueadores e de perda/duplicação de progresso.
- [ ] T14.3 Fazer passagem final de PC/celular e confirmar versão publicada.
- [ ] T14.4 Publicar e conferir entrada de jogador novo e métricas básicas.
**Pronto quando:** experiência publicada abre e o fluxo central funciona na versão pública.

### T15 · Admin abuse/evento ao vivo
- [ ] T15.1 Criar comando restrito a IDs autorizados.
- [ ] T15.2 Implementar boost global 2x/3x com duração, aviso e encerramento.
- [ ] T15.3 Implementar acionamento de evento ao vivo e validar abuso/permissões.
**Pronto quando:** jogador sem permissão não executa comandos; evento começa e termina corretamente.

## Sistema inovador — desenho pendente, entrega mantida no escopo

### T16 · Sistema inovador
- [ ] T16.1 Théo define a proposta e regra central em [[Design - Core Loop e Sistemas#7. Sistema inovador ❓ (do Théo)]].
- [ ] T16.2 Especificar estados, dados, UI necessária, balanceamento e casos extremos.
- [ ] T16.3 Implementar módulo e integração de servidor.
- [ ] T16.4 Integrar a representação visual do Pedro e validar o ciclo completo.
**Pronto quando:** proposta aprovada pelo Théo está jogável, integrada e coberta por critérios de aceitação antes do lançamento.





