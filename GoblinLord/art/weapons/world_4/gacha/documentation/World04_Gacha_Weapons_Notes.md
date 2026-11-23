---
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
tags: [sistema-solar/lua, orbita/p7]
---

# WORLD_04_GACHA_WEAPONS — Notas (Sovaq Studios · Mundo 4, The Everfrost Frontier)

Seis armas de gacha **originais** (7 malhas: as Solstice Twinblades são duas espadas), feitas a partir da prancha do
Gemini `reference/World04_Gacha_Weapons_Concept.webp`. Mesmo estilo dos Mundos 2 e 3: prismas e peças torneadas com
bevel suave, pintura à mão no material e contorno de 0,02 aplicado na exportação.
**Regra do Mundo 4:** a neve e o gelo são **geometria**, não cor. Os montes de neve têm volume, ficam mais grossos que
a peça onde estão (cobrem as duas faces) e encostam nela. O fio da lâmina e o cabo ficam livres.
**Status (20/11/2026):** modelado, revisado no Blender e exportado. **Não foi enviado ao Roblox nem importado no
Studio**, porque o pedido proibia envio.

## Arsenal

| # | Arma | Raridade | Classe | Malha exportada | Comprimento | Triângulos* | Neve** |
|---|---|---|---|---|---:|---:|---:|
| 01 | Rimefang | Comum | Adaga (`Dagger`) | `W4_Common_Rimefang` | 3,16 | 6.968 | 34% |
| 02 | Everfrost Saber | Incomum | Espada (`Sword`) | `W4_Uncommon_EverfrostSaber` | 4,62 | 11.056 | 17% |
| 03 | Aurora Pike | Rara | Lança (`Spear`) | `W4_Rare_AuroraPike` | 8,00 | 6.424 | 19% |
| 04 | Solstice Twinblades (A fria / B lareira) | Épica | Duplas (`DualSwords`) | `W4_Epic_SolsticeTwinblades_A_Cold` / `_B_Hearth` | 4,39 / 4,44 | 4.976 / 6.152 | 24% / 22% |
| 05 | Glacier Bell | Lendária | Greatsword (`Greatsword`) | `W4_Legendary_GlacierBell` | 6,74 | 9.608 | 31% |
| 06 | Northstar Oath | Mítica | Espada (`Sword`) | `W4_Mythic_NorthstarOath` | 4,80 | 8.480 | 15% |

\* No export, já com o contorno. Todas ficam abaixo do limite atual de 20 mil por malha. O Everfrost passa de 10 mil
por causa das 24 agulhas de pinheiro, que já estão com bevel simples.
\*\* Fatia da área de cada arma em material de neve ou gelo, medida por `w4_weapons.snow_share()`. É uma medida
aproximada: conta também as laterais dos montes.

## Assinaturas e onde está a neve

| Arma | Assinatura (da prancha) | Neve e gelo |
|---|---|---|
| Rimefang | lâmina de gelo em pingente quebrado, borda serrilhada, **ponta partida**, ombros de aço escuro, couro com faixas vermelhas | monte compacto ao longo de todo o dorso, um tampão na fenda da ponta, capas nos dois ombros, cristais de gelo saindo dos ombros |
| Everfrost Saber | sabre prateado com fuller de gelo, **guarda de galhos de pinheiro**, cabo azul-marinho, pomo de cristal | um montinho de neve sobre cada tufo de agulhas, capa no centro da guarda, gelo ao longo do fuller e monte na base da lâmina |
| Aurora Pike | haste azul-marinho com veio verde-água espiralado, **cristal com núcleo aurora preso numa gaiola em losango**, ponta de cristal | montes nos ombros superiores da gaiola e nas bordas onde o cristal se apoia, anéis de neve sobre as braçadeiras e o encaixe (as do cabo ficam limpas), cristais de gelo |
| Solstice Twinblades | **contraste frio e lareira**: A prata com fuller de gelo e guarda de espinhos de gelo; B carmesim com fio escuro, canal de brasa e guarda de pétalas de cobre | A: capas grossas na guarda, monte na base, espinhos de gelo. B: monte no dorso, capa na guarda, neve nas pétalas e na base, para não parecer arma fora do inverno |
| Glacier Bell | lâmina larga de geleira com facetas, **espinha reforçada de aço escuro**, **guarda em sino** abrindo sobre a mão | a mais nevada: manto sobre os ombros do sino com pingos na borda, monte longo no dorso, neve na ponta e nas facetas, monte na base |
| Northstar Oath | lâmina fina com **canal azul-meia-noite**, **guarda em estrela-do-norte vazada** com gema verde-azulada, cabo verde-azulado | neve nas bordas internas da estrela, as que ficam viradas para cima; capas nos braços horizontais; gelo nas pontas e ao longo do canal; montes nas faces |

