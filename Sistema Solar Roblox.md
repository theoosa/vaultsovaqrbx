---
tipo: mapa
orbita: mapa
atualizado_em: 2026-11-28
tags: [roblox, sistema-solar/mapa]
---

# 🌌 Sistema Solar Roblox

Mapa do vault. O sistema solar vive no **grafo** (o Graph view 2D e o plugin 3D Graph): as notas ficam nas pastas de
sempre, e são as ligações e as cores que formam o Sol, os planetas, as luas, os cometas e os asteroides. Quanto mais
perto do Sol, mais importante e mais geral é a nota.

| Corpo | O que é | Tag | Cor no grafo |
|---|---|---|---|
| ☀️ **Sol** | Princípios que valem pra **qualquer** jogo de Roblox (e este mapa) | `sistema-solar/sol` | dourado |
| 🪐 **Planetas** | Grandes áreas de conhecimento, em órbita por importância | `sistema-solar/planeta` | uma cor por planeta |
| 🛰️ **Projeto** | Hub do jogo atual | `sistema-solar/projeto` | branco |
| 🌙 **Luas** | Notas específicas de um planeta: estudos com dados, sistemas, documentação técnica | `sistema-solar/lua` + `orbita/pN` | tom claro da cor do seu planeta |
| ☄️ **Cometas** | Vídeos e ideias úteis, mas pontuais ou ainda não validados | `sistema-solar/cometa` | ciano |
| 🪨 **Asteroides** | Notas antigas, incompletas ou desatualizadas. Ficam guardadas, com o problema anotado | `sistema-solar/asteroide` | marrom |

Cada nota tem no frontmatter `orbita:` (sol, lua, cometa, asteroide), `planeta:` (o planeta que ela orbita; o primeiro
é o principal) e a tag `sistema-solar/...`. É o `planeta:` que liga cada lua e cada cometa ao seu planeta no grafo.
Notas que precisam de revisão têm `status: revisar`. Os hubs do Sol e dos planetas ficam na pasta `Sistema Solar`.

**Cores em degradê:** do quente perto do Sol ao frio longe dele. Planetas 1 laranja → 2 coral → 3 rosa → 4 magenta →
5 roxo → 6 violeta → 7 azul. Cada lua e cada cometa leva a tag `orbita/pN` do seu planeta principal, e a lua fica com a
versão clara da cor dele. As regras de cor ficam em `.obsidian/graph.json` (2D, vale a primeira regra que combina) e em
`.obsidian/plugins/3d-graph/data.json` (3D, vale a última).

**Órbitas em escala:** o grafo é uma simulação de física e não fixa posições. A versão exata está no canvas
[[Sistema Solar - Órbitas]]:
- o Sol fica no centro;
- os planetas ficam em órbitas a cada 720 unidades, separados por ângulos iguais de 51,4°;
- as luas ficam em anéis em volta do seu planeta;
- o cinturão de asteroides fica entre os planetas 4 e 5;
- os cometas ficam no anel de fora, na direção do seu planeta.

Os anéis são desenhados pelo `Sistema Solar/Órbitas.svg`.

## ☀️ O Sol
**[[Sol - Fundamentos Roblox]]**: as leis que aparecem em várias fontes e servem pra qualquer projeto. O núcleo é o
[[00 - Conhecimento Consolidado]].

## 🪐 Os planetas, do mais importante pro menos

