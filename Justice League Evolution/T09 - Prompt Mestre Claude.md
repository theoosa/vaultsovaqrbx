---
tipo: prompt-mestre
projeto: Justice League Evolution
tarefa: T09
atualizado_em: 2026-11-25
status: pronto-para-claude
tags: [roblox, justice-league-evolution, T09, pets, ovos, prompt-claude]
---

# T09 — Prompt mestre para implementar e fechar Pets

> Copie o bloco abaixo para Claude com acesso ao Roblox Studio e ao vault. Pesquisa e critérios foram preparados para T09; antes de editar, Claude deve confirmar o estado atual do place e qualquer decisão posterior do Théo.

## Prompt para Claude

Você vai concluir **T09 — Pets** de *Justice League Evolution*. O resultado deve ficar funcionando em Roblox Studio, ser seguro no servidor, ter odds honestas e auditáveis, persistir corretamente e ser documentado no Obsidian. Leia todas as fontes indicadas antes de alterar código e verifique no place o que já existe. O vault é a memória de projeto; código/Config e decisões mais recentes são fonte da verdade.

### Fontes obrigatórias

- [[Projeto - Justice League Evolution]] — hub.
- [[Tasks - Théo]] — T09.1 a T09.5, dependências e aceite.
- [[Design - Core Loop e Sistemas]] — pets e slots.
- [[Economia e Fórmulas - Config v0]] — preços, composição dos multiplicadores, progressão e pendências de espécies.
- [[Contrato de Integração - Back x Front]] — remotes e atributos; confronte regras antigas com o place atual.
- [[T09 - Pets - Evidências e Probabilidades]] — reanálise, odds, cálculos, vídeo frames, fontes e limites estatísticos.
- Notas dos quatro vídeos: [[Noob to Max Stage In +1 Anime Eyes - Codex]], [[Noob to Master in +1 Anime Eyes - Codex]], [[I Went From Noob to MASTER in Roblox +1 Avengers Evolution - Codex]] e [[Noob to Master in Avengers Evolution - Codex]].
- Confirme `Config.Pets`, `Config.Eggs`, slots do rebirth, `ProfileSchema`/DataService, remotes, `PlayerState`/treino, loja/UI, modelos P10 e notas de decisão mais recentes.

Place registrado em outras tarefas como Team Create v45, sem publicar. Isso é histórico, não confirmação de versão atual. Não publique. Preserve alterações alheias.

### Conclusões da pesquisa — não invente evidência

Os quatro vídeos mostram pets equipados, multiplicadores, uma recompensa de ovo/tutorial e competição por Vitórias; **nenhum exibe painel de odds nem conjunto suficiente de hatchings para confirmar se os percentuais anunciados pelos jogos são reais**. Não escreva que outro jogo fraudou as chances sem evidência. Sites de terceiros divergem até sobre se +1 Anime Eyes publicou as taxas. Consulte as imagens/timestamps na nota de pesquisa; trate o que está no vídeo como observação e taxas de sites como fonte secundária.

Para o JLE, faça odds exibidas, dados de Config e sorteio de servidor derivarem da mesma fonte. Teste algoritmo e pesos; não use a UI para mascarar valor diferente do servidor.

### Decisões internas existentes

- Compra de ovo com **Vitórias**; os pets dão bônus de Força/treino segundo o Config e o Contrato atuais.
- Design aprovado registra **um ovo por mundo**, cinco pets por mundo (10 no total); pesos Comum 60%, Incomum 25%, Raro 10%, Épico 4%, Lendário 1%; suspense de abertura. Atribuir um pet a cada tier é a hipótese atual para calcular chance por pet, a confirmar ao fechar os dez IDs; 1 slot inicial e +1 slot nos rebirths 2 e 5.
- Design/Economia dizem que pets devem ser mais fracos que heróis e nunca obrigatórios para vencer. Economia prefere bônus de pets somados primeiro: `MultPet = 1 + soma(bônus equipados)`, depois o grupo compõe com herói, rebirth, mundo/estação e boosts conforme regras centrais atuais. Evite exponenciação por pet ou dano duplicado.
- **Decisão do Théo (25/11): duplicatas podem ser equipadas tranquilamente.** Cada cópia é uma instância do inventário, usa um slot e adiciona seu bônus; três cópias Lendárias podem preencher os três slots. A soma proposta resulta em 2,2× com três Gotham Lendários e 2,8× com três Metrópolis Lendários. Não multiplicar os pets entre si.
- Nomes/IDs de espécie ainda são provisórios; P10.1/P10 precisa da lista final. Não invente uma aprovação do Théo nem mude nomes finais silenciosamente. Se as espécies finais ainda não estiverem no vault/Config, mantenha IDs estáveis necessários ao sistema e registre escolha nominal como pendente antes de pedir assets.

