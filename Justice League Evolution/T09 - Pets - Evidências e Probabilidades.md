---
tipo: pesquisa-de-sistema
tarefa: T09
projeto: Justice League Evolution
atualizado_em: 2026-11-25
status: proposta-para-aprovacao-e-implementacao
tags: [roblox, justice-league-evolution, T09, pets, ovos, odds, progressao]
---

# T09 — Pets: evidências, odds e proposta de sistema

## Resumo executivo

A T09 ainda está aberta: T09.1–T09.5 continuam desmarcadas em [[Tasks - Théo]]. O Design já propõe um ovo por mundo, cinco raridades com chances **60% / 25% / 10% / 4% / 1%**, abertura com suspense e slots em rebirths. A Economia prevê cinco pets por mundo; associar um pet a cada tier é uma inferência simples, mas a lista final ainda precisa confirmar esse mapeamento. A Economia pede dez IDs finais, duplicatas, custos e regra de composição; as espécies/nomes ainda são provisórios e P10/P10.1 dependem do pacote de assets.

Os quatro vídeos não mostram uma tabela de odds nem um conjunto de hatchings com denominador suficiente para validar probabilidades. Eles provam que pet multiplicadores existem, entram cedo no loop de Avengers, competem com outros gastos de Vitórias e fazem parte de bônus acumulados em +1 Anime Eyes. **Os vídeos não provam que as odds de nenhum desses jogos são verdadeiras ou falsas.**

Uma pesquisa pública adicional encontrou números de terceiros para ovos de +1 Anime Eyes (Normal/Shinobi: 45%, 32%, 16%, 6%, 1%), mas também fontes comunitárias que dizem que os odds oficiais não estão publicados. Não encontrei tabela oficial verificável de odds de +1 Avengers Evolution. Esses dados de fãs não são evidência de fraude nem fonte para copiar; mostram por que o JLE deve usar uma única tabela server-side, divulgar o que realmente sorteia e testar a implementação.

## Registros dos vídeos e imagens de referência

### +1 Avengers Evolution — GravyKoalaMan

