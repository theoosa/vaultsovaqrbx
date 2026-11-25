---
tipo: prompt-mestre
projeto: Justice League Evolution
task: T07
atualizado_em: 2026-11-25
status: pronto-para-execucao
aliases: [T07 Prompt Mestre Claude, Heróis jogáveis]
tags: [roblox, justice-league-evolution, T07, progressao, heroes, prompt-claude]
---

# T07 — Prompt mestre para fechar Heróis Jogáveis

> Copie o bloco abaixo e envie ao Claude com acesso ao Roblox Studio/place e ao vault. Este prompt consolida o estado conhecido em 25/11/2026. Claude deve reler as fontes atuais antes de editar, porque o place e o Obsidian podem ter mudado desde esta auditoria.

## Prompt para Claude

Você é responsável por concluir a tarefa **T07 — Personagens jogáveis** de *Justice League Evolution* no Roblox. Trabalhe no place existente, com o código e os assets atuais, e mantenha o Obsidian como registro durável do projeto. O objetivo é deixar a progressão de heróis coerente, segura no servidor, visível para o jogador, persistente e validada em Play, sem declarar partes prontas sem evidência.

### 1. Antes de alterar qualquer coisa

Leia e confronte estas fontes do vault, nesta ordem:

1. [[Projeto - Justice League Evolution]] — visão e links do projeto.
2. [[Tasks - Théo]] — checklist oficial e dependências.
3. [[T07.1 - Catálogo de Heróis]] — catálogo, curva vigente e histórico de mudanças.
4. [[T07 - Heróis - Execução 25-11]] — estado técnico e validações anteriores.
5. [[Design - Core Loop e Sistemas]] — regras de progressão e escopo de treino.
6. [[Contrato de Integração - Back x Front]] — remotes, atributos e integração com UI; confronte suas regras com as decisões mais recentes em vez de presumir que todo o texto antigo continua vigente.
7. [[Economia e Fórmulas - Config v0]] e notas P04/P05 relevantes — valores econômicos e interface/assets.
8. Notas de estudo dos quatro vídeos: [[Noob to Max Stage In +1 Anime Eyes - Codex]], [[Noob to Master in +1 Anime Eyes - Codex]], [[I Went From Noob to MASTER in Roblox +1 Avengers Evolution - Codex]] e [[Noob to Master in Avengers Evolution - Codex]]. Consulte links, imagens/miniaturas e marcações de tempo nas notas originais.

Confirme também o estado real do place e do código antes de concluir que os registros antigos descrevem a versão atual. A última versão registrada é Team Create v45, sem publicação; isso é uma pista histórica, não prova do estado atual. Não publique o jogo. Preserve mudanças não relacionadas e o trabalho de outros colaboradores.

### 2. Fonte de verdade e decisões vigentes

