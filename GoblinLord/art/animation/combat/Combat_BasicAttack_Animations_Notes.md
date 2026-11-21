---
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
status: revisar
tags: [sistema-solar/lua, status/revisar, orbita/p7]
---

> [!warning] Precisa de revisão (desatualizada)
> A inspeção de 17/11 cita `BASIC_INTERVAL` = 0,5 s. Hoje o valor é **0,40 s** (Théo, 19/11; ver [[Balanceamento - Dano das Armas Mundo 1]]). **Sugestão:** atualizar os tempos citados.

# Ataques básicos por classe — Notas (Sovaq Studios)

## O que existe no projeto (inspeção, 17/11/2026)

- **Rig do jogador:** R15. O avatar do jogador usa as juntas padrão; os bonecos de prévia usam `AnimationConstraint`.
- **Animações padrão:** só o `Animate` do Roblox (idle, andar, correr...). Não existe nenhuma animação de combate em asset
  nem pasta de animações.
- **Como o combate anima:** por poses **procedurais** (`CombatClient.ProceduralAnimator`), aplicadas por cima do
  idle e da caminhada. Não usa AnimationTrack nem marcadores de animação.
- **Tempos reais do golpe (`CombatPoses.SLASH`):** duração **0,26 s**, Hit (impacto, número de dano) em **0,085 s**,
  rastro de 0,03 a 0,17 s, blendOut de 0,14 s, um golpe a cada **0,5 s** (`CombatTuning.BASIC_INTERVAL`).
- **Marcador "Hit":** o jogo usa o evento `impact` do track no tempo `SLASH.impact`, e não marcadores de animação.
  As animações de classe usam **esse mesmo instante**. Se os tempos divergirem, o `BasicAttackController` avisa no console.
- **Arma:** a malha é soldada no `RightGripAttachment` pelo `Tool.Grip`. Com o braço parado, a lâmina sai
  perpendicular ao antebraço, apontando pra frente.

## Sistema novo

- `ReplicatedStorage.Combat.ClassAttacks`: uma lista de keyframes por classe. A autoria é feita no espaço do
  personagem, informando:
  - a direção do antebraço, a direção da lâmina e a dobra do cotovelo;
  - o giro e a inclinação do tronco;
  - a flexão das pernas (com os pés parados).

  O solver desconta o giro do tronco e usa o punho (até cerca de 49°) para chegar na lâmina desejada. Assim, a
  trajetória da arma é exatamente a que foi autorada.
- `BasicAttackController` lê o atributo `Class` da arma equipada. Classes que ainda não têm animação usam os golpes antigos.
- **Nada mudou em:** dano, cooldown, velocidade, raridade, classes, VFX e câmera.

## Classe 1 — Espada (corte diagonal), para aprovação

| Tempo | Fase | Pose |
|---|---|---|
| 0–0,035 s | Antecipação | mão sobe acima do ombro direito, lâmina cai por trás do ombro, tronco gira pra direita, joelhos dobram um pouco |
| 0,035–0,085 s | Ataque | a lâmina passa por cima do ombro e desce em diagonal; o tronco gira pra esquerda |
| **0,085 s** | **Hit** | braço estendido na altura do peito, lâmina em diagonal "/" pra frente, braço esquerdo recua (peito aberto) |
| 0,085–0,2 s | Follow-through | a mão termina baixa à esquerda e a lâmina sai pra fora (visível da câmera de trás) |
| 0,2–0,26 s + 0,14 s | Recuperação | volta à guarda e depois ao idle sem estalo |

## Prévias

- Pasta `preview/`:
  - `01`–`03`: linha do tempo de frente, de lado e em 3/4. São 8 instantes, incluindo o Hit, e o último boneco mostra a trajetória da ponta (azul = fora do golpe, amarelo = rastro ativo, vermelho = Hit).
  - `04`–`05`: o seu avatar em Play com a arma real, congelado em 0,035 s e no Hit.
- No Studio:
  - `Workspace.ArtPreview.AnimPreview_Sword`: as fileiras congeladas (z = 60).
  - Bonecos `Loop_*` (z = 30, x = 216–240), que repetem o golpe na velocidade real e em 0,25× quando o jogo está em Play.
- Ferramentas de dev:
  - `ServerStorage.Dev.AnimPreviewRig` (`make`, `pose`, `sheet`).
  - `CombatClient.DevCombat`, um BindableFunction que só existe no Studio (atacar e câmera lenta).