Diferenças em relação à prancha: na Northstar, a estrela ganhou braços mais largos e uma haste fina ligando a gema,
para o vazado aguentar o bevel e a gema não flutuar. A Aurora Pike ficou com 8,00 studs, um pouco mais longa que as
lanças do Mundo 1 (cerca de 7,6).

## Arquivos

```
art/weapons/world_4/gacha/
  reference/World04_Gacha_Weapons_Concept.webp
  blender/World04_Gacha_Weapons.blend          WORLD_04_GACHA_WEAPONS (fonte editável, olho desligado) + W4_Export (final)
  blender/scripts/w4_weapons.py                build(), check(), stats(), snow_share(), render_previews(), solo()
  blender/scripts/w4_export.py                 run(): atlas 1024 + contorno + FBX (exportador do Mundo 1)
  exports/World04_Gacha_Weapons.fbx · export.json
  textures/W4Weapons_All_{BaseColor,Normal,Roughness}.png
  documentation/preview/01_lineup_neutral.png  fundo cinza neutro, com nome, classe e raridade
  documentation/preview/02_lineup_winter.png   apresentação de inverno (céu e flocos só ATRÁS das armas)
```

- **Ajudantes de neve** (`w4_weapons.py`): `drift()` cria um monte ao longo de uma borda, com volume e calombos, mais
  grosso que a peça para cobrir as duas faces. `patch()` cria montes sobre as faces planas, `shard()` cria cristais de
  gelo e `snow_ring()` cria neve sobre a borda de peças redondas. Cada monte é um objeto próprio (`*_Snow*`), editável.
- **Rodar de novo:** no Blender, coloque no `sys.path` as pastas de scripts do GoblinThief e das armas dos Mundos 1 a 4.
  Depois rode `w4_weapons.build()`, `assert not w4_weapons.check()`, `w4_export.run()` e
  `w4_weapons.render_previews(<pasta preview>)`.
- As prévias usam as malhas exportadas, com textura e contorno, no EEVEE com culling, que é como o Roblox desenha.
- **Orçamento:** o `w4_export` sobe o orçamento para 30 mil só durante a exportação. A neve leva o conjunto a cerca de
  27 mil triângulos antes do contorno.

## Pendências

- **Studio:** não foi importado. Para isso é preciso enviar as malhas ao Roblox (no Mundo 3 foi pelo `open_cloud_invoke`,
  no grupo 777088137). Com autorização, o caminho é o mesmo: vitrine em `Workspace.ArtPreview.World4Weapons` e Tools
  em `ServerStorage.Assets.Weapons.World4`. As malhas devem chegar giradas 180°, como as do Mundo 3, e a pegada precisa
  compensar isso.
- Não feito, como pedido: armas de boss, de crafting e de miniboss, dano, aura, animações e VFX.
- O lado do fio na mão (o caso do Nichirin no Mundo 3) só pode ser conferido depois de virar Tool.

## Limpeza da neve (v2, 20/11/2026)

A primeira versão tinha neve que parecia conta, pino ou bolinha: manchas ovais nas lâminas, uma bolinha por tufo de
pinheiro, anéis repetidos na haste da lança, pingos redondos no sino e cristais pontudos. Esses elementos saíram. Ficou
**pouca neve, mas contínua**, sempre sobre bordas, ombros e recessos:

| Arma | Saiu | Ficou / mudou |
|---|---|---|
| Rimefang | 4 manchas nas faces, 4 cristais nos ombros | monte do dorso, tampão na fenda da ponta, capas nos ombros |
| Everfrost Saber | 6 bolinhas nos galhos, 6 manchas no fuller e na base | **uma capa contínua ao longo de cada galho** e a capa da guarda; fuller azul e fio limpos |
| Aurora Pike | 3 anéis de neve na haste, 2 cristais | ombros da gaiola, bordas do cristal e o encaixe; haste e cabo limpos |
| Solstice Twinblades | 8 manchas nas lâminas, 2 bolinhas nas pétalas | A: capas da guarda e monte na borda esquerda. B: capa da guarda e monte na borda **direita** (padrões diferentes) |
| Glacier Bell | 5 pingos, 6 manchas nas facetas, 2 cristais | manto do sino, monte longo no dorso, neve na ponta e na base; facetas de gelo à mostra |
| Northstar Oath | 8 manchas ao longo da lâmina, 2 cristais | neve dentro da estrela vazada, capas nos braços e um monte na borda da lâmina; canal azul limpo |

