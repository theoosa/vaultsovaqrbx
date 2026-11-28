---
tipo: tasks
projeto: Justice League Evolution
responsavel: Théo
papel: back-end, mecânicas, animação, prompts, sistema inovador
atualizado_em: 2026-11-22
tags: [roblox, justice-league-evolution, tasks, sistema-solar/lua, orbita/p6]
orbita: lua
planeta: ["[[Planeta 6 - Métricas e Processo]]", "[[Planeta 7 - Produção - Arte e Técnica]]"]
---

# Quadro de execução — Théo

Hub: [[Projeto - Justice League Evolution]] · Design: [[Design - Core Loop e Sistemas]] ·
Contrato: [[Contrato de Integração - Back x Front]] · Pedro: [[Tasks - Pedro]] ·
Agenda: [[Cronograma - Testers 25-11 e Lançamento 26-11]]

## Como usar

- Os códigos T01–T17 são fixos e aparecem na agenda. Cada linha abaixo é um passo menor da task.
- Faça os passos na ordem; marque [x] e registre a data.
- Uma task só fecha quando o resultado verificável no fim foi alcançado.
- Se uma dependência não estiver pronta, marque ⚠️ bloqueado por [código] e avance para outra task liberada.
- O escopo inteiro continua no lançamento. Os passos organizam a execução; não são cortes.
- Théo prepara prompts e fichas de referência; Pedro gera, modela e valida os assets. Isso aplica a divisão pedida pelo Théo e substitui a instrução antiga que mandava cada um preparar os próprios prompts.

## Mapa rápido

| Quando | Código | Resultado | Depende de |
|---|---|---|---|
| Dom 22 | T01 | Projeto, Config e dados salvos; lacunas do contrato fechadas | — |
| Dom 22–Seg 23 | T17 | Pacotes de prompts entregues ao Pedro | P01 |
| Seg 23 | T02–T04 | Treino, rebirth e combate funcionando | T01; P02/P04 |
| Seg 23 | T16 | Sistema inovador definido e especificado | Decisão do Théo |
| Ter 24 | T05–T08 | Gotham jogável; personagens; Abismo integrado | T01–T04; P03–P08 |
| Qua 25 manhã | T09–T12 | Pets, retenção, monetização e analytics | T01; P07/P10/P11 |
| Qua 25 tarde | T13 | Build pronto e testado pelos testers | T02–T12, T16–T17; P02–P12/P15 |
| Qui 26 | T14–T15 | Correções, publicação e evento de lançamento | T13; P13 |

## Domingo 22/11

### T01 · Estrutura, Config, contrato e save

**Objetivo:** criar a base comum para sistemas, mapa e UI.

1. [ ] T01.1 — Fechar lacunas de integração
   - Conferir o contrato.
   - Acrescentar nomes e payloads que faltam: pedido de ataque; compra/abertura de ovos e pets; resgate de códigos; grupo/fila/estado/resultado do Abismo; dados de presentes, pets, códigos e moeda/progresso do Abismo; eventos do funil.
   - Manter o contrato como fonte única e avisar Pedro quando estiver atualizado.
2. [ ] T01.2 — Criar estrutura do projeto
   - Pastas de Config, dados, serviços, remotes e assets conforme o contrato.
   - Conferir grafia dos nomes e caminhos usados pelo mapa/UI.
3. [ ] T01.3 — Montar Config
   - Valores de treino, rebirth, etapas 1–30, inimigos, chefes, personagens, pets, ovos, recompensas e Abismo.
   - Não deixar valores de balanceamento espalhados nos scripts.
4. [ ] T01.4 — Definir perfil do jogador
   - Força, Vitórias, Rebirths, Mundo, EtapaMax, herói, personagens, pets, presentes, códigos e progresso/moeda do Abismo.
5. [ ] T01.5 — Carregar/salvar com proteção
   - Carregar ao entrar, travar sessão concorrente, autosalvar e salvar ao sair.
   - Não substituir dados válidos por perfil vazio após falha.
6. [ ] T01.6 — Conferir persistência
   - Ganhar Força, Vitórias e item, sair/voltar e conferir tudo.
   - Conferir sessão em outro servidor e falha de save.

