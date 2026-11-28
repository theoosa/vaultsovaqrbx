---
tipo: tasks
projeto: Justice League Evolution
responsavel: Théo
papel: back-end, mecânicas, animação, sistema inovador
atualizado_em: 2026-11-25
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

## ⚠️ Regra de ordem (25/11/2026)
Em 25/11 a T04 (combate) foi começada antes da T05 (etapas e inimigos), da qual ela depende, e ficou impossível de
testar. Para isso não se repetir:
1. **A ordem deste quadro é a ordem de execução.** Ela segue as dependências, não os dias. Os dias antigos ficam no
   [[Cronograma - Testers 25-11 e Lançamento 26-11]]; para as tasks do Théo, vale a ordem abaixo.
2. **Antes de começar qualquer task, conferir a linha "Depende de" no place real** (scripts, objetos, Config), não
   só nas caixas marcadas. Se uma dependência não existir: **parar e fazer a dependência primeiro, ou avisar o
   Théo**, em vez de construir a task pela metade.
3. Placeholder de mapa ou modelo **que segue o Contrato** não é dependência faltando (dá para trocar depois sem mudar
   código). Sistema de jogo faltando **é**.
4. Cada task diz o que **destrava**: ao terminar uma, a próxima é a primeira da ordem cujas dependências estão prontas.

## Mapa de dependências
```text
T01 ✅ → T02 ✅ → T03 ✅
T17 🟢 alinhada pelo Théo (25/11), fora da fila imediata → Pedro P05/P06/P10 → modelos para T06/T07/T09
T02 + T03 → T05 etapas/inimigos → T04 combate → T06 animações → T08 Abismo
                   ├→ T07 heróis ─┐
                   └→ T09 pets ───┴→ T10 recompensas → T11 monetização → T12 analytics → T15 admin
T16.1–T16.2 (decisão, cedo) ……… T16.3–T16.4 depois do loop jogável
Tudo → T13 playtest/build → T14 publicação
```

## Estado atual — 25/11/2026
- **T17:** Théo confirma que está alinhada; não repetir nem manter como próxima execução. As dependências de modelos P05 ainda precisam ser conferidas no place quando a troca visual de herói for fechada.
- **T05:** concluída e integrada com T04; relatório em [[T05 - Etapas - Execução 25-11]].
- **T04:** ligada, place v29 informado por Théo; manual 0,25 s, auto 0,65 s, raio 2. Som/animação e toque seguem pendentes; ver [[T04 - Combate - Execução 25-11]].
- **Próxima pela dependência:** T07 — Heróis jogáveis. Depois, T09; T06 exige o avanço das entregas de animação/modelos conforme a seção de dependências.

## Fase 0 — Fundação ✅
Base que tudo usa: dados, Força e rebirth.

### T01 · Fundação, configuração e persistência
**Depende de:** —
**Destrava:** todas as tasks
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