- **Forma:** a linha de cada monte é reamostrada, então o contorno sai numa curva só. A ondulação vem de duas ondas
  lentas e irregulares, para não repetir como contas. As pontas afinam suavemente e o bevel tem 3 segmentos.
  Os montes de neve caíram de cerca de 90 para 27 objetos. No FBX, cada arma continua sendo uma malha só (o exportador
  junta tudo).
- **Material:** a neve é fosca (rugosidade 0,95, com sombra fria e linhas de vinco azul-acinzentadas), diferente do gelo
  (0,2) e do aço. O grão fino fica na textura pintada, não em geometria.
- **Triângulos com contorno (v1 → v2):** Rimefang 6.968 → 7.208, Everfrost 11.056 → **7.568**, Aurora Pike
  6.424 → 7.280, Solstice A 4.976 → 5.600, Solstice B 6.152 → 5.944, Glacier Bell 9.608 → 10.224,
  Northstar 8.480 → 7.688. Total 53,7 mil → 51,5 mil. As curvas mais suaves custam alguns triângulos em quem perdeu
  pouca peça.
- **Textura:** um único atlas de 1024 para as 7 malhas do mundo (cor, normal e rugosidade), como nos Mundos 1 a 3.
  Por arma, isso equivale a menos de 512.
- **Backup da v1:** `_backup_v1_beads/` guarda o .blend, o script, o FBX, as texturas e as prévias antigas, para
  comparar o antes e o depois.
- Não foi ao Studio: o pedido proíbe envio, e importar exige enviar.

## Legibilidade da neve (v3, 20/11/2026)

Na revisão da v2, várias partes brancas não liam como neve. Eis o que cada uma era no arquivo e o que mudou:

| O que parecia | O que era no arquivo | Mudança |
|---|---|---|
| anéis brancos na haste da lança | braçadeiras de **metal estrutural** (`Pike_Band*`), em aço claro | ficaram, agora em aço escuro: leem como ferragem, não como neve |
| contorno branco em volta das lâminas e da Glacier | o **material do fio** (`iceedge`), quase branco | o fio do gelo virou azul-claro; as lâminas de aço ganharam fio cinza-metal (`steeledge`). Nenhum chanfro é mais branco |
| faixas brancas finas, como uma segunda lâmina | montes de borda (Rimefang, Solstice A e B, Northstar, dorso da Glacier) | viraram **capas sobre a face** (`cap()`): encostam na borda de cima, avançam de 0,09 a 0,34 sobre a face e terminam numa borda inferior irregular. São mais curtas, com comprimentos diferentes |
| neve, gelo e metal quase iguais | neve com linha de vinco fraca | a neve ficou mais fosca (rugosidade 0,97), com sombra de contato azul-acinzentada mais forte nos vincos e quase sem brilho de quina. O gelo continua facetado e mais brilhante |

- **Por arma:**
  - Rimefang: duas capas no dorso, uma baixa e larga e outra curta perto da ponta partida.
  - Solstice: A tem a capa na base, do lado esquerdo; B tem uma capa no meio da lâmina, do lado direito (padrões diferentes).
  - Glacier Bell: o monte que ia de ponta a ponta virou duas capas, uma baixa e outra alta (0,34 de largura), sem moldura branca.
  - Northstar: uma capa curta na base da lâmina, e o canal azul ficou livre.
  - Everfrost e Aurora Pike: as capas dos galhos e da cabeça continuam.
- **Escala:** o boneco R15 de 5,46 studs entrou nas prévias 03 e 04. A Glacier Bell (6,74) fica cerca de 23% mais alta que
  o avatar, igual às greatswords dos Mundos 1 (6,7) e 2 (6,82), que serviram para ajustar as animações. A mão fica no
  topo do cabo, como nelas.
- **Prévias:** 01 de frente, neutra, com rótulos · 02 inverno · 03 três-quartos neutra com o boneco · 04 distância de jogo
  (960×540, como num celular). Todas usam as malhas exportadas, com textura e contorno.
- **Números (v3):** 27 objetos de neve na fonte, unidos numa malha por arma no FBX. Um material e um atlas de 1024 para
  as 7 malhas. Triângulos com contorno: Rimefang 7.264 · Everfrost 7.568 · Aurora Pike 7.280 · Solstice A 5.088 /
  B 5.240 · Glacier Bell 9.128 · Northstar 7.112. Total 48,7 mil (a v2 tinha 51,5 mil e a v1, 53,7 mil).