**Pronto quando:** projeto abre, contrato não tem lacuna bloqueadora e dados permanecem após sair/voltar.

## Domingo 22/11 a segunda 23/11

### T17 · Pacotes de prompts para os assets do Pedro

**Objetivo:** Pedro recebe prompts copiáveis, com estilo e identidade de cada asset definidos.

1. [ ] T17.1 — Criar molde de prompt
   - Definir estilo compartilhado, proporção, paleta, silhueta, detalhe, limites para Roblox e elementos proibidos.
   - Regra de fidelidade: versão/arte de quadrinhos indicada no Design; não misturar filme, desenho e HQ.
2. [ ] T17.2 — Escrever fichas dos 24 personagens
   - Uma ficha por personagem da seção 5 do Design.
   - Traje, cores, emblema, silhueta, acessórios.
   - Incluir cadeira/detalhes do Wally, armadura dourada/asas da Mulher-Maravilha, armadura Dawn of DC do Arrow e visual do Darkest Knight sem terror explícito.
3. [ ] T17.3 — Escrever fichas de inimigos e chefes
   - Gangues, Pinguim, Charada, Coringa, capangas LexCorp, robôs, alienígenas, Lex armado, Metallo e Brainiac.
   - Combate cartunesco, apropriado à classificação etária.
4. [ ] T17.4 — Escrever fichas de pets
   - Fazer depois que P10 fechar os nomes dos dez pets.
5. [ ] T17.5 — Entregar e versionar
   - Numerar prompts com os mesmos IDs de modelo de Pedro.
   - Registrar referências e características que não podem ser alteradas.

**Pronto quando:** Pedro consegue gerar todos os assets listados sem inventar prompt ou nome.

## Segunda 23/11

### T02 · Treino e Força

1. [ ] T02.1 — Conectar estações do mapa; ler Mult e RebirthMin.
2. [ ] T02.2 — Implementar ganho passivo por tick na estação válida.
3. [ ] T02.3 — Implementar clique de treino com limite de taxa no servidor.
4. [ ] T02.4 — Aplicar base × rebirth × herói × pets × boosts pelo Config.
5. [ ] T02.5 — Replicar Forca para HUD, lojas e muros.

**Pronto quando:** estações com multiplicadores diferentes concedem o esperado; spam do cliente não acelera o ganho.

### T03 · Rebirth

1. [ ] T03.1 — Validar requisito de Força pelo Config.
2. [ ] T03.2 — Zerar Força e manter Vitórias, personagens e pets.
3. [ ] T03.3 — Incrementar Rebirths e atualizar multiplicador.
4. [ ] T03.4 — Liberar estações, slots de pet e Mundo 2 conforme Design/Config.
5. [ ] T03.5 — Salvar o resultado e notificar a UI.

**Pronto quando:** rebirth elegível aplica as liberações, preserva itens e persiste; tentativa sem requisito falha.

### T04 · Combate

1. [ ] T04.1 — Implementar pedido de ataque com nome/payload do contrato.
2. [ ] T04.2 — Validar etapa ativa, alvo do jogador, alcance e cadência.
3. [ ] T04.3 — Calcular dano no servidor; não aceitar dano enviado pelo cliente.
4. [ ] T04.4 — Replicar vida, derrota e estado de chefe para barra/UI.
5. [ ] T04.5 — Ligar evento de feedback: número, impacto, hit-stop, som e combo.

**Pronto quando:** ataque válido reduz vida conforme Config; alvo alheio e spam não alteram estado.

### T16 · Sistema inovador

**Objetivo:** implementar a mecânica diferenciadora decidida pelo Théo; não escolher automaticamente uma ideia antiga.

1. [ ] T16.1 — Fechar ideia em uma página: ação do jogador, quando ocorre, progressão, recompensa e diferencial.
2. [ ] T16.2 — Definir fronteira com Pedro: mapa, modelo, UI, animação/efeito; atualizar contrato.
3. [ ] T16.3 — Implementar regra no servidor, com valores no Config e validação.
4. [ ] T16.4 — Integrar e testar o fluxo do início à recompensa.