### T02 · Treino e Força
**Depende de:** T01 ✅
**Destrava:** T03, T04 (Força), T05 (comparar com Força recomendada), T06.1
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
**Depende de:** T01 ✅, T02 ✅
**Destrava:** estações por rebirth, slots da T09, acesso ao Mundo 2 (T05 chama `RebirthService.refreshProgression`)
- [x] T03.1 Validar requisito e pedido no servidor.
- [x] T03.2 Zerar Força e aplicar multiplicador permanente conforme Config.
- [x] T03.3 Liberar estação e slots de pet correspondentes.
- [x] T03.4 Liberar acesso ao Mundo 2 conforme regra aprovada.
- [x] T03.5 Persistir resultado e emitir confirmação para HUD/toast.
✅ 23/11 (Claude): implementado e testado no Studio com DataStore **simulado** (46 testes da lógica pura + 18 casos em Play, todos OK). Place salvo no Team Create (versão 21), sem publicar. Config de 23/11: 1º rebirth em 110 de Força, requisito ×4, treino ×3 por rebirth. Atributos e toasts para a UI em [[Contrato de Integração - Back x Front#Rebirth (T03, implementado em 23/11)]].
⏳ Ficam com outras tasks: portal do Mundo 2 (mapa do Pedro), T05 chamar `RebirthService.refreshProgression` ao vencer etapa, tela de Rebirth (P04) e o significado do "×" do HUD (`MultTotal`).
**Pronto quando:** rebirth válido aplica todas as mudanças uma vez; inválido não altera dados.

## Fase 2 — Loop jogável (treinar → lutar → Vitórias → gastar)
Nesta ordem exata: a T05 cria os inimigos e a corrida; só então a T04 liga o combate; com Vitórias reais, T07 e T09 dão onde gastá-las.

### T05 · Etapas individuais e recompensa de Vitórias
**Depende de:** T01 ✅, T02 ✅, T03 ✅. Mapa das etapas (P03) e modelos de inimigo (P06) **não bloqueiam o código**: até chegarem, usar geometria e rig R15 padrão seguindo os nomes do Contrato (como a T02 fez com as zonas) e trocar pelos do Pedro sem mudar o código
**Destrava:** **T04** (inimigos, HP, dono da corrida), T07 e T09 (Vitórias reais), T06.3–T06.5, T08, T10 (prêmio da melhor etapa), T12
- [x] T05.1 Validar entrada na etapa pelo muro e requisito de Força.
- [x] T05.2 Criar estado individual por jogador: mundo, etapa, wave, inimigos vivos e chefe.
- [x] T05.3 Gerar duas waves de quatro inimigos e avançar só após limpar a wave.
- [x] T05.4 Gerar chefe sozinho nas etapas 5, 10 e 15 de cada mundo.
- [x] T05.5 Manter inimigos e dano privados para o jogador dono; validar ações no servidor.
- [x] T05.6 Concluir etapa e mostrar pad para coletar Vitórias.
- [x] T05.7 Aplicar regra de melhor etapa: recompensa da etapa atual substitui a anterior; não somar recompensas de etapas anteriores.
- [x] T05.8 Ao coletar, retornar ao lobby; ao morrer, retornar sem perder nem ganhar progresso/recompensa.
- [x] T05.9 Configurar 15 etapas por mundo (Mundo 1 etapas 1–15; Mundo 2 etapas 16–30).
🟡 25/11 (Claude): T05.1–T05.9 testadas no Studio (DataStore simulado), **isolamento provado com 2 jogadores reais**; place versão 25, sem publicar. Detalhes em [[T05 - Etapas - Execução 25-11]].
✅ 25/11: "Pronto quando" cumprido depois da integração da T04: o jogador limpou a etapa **só lutando** (auto-ataque), coletou o prêmio certo, e o outro jogador não vê nem acerta os inimigos dele (teste com 2 clientes). ~~⏳ fechava quando a T04 estivesse ligada.~~
⚠️ lacunas sem dono: ataque dos inimigos contra o jogador; ~~viagem entre mundos (portal, `Mundo` do perfil, spawn do lobby de Metrópolis)~~ → feita em 26/11, ver abaixo.
✅ 26/11 (Claude): **viagem Gotham ↔ Metrópolis concluída no Studio** (place v65 salvo no Team Create, **não publicado**).
- **Remote:** `Remotes.IrParaMundo(n)`, ligado à tela `Mundos` do Pedro, sem mudar a UI.
- **Servidor:** `WorldService` + `WorldBootstrap`.
  - Valida o número do mundo e o acesso com `RebirthRules.canAccessWorld`, com limite de 1 pedido/s.
  - Muda só `Mundo` no perfil, encerra a corrida, leva ao `Mundo<n>.Lobby.Spawn` (posição escolhida só pelo servidor) e salva.
  - Ao entrar no jogo e ao renascer, o personagem vai ao Spawn do mundo salvo.
- **Etapas:** a corrida só abre na 1ª etapa do mundo ativo.
- **Comprovado em Play** (DataStore simulado):
  - acesso bloqueado recusado nas 3 combinações (R0/E0, R1/E14, R0/E15);
  - pedidos malformados descartados;
  - viagem válida salva e reaberta como reconexão: só `Mundo` mudou, além do contador de tempo jogado, que avança sozinho;
  - corrida aberta encerrada ao viajar;
  - treino só na estação do mundo ativo;
  - etapa de Gotham não abre estando em Metrópolis, e a etapa 16 abre;
  - respawn e carregamento no Spawn do mundo salvo;
  - perfil em Metrópolis sem acesso volta para Gotham;
  - clique real no botão "IR" da tela `Mundos`.
- **Limitações (não validadas):**
  - **DataStore real não testado.**
  - **Recusa de viagem com compra do pad 2× pendente: implementada, mas não exercitada no teste.**
- **Spawns provisórios** (`Placeholder`): Gotham em (0, 0, 0) e Metrópolis em (0, 0, −70). O Pedro pode mover mantendo o nome `Spawn`.
**Pronto quando:** um jogador completa começo ao fim, recolhe a recompensa correta e outro jogador não vê seus inimigos.

### T04 · Combate e sensação de impacto
**Depende de:** **T05** (inimigos com HP no servidor e dono da corrida) + decisões de combate do Théo (ganho de Força por golpe, raio, intervalo manual, combo). Lógica pura já pronta em `Shared.CombatRules`
**Destrava:** T06.2, T08, T13 (loop completo treinar → lutar → Vitórias)
- [x] T04.1 Receber pedido de ataque e validar estado, alvo, alcance e intervalo no servidor.
- [x] T04.2 Calcular e aplicar dano exclusivamente no servidor.
- [x] T04.3 Remover contador/estado de combo legado do combate; combo e variação de dano não existirão (decisão do Théo, 25/11).
- [x] T04.4 Exibir números de dano e feedback de hit-stop/impacto.
- [ ] T04.5 Definir feedback sonoro de um golpe repetido (sem pitch progressivo de combo; depende de SFX aprovado).
- [ ] T04.6 Integrar animação de ataque ao estado do personagem.
🟡 25/11 (Claude): lógica pura do combate feita e testada (`Shared.CombatRules`, 31/31), **não ligada ao jogo**. Place salvo (versão 23), sem publicar. Detalhes em [[T04 - Combate - Execução 25-11]].
✅ 25/11: a T05 já fornece inimigos reais, HP no servidor e dono da corrida (`StageService.getCombatSnapshot` / `applyEnemyDamage`). ~~⚠️ bloqueio: a T05 não existe no place.~~
✅ 25/11 (2ª execução, Claude): combate **ligado ao jogo** com os provisórios aprovados (raio 2, manual 0,25 s, auto 0,65 s, +0,625 Força por evento × esteira, combo só visual). Auto + manual (PC e controle), AoE, dano no HP da T05, ganho único, recusas e **isolamento com 2 jogadores** testados; uma etapa foi limpa só lutando. Place versão 27, sem publicar. Detalhes na seção 10 de [[T04 - Combate - Execução 25-11]].
↩️ 25/11 (Théo): correção de escopo — não existe combo. Um único ataque por personagem se repete a cada golpe; remover contador/estado legado do place em T04.3. Não haverá variação de dano. ⏳ Abertas: T04.3 (limpeza do código/UI legado), T04.5 (sem SFX aprovado), T04.6/T06.2 (uma animação de ataque por personagem, repetida a cada golpe). Toque no emulador NÃO TESTADO.
~~25/11 (ajuste do Théo): manual 0,25 → **0,65 s** (raio 2 e auto 0,65 mantidos). Medido: etapa normal **15,0 s** só no auto / **7,2 s** clicando no limite; chefe **18,9 s** / **9,1 s**. Se ainda ficar rápido no playtest, medir 0,85 s. Place versão 28. Ver seção 11 de [[T04 - Combate - Execução 25-11]].~~
↩️ 25/11 (Théo): **revertido para 0,25 s provisório** (v29). Cooldown, HP e raio só mudam junto com a curva dos primeiros ~10 min, depois de playtest. Referência: etapa normal 15,0 s só no auto. Ver seção 12 de [[T04 - Combate - Execução 25-11]].
**Pronto quando:** ataque válido causa dano sincronizado; spam, alvo inválido e dano adulterado são rejeitados.

### T07 · Personagens jogáveis
**Depende de:** T05 (Vitórias de verdade para comprar); T07.3 depende dos modelos P05 do Pedro
**Destrava:** multiplicador de herói no treino, T11, T13
- [x] T07.1 Revisar e aplicar a curva de multiplicadores de Gotham e validar a continuidade para Metrópolis; painel atual em [[T07.1 - Catálogo de Heróis]].
  ✅ 25/11 (Théo → Claude, v55): **painel de Metrópolis aplicado** (40× → 500×, preços do painel, todos disponíveis); 24 heróis conferidos, mult sempre crescente (32× → 40× na virada). Ver [[T07 - Heróis - Execução 25-11]].
  ✅ 25/11 (Claude): `MultiplierGrowthFactor = 1.08` aplicado no Config; 24 heróis 1–24, valores conferidos (1,08 / 2,52 / 2,72 / 6,34), catálogo sem mudança; treino com herói equipado testado (2,5 → 2,70 → 2,916/s, sem acumular); combate não recebe o bônus. Place versão 37, sem publicar. Ver [[T07.1 - Catálogo de Heróis]].
  🟡 25/11: os novos estudos e o painel de Gotham foram registrados; ainda não aplicados. Config v37 segue com 1,08^GlobalOrder. T07.1 reaberta até aplicar a curva e impedir queda ao entrar em Metrópolis.
  🟡 25/11 (Claude, v43): **painel de Gotham aplicado** (preços e multiplicadores 1,5× … 32×; 1,08ⁿ removido) e testado: compra dos 12, equipar, treino = 2,5 × mult, sem acumular, combate inalterado. Metrópolis fica no catálogo **indisponível** (não compra, "Em breve"), então hoje não há queda ao entrar no Mundo 2. **Falta:** valores de Metrópolis que continuem acima de 32× para fechar a continuidade. Ver [[T07.1 - Catálogo de Heróis]].
  🟡 25/11 (Claude, v44): **Robin grátis** (0 Vitórias, liberado após a 1ª vitória), testado. Nenhum outro valor mudou; o painel de Metrópolis ainda **não** foi aplicado (decisão do Théo), então a T07.1 segue aberta.
  ✅ 25/11 (Théo → Claude, v45): **herói não é bloqueado por etapa**; trava removida no HeroService e na galeria, testada (compra com EtapaMax 0). Loja do Pedro ainda usa a etapa no botão (aviso no Contrato).
- [x] T07.2 Validar compra com Vitórias no servidor e impedir compra duplicada/custo negativo.
  ✅ 25/11 (Claude, v55): testado no Play pelo remote: sucesso, ordem, duplicata, reequipar grátis, mundo fechado, ID/payload inválido, spam 20× (cobrou 1×), sem saldo; os 12 de Metrópolis cobraram exatamente o painel.
  🟡 25/11: implementado em `Server.HeroService`: lê somente o ID do remote, valida perfil/mundo/etapa/ordem/saldo, limita frequência, cobra uma vez e equipa. Playtest ainda pendente.
- [ ] T07.3 Implementar equipar herói possuído e troca de avatar com os modelos de Pedro.
  🟡 Equipamento lógico implementado junto da compra; troca de aparência bloqueada: `ReplicatedStorage.Assets` ainda não contém modelos de heróis P05.
  🟡 25/11 (Claude): **galeria provisória** (24 bonecos cinza nos lobbies, placa com ×mult/preço/etapa e prompt E que compra/equipa pelo `HeroService`) testada no Play; v39. A troca de aparência continua aguardando P05. Ver [[T07 - Heróis - Execução 25-11]].
- [x] T07.4 Replicar `HeroiAtual` e multiplicador ao treino.
  ✅ 25/11 (Claude, v55): treino = base × mult do equipado (Robin 9,375 · Supergirl 250 · Batman Darkest 3.125/s na base 6,25), sem somar; combate sem bônus (Força 100 + Batman 32× → dano 10).
  🟡 Serviço publica `HeroiAtual`, `HeroiMultiplicador`, inventário e recalcula `ForcaPorSegundo`/`MultTotal`; falta validar em Play.
- [x] T07.5 Persistir posse e herói equipado.
  ✅ 25/11 (Claude, v55): `saveNow` + saída/volta simulada (DataStore simulado): 24 heróis, `HeroiAtual` e saldo iguais; recompra depois da volta não cobrou. Falta repetir no DataStore real (universo de teste).
  🟡 Usa `DataService.claimOnce` na compra e `saveNow` após compra/equipamento; reconexão/save ainda não testados nesta execução.
🟡 25/11 (Codex): serviço e bootstrap adicionados ao place aberto; cooldown de pedido configurado em `Config.Heroes.RequestCooldownSeconds = 0.35`. O Studio desconectou durante a conferência final; save/Team Create não confirmado. Nenhuma caixa de validação/playtest foi marcada.
🟡 25/11 (Claude, v55): **T07.1, T07.2, T07.4 e T07.5 fechadas; T07 continua aberta só pela T07.3** (troca de avatar: nenhum modelo P05 de herói no place). Loja do Pedro ainda tem trava visual por etapa e `%.1f` (Théo: não mexer; aviso no Contrato).
⏳ Aguardando P05 para o avatar visual. Próximo passo da task (histórico): playtest de compra/ordem/saldo/duplicidade, reentrada e impacto do multiplicador no treino; integrar a troca visual quando os modelos chegarem.
**Pronto quando:** comprar, equipar, reentrar e treinar mantém posse, avatar e multiplicador corretos.

### T09 · Pets
**Depende de:** T05 (Vitórias), T03 ✅ (slots por rebirth); modelos P10 + T17.4 para a parte visual
**Destrava:** T10 (ovo nos presentes), T11, T13
- [x] T09.1 Configurar ovos por mundo, catálogo, raridade, custo e multiplicador.
  ✅ 26/11 (Claude, v58): 8 ovos (4 por mundo) × 6 pets = 48 únicos, chances do painel do Théo, preços em Vitórias medidos por tempo (Gotham 10/100, Metrópolis 3 M/250 M). 🟡 bônus do Mítico (+60%/+90%) ainda proposta.
  ✅ 26/11 (Théo → Claude, v59): **ovo caro de Gotham = 500** (barato 10).
- [x] T09.2 Sortear no servidor com pesos do Config.
  ✅ 26/11: `PetRules` + `PetService`; limites testados; 1.000.000 de sorteios por ovo, χ² < 11,07 nos 8.
- [ ] T09.3 Comprar/abrir ovo e enviar `ResultadoOvo` para animação da UI.
  🟡 26/11: ovos de Vitórias completos e testados (cobra 1×, spam, saldo, mundo, inventário cheio). Ovos Robux e ampliação prontos e testados com **recibo simulado** (3x = 3 pets, recibo repetido não dá nada); **faltam os 5 produtos de Robux** (IDs 0 no Config) para testar a compra real.
  ✅ 26/11 (v59): **5 produtos criados** (ovos 39/399/49/499 e ampliação 39; IDs no Config e na nota T09). Recibos com os IDs reais: +1/+3/+1/+3 pets, repetido não dá nada, ampliação 75→125; janela de compra abre. 🟡 Falta só clicar em "Comprar" com uma conta/região sem restrição de itens aleatórios pagos (a do Théo vem restrita no Studio).
- [x] T09.4 Implementar inventário, equipar/desequipar, limite de slots por rebirth e multiplicadores.
  ✅ 26/11: duplicatas somam (3 Lendários = 2,2×, treino ×2,2 medido), slots 1/3 por rebirth, equipar melhores determinístico, combate sem bônus.
- [x] T09.5 Persistir pets, equipamentos e resultados; tratar espaço cheio.
  ✅ 26/11: save + saída/volta simulada preservam pets, equipados, ampliações e recibos (DataStore simulado; real depende do universo de teste).
🟡 26/11 (Claude, v59): **T09 aberta só pelo teste de compra real com conta liberada**, pela aprovação do Mítico/pity e pelos modelos P10 (hoje 48 cachorros-cubo cinza). Relatório: [[T09 - Pets - Execução 25-11]].
**Pronto quando:** compra, sorteio, resultado, equipar e reentrada preservam o pet sem permitir sorteio pelo cliente.
🟢 25/11 — Decisão do Théo: duplicatas podem ser equipadas; cada cópia usa um slot e soma seu bônus. Detalhes e impacto no balanceamento em [[T09 - Pets - Evidências e Probabilidades]].
📚 25/11 (Codex): reanálise dos quatro vídeos não encontrou odds observáveis; taxas de terceiros para +1 Anime Eyes são conflitantes e não oficiais. Proposta de odds/pity e auditoria está em [[T09 - Pets - Evidências e Probabilidades]]. T09.1–T09.5 continuam abertas; não marcar como concluída antes do Playtest e save.

## Fase 3 — Sensação
Animações sobre o combate e os inimigos que já existem.

### T06 · Animações
**Depende de:** T06.1 só depende da T02 ✅ (pode ser feita já); T06.2 depende da T04; T06.3–T06.5 dependem da T05 e dos rigs P05/P06; T06.6 dos modelos finais
**Destrava:** sensação de impacto da T04, intro/telegrafia dos chefes, T08, T13
- [ ] T06.1 Animação de treino por estação.
- [ ] T06.2 Criar uma única animação de ataque para cada personagem; reproduzir a mesma animação a cada golpe, sem sequência de combo.
- [ ] T06.3 Reação de dano e morte/sumiço cartunesco de inimigos.
- [ ] T06.4 Intro do chefe para os seis chefes.
- [ ] T06.5 Ataques telegrafados e reação dos seis chefes.
- [ ] T06.6 Conferir retarget e reprodução em avatar/modelo real em Play.
**Pronto quando:** todas as animações do escopo reproduzem no rig final sem partes desconectadas nem estados presos.

## Fase 4 — Retenção, modo cooperativo e sistema inovador
Precisam do loop completo para ter o que recompensar e reaproveitar.

### T10 · Presentes, códigos, diária e ranking
**Depende de:** DataService ✅ (`claimOnce`, diária, boosts); T05 (diária paga pela melhor etapa); T09 (presentes que dão ovo)
**Destrava:** T11, T12, T13
- [x] T10.1 Recompensas por tempo de sessão com temporizador e resgate único.
  ✅ 26/11 (Claude, v62): `Server.RewardService`. Tempo **total online da conta** (`SegundosJogados` do DataService), cada marco 1× por conta (Config `TimePlayed`). Testado: antes do tempo recusa; 5/30 min = 2x Vitórias 15 min (soma tempo), 10/45 = +1 Revive, 20 = ovo Gotham, 60 = ovo do mundo atual (Metrópolis em M2), ovo entregue com inventário cheio (Théo); repetido/spam 10× não dá nada.
- [x] T10.2 Recompensa diária com janela/estado persistido.
  ✅ 26/11: `DailyRule` existente (UTC, 7 dias, perder 1 dia volta ao 1); paga `WinsReward[EtapaMax] × 1,1,2,2,3,3,5`; **exige a Etapa 1** (Théo). Testado com dias simulados: EtapaMax 0 recusa; mesmo dia recusa; dias 2–7 = 624 (39 × 16); pulo zera; ciclo recomeça; Etapa 20 = 36.379.788.
- [x] T10.3 Recompensas de like, favorito e grupo conforme verificações disponíveis.
  ✅ 26/11: só o **grupo** (777088137) é verificado no servidor (`Player:IsInGroupAsync`); like não tem API e favorito só no cliente → a tela pede os três, mas só o grupo conta (Théo). Prêmio 1× por conta: 2x Vitórias 15 min (`claimOnce("Grupo")`). Testado: API real = membro; erro e fora do grupo não dão nada; 5 pedidos simultâneos = 1 ok. Limite: entrar no grupo pelo site com o jogo aberto só conta ao voltar (cache da API).
- [x] T10.4 Resgate de códigos com validação no servidor, expiração e uso único.
  ✅ 26/11: `ResgatarCodigo` (RemoteFunction → ok, mensagem) e `ResgatarPresente("Codigo:X")`. UPDATE1/GOTHAMCITY: sem validade e sem limite global, 1× por conta; prêmio = poção 2x Vitórias 15 min + 2x Força 15 min **ativadas na hora** (Théo). Testado: maiúsc./espaços ignorados, repetido/inexistente/expirado recusados, 8 simultâneos = 1 ok.
- [x] T10.5 Ranking com fonte de dados definida e atualização segura.
  ✅ 26/11: `Server.RankingService`, **global** (Théo): OrderedDataStore `RankForca_v1`/`RankVitorias_v1`, valor atual arredondado para baixo, grava a cada 2 min e ao sair só se mudou e só de perfil confiável; top 50 a cada 1 min em `ReplicatedStorage.Ranking` + placas provisórias no lobby. Testado no armazenamento **simulado** (o real não é usado no Studio deste place): ordem, falha = mantém e tenta de novo, perfil não confiável não grava.
- Boosts: 2x Força liga `PlayerState.boostMultiplier` (treino 2,5 → 5/s); 2x Vitórias dobra o pad (1 → 2) e acumula com o pad Robux (2 → 4, Théo). Reentrada simulada: marcos, código, grupo, diária e boosts relidos; todos os resgates recusados depois de voltar.
⏳ Não testado: DataStore/OrderedDataStore reais (universo de teste) e dois servidores reais. Pedro: a tela da diária precisa ler `DiariaDisponivel`/`DiaDiaria`; botão de grupo deve usar `GroupService:PromptJoinAsync` (ver Contrato).
**Pronto quando:** cada recompensa cumpre elegibilidade e não pode ser repetida por reenvio ou reentrada.

### Auras (pedido do Théo, 28/11)
- [x] Pesquisar o sistema do +1 Slayer Evolution e do +1 Anime Eyes.
- [x] 12 auras grátis, 1 a cada 2 heróis, nome ligado ao 2º herói do par; só a equipada conta; equipa sozinha a melhor.
- [x] Servidor (`AuraService`), perfil (`AuraAtual`), treino (`auraMultiplier`), efeito no personagem.
- [x] UI provisória (botão, lista, popup "NOVA AURA!") com o UIKit.
- [x] Rebalance simulado e aplicado: preços de Gotham e rampa de Metrópolis ×1 → ×2. Gotham 41:36; Metrópolis 58:26; aos 15 min, 8 heróis e 4 auras.
- [x] Multiplicadores "mais fortes" (Théo 28/11): ×2 → ×18 em Gotham, ×25 → ×100 em Metrópolis; Gotham 41:04, Metrópolis 57:18.
- [x] Théo aprovou; place salvo no Team Create (v79, 28/11), não publicado.
- [ ] VFX final das auras (hoje são partículas nativas provisórias).
- [ ] Testar no DataStore real, no celular e com vários jogadores.
✅ 28/11 (Claude): testado no Play do Studio e salvo (v79), não publicado. Detalhes em [[Auras - Sistema e Rebalance 28-11]].

### Jogo em inglês (pedido do Théo, 28/11)
- [x] Todo texto visível em inglês: servidor, Config, auras, telas e placas do mapa. Os nomes internos continuam em português.
- [x] Varredura no Play: nenhum português na tela, no mapa nem nos prompts.
- [x] Théo aprovou; place salvo (v81, 28/11), não publicado.
- [ ] Creator Dashboard: idioma de origem English + captura e tradução automáticas.
Detalhes: [[Idioma - Jogo em inglês 28-11]].

### T08 · Abismo cooperativo opcional (escopo de lançamento)
**Depende de:** T04, T05, T06 (reaproveita inimigos, chefes e animações); P08 mapa/UI do Abismo
**Destrava:** T13
- [x] T08.1 Definir acesso pelo portal e requisito de entrada.
- [x] T08.2 Criar grupo de 1–4 por convite. ✅ Théo 28/11: **sem matchmaking**. Testado com 2 jogadores (28/11).
- [x] T08.3 Criar ciclo de andar/câmara/ondas reutilizando inimigos e chefes existentes.
- [x] T08.4 Controlar o cronômetro. ~~Vida escalada por tamanho do grupo~~ ✅ Théo 28/11: o grupo **não muda nada** (vida, tempo, estrelas e prêmios iguais com 1–4).
- [x] T08.5 Calcular estrelas (1–3), conclusão e recompensa.
- [x] T08.6 Implementar modificador semanal, ranking, loja/moeda e reset do ciclo.
- [x] T08.7 Salvar progresso e validar resultado/recompensas no servidor.
**Pronto quando:** dois jogadores entram juntos, limpam uma câmara, recebem o mesmo resultado válido e a recompensa persiste.
🟡 28/11 (Claude): testado solo e **co-op com 2 jogadores**: mesma arena, inimigos compartilhados, mesmo resultado, prêmio persistido nos dois, saída no meio e grupos isolados. Um bug do botão NEXT foi corrigido, mas falta rejogar. Place não salvo. Detalhes em [[T08 - Abismo - Execução 28-11]].

### T16 · Sistema inovador
**Depende de:** **T16.1–T16.2: decisão do Théo, fazer cedo** (destrava P15 do Pedro); T16.3–T16.4 dependem do loop jogável (T04, T05) e de P15
**Destrava:** T13
- [ ] T16.1 Théo define a proposta e regra central em [[Design - Core Loop e Sistemas#7. Sistema inovador ❓ (do Théo)]].
- [ ] T16.2 Especificar estados, dados, UI necessária, balanceamento e casos extremos.
- [ ] T16.3 Implementar módulo e integração de servidor.
- [ ] T16.4 Integrar a representação visual do Pedro e validar o ciclo completo.
**Pronto quando:** proposta aprovada pelo Théo está jogável, integrada e coberta por critérios de aceitação antes do lançamento.
📌 26/11 (Théo): o diferencial é o **Abismo + sistema de cartas** (buffs com contrapartidas). "Poderes de Campo" dos heróis: **não** por agora.

### Backlog pós-lançamento
- [ ] **Expedições da Liga** (✅ Théo 26/11: só **depois do lançamento**): heróis comprados e não equipados saem em missões de
  tempo real (1–8 h) e voltam com Vitórias/tickets de ovo, com limite de acúmulo. Loop validado fora do Roblox (AFK Journey,
  Hero Wars); **não é inédito no Roblox** (Arise Crossover, Anime Expeditions). Desenhar valores e regras na época.

## Fase 5 — Monetização, medição e eventos
Ligam-se a sistemas que já precisam existir.

### T11 · Monetização
**Depende de:** os sistemas que cada benefício liga: T02 (2x Força, auto-treino), T05 (2x Vitórias), T09 (slot de pet), T10 (boosts)
**Destrava:** T13
- [ ] T11.1 Configurar passes e produtos aprovados no Design, seção 9.
- [ ] T11.2 Implementar `ProcessReceipt` idempotente com persistência de recibos processados.
- [ ] T11.3 Ligar cada benefício comprado ao sistema correspondente.
- [ ] T11.4 Validar compra concedida, falha, reentrada e recibo repetido.
**Pronto quando:** recibo válido concede uma vez e compra não confirmada não concede benefício.

### T12 · Analytics/funil
**Depende de:** os eventos medidos precisam existir: T02, T03, T05, T07, T09
**Destrava:** T13 (funil conferido no playtest)
- [x] T12.1 Definir eventos e nomes comuns para entrada, treino, etapa, vitória, herói, rebirth e Mundo 2.
- [x] T12.2 Registrar primeiro evento por jogador sem enviar dados pessoais desnecessários.
- [x] T12.3 Registrar progressão e abandono por etapa para análise do funil.
- [ ] T12.4 Conferir eventos em sessão de teste. ⛔ 28/11: precisa de place publicado de teste + View Events (Studio não envia).
🟡 28/11 (Claude): T12.1–T12.3 implementadas e provadas no Studio (rastro local), além do prompt: ritmo, parede, "pegar ou arriscar", funil RobuxOffer e RewardClaimed. Detalhes em [[T12 - Analytics - Execução 28-11]]. T12 salvo na v83.
➕ 28/11: funis de progresso por conquista e `PlayerLeft` (Studio, não salvo); ver [[Funil de Progresso - Guia de leitura e conserto]].
**Pronto quando:** uma sessão completa produz sequência consultável dos marcos do funil.

### T15 · Admin abuse/evento ao vivo
**Depende de:** T02 e T05 (o boost global multiplica treino/Vitórias)
**Destrava:** T13, T14 (evento ao vivo)
- [ ] T15.1 Criar comando restrito a IDs autorizados.
- [ ] T15.2 Implementar boost global 2x/3x com duração, aviso e encerramento.
- [ ] T15.3 Implementar acionamento de evento ao vivo e validar abuso/permissões.
**Pronto quando:** jogador sem permissão não executa comandos; evento começa e termina corretamente.

## Fase 6 — Teste e lançamento
Só com tudo acima pronto.

### T13 · Playtest e build para testers
**Depende de:** **todas as tasks acima prontas**
**Destrava:** T14
- [ ] T13.1 Percorrer conta nova do primeiro treino ao Mundo 2 e Abismo.
- [ ] T13.2 Verificar metas de tempo e primeiro ganho do Design.
- [ ] T13.3 Testar PC, celular de baixo desempenho e interface sem som.
- [ ] T13.4 Testar persistência, reconexão, dois servidores, remotes inválidos e compras.
- [ ] T13.5 Corrigir bloqueadores e preparar build/envio para testers.
**Pronto quando:** fluxo completo não tem bloqueador conhecido e a build de quarta está acessível aos testers.

### T14 · Correções e publicação
**Depende de:** T13
**Destrava:** lançamento
- [ ] T14.1 Consolidar feedback por severidade e reproduzir bugs.
- [ ] T14.2 Corrigir bugs bloqueadores e de perda/duplicação de progresso.
- [ ] T14.3 Fazer passagem final de PC/celular e confirmar versão publicada.
- [ ] T14.4 Publicar e conferir entrada de jogador novo e métricas básicas.
**Pronto quando:** experiência publicada abre e o fluxo central funciona na versão pública.

  🟡 25/11 (Théo): painel de Metrópolis proposto com multiplicadores 40× → 500× e preços arredondados em relação aos prêmios das etapas; ver [[T07.1 - Catálogo de Heróis]]. Ainda não aplicado/testado. T07.1 só fecha após Claude atualizar Config e validar compra, equipamento e efeito exclusivo no treino.



## Atualização do Théo — T09, 25/11/2026 (vigente)

Esta decisão substitui o plano anterior de um ovo por mundo e quaisquer instruções antigas de T09 que mantenham somente ovos comprados com Vitórias.

- Cada mundo terá quatro ovos: dois comprados com Vitórias (barato/caro) e dois Robux (barato/caro).
- Gotham: ovo Robux barato = 39 Robux por 1 hatch; caro = 399 Robux por 3 hatches.
- Metrópolis: ovo Robux barato = 49 Robux por 1 hatch; caro = 499 Robux por 3 hatches.
- Os pacotes de 399/499 dão três sorteios independentes pelas odds normais do ovo; não concedem sorte ou odds aumentadas.
- Ovos de Vitórias: Gotham, barato acessível em aproximadamente 3 minutos e caro em 5–10 minutos. Metrópolis: iniciar a medição ao chegar no mundo; barato em aproximadamente 3 minutos e caro em cerca de 8–10 minutos (alvo dentro da janela 5–10).
- Preços exatos em Vitórias ainda precisam ser calculados medindo ganhos reais por minuto no Config/Play e ajustando até os tempos observados atingirem as metas. Sem boosts pagos no baseline.
- O Design antigo prevê cinco espécies por mundo; quatro ovos por mundo exigem decidir se os pools compartilham espécies ou se o catálogo cresce. Não ampliar o número de modelos/assets em silêncio.
- Manter a referência de raridades 60/25/10/4/1 apenas como baseline; fechar odds verdadeiras por resultado para cada egg, com cada tabela totalizando 100%. As odds de pagos devem ser divulgadas e cumprir a política Roblox.
- Decisão confirmada do Théo: duplicatas podem ser equipadas; cada cópia usa slot e soma o bônus. Não multiplicar pets entre si.

### Para Claude

Use esta atualização como a instrução mais recente. Quando ela divergir do texto/histórico anterior, prevalece esta atualização. T09 permanece aberta até pools, preços, odds, integração server-side, pagamentos, persistência e testes serem concluídos.

## Correção do Théo — 25/11/2026: seis pets por ovo (vigente)

Decisão explícita do Théo: **cada ovo terá seis pets possíveis no seu pool**. Há quatro ovos por mundo e dois mundos, portanto são **48 entradas de pet em pools de ovos** (6 × 4 × 2). Isso conta resultados dos pools; não presumir sem autorização que sejam 48 espécies/modelos únicos, nem reutilizar espécies entre ovos por conta própria.

Ainda precisam de decisão do Théo ou proposta aprovada: quais espécies/IDs entram em cada pool; se uma espécie pode aparecer em mais de um ovo; raridade de cada um dos seis resultados; chances individuais por ovo; buffs finais por pet/raridade; pity. Não usar a tabela de pesos antiga de cinco raridades como odds finais para seis itens sem definir chance por resultado. Não preencher essas lacunas em silêncio.

Esta correção prevalece sobre qualquer nota anterior que fale em cinco pets por mundo, um pet por raridade, pools compartilhados ou espécie única por ovo. Claude deve consultar o Théo quando uma escolha necessária não estiver registrada.

## Odds v2 — proposta Codex para revisão (25/11/2026)

Nova proposta para os oito pools: seis pets/raridades por ovo (Comum, Incomum, Raro, Épico, Lendário, Mítico), sem modelo repetido. Odds por resultado e pendências de aprovação estão em [[T09 - Pets - Evidências e Probabilidades]]. Não implementar como decisão aprovada antes da revisão do Théo.