## Próximo (depois da aprovação)

Lança (estocada), Espadas duplas (X, um Hit só), Greatsword (corte amplo) e Adaga (corte curto), todas com os mesmos
tempos. Depois, comparar as cinco lado a lado.

## Redesign: pegada + idle por classe (fase 2, aguardando aprovação)

### Auditoria e correção da pegada
- O `RightGripAttachment` do R15 manda o eixo Z da arma pra cima do braço. Como as armas foram exportadas com a face
  larga em Z, a lâmina ficava **deitada**: a parte chata virada pra cima e o fio pros lados.
- **Correção:** `Tool.Grip` de todas as armas do Mundo 1 (e o `OffHandGrip` das Gêmeas) foi girado em 90° no eixo
  da lâmina. Os valores antigos ficaram salvos nos atributos `GripOriginal` e `OffHandGripOriginal`.
- Com isso, o fio fica pra frente e pra trás e a face larga fica pros lados. Isso vale também no jogo, porque o
  `CombatServer` usa o `Tool.Grip`.

### Solver (ClassAttacks)
- `M.measure(character)`: lê os attachments reais do rig.
- IK de dois ossos com controle do punho:
  - `{ ik = "handle", d }`: põe a mão esquerda no cabo, com a mesma rotação da mão direita (pegada de duas mãos).
  - `{ ik = "point", p, blade, face }`: põe a mão num ponto, com a lâmina numa direção e a face larga virada pra onde quiser.
- Campos extras de pose: `rootYaw`, `legs`, `head`.

### Idles (`ClassAttacks.idles`)

| Classe | Arma de teste | Pose |
|---|---|---|
| Sword (VV Ultimatum) | Juramento | solta e confiante, espada baixa na direita apontando pro chão, pra fora |
| DualSwords (GPO) | Gêmeas | direita baixa e aberta pro lado, esquerda apoiada no ombro |
| Greatsword (Ichigo / Jaeyun) | Quebra-Portões | lâmina em pé ao lado do rosto, face larga pra frente, duas mãos no cabo, base larga |
| Spear (Nioh / AC) | Lança do Vigia | lança em pé à direita, ponta acima da cabeça, base perto do chão |
| Dagger (AC) | Presa do Covil | base de lado, adaga invertida à frente do quadril, saindo pra fora |

- **Vitrine:** `Workspace.ArtPreview.IdlePoses` (z = 160). As fileiras Front (x 240–200), Side (x 160–120) e
  ThreeQuarter (x 80–40) são montadas por `AnimPreviewRig.idleSheet`.
- **Prévias:** `preview/10`–`15`, incluindo a vista de trás (câmera de jogo).
- **Ainda não aplicado no jogo:** os idles só existem na vitrine. Entram no personagem junto com os combos, depois da aprovação.
- **Correção (adaga, braço dentro do tronco):** o pivô do ombro do R15 fica na borda interna do braço, então girar o braço
  inteiro em volta do próprio eixo o empurrava pra dentro do tronco. Agora os braços guiados por direção usam IK sem essa
  torção: o cotovelo fica pra fora e quem gira é o punho. As outras quatro poses mantiveram a mesma silhueta. Prévias: `preview/16`–`18`.
- **Correção (arma entrando na mão: Espada, Duplas, Greatsword):**
  - **Causa:** o ponto de pegada exportado fica no topo do cabo, colado na guarda, mas a mão de bloco do R15 tem
    cerca de 1,03 de profundidade ao longo do cabo. Metade da mão engolia a guarda.
  - **Correção:** `Tool.Grip` foi deslocado em direção ao pomo em (base da guarda − 0,53) pra face da frente da mão
    ficar logo atrás da guarda. Valores aplicados:

    | Arma | Deslocamento |
    |---|---|
    | Sucateiro | −0,64 |
    | Juramento | −0,53 |
    | Gêmeas (mão direita) | −0,60 |
    | Gêmeas (mão esquerda, `OffHandGrip`) | −0,56 |
    | Quebra | −0,69 |

    Os valores ficam nos atributos `GripHandShift` e `OffHandGripHandShift`.
  - Os cabos medem 0,6–1,3 e são mais curtos que a mão, então o pomo agora fica em parte dentro da mão, atrás.
    A guarda e a lâmina ficam livres.
  - Greatsword: a mão esquerda desceu para `d = −0,75`.
  - Adaga e lança não foram mexidas.
  - Prévias: `preview/19` (antes) e `preview/20`–`22` (depois).