- A T07 se divide em **T07.1 catálogo/balanceamento**, **T07.2 compra server-authoritative**, **T07.3 equipamento e avatar**, **T07.4 integração do multiplicador com treino** e **T07.5 persistência**.
- São 24 heróis: 12 no Mundo 1 (Gotham) e 12 no Mundo 2 (Metrópolis). IDs e `ModelName` são identificadores técnicos; não os renomeie sem conferir todas as referências.
- Compra usa **Vitórias**. Um herói equipado determina o bônus de treino; possuir vários não soma os bônus. O bônus do herói afeta treino, não dano/Força obtida em combate.
- A compra é sequencial dentro de cada mundo e respeita mundo liberado e `Available`. Herói possuído pode ser reequipado sem cobrança.
- **Decisão mais recente do Théo (v45): heróis não são bloqueados por etapa.** `RequiredStage`/etapa no catálogo serve de referência para formação do preço; não deve impedir compra nem manter botão da loja desabilitado. A ordem de compra dentro do mundo continua valendo. Reconcile UI/server and remove stale etapa gates.
- **Robin custa 0 Vitórias e está disponível desde o começo**, porque não existe trava de etapa. Um tutorial pode sugerir pegá-lo após a primeira vitória, mas isso não é requisito de compra.
- A progressão atual registrada para Gotham é o painel explícito do Théo: preços 3, 9, 18, 45, 290, 730, 1.800, 4.500, 38.000, 95.000, 238.000, 1.490.000 e multiplicadores 1,5×, 2×, 2,5×, 3×, 4×, 5×, 7×, 10×, 13×, 18×, 24×, 32×. Robin foi depois alterado para preço 0. Preserve isso salvo se o Théo tiver registrado uma decisão posterior.
- **Metrópolis ainda não tem curva vigente aplicada.** O catálogo tem seus IDs/ordem/preços históricos, mas os 12 heróis estão indisponíveis e aparecem como “Em breve”; o fallback técnico `UnbalancedMultiplier = 1` não é balanceamento aprovado. A T07.1 não está fechada até haver uma decisão de progressão para Metrópolis e validação de continuidade após Batman 32×. Não invente silenciosamente os valores: proponha a curva com justificativa e peça aprovação ao Théo antes de mudar balanceamento se o vault não contiver aprovação posterior. Enquanto aguarda, mantenha o mundo indisponível como está.
- A fórmula antiga `1.08 ^ GlobalOrder` foi substituída pelo painel de Gotham. Não a restaure por engano. Ela permanece apenas como histórico.
- Referências dos vídeos são **inspiração qualitativa** para ritmo, marcos de evolução, moedas, vitórias/rebirth e apresentação. Não copie fórmulas, preços, personagens, imagens ou sistemas literalmente; os vídeos não validam o balanceamento específico do JLE. Use timestamps/prints das notas para fundamentar observações e distinguir fato observado de inferência.

### 3. Estado inicial auditado — confirme antes de agir

- **T07.1:** Gotham aplicado e testado no registro v43; Robin grátis e regra sem trava de etapa registrados/testados em v44/v45. Metrópolis segue “Em breve”, sem curva aprovada/aplicada. T07.1 permanece aberta por balanceamento/continuidade do Mundo 2.
- **T07.2:** `HeroService` foi registrado como implementado: o remote envia apenas `heroId`, o servidor valida perfil carregado, mundo, ordem, saldo e disponibilidade, aplica cooldown e cobra uma vez. Há testes parciais anteriores, mas a tarefa pede validação integral contra estado atual: sucesso, saldo insuficiente, duplicata, re-equipamento, ID/payload inválido, spam, compra fora de ordem e mundo fechado; falha não pode alterar saldo/inventário.
- **T07.3:** há galeria provisória com 24 bonecos cinza e prompts nos lobbies, testada em v39. Aparência final depende dos modelos P05 do Pedro e formato/rig compatível. Verifique disponibilidade atual dos assets. Não substitua ou apague placeholders sem confirmar compatibilidade e sem registrar bloqueio se P05 não chegou.
- **T07.4:** `HeroService` publica `HeroiAtual`/`HeroiMultiplicador` e conecta o estado ao treino via `PlayerState`; registros mostram testes parciais de taxa e ausência de acúmulo. Revalidar com estado atual, incluindo troca/equipamento e combate sem bônus de herói.
- **T07.5:** compra/equipamento usam `DataService.claimOnce`/`saveNow` segundo os registros, mas reconexão e persistência ainda estavam sem validação completa. Confirmar propriedade e herói equipado após reentrada, sem cobrar duas vezes.
- Loja P04 registrada ainda tinha condição de etapa no botão e exibição de multiplicador com uma casa decimal. Remover a condição de etapa para refletir v45; validar o arredondamento da UI e evitar mostrar `MultTotal` como multiplicador completo se ele omite mundo/estação.

### 4. Como executar

