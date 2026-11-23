---
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
tags: [sistema-solar/lua, orbita/p7]
---

# GoblinLord v3 — Asset Notes (Sovaq Studios)

Remake do primeiro chefe (o Goblin Lord realista de `GoblinLord_AssetNotes.md`) na identidade definitiva da Sovaq:
**BLOCKY + STYLIZED + HAND-PAINTED + CARTOONISH**, corpo R15 de blocos rígidos e contorno escuro sutil.
É o mesmo padrão e o mesmo pipeline do GoblinThief v3.

## Identidade preservada do concept

- Coroa de bronze com 9 chifres de osso e uma caveira na frente.
- Barba branca em bloco com ponta recortada, bigode e duas presas.
- Sobrancelhas brancas pesadas e olhos âmbar semicerrados: expressão severa, de quem manda.
- Orelhas longas em prisma e cabelo branco em blocos atrás e nas laterais.
- Peitoral de bronze com placa inferior em camada, correias de couro em X com argola e colar de presas.
- Ombreiras de bronze em duas camadas, com a **caveira na ombreira DIREITA** dele, como no concept.
- Braçadeiras de couro com placa de bronze. Mãos em bloco.
- Faixa carmesim, cinto com fivela, tanga na frente e atrás com barra escura e 3 presas no cinto.
- Gola e capa de pele com barra recortada. A capa é rígida e vai até a coxa: foi encurtada em relação ao concept para
  não atravessar as pernas ao andar.
- Pés descalços em bloco, com dedões.
- Cutelo dentado como asset separado.

## Arquivos

```
art/characters/goblin_lord/
  blender/GoblinLord_v3.blend        GL3_Body / GL3_Head / GL3_Weapon (construção) + GL3_Export (peças finais)
  blender/scripts/gl3_model.py       modelo v3 (objetos nomeados "<ParteR15>__<peça>")
  blender/scripts/gl3_build.py       constrói no Blender (usa as ferramentas da pasta do GoblinThief)
  blender/scripts/gl3_export.py      bake em 3 atlas + contorno + 15 peças R15 + cutelo
  exports/GoblinLordV3.fbx            15 MeshParts R15
  exports/GoblinLordV3_Cleaver.fbx    cutelo (origem = centro do cabo)
  exports/GoblinLordV3.glb, export_v3.json
  textures/GoblinLordV3_{Body,Head,Weapon}_{BaseColor,Roughness,Normal}.png   1024²
  documentation/preview_v3_roblox/    prévias aprovadas
```

A versão realista (v1: `GoblinLord.blend`, `exports/GoblinLord*.fbx`, `textures/GoblinLord_*`) continua intacta.

## Triângulos (Roblox: máx. 20.000 por malha)

- Cabeça: 19.000 (com o contorno).
- Corpo: 19.000 nas 14 peças. A maior é a UpperTorso, com 4.444.
- Cutelo: 3.176.

Contorno: 0,036 stud no corpo e 0,03 na cabeça e no cutelo, antes da escala no Studio.

## Roblox Studio (place "Lute contra um Goblin", grupo 777088137)

- Assets: personagem **77219983572678** (Model com 15 MeshParts R15 e SurfaceAppearance) · cutelo **99916240626129**.
- Escala: **2× o jogador** (10,92 studs contra 5,46), escala uniforme. O cutelo usa o mesmo fator (7,39 studs).
- Rig: o mesmo do `roblox/R15BlockRig.luau`, com 15 articulações (AnimationConstraint + BallSocket), Humanoid R15,
  Animator, HumanoidRootPart, grip/hat/face attachments e HipHeight 0,90.
  Ajuste específico do Lord: a barba pertence à Head e a caveira e as ombreiras pertencem aos braços, então as
  caixas dessas peças não servem para achar as articulações. Pescoço, cintura e ombros foram posicionados pelas
  alturas do modelo no Blender: pescoço 3,77/6,37, ombro 3,45/6,37 e cintura 2,2/6,37 da altura, o que dá
  6,46 / 5,91 / 3,77 studs.
- Colisão: CollisionFidelity Box. Só Head, UpperTorso e LowerTorso colidem.
- Atributos: `AssetId`, `Archetype = "GoblinLord"`, `StyleVersion = 3`.
- Templates: **`ServerStorage.Assets.Enemies.GoblinLord`** e **`ServerStorage.Assets.Weapons.GoblinLordCleaver`**.
- Prévia: **`Workspace.ArtPreview.GoblinLord`** (x = 60, HRP ancorada) e `GoblinLordCleaver` ao lado.
  A prévia realista antiga (`GoblinLord_Static`) foi removida.

## Testes (Play, servidor, 16/11/2026)

| Teste | Resultado |
|---|---|
| Altura | 10,92 studs = 2,00× o jogador |
| Física | o clone do template cai e fica em pé: base 0,00, UpVector 1,00, estado `Running`, floor = Plastic |
| Idle padrão R15 (`rbxassetid://16562317918`) | toca e mexe os membros |
| Andar (`MoveTo`) | 11,1 studs em 2 s, continua em pé. **A animação de andar padrão (`16562319406`) NÃO carregou** ("Asset is not trusted for this place"). Ele se desloca, mas sem a animação de caminhada. |
| Cutelo soldado no `RightGripAttachment` (WeldConstraint) | o NPC continua estável |
| Visual no Studio | blocos, cores, contorno, coroa, barba e caveira conferidos de frente |

Não verificado: costas e perfil no Studio (conferidos no Blender), desempenho com vários chefes, mobile.
Ainda falta o Script de servidor para animações e IA. O cutelo não vem soldado no template: fica à parte, pronto para a lógica de combate.