- **Backups:** `_backup_v1_beads/` e `_backup_v2_strips/`.
- **Studio:** não foi importado. Este pedido também proíbe envio, e importar exige enviar.

## Neve na pose de espera + orçamento (v4, 20/11/2026)

- **Pose de espera medida no jogo:** equipei em Play uma Tool do Mundo 2 de cada classe (mesmo contrato de pegada) e
  medi para onde fica o "para cima" do mundo nos eixos do Blender, já com a pose de espera aplicada
  (`w4_weapons.CARRY_UP`):
  - espada: +X, um pouco −Z (lâmina abaixada, fio para cima);
  - adaga: +X, −Y, −Z (a face da frente fica meio para cima);
  - lança: +Z;
  - greatsword: +Z, um pouco −X;
  - dupla, mão direita: +X;
  - dupla, mão esquerda: +Y (a face de trás fica para cima).
  A neve antiga ficava, em várias armas, em superfícies viradas para baixo nessa pose.
- **Neve refeita do zero** (`SNOW` / `snow_*()`, separada da construção das armas). As capas só ficam onde a superfície
  aponta para o "para cima" da pose; as faces verticais recebem no máximo uma película fina e de baixo contraste
  (`frost()`, sem volume).
  - Rimefang: ombro direito e a frente da guarda.
  - Everfrost: embaixo do galho direito e na ponta direita da guarda.
  - Aurora Pike: os dois ombros da gaiola.
  - Solstice A: o braço direito de baixo da guarda.
  - Solstice B: capas baixas no verso da guarda e da base.
  - Glacier Bell: manto do sino, ombro da ponta e topo da espinha.
  - Northstar: borda de baixo do braço direito da estrela e um vão interno.
- **Removido:** as capas de face da v3 (eram placas em faces verticais), o tampão da ponta partida, as capas de cima dos
  galhos e dos braços da estrela (viradas para baixo na pose) e o anel de neve do encaixe.
- **Leveza:** o bevel das peças duras passou a 1 segmento (a neve fica com 2). As faixas do enrolamento dos cabos ficaram
  com o dobro do espaçamento, as agulhas do pinheiro ficaram sem bevel, a neve é reamostrada a cada 0,12 e o gelo fino
  não tem bevel.
- **Triângulos no FBX, com o contorno** (sem contorno é a metade). Orçamento pedido entre parênteses:
  - Rimefang 2.368 (1.200 a 2.000)
  - Everfrost 2.888 (1.500 a 2.500)
  - Aurora Pike 3.400 (1.800 a 3.000)
  - Solstice A + B 4.168 (2.500 a 4.000)
  - Glacier Bell 3.248 (2.500 a 4.500), dentro
  - Northstar 2.512 (1.800 a 3.000), dentro
  - Total 18,6 mil (v3: 48,7 mil).

  Sem o contorno, todas ficam dentro do orçamento. As que passam, passam só por causa do contorno de 0,02, que dobra a
  malha e é o estilo pedido para o jogo.
- **Neve (com o gelo fino), sem contorno:** Rimefang ~576 → menos de 400 sem o bevel do gelo · Everfrost ~350 ·
  Pike 288 · Solstice ~320 / ~380 · Glacier ~750 (a mais nevada) · Northstar ~430.
- **Texturas:** um conjunto único de 1024 (cor, normal, rugosidade) para as 7 malhas, como nos Mundos 1 a 3. São 3
  texturas no total, em vez de 21 se cada arma tivesse um conjunto próprio de 512, e ocupam menos memória que sete
  conjuntos de 512. Cada arma fica com 1 malha e 1 material.
- **Prévias:** 01 a 04 com as mesmas câmeras da v3 (o antes está em `_backup_v3_facecaps/`) + **05 pose de espera**.
- **Ferramentas:** Blender 5.3, com tudo gerado por script (prismas, peças torneadas, modificadores Bevel, Boolean
  e Solidify) e textura gerada por bake no Cycles. Não usei Shrinkwrap, Sculpt nem Voxel Remesh: as capas nascem do
  próprio contorno da peça, então já encaixam nela.
- **Pendências:** Studio não testado (o pedido proíbe envio). A pose foi medida com Tools do Mundo 2; vale conferir
  quando as do Mundo 4 virarem Tools. Na distância de jogo, a neve da Northstar e da Solstice B ainda é discreta.
