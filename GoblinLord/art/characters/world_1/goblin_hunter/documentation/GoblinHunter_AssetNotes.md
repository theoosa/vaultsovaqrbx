---
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
tags: [sistema-solar/lua, orbita/p7]
---

# GoblinHunter — Asset Notes (Sovaq Studios · World 1 — segundo chefe)

Caçador goblin: atento, observador e desconfiado.
Segue a mesma linguagem do GoblinThief v3: **ROBLOXIAN BLOCKY + STYLIZED + HAND-PAINTED + CARTOONISH**, com corpo R15 de
blocos rígidos, mãos e pés em bloco, pintura à mão e contorno escuro sutil.
Concept: `reference/GoblinHunter_Concept.webp`.

## Assinaturas visuais (inegociáveis)

- **Orelha DIREITA** do personagem (−X no Blender) bem maior que a esquerda, com a **ponta dobrando para baixo em gancho**.
  É um prisma em bloco, legível de frente e de costas.
- **Marca de caça laranja** no **olho ESQUERDO** (+X): um corte da testa à bochecha que continua por cima da pálpebra,
  com um traço menor ao lado.
- Expressão: olhos semicerrados, sobrancelhas só levemente baixas e boca firme e reta. Sem sorriso e sem cara de monstro.

## Design

- Cabelo curto castanho-escuro em blocos: franja irregular puxada para a direita, laterais e pontas na nuca.
- Colete verde-floresta sem mangas sobre camisa creme com decote em V. Mangas brancas com punho dobrado.
- Calça marrom com barra dobrada, faixa de canela verde e botas marrons.
- Cinto com fivela de ferro.
- Bolsa de caça no quadril direito, com alça cruzando o peito do ombro esquerdo até o quadril direito.
- Protetor de arqueiro no antebraço esquerdo.
- Aljava inclinada nas costas, com as penas das flechas aparecendo por cima do ombro direito.
- Arco simplificado (4 segmentos e corda) na diagonal oposta, só decorativo.
- Tudo o que fica nas costas pertence à UpperTorso (peças rígidas).

## Arquivos

```
art/characters/world_1/goblin_hunter/
  reference/GoblinHunter_Concept.webp
  blender/GoblinHunter.blend          GH_Body / GH_Head (construção) + GH_Export (15 peças finais)
  blender/scripts/gh_model.py          modelo (objetos "<ParteR15>__<peça>")
  blender/scripts/gh_build.py          constrói (usa as ferramentas da pasta do GoblinThief)
  blender/scripts/gh_export.py         bake em 2 atlas + contorno + separação nas 15 peças R15
  exports/GoblinHunter.fbx (+ .glb, export.json)
  textures/GoblinHunter_{Body,Head}_{BaseColor,Roughness,Normal}.png   1024²
  documentation/preview/              prévias aprovadas (frente, três-quartos, costas, rosto)
```

## Triângulos (Roblox: máx. 20.000 por malha)

- Cabeça: 13.912 (com o contorno).
- Corpo: 19.000 nas 14 peças. A maior é a UpperTorso, com 7.344, porque inclui aljava, flechas e arco.

Contorno: 0,03 stud no corpo e 0,026 na cabeça, antes da escala no Studio.

## Roblox Studio

- Asset (grupo 777088137): **72093576447518** (versão atual, com texturas novas) · primeiro upload: 115561844475996.
- Escala: **1,5× o jogador** (8,19 studs contra 5,46), uniforme.
- Rig: R15 de blocos rígidos com 15 articulações (AnimationConstraint + BallSocket), Humanoid R15, Animator,
  HumanoidRootPart, grip/hat/face attachments e HipHeight 1,64.
  Pescoço, ombros, cintura e quadril foram posicionados pelas alturas do modelo (0,640 / 0,611 / 0,439 / 0,347 da
  altura), porque a aljava e o arco aumentam a caixa da UpperTorso.
- Colisão: Box. Só Head, UpperTorso e LowerTorso colidem.
- Atributos: `AssetId`, `World = 1`, `Archetype = "GoblinHunter"`, `StyleVersion = 3`.
- Template: **`ServerStorage.Assets.Enemies.GoblinHunter`**.
- Prévia: **`Workspace.ArtPreview.GoblinHunter`** (x = 115) e `PlayerScaleReference_Hunter`.

## Testes (Play, servidor, 16/11/2026)

| Teste | Resultado |
|---|---|
| Altura | 8,19 studs = 1,50× o jogador |
| Física | o clone do template cai e fica em pé: base 0,00, UpVector 1,00, estado `Running` |
| Idle padrão R15 | toca e mexe os membros |
| Andar (`MoveTo`) | 11,1 studs em 2 s, continua em pé. **A animação de andar padrão NÃO carregou** ("Asset is not trusted for this place"). Ele se desloca, mas sem a animação de caminhada. |
| Lados das assinaturas | orelha grande à direita do personagem: conferido na captura do Studio |
| Texturas no Studio | OK depois da correção (ver abaixo): conferido de frente na captura do Studio e confirmado pelo usuário que antes estava cinza |

## Correção: texturas cinza (16/11/2026)

O primeiro preview ficou cinza no Studio, nas minhas capturas e no Studio do usuário. Diagnóstico:

- Os PNGs, as UVs das malhas e as SurfaceAppearances estavam corretos. As imagens abriam em 1024² via EditableImage.
- Um modelo recém-inserido do mesmo asset aparecia colorido.
- O problema estava nas **instâncias** criadas logo após o upload: o render ficou preso sem textura, e trocar a
  SurfaceAppearance não resolvia.

Solução aplicada:

1. Exportei texturas com 1 pixel alterado no canto de tinta, para gerar imagens novas e evitar a deduplicação do Roblox.
2. Novo upload (asset 72093576447518).
3. Refiz a escala, o rig, a prévia e o template a partir de uma inserção nova desse asset.

Os testes de Play (em pé, idle, `MoveTo`) foram refeitos depois disso e passaram.
Uploads intermediários que ficaram no grupo sem uso: 115561844475996 (`GoblinHunter`) e 72395546974583 (`GoblinHunter_r2`).

## Pendências

- Ainda não há Script de servidor para animações e IA.
- A animação de andar padrão do Roblox não é aceita neste place: será preciso criar animações próprias do grupo.
