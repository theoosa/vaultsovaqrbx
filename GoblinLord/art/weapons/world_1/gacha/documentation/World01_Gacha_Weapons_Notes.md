---
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
status: revisar
tags: [sistema-solar/lua, status/revisar, orbita/p7]
---

> [!warning] Precisa de revisão (desatualizada)
> O status do topo ("prévia para aprovação, ainda não exportado") contradiz a seção "v3 aprovada e integrada no Studio (17/11/2026)" mais abaixo. **Sugestão:** atualizar a linha de status do topo.

# WORLD_01_GACHA_WEAPONS — Notas (Sovaq Studios · Mundo 1, Reino Goblin)

Seis armas de gacha (7 objetos) modeladas a partir de `reference/World01_Gacha_Weapons_Concept.png`.
Estilo: **Robloxiano em blocos + estilizado + pintado à mão + cartunesco**, o mesmo dos personagens aprovados
(GoblinThief, GoblinHunter, GoblinLord). As peças são prismas e blocos com bevel suave, com pintura feita no
material e contorno escuro sutil (na prévia é um Solidify; no export será a casca invertida).
**Status: prévia para aprovação. Ainda não exportado para o Roblox.**

## Estrutura (Blender: `blender/World01_Gacha_Weapons.blend`)

```
WORLD_01_GACHA_WEAPONS
  COMMON_SWORD_SUCATEIRO              Empty "COMMON_SWORD_SUCATEIRO" (pegada) → peças Sucateiro_*
  UNCOMMON_DAGGER_PRESA_DO_COVIL      Empty → Presa_*
  RARE_SPEAR_VIGIA                    Empty → Vigia_*
  EPIC_DUAL_SWORDS_GEMEAS_DA_PILHAGEM
    SWORD_A                           Empty "EPIC_DUAL_SWORDS_GEMEAS_SWORD_A" → GemeasA_*
    SWORD_B                           Empty "EPIC_DUAL_SWORDS_GEMEAS_SWORD_B" → GemeasB_*
  LEGENDARY_GREATSWORD_QUEBRA_PORTOES Empty → Quebra_* (o furo usa um cortador booleano oculto)
  MYTHIC_SWORD_JURAMENTO_DA_HORDA     Empty → Juramento_*
```

- **Pivô:** cada Empty fica no **ponto de pegada** (centro da empunhadura, logo abaixo da guarda; na lança, no meio
  da haste). A lâmina ou a haste aponta para +Z e a face plana fica virada para a câmera (−Y). Unidades em studs
  (o jogador tem cerca de 5,46).
- **Código:** `blender/scripts/w1_weapons.py`. Rodar `build()` reconstrói a coleção. Usa os blocos, prismas e materiais
  pintados da pasta de scripts do GoblinThief.
- Na prévia, cada arma está deslocada no eixo X. No export, cada uma sai com origem na pegada.

## Comprimentos aproximados (studs)

Sucateiro 4,0 · Presa 2,9 · Vigia 7,4 · Gêmeas A 4,2 / B 3,2 · Quebra-Portões 6,5 · Juramento 4,7.

## Assinaturas por arma

| Arma | Silhueta | Paleta | Assinatura |
|---|---|---|---|
| 01 Lâmina do Sucateiro (Comum, Espada) | larga, assimétrica, com recorte angular perto da ponta | verde oxidado, turquesa, cobre, laranja ferrugem; cabo azul-petróleo com amarras ocre | placas remendadas (cobre, aço reaproveitado, ferrugem) com rebites; guarda feita de peças diferentes |
| 02 Presa do Covil (Incomum, Adaga) | compacta, presa curva com gancho na espinha | vinho, marfim, verde-amarelado; cabo verde-escuro | guarda em mandíbula com duas presas e olhos verde-amarelados; fio de marfim; pomo em garra |
| 03 Lança do Vigia (Rara, Lança) | longa, ponta larga com farpas bifurcadas | madeira verde-escura, metal marfim, âmbar | bandeira dividida em duas tiras com o olho goblin atravessando as duas |
| 04 Gêmeas da Pilhagem (Épica, Espadas duplas) | A: crescente longa · B: cutelo curto e angular | A: azul-escuro e turquesa · B: aço, cobre e vermelho-alaranjado · cabo teal comum | cada lâmina tem meia runa (turquesa / laranja) que forma um losango quando as duas ficam lado a lado; guardas e pomos diferentes |
| 05 Quebra-Portões (Lendária, Greatsword) | lâmina enorme e retangular, ponta chanfrada, furo assimétrico perto do topo | carvão, roxo profundo, ouro envelhecido, laranja quente | guarda de "mandíbula de portão" (dentes de ouro em cima, roxos embaixo) com núcleo laranja; empunhadura longa de duas mãos |
| 06 Juramento da Horda (Mítica, Espada) | elegante e robusta, perfil angular com nervura central | prata/marfim, ouro envelhecido; cabo violeta | esmeralda grande presa por três garras de ouro; guarda real assimétrica (braço esquerdo longo e curvo, direito curto) |