**Pronto quando:** brief fechado, assets/UI de Pedro conectados e fluxo completo testado. A ideia precisa ser fechada cedo para a implementação e P15 entrarem na agenda.

## Terça 24/11

### T05 · Etapas individuais e Vitórias

1. [ ] T05.1 — Criar estado separado por jogador: etapa, wave, inimigos e progresso.
2. [ ] T05.2 — Isolar inimigos: cada jogador vê/acerta os seus; ninguém altera a corrida alheia.
3. [ ] T05.3 — Executar etapas normais com duas waves de quatro; avançar quando wave limpa.
4. [ ] T05.4 — Executar só o chefe em 5/10/15 e 20/25/30.
5. [ ] T05.5 — Implementar muro, entrada, Força recomendada sem bloqueio e pad.
6. [ ] T05.6 — Pad paga somente a maior etapa limpa e encerra corrida; morte não dá nem tira nada.
7. [ ] T05.7 — Testar avançar, coletar, morrer, resetar e tentar coletar sem limpar.

**Pronto quando:** corrida completa funciona com todas as regras acima.

### T06 · Animações

1. [ ] T06.1 — Combo de ataque do jogador, sincronizado com impacto.
2. [ ] T06.2 — Pose/animação de treino.
3. [ ] T06.3 — Reação ao golpe e derrota dos inimigos.
4. [ ] T06.4 — Intro e ataques telegrafados de Pinguim, Charada e Coringa.
5. [ ] T06.5 — Intro e ataques de Lex, Metallo e Brainiac.
6. [ ] T06.6 — Conferir no Studio nos rigs reais; corrigir proporção, membros e leitura dos ataques.

**Pronto quando:** ataque, treino, reação e seis chefes funcionam nos rigs recebidos.

### T07 · Heróis jogáveis

1. [ ] T07.1 — Validar compra em sequência, saldo e IDs no servidor.
2. [ ] T07.2 — Equipar o modelo do Pedro com nome igual ao Config.
3. [ ] T07.3 — Aplicar multiplicador ao equipar/desequipar.
4. [ ] T07.4 — Atualizar HeroiAtual e inventário para a UI.
5. [ ] T07.5 — Salvar compra/equipamento e testar reconexão.

**Pronto quando:** compra, avatar e treino mudam corretamente e persistem.

### T08 · Abismo cooperativo

**Esclarecimento do Théo em 28/11/2026:** manter co-op com vários jogadores (o quadro registra 1–4 pessoas), cada um controlando um único boneco/herói. Não há time de quatro personagens por jogador nem troca de personagens.

1. [ ] T08.1 — Validar entrada solo/grupo/fila, requisito e limite de 1–4 participantes; um boneco por participante.
2. [ ] T08.2 — Criar sessão/grupo isolado; tratar saída, desconexão e liderança.
3. [ ] T08.3 — Criar andares/câmaras com inimigos/chefes reciclados e vida escalada pelo grupo.
4. [ ] T08.4 — Medir cronômetro e conceder 1–3 estrelas via Config.
5. [ ] T08.5 — Aplicar modificadores/bênçãos e reset de ciclo sem apagar progresso permanente aprovado.
6. [ ] T08.6 — Conceder Vitórias/moeda do Abismo com claim idempotente e limites econômicos provados.
7. [ ] T08.7 — Integrar resultado, melhor marca, ranking e loja de moeda conforme sistemas realmente disponíveis.
8. [ ] T08.8 — Testar solo, co-op, saída, retry, recompensa, reset e isolamento entre grupos.

Pesquisa e prompt: [[T08-Abismo-Pesquisa|T08 Abismo — pesquisa]] · [[T08-Prompt-Mestre-Abismo|Prompt mestre T08]].

**Pronto quando:** jogadores concluem as câmaras em solo ou co-op, cada um com um boneco, recebem estrelas/recompensas uma vez e grupos distintos não compartilham estado.

## Quarta 25/11 — manhã e testers

### T09 · Sistema de pets

