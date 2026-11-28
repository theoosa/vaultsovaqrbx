---
tipo: design-de-jogo
projeto: Justice League Evolution
definido_por: Théo
atualizado_em: 2026-11-22
tags: [roblox, justice-league-evolution, core-loop, progressao, rebirth, etapas, sistema-solar/lua, orbita/p2]
orbita: lua
planeta: ["[[Planeta 2 - Core Loop, Onboarding e Retenção]]", "[[Planeta 4 - Monetização]]"]
---

# Design — Core Loop e Sistemas

Hub: [[Projeto - Justice League Evolution]] · Referência de gênero: [[11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer)]]

> ✅ = **decidido pelo Théo** (22/11). 💡 = **padrão adotado**: a IA de cada um implementa assim e ajusta no playtest,
> sem precisar de aprovação (o Théo pode mudar quando quiser). ❓ = em aberto.

## Core loop ✅
**Em uma frase (< 10 s, Jay #07):** *"Treine, derrote vilões nas etapas, ganhe vitórias e desbloqueie os heróis da Liga."*

1. **Treinar** numa mini estação → ganha **Força**.
2. **Etapas:** com mais Força, vence etapas mais altas → ganha **Vitórias**.
3. **Gastar Vitórias** em **personagens da DC** (jogar como eles) e **pets**.
4. **Rebirth** → mais multiplicador de treino → recomeça mais rápido.

Lançamento com **2 mundos de 15 etapas cada**. Na v1, as Vitórias compram só **personagens e pets**. Outras mecânicas
ficam para updates.

## 0. Mundos ✅ (22/11)
| | **Mundo 1 — Gotham City** (Batman) | **Mundo 2 — Metrópolis** (Superman) |
|---|---|---|
| Clima | Cidade **noturna**: becos, telhados, docas e o **Asilo Arkham** ao fundo | Cidade **clara e moderna**: arranha-céus, avenidas, o prédio da **LexCorp** e tecnologia alienígena |
| Inimigos comuns | **Capangas e gangues** (ameaças "pé no chão") | Evoluem de **capangas da LexCorp** para **robôs** e **ameaças alienígenas** |
| Chefe etapa 5 / 20 | **Pinguim** | **Lex Luthor** com armadura |
| Chefe etapa 10 / 25 | **Charada** | **Metallo** |
| Chefe etapa 15 / 30 | **Coringa** | **Brainiac** |
| Por que nessa ordem | Gotham é crime urbano: um primeiro desafio mais humano | Metrópolis atrai supervilões poderosos: combina com a subida de poder depois de Gotham |

Fontes: [DC — Batman](https://www.dc.com/characters/batman) · [DC — as cidades do universo DC](https://www.dc.com/blog/2023/01/30/a-super-place-to-live-rating-the-cities-of-the-dc-universe) ·
[DC — Lex Luthor](https://www.dc.com/characters/lex-luthor) · [DC — Brainiac](https://www.dc.com/characters/brainiac).
O Abismo recicla os inimigos e chefes dos dois mundos.

## 1. Treino e Força ✅
- O jogador treina em **mini estações**. As estações melhores são liberadas pelo **número de rebirths**.
- Treinar dá **Força** (o nome pode mudar, mas o conceito inicial é Força).
- 💡 Como nos três jogos de referência: ganho passivo por tick parado na estação **+ clique na tela** somando ao ganho.
  Ganho por tick = `base da estação × multiplicador de rebirth × herói × pets × boosts`.
- 💡 Estações por mundo: 1x (inicial) · 2x (entrar no grupo do Roblox) · 4x · 10x · 20x · 35x · 50x (por rebirth) · e
  1–2 estações só com Robux (100x / 250x). O Mundo 2 traz estações com base mais alta.

## 2. Etapas ✅
- **Cada etapa começa num muro opaco** que mostra **o número da etapa e a Força recomendada**.
- Dentro da etapa nascem **2 waves de 4 inimigos = 8 inimigos por etapa**, cada um com uma vida definida (✅ 22/11).
- **Etapas individuais** ✅: cada jogador tem a própria corrida, e **os seus inimigos só aparecem para você**. Outros
  jogadores podem estar na mesma pista, mas não veem nem acertam os seus inimigos. O multiplayer fica no
  [[#10. Abismo — modo cooperativo (estilo Genshin) ✅ lançamento|Abismo]].
- **Chefes nas etapas 5, 10 e 15:** sem waves e sem capangas, **só o chefe**.
- A Força recomendada **não bloqueia** a entrada: o jogador pode arriscar (é assim nos jogos de referência e gera os
  momentos de "quase").
- 💡 Dano por golpe = Força do jogador × multiplicador do golpe. A vida do inimigo é tabelada por etapa (ver Balanceamento).
  Uma etapa com a Força exatamente igual à recomendada deve levar **~15–20 s**. Com 10x a recomendada, os inimigos
  morrem num golpe só.
- 💡 Chefes: 2–3 ataques **telegrafados** (círculo e cone no chão), barra de vida grande e intro curta. É espetáculo,
  não parede (#11).
- 💡 Entre as etapas, um obstáculo leve de travessia (voo, salto, plataforma) para a pista parecer aventura. Fica para o
  Mundo 2 ou para um update se faltar tempo.

## 3. Vitórias ✅ ("só vale a maior")
- Cada etapa dá mais vitórias que a anterior.
- **Não acumulam entre as etapas:** se o jogador limpa as etapas 1 e 2, recebe **só as vitórias da etapa 2** (ex.: 3),
  e não 1 + 3.
- 💡 Como funciona na prática (igual aos jogos de referência): ao limpar uma etapa, aparece um **pad "Pegar X
  vitórias"**. Pisar nele **entrega as vitórias daquela etapa e leva de volta ao lobby**. Se o jogador seguir para o
  próximo muro, arrisca por uma recompensa maior. Se morrer, volta ao lobby **sem nada daquela corrida**.
  - ✅ **Morrer não tira nada e não dá nada:** o jogador volta ao lobby com a Força e as Vitórias que já tinha, e
    a corrida em que morreu não paga (22/11).
  - 💡 Revive grátis vem das recompensas por tempo de jogo; revive pago é um produto barato.

## 4. Rebirth ✅
O rebirth:
- **zera a Força** (Vitórias, personagens e pets ficam);
- **aumenta o multiplicador de treino** de forma permanente;
- **libera estações novas**;
- **libera o Mundo 2** (junto com vencer o chefe da etapa 15, 💡).
- 💡 Requisito de Força para o rebirth: cresce por rebirth (ex.: `1.000 × 4^n`). Multiplicador: `1 + n` (1x, 2x, 3x...,
  igual ao Avengers). +1 slot de pet nos rebirths 2 e 5.

## 5. Personagens da DC ✅
- Comprados com **Vitórias**. O jogador **joga como eles** (troca de avatar).
- Cada um dá um **multiplicador de Força** no treino.
- 💡 Compra **em sequência** (precisa ter o anterior), como no Avengers: deixa claro qual é o próximo objetivo.
- ✅ **12 personagens por mundo, 24 no lançamento** (22/11), em ordem de compra (do mais fraco ao mais forte):

| # | Mundo 1 — Gotham | Mundo 2 — Metrópolis |
|---:|---|---|
| 1 | Robin — Damian Wayne | Supergirl — Kara Zor-El |
| 2 | Batgirl — Barbara Gordon | Shazam — Billy Batson |
| 3 | Nightwing — Dick Grayson | Lanterna Verde — Hal Jordan |
| 4 | Batwoman — Kate Kane | Aquaman — Arthur Curry |
| 5 | Red Hood — Jason Todd (anti-herói) | Cyborg — Victor Stone |
| 6 | Catwoman — Selina Kyle (anti-heroína) | Martian Manhunter — J'onn J'onzz |
| 7 | Harley Quinn (versão anti-heroína) | Canário Negro — Dinah Lance |
| 8 | Green Arrow — Oliver Queen | Green Arrow — traje blindado do Dawn of DC |
| 9 | Flash — Barry Allen | **Flash — Wally West na Cadeira de Mobius** |
| 10 | Mulher-Maravilha — Diana | Mulher-Maravilha — armadura da Águia Dourada |
| 11 | Superman — traje clássico | Superman — traje preto de regeneração (quadrinhos) |
| 12 | **Batman — Bruce Wayne, traje clássico** | **Batman — The Darkest Knight** |

  - Os 5 últimos de cada mundo são os **mesmos heróis** (no Flash, o manto passa de Barry para **Wally West**): no
    Mundo 2 voltam numa **versão evoluída**. Isso é a fantasia
    "Evolution" do gênero (o avatar muda de visual, #11) aplicada aos heróis.
  - **Fiéis ao canon:** conferir cada traje em wiki e arte
    oficial, principalmente o **traje preto de regeneração** do Superman (fase "Reign of the Supermen") e a
    **The Darkest Knight**.
  - ✅ **Versões do Mundo 2 (aprovadas pelo Théo em 22/11).** Mulher-Maravilha e Green Arrow como o Claude sugeriu; o
    Théo trocou o Flash por **Wally West na Cadeira de Mobius** e o Batman Hellbat pelo **The Darkest Knight**.
    | Herói | Traje sugerido | Origem | O que muda no visual |
    |---|---|---|---|
    | Mulher-Maravilha | **Armadura da Águia Dourada** | *Kingdom Come* (Waid e Alex Ross, 1996); entra na continuidade em *Wonder Woman* vol. 2 #144; volta no filme *Mulher-Maravilha 1984* | Armadura dourada completa, elmo de águia e **asas**. É o maior salto visual dos três |
    | Flash | **Wally West na Cadeira de Mobius** (escolha do Théo) | *Flash Forward* #6 (2020) | A versão cósmica do Wally, ligada ao conhecimento e aos poderes da cadeira. A cadeira pode virar parte do modelo ou um efeito |
    | Batman | **The Darkest Knight** (escolha do Théo) | *Dark Nights: Death Metal* (2020): a forma mais poderosa do Batman Who Laughs, vinda do Multiverso Sombrio, com poderes cósmicos | ✅ É um vilão, e o Théo aprovou mesmo assim (22/11). Para **todas as idades**, só suavizar o terror (sem sorriso macabro nem sangue) |
    Fontes das duas: [DC — Multiverso Sombrio](https://www.dc.com/blog/2017/06/16/dc-hints-at-evil-versions-of-batman-for-dark-nights-metal-one-shots) ·
    [DC — Darkest Knight](https://www.dc.com/blog/2020/08/13/dark-nights-death-metal-lobo-tomizes-november-with-a-multiversal-last-stand) ·
    [DC — final de Flash Forward](https://www.dc.com/blog/2020/02/05/dc-reveals-epic-game-changing-plans-for-free-comic-book-day-2020).
    | Green Arrow | **Traje blindado do Dawn of DC** | *Green Arrow* (Joshua Williamson, 2023); o #7 explica a mudança | Partes blindadas cinza, capuz e capa maiores, arco e flechas tecnológicos |
    Fontes: [DC — as armaduras da Mulher-Maravilha](https://www.dc.com/blog/2020/07/27/going-for-the-gold-inside-wonder-woman-1984s-iconic-winged-armor) ·
    [Den of Geek — Águia Dourada](https://www.denofgeek.com/movies/wonder-woman-costume-golden-eagle-armor-explained/) ·
    [ComicBook — traje novo do Green Arrow](https://comicbook.com/comics/news/dc-green-arrow-new-costume-2023-joshua-williamson/) ·
    [ComicBook — Green Arrow #7](https://comicbook.com/comics/news/green-arrow-7-new-costume-arrowcar-dc-spoilers).
    Antes de modelar, conferir a arte oficial das edições citadas (regra de fidelidade).
- 💡 Habilidade própria (E/R) **não** entra na v1 (Théo escolheu só o multiplicador). Fica como update, e combina com o
  sistema inovador.

## 6. Pets ✅
- Comprados com **Vitórias** (ovos). Dão bônus de Força.
- 💡 1 ovo por mundo, 5 raridades (Comum 60% · Incomum 25% · Raro 10% · Épico 4% · Lendário 1%), abertura com
  suspense (tremer → rachar → revelar, Tap #02). 1 slot no início, +1 nos rebirths 2 e 5.
- **Decisão do Théo (25/11): duplicatas podem ser equipadas.** Cada cópia ocupa um slot e soma seu bônus; três Lendários repetidos podem ocupar os três slots. Os bônus somam entre si, não multiplicam pet por pet.
- 💡 Pets com tema DC (Krypto, Ace, Streaky...): a licença cobre.

## 7. Sistema inovador ❓ (do Théo)
✅ **Vai ser implementado; o desenho ainda será discutido** (22/11). O gênero está saturado (#11), e a licença da DC é o
diferencial na thumbnail. Falta um diferencial **no gameplay**. É a parte criativa do Théo. Ideias para a discussão 💡:
1. **Chamado da Liga:** a cada 10 min, um vilão gigante invade o lobby (Darkseid, Apocalypse...). Todos os jogadores
   lutam juntos e cada um ganha vitórias pelo dano que causou. Junta o FOMO do Akaza do Slayer com cooperação, e é ótimo
   para clipes.
2. **Fusão de heróis:** dois heróis comprados viram uma forma combinada com multiplicador maior (ex.: Batman + Superman
   → "World's Finest").
3. **Evolução do traje:** cada herói tem 3 estágios visuais (traje básico → clássico → lendário), liberados por rebirth.
   Traz a fantasia "Evolution" do Venom (o avatar muda) para os heróis.

## 8. Ganchos de retenção 💡 (escopo do lançamento)
Em ordem de prioridade (#11, Jay #07, Jaymeal #09):
1. **Like + favorito + grupo** → boost grande de Força no primeiro minuto.
2. **Presente por tempo de jogo** (5, 10, 20, 30, 45, 60 min): 2x vitórias por 15 min, revive, ovo.
3. **Códigos** (lançamento, "JUSTICE", 1k likes...).
4. **Recompensa diária** (7 dias).
5. **Ranking** de Força e de Vitórias no lobby.
6. Depois do lançamento: missões em cadeia, ganho offline, bônus de amigos, índice de heróis.

## 9. Monetização 💡 (Planeta 4)
- **Passes:** 2x Vitórias · 2x Força · Auto-treino · +1 slot de pet · Estação VIP (100x).
- **Produtos baratos e recompráveis:** poção 2x Força (15 min) · poção 2x Vitórias · revive · pacotes de Força (tempo
  de treino pulado) · ovo premium.
- **Starter pack de 72 h**, com preço casado com os pacotes de Robux (Tap #02).
- ✅ A licença não limita a monetização (22/11).

## 10. Abismo — modo cooperativo (estilo Genshin) ✅ lançamento
✅ (22/11) Um modo chamado **Abismo**, separado das etapas, que **dá para jogar em grupo, mas não é obrigatório** (dá para ir
sozinho). A inspiração é o **Abismo Espiral do Genshin Impact**. ✅ **Entra no lançamento (26/11).**

💡 Como o Abismo funciona e como adaptar:
| Abismo (Genshin) | Abismo da Liga 💡 |
|---|---|
| Andares com várias câmaras, cada uma com ondas de inimigos **já vistos no mundo aberto** | **Andares** (ex.: 12), cada um com 3 câmaras de ondas de **inimigos reciclados das etapas** e um chefe das etapas no último andar de cada bloco |
| **Cronômetro** por câmara; as estrelas (1–3) dependem do tempo que sobra | Cronômetro por câmara; **1–3 estrelas** pelo tempo. As estrelas dão a recompensa |
| Reseta a cada ciclo (≈ 2 semanas a 1 mês), com **bênção/modificador** diferente | **Ciclo semanal** com um **modificador** que muda (ex.: "Kryptonita: −50% de vida", "Speed Force: +30% de velocidade de ataque") |
| Recompensa só na primeira vez de cada estrela no ciclo | Estrelas dão **Vitórias + moeda exclusiva do Abismo** (gasta em cosméticos, auras ou um herói exclusivo) |
| Solo | **1 a 4 jogadores** (party ou fila); a vida dos inimigos escala com o tamanho do grupo |
| — | **Ranking semanal** do andar mais alto com o menor tempo (competição visível, Jaymeal #09) |

- Acesso por um **portal no lobby** com requisito mínimo (ex.: ter vencido a etapa 10 ou 1 rebirth).
- É o principal **motivo para voltar toda semana** (reset + modificador novo) e para **jogar com amigos** (convites
  trazem jogadores, #11).
- ✅ **Recicla os inimigos e os chefes das etapas**, como o Abismo do Genshin faz: os mesmos modelos e animações, com
  mais vida, combinações novas e o modificador da semana. Não precisa de modelo novo.

## Balanceamento 💡 (Config v0; calibrar no playtest)

> Os números são hipóteses de trabalho, não fórmulas confirmadas de Venom Evolution, Avengers Evolution ou Slayer Evolution. A pesquisa mostra o loop de gênero, mas não publica as tabelas internas. Fórmulas e IDs estão em [[T01.2 - Config v0 e Handoff para Claude]].

A curva é contínua: Metrópolis usa as etapas globais 16–30, sem reiniciar o expoente. Força recomendada = arredondar(100 × 2,5^(n−1)); Vitórias = arredondar(1 × 2,5^(n−1)). O Config contém a fórmula e gera os 30 registros.

| Etapa Gotham | Força rec. | Vitórias | Etapa Metrópolis | Força rec. | Vitórias |
|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 1 | 16 | 93132257 | 931323 |
| 2 | 250 | 3 | 17 | 232830644 | 2328306 |
| 3 | 625 | 6 | 18 | 582076609 | 5820766 |
| 4 | 1563 | 16 | 19 | 1455191523 | 14551915 |
| **5 👑** | 3906 | 39 | **20 👑** | 3637978807 | 36379788 |
| 6 | 9766 | 98 | 21 | 9094947018 | 90949470 |
| 7 | 24414 | 244 | 22 | 22737367544 | 227373675 |
| 8 | 61035 | 610 | 23 | 56843418861 | 568434189 |
| 9 | 152588 | 1526 | 24 | 142108547152 | 1421085472 |
| **10 👑** | 381470 | 3815 | **25 👑** | 355271367880 | 3552713679 |
| 11 | 953674 | 9537 | 26 | 888178419700 | 8881784197 |
| 12 | 2384186 | 23842 | 27 | 2220446049250 | 22204460493 |
| 13 | 5960464 | 59605 | 28 | 5551115123126 | 55511151231 |
| 14 | 14901161 | 149012 | 29 | 13877787807814 | 138777878078 |
| **15 👑** | 37252903 | 372529 | **30 👑** | 34694469519536 | 346944695195 |

O prêmio continua sendo somente o da maior etapa concluída e coletada na corrida; recompensas anteriores não se somam. Morrer não tira nem concede Vitórias. Etapas normais: 2 waves × 4 inimigos; etapas locais 5, 10 e 15: apenas o chefe. Força recomendada não bloqueia a entrada.

Valores de combate v0: intervalo de ataque 0,65 s; dano por golpe = Força × 0,1; inimigo normal = 0,3 × Força recomendada (3 golpes no recomendado); chefe = 3 × Força recomendada (30 golpes). Com oito inimigos normais em sequência, o alvo calculado é 15,6 s; chefe, 19,5 s. A 10× Força recomendada, inimigos normais morrem com um golpe. Claude deve confirmar no fluxo real, incluindo animações e deslocamento.

### Curva de dificuldade ✅ (Théo, 25/11)
- **Começo fácil, intuitivo, bonito e "liso":** nos primeiros ~10 min o jogador avança sem travar, com recompensa
  frequente e controles óbvios (viciado em 60 s, preso em 5 min — Jay #07; "early game muito rápido" — Tap #02;
  "sempre uma recompensa a poucos minutos" — #11).
- **Depois de ~10 min, a dificuldade sobe aos poucos:** pede grind, mas um grind que **recompensa mais** (prêmios,
  estações, heróis e rebirths maiores), com a "parede" de verdade só no meio do jogo (Tap #02) e sem punir (Design §3:
  morrer não tira nada).
- Toda mudança de balanceamento (combate, etapas, treino, preços) passa por esta regra e é medida no playtest.
  ~~O combate de 25/11 segue a regra: no auto, uma etapa no poder recomendado leva ~15 s e o clique dobra o ritmo.~~
  (Superado: o manual voltou a 0,25 s provisório; ver a diretriz do Théo abaixo e [[T04 - Combate - Execução 25-11]] §12.)
- ⚠️ A simulação de ritmo existente ([[T01.2 - Config v0 e Handoff para Claude]], rebalanceamento de 23/11) é anterior
  ao combate real e não mede onde a dificuldade "vira" perto dos 10 min. Falta refazê-la com os tempos de combate medidos.

Metas históricas de playtest: 1ª vitória abaixo de 60 s; primeiro herói por volta de 3 min; primeiro rebirth entre 5–8 min; fim do Mundo 1 em 45–60 min. **Superadas nas metas conflitantes:** primeiro rebirth perto de 1 min e Gotham em 30–45 min. A auditoria atual de progressão e a simulação pendente estão em [[Progressão - Auditoria completa de curva, rebirths e máquinas]]. Ajustar a tabela como conjunto após medir tempo, taxa de clear e gastos.

## Diretriz registrada — ritmo inicial e comportamento básico dos inimigos (25/11)

### Decisões explícitas do Théo

- O início da gameplay deve ser fácil, intuitivo, bonito, suave e visualmente limpo.
- Por volta dos primeiros 10 minutos, a dificuldade deve começar a subir gradualmente. O jogador deve sentir um desafio um pouco maior e um grind mais recompensador, sem perder a clareza do loop.
- Os inimigos/personagens devem perceber o jogador quando ele se aproxima, ser atraídos por ele, avançar em sua direção e causar dano quando estiverem em alcance de ataque. Essa interação básica faz parte da fantasia de combate PvE desejada.
- As referências de jogos ajudam qualitativamente: Avengers Evolution para o loop de combate próximo com auto-ataque e input manual adicional; Venom Evolution para modelo/progressão, mundos, treino e recompensas. Venom não é referência do estilo de combate. As regras exatas de JLE vêm das decisões do Théo, não de fórmulas copiadas dos vídeos.

### Aplicação e limites

- Tratar “por volta de 10 minutos” como início de uma curva gradual, não como uma troca brusca de dificuldade acionada por relógio. Esta é uma orientação de design; calibrar a curva usando playtests.
- Preservar o começo acessível e manter recompensas/objetivos próximos. Depois, aumentar progressivamente a Força recomendada e o esforço de treino junto com recompensas que tornem o grind satisfatório. Usar as curvas de `Config` e medir tempo de clear, progressão de Força e Vitórias; não inventar valores finais a partir dos vídeos.
- **Correção do Théo (25/11):** não haverá combo. Cada personagem terá uma única animação de ataque repetida a cada golpe; sem sequência de ataques, contador, pitch progressivo ou variação de dano. Dano depende da Força e do multiplicador fixo do Config.
- O combate de jogador da T04 já foi testado no place v27 com `AttackIntervalSeconds = 0.65`, intervalo manual de `0.25 s`, raio `2`, ganho `0.625` por evento acertado. O contador/estado de combo do código v29 é legado e deve ser removido; cada personagem terá uma única animação de ataque repetida a cada golpe. O relatório mediu 2–5 s ao clicar no limite. Não aumentar cooldown ou HP automaticamente: avaliar isso dentro da curva completa, preservando a facilidade inicial e comparando sessões com auto-ataque e com clique.
- A detecção, perseguição e ataque dos inimigos não estavam implementados no relatório T04 v27; registrar como requisito futuro, ainda sem task atribuída. Não afirmar que está pronto nem alterar T04/T05 retroativamente.
- Alcance de percepção, velocidade de perseguição, alcance/cadência/dano do ataque inimigo, comportamento de retorno e tratamento de morte ainda não têm valores definidos. Buscar as regras existentes no place/Config; se ausentes, deixar como decisões de design para uma task futura, centralizadas no Config e testadas em servidor.
- A IA e o dano precisam respeitar a corrida individual da T05: inimigo só persegue/atinge o jogador autorizado daquela sessão; não atravessa sessões privadas nem acerta outros jogadores. Usar autoridade server-side e a arquitetura real do place.

### Fontes

- Decisão explícita do Théo nesta conversa, 25/11.
- T04 - Combate - Execução 25-11: estado v27 e medições de ritmo; T05 - Etapas - Execução 25-11: corridas individuais e escopo ainda sem ataque de inimigo.
- Vídeos Úteis/11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer): referências qualitativas e limites de uso registrados; Avengers para combate automático próximo + ataque manual, Venom apenas para progressão/modelo de jogo.
- Design - Core Loop e Sistemas: Config v0 e metas de tempo, a calibrar em playtest.

### Errata — medições reais da T04 v27 substituem a estimativa anterior

Uma observação anterior dizia que o clique dobraria o ritmo e não tornaria a luta trivial. Isso era uma estimativa anterior ao teste integrado e não descreve a medição v27. A execução real mediu, sem deslocamento: etapa normal raio 2 = 13,0 s no auto e 3,8 s com clique no limite; raio 10 = 7,2 s e 1,8 s; chefe = 18,9 s e 5,2 s. Use a tabela da execução T04 v27 como evidência atual. A recomendação agora é avaliar esses tempos junto à curva dos primeiros 10 minutos antes de mudar cooldown, HP ou raio.

> **Nota de Claude (25/11):** a medição limpa da etapa normal só no auto (raio 2) deu **15,0 s**, não 13,0 s (que veio de uma medição contaminada); os demais tempos acima continuam valendo. Detalhes em [[T04 - Combate - Execução 25-11]] §11–12.

## Onboarding e ritmo do Mundo 1 (decisões do Théo, 25/11/2026)

Meta atual de Gotham: **30–45 min**. O primeiro herói (Robin) custa **0 Vitórias** e é desbloqueado ao interagir com ele após a primeira vitória; *(Atualização 25/11, decisão do Théo: heróis **não** são bloqueados por etapa; o Robin grátis pode ser pego desde o início, e o tutorial apenas guia até ele depois da 1ª vitória.)* os outros preços do painel Gotham permanecem iguais. O tutorial ensina o core loop por ações: (1) seta leva à primeira etapa; (2) após receber a primeira Vitória, guia ao Robin grátis; (3) guia à estação de treino; (4) se o Rebirth ficar disponível antes ou durante isso, destacar o botão/ação de Rebirth sem interromper o caminho essencial. Depois, o jogador segue treino → etapa → Vitórias → herói → treino.

Recompensa diária, presente por tempo de jogo e recompensa de grupo são opcionais e não bloqueiam nem atrasam o tutorial/core loop. Começam a contar/ficam visíveis enquanto o jogador joga. Depois que o jogador tiver Vitórias suficientes para o primeiro pet, mostrar uma orientação curta para o ovo/pet. Quando puder comprar um herói ainda não possuído, destacar o próximo herói disponível com seta; evitar setas concorrentes ou repetição que impeça jogar.

**Estação inicial:** proposta atual do Théo é estação normal **2×** e estação de grupo **4×**, como recompensa gratuita e opcional por entrar no grupo. Isso atualiza a hipótese anterior 1×/2× desta nota. O balanceamento-base deve ser medido sem a estação de grupo; fazer também playtest com 4×, pois esse bônus acelera treino e pode reduzir o tempo de Gotham. Não obrigar o jogador a entrar em grupo para progredir.

A dificuldade pode começar a subir nas etapas 6–7, mas como aumento gradual para nível médio: uma pequena volta de treino deve permitir progresso; sem parede abrupta. Compatibilizar com a regra existente de começo acessível nos primeiros ~10 min. Meta de 30–45 min substitui para o alvo atual a antiga hipótese de 45–60 min. Medir checkpoints, não ajustar apenas a Força base: também considerar recompensas de Vitórias, preços, força recomendada, ganhos por estação e bônus/heróis.

Referências de gancho: [[07 - TikTok - Jay - Core loop, D1 e habilidade de game design]] sugere tutorial/primeira sessão curtos, 20–30 min de conteúdo convincente, engajar nos primeiros 5 min; [[09 - TikTok - Jaymeal - Bounce rate e playtime]] recomenda tutorial por ação com recompensa em cada passo; [[11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer)]] registra recompensas por tempo/diárias e objetivos a poucos minutos. Essas referências apoiam o formato, não comprovam tempos ou valores finais para JLE.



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


## Auditoria atual da progressão (25/11/2026)

A auditoria timestampada, decisões recentes e pendências da simulação estão em [[Progressão - Auditoria completa de curva, rebirths e máquinas]]. Decisões vigentes: primeiro rebirth perto de 1 minuto; máquinas permanentes nos rebirths 0/2/8/14/20/26. A máquina de grupo 2× é separada. A simulação antiga de 23/11 não inclui essa escada completa e não fecha a curva final.



## Marcos de desbloqueio das máquinas (Théo, 25/11/2026)

Decisão atual: máquina inicial liberada com 0 rebirths, segunda máquina com 2, depois novos desbloqueios a cada aproximadamente 6 rebirths: 8, 14, 20 e 26. Isto define os requisitos de desbloqueio; **não define nem confirma os multiplicadores de cada máquina**. A proposta mais recente da estação inicial é 2× e da estação opcional de grupo é 4×. Reconciliar os valores das máquinas permanentes com o Config/place antes de alterar o balanceamento. A máquina de grupo é separada da sequência. Ver [[Progressão - Auditoria completa de curva, rebirths e máquinas]].

> [!success] Atualização 28/11 — curva aplicada no place v63 (26/11)
> Rebirth `60 × 2,5ⁿ` / treino `1,45ⁿ`; estações por mundo Gotham 1/2/3,5/7/13/25× (R0/2/5/8/11/13) e Metrópolis 10/25/55/120/280/650× (entrada/R19/21/23/25/27). Simulado: Gotham 46 min, Metrópolis 59 min. Os valores antigos desta nota (110 × 4ⁿ, 3ⁿ, escada 0/2/8/14/20/26, 1/4/10/20/35/50×) estão **obsoletos**. Detalhes em [[Progressão - Auditoria completa de curva, rebirths e máquinas]].