### Proposta para parâmetros ainda sem aprovação

Confirme se já há aprovação posterior no vault antes de usar. Se não houver, documente como proposta, confira qualquer mensagem/decisão recente acessível e apresente o bloco para aprovação do Théo antes de hardcodear balanceamento. Continue código independente e provas que não dependem desses valores.

1. Odds base 60/25/10/4/1 e um pet por raridade em cada ovo. Se o pool tiver múltiplos pets por raridade, atribua chance **por pet final**; as probabilidades individuais precisam totalizar 100%.
2. Pity simples: 1% base para lendário e garantia na 25ª abertura consecutiva sem lendário do mesmo EggId. Persistir contador separado por ovo e resetar quando sair lendário. Mostrar sempre odds e contador reais; na abertura garantida, UI diz 100% para lendário. Sem boosts de sorte na v1.
3. Duplicatas podem ser equipadas (decisão do Théo): cada cópia ocupa um slot e soma uma vez ao bônus total. Três Lendários repetidos são válidos com três slots; não multiplicar pet por pet. Não introduza fusão, shards ou segunda moeda sem aprovação.
4. Bônus de treino como hipótese para balanceamento/playtest: Gotham +5/+10/+15/+25/+40%; Metrópolis +10/+15/+25/+40/+60%. Cada é uma fração aditiva no grupo de pets, não um multiplicador independente. Teste contra heróis e slots; reequilibre a proposta se ultrapassar o papel de apoio, mas peça aprovação para valores finais.
5. Definir custo de cada ovo em Vitórias por tabela Config. Simular preço equivalente a 2–3 clears da primeira etapa do mundo e medir se abrir um ovo compete de forma justa com a próxima compra de herói. Não deixe o item de 1% ser necessário para vencer.
6. Limite inicial de 30 cópias configurável. Se o inventário estiver cheio, falhar antes de cobrar, avançar pity ou sortear; informar como liberar espaço.

### Odds verdadeiras e política Roblox

Mesmo sendo ovo comprável com Vitórias gratuitas, mostre odds por honestidade. O painel e o sorteio devem ler o mesmo Config. Use pesos inteiros/basis points e valide soma de 10000. Teste cada pool e resultado possível.