- **Correção (Duplas, espada do ombro dentro do corpo):** a lâmina da mão esquerda atravessava o braço e o ombro.
  - A mão esquerda agora usa IK num ponto: `p = (-1.3, 1.7, -1.3)`, lâmina `(-0.5, 0.25, 0.83)`, face larga pra cima.
  - Esse ponto foi escolhido por uma busca automática entre posições sem colisão com cabeça, tronco e braços.
  - A espada só toca a própria mão e o antebraço (o cabo dentro da mão), nas 3 vistas.
  - Prévia: `preview/23`.

## Combos de 4 golpes — 5 classes (fase 3, aguardando aprovação)

### Arquitetura (usa o sistema que já existia, sem criar outro em paralelo)
- O jogo já tinha 1 clique = 1 golpe, cadência fixa (`CombatTuning.BASIC_INTERVAL = 0.5`), Hit em 0,085 s e uma
  variação a cada clique que volta ao início depois de 0,8 s parado. Os combos usam isso: **cada clique toca o próximo
  dos 4 golpes** da classe.
- **Tempo, idêntico nas 5 classes** (as constantes ficam em um lugar só e valem pra todas):
  - cada golpe dura a cadência inteira (0,5 s);
  - Hits clicando direto: **Hit1 0,085 · Hit2 0,585 · Hit3 1,085 · Hit4 1,585 s**;
  - combo inteiro em **2,0 s**, já com a volta ao idle dentro do 4º golpe;
  - 1 Hit por golpe (as Duplas também, mesmo movendo as duas lâminas). Dano e cooldown não mudaram.
- **Marcadores:** o projeto não usa marcadores de animação, o dano sai do evento `impact`. Criei
  `BasicAttackController.Hit` (BindableEvent), que dispara `(passo, "Hit1".."Hit4")` uma vez por golpe.
- **Continuidade:**
  - antecipação 0–0,03 s, Hit 0,085 s, follow-through até 0,16 s;
  - de 0,16 a 0,5 s o corpo flui até a prontidão do golpe seguinte e nunca volta ao idle no meio do combo;
  - no 4º golpe, a pose final segura até 0,34 s e volta ao **idle aprovado da própria classe** em 0,5 s.
- **Idle no jogo:** o idle aprovado de cada classe agora é a camada base do personagem quando ele não ataca
  (`ProceduralAnimator.base`). Ao andar ou pular, as pernas voltam pra animação padrão (`legMask`) e os braços continuam
  segurando a arma.
- **Pés plantados:** IK de pernas (`step` e `shift` pra passos e transferência de peso), sem deslizar.
- **Arquivos:**
  - `ReplicatedStorage.Combat.ClassAttacks`: motor, idles, coreografia e ajustes.
  - `CombatClient.ProceduralAnimator`: camada base e máscara de pernas.
  - `CombatClient`: medidas do rig e idle base.
  - `BasicAttackController`: passo do combo e evento Hit.

### Coreografia

| Classe | 1 Abertura | 2 Continuação | 3 Intensificação | 4 Finalização |
|---|---|---|---|---|
| Espada | diagonal ↘ do alto-direita | revés na outra diagonal (forma X) | corte horizontal largo, base baixa | passo à frente, diagonal subindo, espada erguida em linha |
| Lança | estocada do quadril, 2 mãos | varrida lateral larga, 1 mão | varrida vertical subindo até o alto | bote longo com passo grande, lança inteira em linha |
| Duplas | direita sobe em diagonal | esquerda corta na horizontal | as duas giram juntas, em alturas diferentes | as duas descem cruzando: braços cruzados e lâminas abertas em X |
| Greatsword | tomba sobre o ombro e desce pesada | varrida horizontal de volta | corte vertical subindo até erguida (a esquerda volta ao cabo) | golpe por cima com avanço, lâmina rente ao chão, pose baixa e larga |
| Adaga | corte curto subindo pela direita (braço alto) | desce em diagonal até baixo-esquerda | revés horizontal, braço aberto pro lado | punho sobe e crava pra baixo, pose bem baixa |

### Qualidade: checagem automática (`ServerStorage.Dev.ComboFix`)
- Varre o combo inteiro de 0,02 em 0,02 s e mede:
  - braços dentro do tronco ou da cabeça;
  - lâmina dentro do corpo (por amostras ao longo dela, já que o hull de colisão do Roblox dava falso positivo);
  - arma abaixo do chão;
  - mão fora do alcance do braço.
