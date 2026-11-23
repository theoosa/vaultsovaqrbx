---
orbita: asteroide
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
status: revisar
tags: [sistema-solar/asteroide, status/revisar]
---

> [!warning] Asteroide — precisa de revisão
> Versão realista (v1) do Goblin Lord, substituída pela identidade blocky em [[GoblinLord_v3_AssetNotes]]. **Sugestão:** manter como histórico, marcada como versão antiga.

# GoblinLord — Asset Notes (Sovaq Studios)

Boss NPC original da Sovaq Studios, construído a partir do concept `reference/GoblinLord_Concept.png`.
Modelagem procedural em Blender 5.3 (Python, via MCP), bake PBR e integração no Roblox Studio
(place "Lute contra um Goblin", grupo 777088137).

## Estrutura de pastas

```
art/characters/goblin_lord/
  reference/        concept original + recortes por vista (front, three_quarter, side, back, head)
  blender/
    GoblinLord.blend    projeto editável (peças de construção + malhas baked + materiais procedurais)
    scripts/            código que gera tudo (rodar de novo reconstrói o personagem)
      gob_build.py      orquestra: cria as coleções GL_Body / GL_Head / GL_Armor / GL_Cloth / GL_Weapon
      gob_mats.py       materiais PBR procedurais (pele, bronze, couro, carmesim, pelo, cabelo, osso, ferro)
      gob_body.py       anatomia (marcos do esqueleto: SHOULDER, ELBOW, WRIST, HIP, KNEE, ANKLE, HEAD_C)
      gob_head.py       cabeça, olhos, orelhas, presas, barba, cabelo, coroa, caveira
      gob_armor.py      couraça em camadas, ombreiras, braçadeiras, arreio, cintos, bolsas, presas
      gob_cloth.py      faixa carmesim, tanga frente/trás com borda tecida, manto e capa de pele
      gob_weapon.py     cutelo (asset separado; origem = centro do cabo)
      gob_export.py     decimação, UV, bake 1024 (BaseColor/Normal/Roughness/Metallic), FBX + GLB
      gob_preview.py    estúdio neutro de look-dev (Cycles)
      cuhkit.py         toolkit de blocos de construção (método por fwjelaa / FWJ STUDIOS — ver créditos)
  exports/
    GoblinLord.fbx          personagem (4 malhas) com texturas embutidas — é o que foi enviado ao Roblox
    GoblinLord_<Grupo>.fbx  cada grupo separado (Body, Head, Armor, Cloth, Weapon)
    GoblinLord.glb          tudo em glTF binário
    export.json             contagem de triângulos e bounding boxes
  textures/         GoblinLord_<Grupo>_{BaseColor,Normal,Roughness,Metallic}.png  (1024 × 1024)
  documentation/    este arquivo + renders (front, three_quarter, side, back, face)
```

## Convenções

- Unidades: **studs** (1 unidade do Blender = 1 stud). Altura no arquivo: 6,94 studs.
  No Studio o modelo foi escalado uniformemente com `Model:ScaleTo` (fator 1,5725) para **10,92 studs**,
  2× a altura do jogador R15 de referência (5,46). Largura 6,31 e profundidade 3,44 seguem a mesma proporção.
- Blender: pés em z = 0, frente para **−Y**, esquerda do personagem = +X.
- Export FBX: forward −Z, up Y → no Roblox a frente fica em −Z (LookVector), em pé sobre o chão.
- Nomes: peças de construção `GL_*`; malhas finais `GoblinLord_<Grupo>`; materiais finais `GoblinLord_<Grupo>_Mat`.

## Malhas e orçamento (Roblox: máx. 20.000 triângulos por malha)

| MeshPart | Conteúdo | Tris (low) | Tris (high, só no .blend) |
|---|---|---|---|
| GoblinLord_Body  | pele: tronco, braços, mãos com dedos e unhas, pernas, pés com dedos | 15.679 | 120.756 |
| GoblinLord_Head  | cabeça, olhos âmbar com pálpebras, orelhas, presas, barba, bigode, sobrancelhas, cabelo, coroa de chifres com caveira | 15.680 | 257.910 |
| GoblinLord_Armor | couraça + placas peitorais sobrepostas + 3 lâminas abdominais, ombreiras em 3 camadas (caveira na direita), braçadeiras, arreio em X, colar e amuletos de presas, cintos, fivela, bolsas | 17.640 | 215.440 |
| GoblinLord_Cloth | faixa carmesim, tanga frente/trás com borda de losangos, faixa lateral, manto e capa de pele | 9.799 | 103.356 |
| GoblinLord_Weapon (asset separado) | cutelo dentado, guarda com espinhos, cabo enrolado em couro, pomo | 3.920 | 27.004 |

Personagem: **58.798 triângulos** em 4 MeshParts, mais 3.920 da arma. Cada malha tem 1 UV set e 4 mapas 1024² próprios.

## Materiais (procedurais → baked)

Pele oliva com manchas, sardas, poros, rugas e escurecimento de cavidade (AO local) e subsurface leve ·
bronze envelhecido com pátina, bordas polidas, amassados e arranhões · couro com rachaduras e bordas gastas ·
tecido carmesim com trama, sujeira na barra e borda tecida · pelo escuro com mechas · cabelo e barba branco-acinzentados ·
osso e marfim com rachaduras · ferro com ferrugem e arranhões.
O bake de cor, rugosidade e metal é feito por **emissão**, então o metal mantém a cor (não sai preto).
O mapa Normal captura escultura e bump.

## Roblox Studio

- Asset do personagem (grupo 777088137): **119032542635096** (Model → 4 MeshParts com SurfaceAppearance completo).
- Asset da arma: **123319504620567**.
- Prévia: `Workspace.ArtPreview` (PreviewPad, PlayerScaleReference R15, GoblinLord_Static e a versão com rig).
- Template reutilizável: `ServerStorage.Assets.Enemies.GoblinLord` (ver seção Rig).

## Créditos

`cuhkit.py` e a abordagem de bake vêm do pacote "Picture → Roblox Model", método por **fwjelaa (FWJ STUDIOS)**.