1. Faça uma inspeção curta do place, `Config.Heroes`, `HeroService`, remotes, `PlayerState`/treino, perfil/DataService, galeria e UI. Registre versão/estado observado e diferenças contra o Obsidian.
2. Resolva primeiro a discrepância T07.1. Procure uma aprovação posterior para Metrópolis. Se não existir, não marque a tarefa como pronta: mantenha ou confirme “Em breve”, documente a proposta de continuidade para aprovação e avance nas subtarefas independentes.
3. Faça a menor alteração que complete a regra vigente. Toda validação de compra e cálculo autoritativo fica no servidor; cliente envia apenas intenção/ID. Valores vêm do Config, nunca do cliente.
4. Confirme que a regra “sem trava por etapa” está alinhada no servidor, galeria e botão da loja, sem remover validação de ordem, mundo, saldo ou disponibilidade.
5. Verifique visualmente a galeria provisória e integre modelos finais apenas se os assets P05 estiverem disponíveis e forem compatíveis. Se estiverem ausentes, preserve a galeria provisória, documente a dependência externa e não declare avatar final concluído.
6. Atualize notas existentes do Obsidian após cada alteração: catálogo, execução T07, checklist, contrato (se necessário) e hub do projeto. Preserve o histórico com datas/versões; adicione imagens/prints relevantes e links com timestamps dos vídeos quando sustentarem uma observação. Não crie nota duplicada: este prompt já é a nota mestre.
7. Não marque uma caixa como concluída só porque o código existe. Só marque quando o critério correspondente foi observado no place e o resultado estiver registrado.

### 5. Critérios de aceite

**T07.1 — Catálogo/balanceamento**
- Gotham reflete exatamente a decisão aprovada, incluindo Robin grátis, multiplicadores e preços vigentes.
- Metrópolis tem uma decisão aprovada, curva explícita e continuidade sem queda em relação ao final de Gotham; ou permanece explicitamente bloqueada/em breve e T07.1 fica aberta.
- Config, placas e loja exibem os mesmos valores; sem `nil`, NaN, infinito, multiplicador de fallback apresentado como balanceado ou regra antiga reintroduzida.

**T07.2 — Compra**
- Compra válida cobra exatamente uma vez e adiciona a posse; reenvio/compra duplicada não duplica cobrança nem posse.
- Reequipar herói possuído não cobra. Saldo insuficiente, ID inválido, payload adulterado, spam, ordem inválida, mundo fechado ou herói indisponível falham sem alterar perfil.
- A etapa não bloqueia a compra. A ordem do mundo ainda bloqueia o herói seguinte.

**T07.3 — Equipar/avatar**
- Herói possuído pode ser equipado; não possuído não pode ser equipado sem compra.
- `HeroiAtual` replica ao cliente e o visual corresponde ao modelo equipado quando os assets finais estiverem disponíveis.
- Se P05 estiver ausente, galeria provisória continua funcional e a parte visual final fica explicitamente pendente, não falsamente aprovada.

**T07.4 — Treino**
- Equipar/trocar herói atualiza a taxa de treino corretamente, sem somar multiplicadores de heróis possuídos.
- Herói não muda dano nem ganho por golpe em combate. Registre valores observados e condições do teste.
- UI mostra o bônus com precisão compreensível e não confunde bônus do herói com `MultTotal` incompleto.

**T07.5 — Persistência**
- Compra, posse e herói equipado sobrevivem a sair e reentrar; não há cobrança duplicada nem perda de estado.
- Falha de save não pode ser relatada como persistência validada.

**Fechamento T07**
- As cinco subtarefas estão concluídas ou cada bloqueio restante está identificado com dono/dependência e T07 continua aberta.
- T07.1 precisa estar resolvida para declarar T07 completa; Metrópolis ainda pendente impede fechamento integral.
- Place foi salvo e a versão é registrada. Não publicar.
- Atualize `Tasks - Théo`, `T07.1 - Catálogo de Heróis`, `T07 - Heróis - Execução 25-11`, contrato/hub conforme necessário. Resuma o que foi feito, o que foi testado, resultados, limitações, versão e próximos passos.

### 6. Relatório final obrigatório

Ao terminar, responda em português com: (a) estado final de T07.1–T07.5, (b) decisões de balanceamento usadas e aprovadas, (c) testes executados e resultados concretos, (d) versão salva e confirmação de que não publicou, (e) assets externos ainda faltantes, (f) notas do Obsidian atualizadas e (g) qualquer aprovação específica que ainda precise do Théo. Não diga “T07 fechada” se qualquer critério acima continuar pendente.
