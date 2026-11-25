---
tipo: estudo-de-genero
fontes:
  - "YouTube: 'De Noob ao VENOM MAIS FORTE sem Robux! (+1 Venom Evolution)' (27:40, U6ubuKMAGlA), transcrição completa"
  - "YouTube: 'DO NOOB A GOD NO +1 EVOLUÇÃO DOS VINGADORES' (FLOKII BLOX, 25:06, yqj3hO1nv1w), transcrição completa"
  - "YouTube: 'Noob to pro +1 slayer evolution' (18:03, y5wP36RV49s), transcrição em hindi; 2 outros vídeos sem fala"
  - "Pro Game Guides: Complete +1 Venom Evolution Beginner's Guide (07/11/2026)"
  - "Rotrends e API pública do Roblox (descrições, CCU, favoritos), lidos em 22/11/2026"
estudado_em: 2026-11-22
projeto: Justice League Evolution
tags: [roblox, genero, incremental-simulator, core-loop, retencao, monetizacao, sistema-solar/lua, orbita/p2]
orbita: lua
planeta: ["[[Planeta 2 - Core Loop, Onboarding e Retenção]]", "[[Planeta 1 - Ideia, Nicho e Fantasia]]", "[[Planeta 4 - Monetização]]"]
---

# Gênero "+1 X Evolution" — Venom, Avengers e Slayer

> **Tese:** é um *incremental simulator* em que **o número cresce sem parar e o avatar muda de visual a cada
> evolução**. O jogador treina parado, gasta a força numa pista de etapas, e as vitórias compram o próximo personagem.
> O que segura o jogador não é a dificuldade, e sim **uma recompensa sempre a poucos minutos de distância**.
> Estudado para o [[Projeto - Justice League Evolution]].

É lua (não cometa) porque traz números reais de vários jogos e três fontes que concordam entre si.

## O mercado (dados de 22/11/2026)
| Jogo | Criador | Criado em | CCU agora | Favoritos | Observação |
|---|---|---|---:|---:|---|
| +1 Venom Evolution | Bottled Potential | 05/10 | ~27k (pico 101,9k) | 308k | Top Earning #91, sessão média 15,8 min, 96,7% de likes, 77M visitas em 7 semanas (Rotrends) |
| +1 Avengers Evolution | +1 Spidey Evolution | 29/10 | ~4k | 8,6k | Marvel sem licença. Heróis comprados em sequência |
| +1 Slayer Evolution | Fluxzi | 02/11 | ~3,5k | 161k | 15 personagens, 17 etapas, 35 títulos, 10 zonas de treino |
| +1 Sukuna Evolution | +1 Domain | 28/10 | ~3,4k | 342k | Já está no **Mundo 4** em 25 dias |
| +1 Superhero Evolution | Giggity Goo Games | 27/07 | ~275 | 643k | Já foi grande e hoje está quase vazio |

- **O gênero está saturado:** a busca "+1 Evolution" devolve mais de 20 jogos ativos (Ghoul, Scary, Catboy, Sandworm,
  Power Fruit, Super Saiyan...). Isso confirma o Tap #04: copiar algo cuja demanda já foi atendida não pega. O
  diferencial precisa ser visível.
- **Os jogos morrem rápido sem update:** o Superhero Evolution caiu de jogo grande para 275 CCU em 4 meses. Os que estão
  vivos lançam **um mundo novo a cada 1–2 semanas** e fazem *admin abuse* no dia do update.
- **Nomes do gênero:** "+1 [Fantasia] Evolution" com uma tag na frente ([UPD🧬], [W2🌍], [🏴‍☠️W4]). A tag muda a cada
  update e mostra que o jogo está vivo.

## O core loop (igual nos três)
1. **Treinar:** ficar parado numa estação (alto-falante no Venom, campo de treino no Avengers, pedra no Slayer) e
   **clicar na tela ao mesmo tempo**. Clicar soma ao ganho passivo (Avengers: 4k por clique contra 42k no campo).
2. **Etapas:** a pista sai do lobby. Cada etapa mostra o **poder recomendado** (Avengers: 210 → 700 → 4,4k → 18k →
   88k → 310k → 1,5M → 140M → 420M → 2,4B → 11B). Ao entrar, os inimigos nascem. Matou todos, a etapa está limpa.
3. **Vitórias:** depois de limpar, **você escolhe entre pegar as vitórias daquela etapa (e voltar) ou arriscar a
   próxima**. Avengers: 1 → 3 → 8 → 15 → 50 → 120 → 280 → 650 → 3k → 6,5k → 13k → 26k → 50k → 100k (último). As
   etapas não somam: só vale onde você parou. Esse *push your luck* é o momento de maior tensão do jogo.