- Um ajustador procura o menor deslocamento da mão (às vezes com um giro pequeno da lâmina) que tira a colisão. Os
  valores ficam no bloco "AJUSTES AUTOMÁTICOS" do módulo. A pose de prontidão entre golpes também é ajustada (`readyFix`).
- **Limitações conhecidas** (braço de bloco de 1 stud de grossura):
  - Lança: a ponta de trás da haste raspa no antebraço direito perto do punho nas estocadas, porque a pegada
    aprovada é no meio da haste.
  - Adaga: a lâmina invertida passa rente ao antebraço.
  - Duplas: o antebraço direito encosta um pouco no tronco em duas transições.
  - Greatsword: com as duas mãos no cabo, os braços cruzam à frente do peito, igual ao idle aprovado.
  - Os cortes que cruzam o corpo na Greatsword são com uma mão (estilo Ichigo); com as duas, o braço esquerdo entrava no tronco.

### Testes
- Em Play com o seu avatar:
  - spam de cliques gera golpes em 0,00 / 0,50 / 1,00 / 1,51 s, e o 5º reinicia o combo;
  - Hit4 das Duplas congelado: o X aparece certo;
  - volta ao idle das Duplas depois do combo;
  - sem erros no console.
- **Vitrine:** `Workspace.ArtPreview.ComboPreview`, uma fileira congelada por classe com idle, Hit1, fim1, Hit2, fim2,
  Hit3, fim3, Hit4 e pose final, em 3 vistas.
  - Posição: classes a cada 240 studs em X a partir de x = 300, z = 220.
  - O script `ComboLoop` faz bonecos repetirem o combo inteiro em Play, na velocidade real e em 0,25×.
- **Não verificado:** vídeo em velocidade real (o Studio não grava). A fluidez em movimento precisa ser vista em Play,
  na vitrine ou atacando.
- Prévias: `preview/combos/01`–`13`.

## Correções pós-revisão (braços no avatar real, espada no ombro, trava de Shift)

- **Causa dos braços estranhos no jogo:** o avatar usa o rig novo (`AnimationConstraint`), e a animação padrão de
  idle e andar do Roblox era multiplicada por cima da nossa pose. A vitrine não tem animação, então lá parecia certo.
  No avatar, a mão ficava cerca de 0,5 stud fora do lugar e a lâmina girava 18°.
  - **Correção** (`ProceduralAnimator`): as poses de classe (idle e combo) agora **substituem** a animação padrão
    (`apply(offset, w)`, `track.override`). No tronco, cabeça e braços a substituição é total. Nas pernas vale só
    parado: andando, a animação de andar volta.
  - Os sequenciais Especial e Nuke continuam somando por cima, como antes.
  - Medido em Play no avatar: desvio de **0,00 stud e 0°** nas 5 classes.
- **Duplas, espada de cima:** agora fica **apoiada no ombro**, com a mão à frente do ombro esquerdo e a lâmina deitada
  pra trás encostando no topo do ombro.
  - Posição: `p = (-1.05, 0.95, -0.75)`, lâmina `(-0.10, 0.35, 1.00)`, achada por busca (contato com o ombro, sem
    colisão, sem tapar o rosto).
  - No golpe 1 ela continua apoiada enquanto a direita ataca.
- **Trava de Shift:** `StarterPlayerScripts.ShiftLock`. A opção nativa do Roblox foi desligada
  (`EnableMouseLockOption = false`), porque dependia da configuração de cada jogador e mostrava outro cursor.
  - Shift liga e desliga.
  - Mouse preso no centro, câmera deslocada 1,75 pra direita, personagem vira com a câmera.
  - Ponto branco de 6 px com contorno escuro sutil no centro da tela.
  - Não age em cenas de câmera (Especial/Nuke) nem com o personagem ancorado.
  - Testado em Play (liga e desliga).
- Prévias: `preview/combos/14`–`16`.

## Correção: braços encolhidos no avatar real

- **Causa:** o avatar do jogador tem braços mais longos que o boneco de referência e ombros um pouco mais estreitos.

  | Medida | Avatar | Boneco |
  |---|---|---|
  | Braço de cima | 1,41 | 1,24 |
  | Antebraço | 1,27 | 1,12 |
  | Alcance ombro→pegada | 2,25 | 2,02 |

  O solver escalava as posições das mãos pela largura dos ombros e usava os comprimentos de braço do boneco. Com o
  alvo curto demais pro braço longo, o cotovelo dobrava: 66° na Espada, contra 1° no boneco. A Greatsword não sofria
  porque o alvo da mão dela é longe, então o braço se estica todo de qualquer jeito.