A documentação Roblox para itens randômicos pagos exige informar todos os resultados e odds numéricas verdadeiras quando o jogador usa Robux ou moeda que pode ser comprada com Robux; percentuais finais precisam totalizar 100%, e pity/luck/pesos exclusivos alteram as odds a mostrar. `PolicyService:GetPolicyInfoForPlayerAsync()` e `ArePaidRandomItemsRestricted` devem ser considerados se monetização/Robux entrar no fluxo. Nesta versão não introduza compras de ovos, moeda comprável, boost de sorte pago ou troca de pets. Se esse escopo mudar, pare a venda aleatória até implementar política e odds personalizadas corretamente. Fonte primária: [Roblox Creator Hub — Paid Random Items](https://create.roblox.com/docs/production/monetization/paid-random-items) e [PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService).

Nunca conclua que odds são falsas por um ou poucos hatchings. Para chance p após n aberturas independentes, `P(ao menos um) = 1 - (1-p)^n`; 1% dá só 9,56% de chance em 10 tentativas, 22,22% em 25 e 63,40% em 100. Uma divergência de amostra precisa de volume e teste estatístico adequado; a prova de implementação começa pelo Config real que o servidor utiliza.

### Plano de trabalho

1. Inspecione o DataModel e arquivos atuais; identifique o save Schema e as APIs já existentes, sem duplicar remotes/services. Registre a versão/place que está realmente aberto.
2. Reconcile as decisões acima com Config, hub, Contrato e decisões recentes. Liste em Obsidian qualquer diferença com fonte/data.
3. Conclua T09.1: pools e parâmetros explícitos em Config. Não misture ids de UI/asset e pet; confirme dez IDs e modelos esperados por P10.
4. Conclua T09.2: função pura de seleção por pesos, reproduzível por seed em teste, usada exclusivamente no servidor. Cliente manda apenas `EggId`/intenção e nunca pode escolher pet, raridade, peso, chance, pity ou preço. Validar mundo liberado, saldo, frequência, perfil carregado e disponibilidade antes de transação.
5. Conclua T09.3: compra e hatch atômicos/idempotentes. Cobrar exatamente uma vez e devolver um `ResultadoOvo` vindo do servidor. Cliente anima o resultado autoritativo, nunca faz novo sorteio ao reproduzir animação. Em falha, saldo, pity e inventário permanecem iguais.
6. Conclua T09.4: equipar/desequipar com validação de posse, único ID por loadout, limites de slots que refletem Rebirths 0/2/5, atualização do treino sem duplicar categoria. Equip Best tem critério determinístico e segue slots. Inventário cheio não permite hatch.
7. Conclua T09.5: salvar cópias, loadout, pity por ovo e schema; testar saída/reentrada, duas chamadas próximas, erro/retry e save. Não afirmar persistência real se DataStore foi simulado.
8. Se os modelos P10 não chegaram, terminar sistema lógico com placeholder já disponível e deixar a troca visual como bloqueio explícito. Não atrasar código server-authoritative por assets, mas não marcar arte final pronta.
9. Playtest no Studio em condições controladas. Registrar saldo antes/depois, id, inventário, pity, multiplicador, slots, resultados e save. Testar loja/visual no tamanho real de UI. Não publicar.
10. Atualize [[Tasks - Théo]], [[Economia e Fórmulas - Config v0]], [[Contrato de Integração - Back x Front]], esta pesquisa e hub conforme necessário. Preserve histórico e diferencie implementado, testado, simulado, não testado e bloqueado.

### Aceite detalhado

**T09.1 — Config:** dois ovos, pools explícitos, 10 pets, pesos/odds que somam exatamente 100%, bônus/custo/modelos/pity/inventário sem fallback escondido. Valores finais coincidem entre UI e servidor.

**T09.2 — sorteio:** cases de boundary de cumulativos e pesos zero/invalid; Monte Carlo de 1.000.000 rolls com seed e distribuição verificada por tolerância estatística; resultado server-side; nenhum payload de cliente muda resultado. Testar pity inicial, incrementos, garantia e reset.

**T09.3 — abrir:** sucesso cobra uma vez, adiciona exatamente o resultado e envia o resultado; duplicata de remote não cria outro hatch nem cobrança; falta de saldo, mundo fechado, egg inválido, perfil carregando, inventário cheio, spam e falha não alteram estado.

**T09.4 — equipar:** não possuído recusa; posse permite equipar/desequipar; sem passar slots; duplicatas equipadas ocupam slots e somam bônus aditivamente; multiplicador real muda treino uma vez por cópia; combat damage não recebe um segundo bônus; “equip best” é determinístico.

**T09.5 — save:** cópias, equipamentos e pity sobrevivem reentrada; reenvio não cobra nem concede item a mais; resultados registrados fazem save com tratamento de erro; documentar se DataStore foi teste simulado ou real.

Feche T09 só quando os cinco critérios passarem. Se o nome/modelo de pets depender do Pedro, registre dono e dependência; não marque a parte visual como entregue. Place salvo, versão no relatório, jogo não publicado.

### Resposta final

Em português, apresente por subtarefa o que foi alterado e o que foi provado; mostre as odds efetivamente usadas e publicadas, bônus/preço, cálculo do pity, resultados do teste e limites estatísticos; confirme a versão salva e que não publicou; liste arquivos/notas Obsidian e qualquer dependência P10/aprovação do Théo. Não alegue odds verificadas por vídeo nem diga T09 fechada se algum teste/decisão essencial estiver pendente.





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

## Odds v2 — proposta para revisar com o Théo (25/11/2026)

Esta proposta assume a decisão mais recente: **4 ovos por mundo; 6 pets em cada ovo; raridades Comum, Incomum, Raro, Épico, Lendário e Mítico em todos os ovos; nenhum modelo/pet repetido entre pools**. Portanto são 8 pools e 48 modelos únicos. As porcentagens abaixo são por hatch individual; como cada pool tem exatamente um resultado de cada raridade, também são as chances daquele pet. Cada coluna soma 100%.

| Raridade / pet | Gotham Vitórias barato | Gotham Vitórias caro | Gotham Robux 39 (1 hatch) | Gotham Robux 399 (por hatch, 3) | Metrópolis Vitórias barato | Metrópolis Vitórias caro | Metrópolis Robux 49 (1 hatch) | Metrópolis Robux 499 (por hatch, 3) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Comum | 50% | 35% | 28% | 12% | 45% | 30% | 24% | 8% |
| Incomum | 25% | 25% | 24% | 18% | 25% | 25% | 23% | 16% |
| Raro | 14% | 18% | 20% | 22% | 16% | 20% | 20% | 22% |
| Épico | 7% | 12% | 14% | 20% | 8% | 14% | 16% | 20% |
| Lendário | 3% | 7% | 9% | 16% | 4% | 7% | 10% | 19% |
| Mítico | 1% | 3% | 5% | 12% | 2% | 4% | 7% | 15% |
| **Total** | **100%** | **100%** | **100%** | **100%** | **100%** | **100%** | **100%** | **100%** |

### Leituras do giro triplo

Os ovos de 399/499 fazem três rolls independentes; a chance de receber pelo menos um pet específico/raro no pacote é `1-(1-p)^3`, não `3p`.

- Gotham Robux 399: chance de ao menos um Mítico = **31,85%** por pacote; média de 8,33 rolls individuais até o primeiro Mítico. Comprando pacotes triplos inteiros, a média é 3,14 pacotes (≈1.253 Robux), sem pity e sem garantia.
- Metrópolis Robux 499: chance de ao menos um Mítico = **38,59%** por pacote; média de 6,67 rolls individuais até o primeiro Mítico. Comprando pacotes triplos inteiros, a média é 2,59 pacotes (≈1.293 Robux), sem pity e sem garantia.
- Isso não é garantia. Não incluir pity sem aprovação; se futuramente houver pity/luck, a odds real muda por usuário e a UI tem que mostrar essa mudança.

### Por que essa curva

- Os vídeos Avengers mostram pet multiplicador desde o tutorial e depois pets competindo com outros gastos de Vitórias, mas não mostram chances. +1 Anime Eyes mostra multiplicadores de pets crescendo muito em fases avançadas, sem odds verificáveis nos quatro vídeos.
- Fontes de terceiros de +1 Anime Eyes listam pools assimétricos de cinco pets com cauda rara (ex.: 45/32/16/6/1 em alguns ovos), mas há divergência entre guias comunitários e nenhuma confirmação oficial do Config. Usei isso só como referência de formato, não como taxa “validada”.
- A proposta aumenta a chance de raridades superiores em ovo caro e em Metrópolis, deixando o ovo barato acessível e o Mítico raro sem ficar invisível. É um ponto inicial de balanceamento, não uma medição de mercado nem decisão final.

### Pendências antes de aprovar/implementar

1. Aprovar ou ajustar esta matriz.
2. Atribuir nomes/IDs e buffs aos 48 modelos únicos, sem reutilizar modelos entre ovos.
3. Fixar os dois preços de ovos em Vitórias por mundo após medir as metas de tempo já registradas.
4. Definir eventual pity separadamente; atualmente esta tabela não inclui pity.
5. Validar odds exibidas, Config e RNG do servidor como a mesma fonte; testar 3-roll e publicar odds reais dos ovos Robux antes da compra.