4. **Gastar:** as vitórias compram o próximo personagem (sempre em sequência, sem pular), ovos de pet, auras e evoluções.
5. **Rebirth:** zera a força e o nível, aumenta o multiplicador (2x → 3x → 4x...), libera estações melhores e mais slots
   de pet (Avengers: 5 rebirths → 3 pets).
6. **Mundo 2:** abre ao vencer o chefe final da etapa 15 (Venom: Mundo 2 a partir da etapa 16 e Mundo 3 da 31).

**O ritmo:** subir de nível é rápido e **as vitórias são o gargalo** (Venom, 7:21). No Mundo 2 inverte: as vitórias
sobram e falta nível (Venom, 13:19). O jogo alterna o gargalo para nunca ficar parado.

## As etapas
- **Etapas normais:** ondas de capangas. **Chefes a cada poucas etapas**, sozinhos ou com capangas, com HP visível
  (Venom: 1,5M na 12, 14M na 15, 291B na 30, 5,1 quatrilhões na 45).
- **Chefes com padrões simples e telegrafados:** zonas em círculo e em cone no chão, 3–4 ataques, escudo com torres para
  quebrar a cada ~30% de vida (Venom, 11:40). Ninguém achou difícil. **O chefe é espetáculo, não barreira.**
- **Entre as etapas há obstáculos de travessia** (Venom: paredes para grudar, roda-gigante, plataformas que somem,
  helicóptero, canhão). Isso deixa a pista com cara de aventura e não de menu.
- **Recomendado acima do que você tem não impede de entrar.** O jogador arrisca e às vezes vence (Avengers venceu
  140M tendo 64M usando as habilidades). Esse "quase" gera clipes e conversa.
- **Morrer:** revives gratuitos vêm das recompensas por tempo de jogo, e a etapa recomeça.

## A fantasia de evolução
- **O avatar muda de visual por etapa da evolução:** no Venom nasce uma cabeça no ombro no nível 5, a armadura cobre o
  corpo no 28, aparecem tentáculos no 45 e ele fica gigante no 100. **Cada evolução tem um golpe especial próprio.**
  É o que mantém o youtuber falando "olha isso".
- **Avengers e Slayer** trocam o modelo pelo personagem da franquia (Viúva Negra → Falcão → Homem-Formiga → Homem-Aranha
  → Pantera → Capitão → Dr. Estranho → Feiticeira → Hulk → Homem de Ferro → Capitã Marvel → Thor). Cada herói tem
  **2 habilidades (E e R)**, pode voar etc. O mais caro do mundo custa 300k vitórias.