| # | Planeta | Por que está nessa órbita |
|---:|---|---|
| 1 | [[Planeta 1 - Ideia, Nicho e Fantasia]] | A fantasia decide o PTR, a métrica mais importante. Um core loop forte não salva uma fantasia que ninguém entende (Jay #03, #07) |
| 2 | [[Planeta 2 - Core Loop, Onboarding e Retenção]] | Prender o jogador em 60 s e trazê-lo de volta no dia seguinte (Jay #03, #07) |
| 3 | [[Planeta 3 - Game Feel]] | Feedback, SFX e suspense separam os jogos do topo (Tap #02) |
| 4 | [[Planeta 4 - Monetização]] | Conversion rate pesa no algoritmo; o jogo precisa se pagar (Tap #01, #02) |
| 5 | [[Planeta 5 - Marketing e Lançamento]] | Sem CTR e sem vídeo na página, o jogo não é jogado (Tap #01, skum #08) |
| 6 | [[Planeta 6 - Métricas e Processo]] | Ler os números, lançar rápido, melhorar com consistência (Jay #03, #07) |
| 7 | [[Planeta 7 - Produção - Arte e Técnica]] | Como fazemos as coisas: 3D, animação, UI, performance. Essencial, mas é o "como", não o "o quê" |

Critérios da ordem: relevância pra Roblox em geral, utilidade em vários projetos, impacto em design, qualidade e
lançamento, e quanto é prático e atual.

## 🛰️ Projetos atuais
Dois jogos separados. Nenhuma decisão de um vale para o outro.
- **[[Projeto - Fight a Goblin]]**: o que já foi decidido, o que já está implementado e o que ainda é proposta.
- **[[Projeto - Justice League Evolution]]** (desde 22/11): incremental simulator com os heróis da DC; testers em
  25/11 e lançamento em 26/11.

As notas de cada projeto são luas dos planetas acima.

## ☄️ Cometas
Fila de entrada: [[Vídeos Úteis]]. Um cometa vira lua quando outra fonte confirma, ou quando traz números e casos reais.

| Cometa | Órbita principal | Por que é cometa |
|---|---|---|
| [[05 - TikTok - momentumcash - Prompts de Claude para Roblox]] | Planeta 3 | 19 prompts sem número nem caso real; conteúdo de divulgação do Discord dele |
| [[06 - TikTok - lihfolk - Modelos com IA e thumbnails de alto CTR]] | Planeta 7 | O CTR de 4–6% é dele, não dá pra checar; a parte de Claude Design é opinião |
| [[08 - TikTok - skumstudio - Como rodar ads com pouco dinheiro]] | Planeta 5 | Números de uma só fonte (8% de CTR, US$ 16/dia → 100 jogadores) |
| [[09 - TikTok - Jaymeal - Bounce rate e playtime]] | Planeta 2 | Carrossel de dicas sem dados (combina com o Jay, mas não traz números) |
| [[10 - TikTok - Vários - UI, 3D, animação e live ops]] | Planeta 7 | Clipes curtos, 3 deles sem fala |
| [[15 - YouTube - Tizzy - 4 jogos virais e o fracasso de Boats Go Boom]] | Planeta 2 | Pós-mortem e números autorrelatados; diagnóstico não corroborado |

## 🪨 Cinturão de asteroides
Nenhum foi apagado. Cada um tem um aviso no topo com o problema e uma sugestão.

| Nota | Onde está | Problema | Sugestão |
|---|---|---|---|
| [[LISTA]] | raiz do vault | Cronograma da semana de 17/11, sem data e sem links | Arquivar como histórico ou atualizar |
| [[GoblinLord_AssetNotes]] | `GoblinLord/art/...` | Goblin Lord realista (v1), substituído pelo [[GoblinLord_v3_AssetNotes]] | Manter como histórico |

Luas que precisam de revisão (`status: revisar`), mas continuam na órbita:
- [[Protótipo de Combate - Técnico]]: descreve a fase 1 (16/11), anterior ao dano no servidor, ao combo de 4 golpes e aos 0,40 s.
- [[Combat_BasicAttack_Animations_Notes]]: ainda cita 0,5 s entre golpes.
- [[World01_Gacha_Weapons_Notes]]: a linha de status do topo ("ainda não exportado") contradiz a seção "integrada no Studio (17/11)".

As notas de `GoblinLord/art` não foram movidas: ficam ao lado dos `.blend` e dos scripts, e os caminhos relativos
delas quebrariam.

## ⚠️ Contradições em aberto (para o Théo decidir)
1. **O Mundo 4 é o mundo de neve?** [[Visão geral - Mundos e Armas]] diz "Mundo 4: não definido" e que o mundo de neve
   vem num update. As armas de [[World04_Gacha_Weapons_Notes]] são de inverno ("The Everfrost Frontier").
2. **O dano depende do mundo?** [[Mecânica - Nuke]] diz que uma arma do Mundo 3 é melhor que uma do Mundo 1.
   [[Balanceamento - Dano das Armas Mundo 1]] diz que só a raridade define o dano, mas vale só pro Mundo 1.
3. **Quem é o primeiro chefe?** [[GoblinLord_v3_AssetNotes]] chama o Goblin Lord de "primeiro chefe", mas
   [[Balanceamento - Chefes Mundo 1]] começa pelo Goblin Thief e não tem nenhum "Goblin Lord".
4. **SFX com IA:** o Tap (#02) diz que não funciona; o momentumcash (#05) diz pra usar ElevenLabs. Hoje o Sol registra
   a síntese "IA gera candidatos, a curadoria é à mão".
5. **Réguas de CTR:** 1–2% de média (Tap #01), 4–6% com ChatGPT (lihfolk #06), 8% com ForgeUI (skum #08).
6. **O Sol tem uma parte de projeto:** a seção *Aplicação direta: Fight a Goblin* do [[00 - Conhecimento Consolidado]]
   é específica do projeto. Recomendação: mover essa seção, com o texto intacto, para o [[Projeto - Fight a Goblin]].
   **Não foi feito:** espera sua aprovação.

## Como manter o sistema
1. Link novo → [[Vídeos Úteis]] (fila).
2. Estudar seguindo [[_Como estudo os vídeos]]. A nota nasce em `Vídeos Úteis` com `orbita: cometa`, a tag
   `sistema-solar/cometa` e o `planeta:` certo.
3. Promover a lua (trocar pra `orbita: lua` e `sistema-solar/lua`) quando outra fonte confirmar ou quando trouxer
   números e casos reais. A nota não muda de pasta.
4. O que valer pra qualquer jogo entra no [[00 - Conhecimento Consolidado]]; o planeta ganha o link.
5. Nota velha ou superada → aviso de asteroide no topo. Nunca apagar.
6. Antes de gerar atividades, tarefas, prompts ou código, consultar [[Regra de trabalho - Obsidian como segundo cérebro]]; depois registrar decisões e aprendizados e ligar a nota ao hub. Esta regra vale para toda a IA que trabalhar no vault.