## Prévias (`documentation/preview/`)

- `01_lineup_front.png`: as seis juntas, de frente.
- `02_lineup_three_quarter.png`: a coleção em três-quartos.
- `03_silhouettes.png`: silhuetas pretas (teste de unicidade).
- `10_*_front.png` / `11_*_three_quarter.png`: cada arma individualmente.

## Próximos passos (só depois da aprovação)

Export por arma com origem na pegada, bake pintado, casca de contorno, upload para o grupo e encaixe no
`RightGripAttachment` (as Gêmeas usam as duas mãos).

## v3 aprovada e integrada no Studio (17/11/2026)

- v2: cores mais saturadas e detalhes extras. v3: **fio afiado** (centro grosso afinando até a borda, com faixa de metal
  polido). As auras de chamas foram **desligadas** (`AURA = False`); a aura final, no estilo "haki" colado na arma,
  será feita no Roblox (casca brilhante + partículas + luz).
- Export (`blender/scripts/w1_export.py`): um atlas pintado de 1024 para as 7 malhas, contorno de 0,02 e origem na pegada.
  Triângulos por arma: 3,0k–6,2k. Arquivo: `exports/World01_Gacha_Weapons.fbx`.
- Asset do grupo 777088137: **132043015219410**.
- **Tools** em `ServerStorage.Assets.Weapons.World1`: LaminaDoSucateiro, PresaDoCovil, LancaDoVigia, GemeasDaPilhagem,
  QuebraPortoes, JuramentoDaHorda.
  - `Handle` = a malha, sem colisão, Massless. `Tool.Grip` foi calculado a partir da pegada do Blender, com a lâmina para frente.
  - Atributos: `DisplayName`, `Rarity`, `Class`, `World = 1`, `Source = "Gacha"`.
  - **Gêmeas:** `Handle` = espada A. A espada B está como `OffHand` dentro da Tool, com o atributo `OffHandGrip`.
    Falta o script que a solda na mão esquerda (`LeftGripAttachment`) ao equipar.
- Vitrine: `Workspace.ArtPreview.World1Weapons` (x = 136–152) e `WeaponGripTest` (boneco segurando o Juramento pela pegada).
- Não testado: equipar de verdade em Play, nem a escala nas mãos dos chefes maiores (as armas foram dimensionadas para o jogador).

## Combate: armas reais, auras e cadência (17/11/2026)

- O `CombatServer` solda a arma equipada (Tool de `Assets.Weapons`) na mão. As Gêmeas também soldam a `OffHand` na mão esquerda.
  As teclas 1–6 trocam de arma (teste). Lendária e Mítica ganham aura "haki" (casca ForceField + fumaça + faíscas + luz).
- `ReplicatedStorage.Combat.CombatTuning`: `BASIC_INTERVAL = 0.5` (2 golpes/s, igual para todas as armas, então o DPS é igual),
  `BASIC_BUFFER = 1`, `SPECIAL_COOLDOWN = 6`, `NUKE_COOLDOWN = 10` (aplicado no cliente, contado do fim do Nuke).
- Teste de lógica com spam por 3 s (91 cliques): 7 golpes, nenhum mais rápido que 0,5 s. Ainda não há validação no servidor.