## Ganchos de retenção (o que deixa desconfortável sair)
| Gancho | Exemplo | Por que prende |
|---|---|---|
| Recompensa por like + favorito + grupo | Venom: 1,2M de EXP (47M no guia) no primeiro minuto | Dá um salto de nível imediato e sobe os favoritos, que pesam no algoritmo |
| Códigos | 2x por 30 min, baú, revive | Trazem o jogador de volta a cada update (Discord) |
| Presente por tempo de jogo | Botão amarelo: 2x vitórias por 15 min, revive grátis, troféu, mega baú | **Sempre há um presente "quase pronto"** |
| Recompensa diária | Slayer: vitórias, dados e 2x todo dia | Motivo para voltar amanhã (D1) |
| Ganho offline | Slayer e Sukuna | O jogador não "perde" por sair, mas volta para buscar |
| Missões em cadeia | Avengers: ganhar 25k de poder → 100 vitórias, poção 300%, ovo | Sempre um próximo objetivo pequeno |
| Chefe de mundo com hora marcada | Slayer: o Akaza volta ao lobby a cada poucos minutos | **FOMO**: "faltam 30 s, não saio agora" |
| RNG de títulos e auras | Slayer: 35 títulos de Comum a SECRET; auras de 3% de chance | Um caça-níquel leve por cima do loop |
| Índice / coleção | Avengers: completar o índice dá 2x | Completar a coleção |
| Bônus de amigos | Venom: +20% por amigo (até 60%) | Convites viram crescimento |
| Admin abuse e eventos | Venom: estação 10x e 3x vitórias no dia do update | Pico de CCU no lançamento do update |
| Ranking global | Todos | Competição visível (Jaymeal #09) |

## Monetização observada
- **Estações de treino só com Robux** (Venom: Concert Rig, Sonic Cannon, Doom Siren...; Avengers: "o resto é com
  Robux").
- **2x vitórias (passe)** dobra o que sai do pad de recompensa.
- **Slots extras** (itens, pets) com Robux; **baús/ovos** com Robux; ofertas tipo "250x de poder" no meio do treino.
- Venom: **5 passes e 36 produtos** (Rotrends). Muitos produtos baratos e recompráveis, como o Tap #02 descreve.

## Insights para levar
1. **O diferencial tem que estar na thumbnail e no nome**, porque o gênero está lotado (Tap #04). Para o
   Justice League Evolution, o diferencial óbvio é a **licença oficial da DC**: nenhum concorrente pode mostrar os
   heróis de verdade.
2. **O avatar precisa evoluir de forma visível**, com um golpe especial por herói.
3. **O pad "pegar agora ou arriscar"** e o **poder recomendado no muro** são o coração do suspense (Tap #02).
4. **Sempre um presente a minutos de distância** (tempo de jogo, missão, chefe do lobby). A escada 60 s → 5 min →
   30 min → D1 do Jay #07 aparece inteira nesses jogos.
5. **Plano de updates desde o dia 1:** mundo novo a cada 1–2 semanas e admin abuse, senão o jogo cai como o
   Superhero Evolution.

## Relacionado
- [[00 - Conhecimento Consolidado]] · [[Projeto - Justice League Evolution]]
- [[03 - Jay - Como faria 100k no Roblox do zero]] e [[07 - TikTok - Jay - Core loop, D1 e habilidade de game design]] (escada de retenção)
- [[02 - Tap - Psicologia Nintendo aplicada ao Roblox]] (suspense, parede no mid game, produtos baratos)
- [[04 - Tap - Nichos que dão dinheiro e como achar uma boa ideia]] (saturação, timing, comunidade)

## Complemento: vídeos enviados pelo Théo em 25/11/2026

- [Avengers Evolution — NTqvb_SFcPo](https://www.youtube.com/watch?v=NTqvb_SFcPo): “Noob VS Max Level in Roblox Avengers Evolution”. Referência de combate do JLE: em 4:28–4:36, Doom ataca automaticamente quando o jogador entra em combate; o vídeo também distingue ataques M1/clique de habilidades acionadas por botão. Usar como referência geral para auto-ataque e input manual adicional, sem copiar fórmulas de dano ou cooldown.
- [Venom Evolution — 86PHizYsueU](https://www.youtube.com/watch?v=86PHizYsueU&t=3s): “GASTEI 999 MIL ROBUX ATÉ ZERAR O VENOM EVOLUTION!”, Canal Clash War (~21:13), legenda automática em português. O endereço anteriormente anotado, 86PHizYsuU, tinha erro de digitação; a afirmação anterior de indisponibilidade se referia ao endereço incorreto.
  - Usar o vídeo para entender o modelo de jogo e sua progressão: etapas e mundos, evolução visual, chefes, recompensas e treino na esteira. Em 19:51–20:10, o jogador fala de farm na esteira e autoclique para progressão/ranking.
  - **Não usar Venom como referência de combate de JLE.** O estilo de combate não é o desejado e, conforme esclarecido pelo Théo, Venom não tem combate automático. A cena em que uma habilidade ativada faz Venom sair do avatar é uma habilidade acionada pelo jogador, não auto-ataque por proximidade. Avengers é a referência para o combate automático próximo do inimigo e o ataque manual extra.
  - A Hive Queen (12:04–12:55) tem objetivos em fases envolvendo Tesla, útil como observação geral de design de chefes, fora da decisão de combate T04.
- As definições de JLE — auto-ataque por proximidade, clique manual como ataque extra e ganho de Força uma vez por evento aceito — vêm das decisões explícitas do Théo, não de fórmulas demonstradas nesses vídeos. Estudo registrado em paráfrase e timestamps, sem transcrição integral.



## Dois vídeos novos de Venom Evolution (25/11/2026)

- [[12 - YouTube - BayoBlox - Evolui de Noob a Venom]]: 40:08, progressão inicial. A transcrição automática veio em inglês por dublagem; números incertos foram anotados com ressalva. Fala de nível + Vitórias e formas 4×/8×/32× antes do Mundo 2; 99× aparece depois.
- [[13 - YouTube - Venom Evolution - Novo Mundo 3]]: cerca de 53 min, começa com Mundos 1 e 2 concluídos; mostra evento, esteiras 8×/10× e o Mundo 3. Não representa onboarding nem economia sem boost.
- Nenhum demonstra fórmula de heróis do JLE. O painel recomendado de Gotham está em [[T07.1 - Catálogo de Heróis]]. A fala sobre autoataque no primeiro vídeo fica fora do estudo de combate e não substitui as decisões do Théo.