- **Correção** (`ClassAttacks.measure` e `solve`):
  - o modo por direção (idles) usa os comprimentos reais do braço do rig;
  - o modo por ponto (combos e alguns idles) reescala a posição autorada em volta do ombro do próprio rig, pelo
    alcance do braço dele (`REF` = boneco de referência).
  - Assim o cotovelo dobra igual ao autorado em qualquer avatar R15. No boneco, nada mudou.
- **Medido em Play no avatar** (cotovelo real, direito/esquerdo), com 0,00 de desvio de pegada nas 5 classes:

  | Classe | Avatar | Boneco |
  |---|---|---|
  | Espada | 1°/1° | 1°/1° |
  | Duplas | 1°/139° | 1°/155° |
  | Greatsword | 1°/1° | 1°/1° |
  | Lança | 90°/15° | 92°/15° |
  | Adaga | 72°/21° | 75°/17° |

- Prévias lado a lado (avatar no meio): `preview/combos/17`–`19`.

## Status: APROVADO (17/11/2026)
Idles por classe, combos de 4 golpes das 5 classes, correção dos braços no avatar real, espada das Duplas no ombro e
trava de Shift: aprovados pelo Théo.

## Locomoção por classe (andar / correr) + corrida no Shift + trava no Alt

- **O que deixava o andar duro:** os braços ficavam presos na pose de idle e só as pernas usavam a animação padrão.
- **Agora** (`ClassAttacks.locomotion`) o andar e o correr são procedurais pra cada classe:
  - **Pernas:** ciclo de passada sincronizado com a distância percorrida, pra não deslizar. Passada de 5,5 studs
    andando e 8,5 correndo; andando de costas, a passada inverte.
  - **Tronco:** quadril gira com a perna, ombros giram ao contrário, sobe e desce no passo, e inclina pra frente ao
    correr (estilo anime).
  - **Braços andando:** a pose de idle aprovada da classe. A Espada sobe um pouco a ponta pra não raspar no chão.
  - **Braços correndo:**

    | Classe | Pose na corrida |
    |---|---|
    | Espada, Duplas, Adaga (Naruto) | braços levemente pra trás, lâminas deitadas atrás do corpo |
    | Lança (Persona / GPO) | lança baixa ao lado, ponta à frente, braço esquerdo balançando |
    | Greatsword (VV / Ichigo) | arrastada atrás com o braço pra trás, ponta baixa, face larga pra cima (lê da câmera de trás); braço esquerdo balançando |

    A Greatsword no ombro bateu na cabeça (lâmina de 1,75 de largura), por isso ficou arrastada.
  - **Transições:** parado ↔ andando ↔ correndo são contínuas. No ar (pulo, queda, escalada, nado) as pernas usam a
    animação padrão e os braços continuam segurando a arma.
  - **Atacando em movimento:** as pernas seguem a corrida (`ProceduralAnimator.legSource`) e o tronco e os braços fazem o golpe.
- **Corrida:** `StarterPlayerScripts.Sprint`. **Shift alterna andar/correr**, com velocidades em `CombatTuning`:
  `WALK_SPEED = 16` e `RUN_SPEED = 26`.
  - Respeita o travamento do combate (não mexe enquanto o WalkSpeed é 0).
  - Em celular aparece um botão pequeno "»".
- **Trava de câmera:** passou do Shift pro **Alt**.
- **Checagem:** 8 fases da passada × andar/correr × 5 classes. Limpo, exceto:
  - toques leves de mão no tronco nas Duplas;
  - a ponta de trás da haste da Lança perto do braço;
  - a Greatsword andando, com os braços cruzados igual ao idle aprovado.
- **Testado em Play no avatar:** Shift corre a 26, Alt trava com o ponto no centro, atacar correndo funciona e o console não mostra erros.
- **Vitrine:** `Workspace.ArtPreview.LocoPreview` (z = 320). Fileiras congeladas Run_A, Run_B e Walk, e o script
  `LocoLoop` com bonecos andando e correndo no lugar em Play.
- Prévias: `preview/locomotion/01`–`04`.