![Thumbnail do vídeo Avengers Evolution](https://i.ytimg.com/vi/fzVqdexAAAE/hqdefault.jpg)

- Vídeo: [I Went From Noob to MASTER in Roblox +1 Avengers Evolution](https://youtu.be/fzVqdexAAAE)
- [00:47–01:25 — tutorial, ovo e pets](https://youtu.be/fzVqdexAAAE?t=47): a nota da observação registra um pet Épico ×6 do tutorial e outro pet ×10 de um ovo. A filmagem não mostra painel de chances, tamanho do pool ou número total de tentativas.
- [01:07–01:23 — rebirth e slot](https://youtu.be/fzVqdexAAAE?t=67): a legenda automática fala de slot adicional por rebirth; precisa tratar como observação de fala/transcrição, não regra confirmada pela UI.
- [07:40–09:29 — pets e gastos de Vitórias](https://youtu.be/fzVqdexAAAE?t=460): os pets melhores elevam multiplicador e concorrem por Vitórias com heróis, auras e títulos.
- [20:00 — fim do arco](https://youtu.be/fzVqdexAAAE?t=1200): frame de fim de jogo e rebirth; não contém odds.
- Nota preexistente: [[I Went From Noob to MASTER in Roblox +1 Avengers Evolution - Codex]].

![Thumbnail do segundo vídeo Avengers Evolution](https://i.ytimg.com/vi/robrZ5G6g-M/hqdefault.jpg)

- Vídeo: [Noob to Master in Avengers Evolution](https://youtu.be/robrZ5G6g-M)
- [30:00 — pet/ovo limitado visível na UI](https://youtu.be/robrZ5G6g-M?t=1800); [32:00 — máximo de rebirth](https://youtu.be/robrZ5G6g-M?t=1920). São frames avançados, com muitos bônus e automação, sem odds de pet exibidas.
- Nota preexistente: [[Noob to Master in Avengers Evolution - Codex]].

### +1 Anime Eyes

![Thumbnail do vídeo +1 Anime Eyes, nValid](https://i.ytimg.com/vi/kulnzTLqVoA/hqdefault.jpg)

- Vídeo: [Noob to Max Stage In +1 Anime Eyes](https://youtu.be/kulnzTLqVoA)
- [05:00 — exploração do Mundo 2](https://youtu.be/kulnzTLqVoA?t=300); [10:00 — Mundo 3/Void](https://youtu.be/kulnzTLqVoA?t=600); [15:00 — progressão alta e evento Kyubi](https://youtu.be/kulnzTLqVoA?t=900).
- Em 10:00 a UI observada mostra Pets ×83,6; em 15:00, ×106,5. Confirma que pets participam do multiplicador agregado; não mostra a composição, taxa de drop ou chance de cada pet.
- Nota preexistente: [[Noob to Max Stage In +1 Anime Eyes - Codex]].

![Thumbnail do vídeo +1 Anime Eyes, JONA G.](https://i.ytimg.com/vi/lL1H1mQBn68/hqdefault.jpg)

- Vídeo: [Noob to Master in +1 Anime Eyes](https://youtu.be/lL1H1mQBn68)
- [05:00 — nível 512, 45 rebirths, Pets ×16,4](https://youtu.be/lL1H1mQBn68?t=300); [15:00 — Pets ×55,4 e 220 rebirths](https://youtu.be/lL1H1mQBn68?t=900).
- Nota preexistente: [[Noob to Master in +1 Anime Eyes - Codex]].

As miniaturas acima são visuais de referência incorporados por URL; os links temporizados abrem o frame do vídeo. Não foram salvos screenshots locais dos frames nem foi possível verificar no jogo ao vivo a tabela de chances. Isso fica explícito para ninguém confundir referência visual com evidência de probabilidade.

## O que os dados permitem concluir

| Tema | Evidência | Confiança | Consequência para JLE |
|---|---|---|---|
| Pets são progressão paralela | Avengers mostra pets desde o tutorial e depois competindo por Vitórias; Anime Eyes exibe multiplicador de pets | Média/alta, visual/falas gravadas nas notas | Mostrar ovos como opção paralela, sem tornar o drop obrigatório para vencer |
| Multiplicadores de pet crescem | Anime Eyes mostra Pets ×16,4 / ×55,4 / ×83,6 / ×106,5 em frames diferentes | Alta para os valores visíveis, baixa para fórmula e composição | Não copiar magnitude; bônus de JLE deve ser calibrado com herói, estação, rebirth e número de slots |
| Rebirth pode aumentar capacidade | Avengers tem menção em legenda e o Design JLE já aprova slots nos rebirths 2 e 5 | Média para concorrente; alta para a decisão interna registrada | Usar os marcos internos de T03; não copiar número de slots de outro jogo |
| Odds de drop no concorrente | Não há painel de odds visível nos quatro vídeos | Não demonstrada | Não atribuir percentuais a nenhum concorrente com base só nessas gravações |
| Odds 45/32/16/6/1 em +1 Anime Eyes | Listagens atuais de terceiros citam esses percentuais para alguns pools; outra wiki afirma que odds não foram publicados | Baixa/média, secundário e contraditório | Guardar como comparação, não como verdade auditada ou decisão de JLE |

## Auditoria de “odds falsas” e limites da prova

1. **Um resultado isolado não prova fraude.** Com chance verdadeira de 1%, 10 tentativas ainda têm 90,44% de chance de não revelar o item. Até 100 tentativas têm 36,60% de chance de nenhum sucesso.
2. **Uma UI bonita não prova a tabela do servidor.** A confirmação forte é confrontar as odds exibidas com o pool/Config usado pelo serviço de sorteio, e depois conferir contagens agregadas dos resultados do servidor.
3. **Vídeo editado é amostra enviesada.** A pessoa pode mostrar só o drop raro, cortar tentativas, usar bônus de sorte, ovos diferentes ou um evento. Sem número de tentativas e estado do modificador, o drop não testa a chance.
4. **Faça auditoria de implementação:** pesos inteiros ou basis points; somatório exato 10000; todos os itens do pool aparecem uma vez e têm chance publicada; escolha ocorre no servidor; UI calcula odds a partir do mesmo Config; bônus/pity atualizam a chance realmente exibida; pedidos repetidos não rerrolam sem custo/resultado consistente.
5. **Teste estatístico:** simulação local de pelo menos 1.000.000 sorteios com seed registrada; comparar taxas medidas com distribuição esperada via intervalos de confiança/teste qui-quadrado adequado, sem exigir contagem exata por item. Depois, se telemetria for usada, guardar somente contagem agregada por egg/resultado/estado de modificador e comparar quando a amostra for grande. Não concluir falsidade por variação pequena em amostra pequena.
6. **Política Roblox:** odds publicadas precisam ser as chances numéricas reais para itens aleatórios pagos diretamente com Robux ou moeda comprável com Robux; a documentação pede todos os resultados, percentuais somando 100% e odds atualizadas se um resultado só puder ser obtido uma vez. Boosts de sorte/pity também mudam odds e precisam ser explicados. Para aleatoriedade ganha sem pagamento de Robux ou moeda comprada com Robux, a documentação diz que a divulgação não é obrigatória; o JLE ainda deve mostrar odds por transparência. Reavaliar se uma monetização futura mudar a fonte de pagamento.

Fontes atuais:
- [Roblox Creator Hub — Paid Random Items](https://create.roblox.com/docs/production/monetization/paid-random-items) (fonte primária para requisito de odds e PolicyService).
- [Roblox Creator Hub — PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService) (restrições por jogador/localidade para itens pagos aleatórios).
- [Game.Guide — ovos de +1 Anime Eyes](https://www.game.guide/1-anime-eyes/eggs) (terceiro, informa Normal/Shinobi 45/32/16/6/1; não oficial).
- [Bloxron — ovos de +1 Anime Eyes](https://bloxron.com/plus-1-anime-eyes/eggs) (terceiro; lista piscinas e chances, não valida implementação do jogo).
- [Wiki comunitária — pets de +1 Anime Eyes](https://1animeeyeswiki.wiki/en/pets/) e [guia de ovos](https://1animeeyeswiki.wiki/en/pets/1-anime-eyes-egg-guide/) (declara que odds exatas não são oficialmente publicadas; fonte comunitária, não oficial).
- [Guia comunitário de +1 Avengers Evolution](https://bloxdex.gg/games/1-avengers-evolution) (declara que a wiki está em construção para pets/odds; não traz odds auditadas).

## Chance matemática do painel de Design atual

O Design propõe um pet por raridade por ovo, então se o pool tiver exatamente esses cinco pets, a chance de cada pet é a mesma da sua raridade:

| Raridade | Odds por abertura | Chance acumulada em 10 | em 25 | em 50 | Aberturas médias sem pity |
|---|---:|---:|---:|---:|---:|
| Comum | 60% | 99,9895% | praticamente 100% | praticamente 100% | 1,67 |
| Incomum | 25% | 94,37% | 99,925% | >99,999% | 4 |
| Raro | 10% | 65,13% | 92,82% | 99,48% | 10 |
| Épico | 4% | 33,52% | 63,96% | 87,01% | 25 |
| Lendário | 1% | 9,56% | 22,22% | 39,50% | 100 |

`P(ao menos um em n) = 1 - (1-p)^n`; média até o primeiro = `1/p`. Valores assumem aberturas independentes, odds fixas, sem luck, sem pity e um resultado por raridade. Odds de categoria não são odds do pet se houver vários pets dentro da categoria: nesse caso, cada item precisa de uma chance final explícita e a soma de todos os resultados precisa ser 100%.

**Impacto importante:** a taxa 1% significa 100 aberturas em média, não garantia em 100. Se cada ovo custar C Vitórias, custo médio esperado do primeiro lendário é `100 × C`; com limite de 25, é no máximo `25 × C` e a média do hard pity proposto abaixo é aproximadamente `22,22 × C`. Usar esse cálculo antes de fixar o custo do ovo.

## Proposta recomendada para v1 (não confundir com decisão anterior aprovada)

Decisões já escritas em Design: um ovo por mundo; cinco raridades; pesos 60/25/10/4/1; bônus de Força; abertura com suspense; 1 slot inicial e +1 nos rebirths 2 e 5; dez pets ao todo e espécies finais pendentes. Confirme no Config/place se isso já foi aplicado.

Proposta desta pesquisa, sujeita a aprovação do Théo:

- Manter odds 60/25/10/4/1 em cada ovo de mundo, um pet individual por tier; sem luck boosts na v1.
- Implementar pity transparente: 1% base para Lendário e garantia na 25ª abertura consecutiva sem Lendário do mesmo ovo. Persistir contador separado por ovo; resetar ao receber Lendário. Mostrar `Lendário: 1% base · garantido na abertura N/25`; quando N=25, a chance real da próxima abertura é 100%. Pity não pode alterar o resultado sem aparecer na descrição do usuário.
- **Decisão do Théo (25/11): duplicatas podem ser equipadas normalmente.** Cada cópia ocupa um slot e seu bônus soma como cópia independente; três Lendários repetidos cabem nos três slots. Com os buffs propostos, isso dá 2,2× em Gotham (1 + 0,4 + 0,4 + 0,4) e 2,8× em Metrópolis (1 + 0,6 + 0,6 + 0,6). Isso é decisão do JLE, não algo comprovado pelos vídeos. Cópias não se multiplicam entre si.
- Bônus-base de treino como primeira hipótese para simular (não aprovado ainda): Gotham +5%, +10%, +15%, +25%, +40%; Metrópolis +10%, +15%, +25%, +40%, +60%. Composição aditiva dentro de pets: `MultPet = 1 + soma(BonusTreino dos pets equipados)`, e depois MultPet compõe com os outros grupos conforme o sistema central. Um único pet equipado não deve superar os heróis de progressão equivalentes; slots de rebirth são 1, 2, 3.
- O preço do ovo deve ser expresso em Vitórias e alvo de clears, não arbitrado sem medida. Simular um preço de aproximadamente 2–3 clears da primeira etapa de cada mundo; comparar contra comprar heróis, e ajustar em Play para a primeira abertura cedo e o ciclo lendário não consumir a economia inteira. O número final deve ficar explícito em Config.
- Limite inicial de inventário de 30 cópias, alinhado ao espaço mostrado em referências da categoria; tornar configurável. O hatch só é iniciado se há espaço para qualquer resultado. Full inventory: não cobrar, não incrementar pity, não sortear. Mostrar motivo e atalho para gestão de pets.
- Gacha paga com Wins apenas na v1. Não adicionar ovos vendidos por Robux, Wins compráveis por Robux, bônus de sorte pago ou troca de itens dentro da T09. Se houver moeda comprável por Robux mais tarde, integrar PolicyService e as odds reais antes de qualquer compra.

## Economia e composição de bônus

- Design pede que pets sejam bônus menores que heróis e não necessários para vencer. O multiplicador deve aplicar ao treino/Força por segundo (conforme Config/Contrato atual), e não dar um segundo bônus de dano além da Força já adquirida.
- MultPet por soma evita que 3 slots multipliquem um ao outro em cascata. Com hipótese W1, 3 lendários de origens distintas dão `1 + .4 + .4 + .4 = 2.2×`; W2 é `2.8×`. Com limites únicos por espécie e dois mundos, o maior loadout pode ser diferente; medir combinação máxima real.
- A partir dos valores de heróis, testar se abrir ovo compete de forma justa com a próxima compra. Garantir retorno de investimento determinístico suficiente em comum/incomum e não deixar que o progresso do jogador dependa de obter o 1%.
- Persistir `OwnedPets`, `EquippedPets`, contadores de pity por EggId, e versão do schema. Rebirth preserva pets e contadores salvo regra posterior explícita.

## Checklist T09 a fechar

- **T09.1:** dois ovos (um por mundo), pool com dez IDs, raridades/odds/bônus/preços/modelos explícitos e compatíveis com slots/economia.
- **T09.2:** regra pura de seleção testável; servidor chama RNG; cliente jamais envia raridade/pet/chance; weights totalizam exatamente 100%; simulação estatística e caso determinístico de pity.
- **T09.3:** comprar/abrir com cobrança única e resultado replicado em `ResultadoOvo`; UI anima apenas o resultado recebido do servidor. Falha não cobra nem dá item.
- **T09.4:** equipar/desequipar server-side, validar posse e slots por rebirth, bonus efetivo e duplicatas equipadas ocupam slots e somam bônus aditivamente, sem multiplicar o próprio pet. Inventário cheio falha antes do custo.
- **T09.5:** sair/entrar mantém posse, equipamentos e pity; replay/reenvio não dá hatch grátis, item duplicado por race, nem cobrança dupla. Save falho não é “persistência testada”.

### Referências ao projeto

[[Projeto - Justice League Evolution]] · [[Tasks - Théo]] · [[Design - Core Loop e Sistemas]] · [[Economia e Fórmulas - Config v0]] · [[Contrato de Integração - Back x Front]] · [[Noob to Max Stage In +1 Anime Eyes - Codex]] · [[Noob to Master in +1 Anime Eyes - Codex]] · [[I Went From Noob to MASTER in Roblox +1 Avengers Evolution - Codex]] · [[Noob to Master in Avengers Evolution - Codex]]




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