1. [ ] T09.1 — Validar ovo, mundo, custo, chances e raridades pelo Config.
2. [ ] T09.2 — Sortear no servidor e enviar resultado à UI pelo evento do contrato.
3. [ ] T09.3 — Validar compra, posse, equipamento e slots de rebirth.
4. [ ] T09.4 — Aplicar multiplicador de pet ao treino.
5. [ ] T09.5 — Persistir inventário/equipamento e ligar à animação do Pedro.

**Pronto quando:** comprar, sortear e equipar funciona sem confiar no cliente e persiste.

### T10 · Recompensas e retorno

1. [ ] T10.1 — Like/favorito/grupo: validar elegibilidade e resgate único.
2. [ ] T10.2 — Presentes aos 5/10/20/30/45/60 min; controlar cada marco uma vez.
3. [ ] T10.3 — Códigos: validar código, prazo, limite e duplicidade.
4. [ ] T10.4 — Diária de sete dias; controlar virada do dia e sequência.
5. [ ] T10.5 — Rankings de Força/Vitórias sem confiar em valor do cliente.

**Pronto quando:** todas as recompensas elegíveis são concedidas uma vez e aparecem corretamente.

### T11 · Monetização

1. [ ] T11.1 — Registrar passes/produtos do Design e IDs no catálogo/Config.
2. [ ] T11.2 — ProcessReceipt idempotente; recibo repetido não duplica prêmio.
3. [ ] T11.3 — Aplicar passes/consumíveis e testar propriedade e reentrega.

**Pronto quando:** compra confirmada concede o benefício certo; IDs só são criados/publicados com o OK do Théo.

### T12 · Analytics

**Depende de:** os eventos medidos precisam existir em T02, T03, T05, T07 e T09.
**Destrava:** T13 (funil conferido no playtest).

1. [ ] T12.1 — Definir eventos e nomes comuns para entrada, treino, etapa, vitória, herói, rebirth e Mundo 2.
2. [ ] T12.2 — Registrar o primeiro evento por jogador sem enviar dados pessoais desnecessários.
3. [ ] T12.3 — Registrar progressão e abandono por etapa para análise do funil.
4. [ ] T12.4 — Conferir eventos em sessão de teste e consultar a sequência no Analytics.

**Pronto quando:** uma sessão completa produz sequência consultável dos marcos do funil.

Prompt e pesquisa: [[T12-Prompt-Mestre-Claude|T12 Prompt Mestre Claude]] · [[T12-Analytics-Pesquisa|T12 Analytics e funil Pesquisa]].

### T13 · Build de testers

1. [ ] T13.1 — Preparar fluxo: treino, combate, pad, herói, pet, rebirth, Mundo 2 e Abismo.
2. [ ] T13.2 — Confirmar integração de todas as partes usando o contrato.
3. [ ] T13.3 — Testar PC, celular fraco e sem som.
4. [ ] T13.4 — Registrar defeito com passo, esperado, observado e dispositivo.
5. [ ] T13.5 — Classificar bloqueio: impede jogar; quebra progresso; UI/visual; polimento.

**Pronto quando:** build completo foi percorrido e existe lista reproduzível de defeitos.

## Quinta 26/11

### T14 · Correções e publicação

1. [ ] T14.1 — Corrigir bloqueios de save/progresso.
2. [ ] T14.2 — Corrigir bloqueios de combate/etapa/recompensa.
3. [ ] T14.3 — Corrigir problemas de integração com mapa/UI/modelos.
4. [ ] T14.4 — Reexecutar o fluxo afetado após correção.
5. [ ] T14.5 — Publicar build testado e conferir servidor ao vivo.

**Pronto quando:** versão publicada é a testada e servidor real completa uma partida.

### T15 · Admin abuse

1. [ ] T15.1 — Criar boost global 2x/3x com duração e mensagem no Config.
2. [ ] T15.2 — Restringir a operador autorizado, registrar início/fim e impedir duplicidade.
3. [ ] T15.3 — Ensaiar em servidor privado, preparar anúncio e executar no lançamento.

**Pronto quando:** operador autorizado liga/desliga o evento sem prêmio duplicado.
