---
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
tags: [sistema-solar/lua, orbita/p7]
---

# GoblinThief — Asset Notes (Sovaq Studios · World 1 — Goblin Kingdom)

Primeiro goblin oficial do jogo: um ladrão medieval esperto, ganancioso, desconfiado e meio irritado.
**Versão atual: v3, estilo Roblox de verdade.**
Identidade visual definitiva da Sovaq: **BLOCKY + STYLIZED + HAND-PAINTED + CARTOONISH**, com contornos escuros sutis
no espírito de Persona 5.
Fonte: `reference/GoblinThief_Concept.png` + briefings do usuário (16/11/2026).

## Histórico

| Versão | Script | Visual | Status |
|---|---|---|---|
| v1 | `tf_model.py` | orgânico estilizado | substituída (asset 123803083796403) |
| v2 | `tf_blocky.py` | blocos arredondados fundidos | só prévia (`preview_v2_blocky/`) |
| **v3** | **`tf_roblox.py`** | **blocos separados estilo R15, mãos-bloco** | **no jogo** (asset 94517329172474) |

## Decisões

- **Bolsa de saque no quadril DIREITO do personagem**, na frente (lado esquerdo de quem olha de frente),
  igual ao concept, por decisão do usuário. Os textos dos briefings dizem "esquerdo".
- **Corpo R15 rígido**: 15 peças em bloco com cantos levemente suavizados. Sem dedos, sem anatomia, sem pele deformável.
  Cada peça gira na sua articulação, como os avatares clássicos de bloco.
- **Cores por bloco**: camisa branca (tronco de cima, mangas e punho dobrado), calça marrom (tronco de baixo, coxas,
  canelas e barra), pele oliva (antebraços, mãos, faixa da canela, V do decote, cabeça) e botas marrons.
- **Rosto em blocos chapados**: olhos semicerrados sob pálpebras pesadas, sobrancelhas brancas baixas e bravas,
  nariz em bloco, sorriso torto subindo do lado esquerdo dele e um dentinho triangular.
- **Cabelo**: algumas massas brancas grossas e lisas (uma subdivisão), sem fios e sem espetos.
- **Contorno**: casca invertida por peça (0,03 stud no corpo, 0,026 na cabeça, antes da escala no Studio), que separa
  rosto, cabelo, roupa e bolsa. Cor de "tinta" quase preta.
- **Escala**: 1,30× a altura do jogador R15 de referência do place (7,10 contra 5,46 studs), com escala uniforme.

## Estrutura

```
art/characters/world_1/goblin_thief/
  blender/GoblinThief.blend        coleções TF_Body / TF_Head (construção) e TF_Export (15 peças finais)
  blender/scripts/
    tf_build.py       constrói (VERSION padrão = v3; VERSION=1/2 reconstrói as anteriores)
    tf_roblox.py      v3: corpo R15 em blocos, rosto, bolsa (+ orelhas e cabelo de tf_blocky)
    tf_mats.py        materiais pintados (luz estilizada, gradiente, AO suave, tinta nos vincos, realces)
    tf_export_r15.py  bake em 2 atlas + contorno + separa nas 15 peças R15 + FBX/GLB
    tf_export.py      funções de bake/UV/contorno (biblioteca)
    tf_preview.py     prévia estilo Roblox + contorno de prévia
  exports/GoblinThief.fbx (+ .glb, export.json)
  textures/GoblinThief_Body_{BaseColor,Roughness,Normal}.png   atlas 1024 das 14 peças do corpo
  textures/GoblinThief_Head_{BaseColor,Roughness,Normal}.png   atlas 1024 da cabeça
  documentation/preview_v3_roblox/   prévias aprovadas (frente e três-quartos)
roblox/R15BlockRig.luau            montador de rig R15 para personagens em blocos (reutilizável)
```

## Triângulos (Roblox: máx. 20.000 por malha)

Cabeça: 18.000 (9.000 + contorno). Corpo: 14.016 no total, nas 14 peças (a maior é a LowerTorso, com cinto e bolsa: 4.136).
Personagem inteiro: cerca de 32.000 triângulos e 2 texturas 1024 (mais Normal e Roughness).

## Roblox Studio

- Asset (grupo 777088137): **94517329172474**, um Model com 15 MeshParts nomeadas como R15, todas com SurfaceAppearance.
- Rig: `R15BlockRig` cria uma HumanoidRootPart (invisível, sem colisão), os attachments `*RigAttachment` em cada
  peça e chama `Humanoid:BuildRigFromAttachments()`. Resultado: 15 articulações (AnimationConstraint + BallSocket;
  é o formato atual do Roblox no lugar dos Motor6D), Humanoid R15 (AutomaticScaling desligado, HipHeight 1,27),
  Animator, `Left/RightGripAttachment`, `HatAttachment` e `FaceFrontAttachment`.
- Colisão: CollisionFidelity Box. Só Head, UpperTorso e LowerTorso colidem.
- Atributos: `AssetId`, `World = 1`, `Archetype = "GoblinThief"`, `StyleVersion = 3`.
- **Template**: `ServerStorage.Assets.Enemies.GoblinThief` (desancorado, clonável).
- **Prévia**: `Workspace.ArtPreview.GoblinThief` (x = 80, HRP ancorada), ao lado de `PlayerScaleReference_Thief`.

## Testes (Play, servidor, 16/11/2026)

| Teste | Resultado |
|---|---|
| Altura | 7,10 studs = 1,30× o jogador |
| Física | o clone do template cai e fica em pé: base 0,00–0,01, UpVector 1,00, estado `Running` |
| Idle padrão R15 (`rbxassetid://16562317918`) | toca no Animator e mexe os membros |
| Andar (`MoveTo`) | 9,2 studs em 2 s, continua em pé. **A animação de andar padrão (`16562319406`) NÃO carregou**: o Roblox recusou com "Asset is not trusted for this place". Ele se desloca, mas sem a animação de caminhada. |
| Visual no Studio | blocos, cores, contorno e bolsa conferidos de frente e de três-quartos |

Não verificado: costas e perfil capturados no Studio (conferidos no Blender), desempenho com muitos NPCs, mobile.
Ainda não há Script de animação para NPC no servidor: as animações acima foram tocadas manualmente no teste.
