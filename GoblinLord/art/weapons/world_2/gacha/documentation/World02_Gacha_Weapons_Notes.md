---
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
tags: [sistema-solar/lua, orbita/p7]
---

# WORLD_02_GACHA_WEAPONS — Notas (Sovaq Studios · Mundo 2, fantasia medieval / RPG)

Seis armas de gacha (7 malhas: as Gêmeas são duas espadas), modeladas a partir da prancha do Gemini
`reference/World02_Gacha_Weapons_Concept.webp`.
Estilo: o mesmo das armas do Mundo 1 e dos personagens aprovados (Robloxiano em blocos e prismas com bevel suave,
pintura feita no material, contorno escuro). A paleta e as formas são do Mundo 2: prata, marfim, cristais, ouro,
elementos dracônicos e celestes. Não há sucata nem remendos.
**Status: aprovado pelo Théo em 19/11/2026.** Modelado, exportado, enviado ao grupo, integrado como Tools e salvo
no place (versão 114).

## Arsenal

| # | Arma | Raridade | Classe (`Class`) | Tool | Comprimento |
|---|---|---|---|---|---:|
| 01 | Lança do Patrulheiro | Comum | Lança (`Spear`) | `LancaDoPatrulheiro` | 7,65 |
| 02 | Espada do Juramento | Incomum | Espada normal (`Sword`) | `EspadaDoJuramento` | 4,69 |
| 03 | Presa de Dracovórnio | Rara | Adaga (`Dagger`) | `PresaDeDracovornio` | 3,31 |
| 04 | Quebra-Escamas | Épica | Greatsword (`Greatsword`) | `QuebraEscamas` | 6,82 |
| 05 | Gêmeas da Aurora Arcana | Lendária | Espadas duplas (`DualSwords`) | `GemeasDaAuroraArcana` | A 4,32 · B 4,42 |
| 06 | Lança do Dragão Celeste | Mítica | Lança (`Spear`) | `LancaDoDragaoCeleste` | 7,69 |

Comprimentos em studs (o jogador tem ~5,46). Seguem os tamanhos do Mundo 1 por classe porque as animações de idle,
corrida e combo foram calibradas com eles.

## Assinaturas (o que veio da prancha)

| Arma | Silhueta | Paleta | Assinatura |
|---|---|---|---|
| Patrulheiro | lança longa, ponta em folha larga | prata fosca, azul-acinzentado, marfim, ouro envelhecido | anel de ouro no encaixe da ponta, com duas asas de penas prateadas varrendo para trás |
| Juramento | lâmina larga com fenda vazada no centro e farpas perto da guarda | prata clara, azul-real, ouro pálido | **guarda de dois anéis entrelaçados** (um inclina o topo para frente, o outro para trás, então eles se atravessam) com faixa azul; pomo em losango vazado |
| Dracovórnio | presa curva, gume de marfim convexo, ponta curvando para trás | marfim, obsidiana, ametista, vinho, âmbar | espinha de obsidiana com 4 placas de osso em escama e 5 cristais de ametista; gancho de âmbar na guarda; **pomo em chifre de obsidiana enrolado**, ponta de âmbar |
| Quebra-Escamas | lâmina muito larga com ponta em chanfro diagonal | aço azul-acinzentado, carvão, bronze escuro, vermelho queimado | **lâmina arquitetônica**: campo de carvão acompanhando o chanfro, seta de aço em Λ e dois chevrons vermelhos; guarda de bronze em suporte com as pontas viradas para cima |
| Gêmeas A ("aurora") | lâmina ondulada como chama, ponta inclinada | turquesa, rosa-perolado, ouro rosé | guarda em **sol** (raios em ouro rosé com gema turquesa) |
| Gêmeas B ("arcana") | lâmina reta com nervura | violeta, azul-noite, prata perolada | guarda em **órbitas**: dois anéis cruzados em volta de um orbe violeta |
| Dragão Celeste | lança com cabeça de tridente | prata celeste, azul profundo, azul-céu, branco perolado, ouro | **cabeça dracônica**: lâmina central, dois chifres varridos com o interior azul-céu, asas inferiores e uma estrela-bússola de ouro no núcleo |

Lado a lado, as Gêmeas formam o par sol e noite: guardas, cores e lâminas são complementares.

## Arquivos

```
art/weapons/world_2/gacha/
  reference/World02_Gacha_Weapons_Concept.webp   prancha aprovada (Gemini)
  blender/World02_Gacha_Weapons.blend             coleções WORLD_02_GACHA_WEAPONS + W2_Export (malhas finais)
  blender/scripts/w2_weapons.py                   build() reconstrói as seis armas; check() acusa peças soltas
  blender/scripts/w2_export.py                    run(): atlas 1024 + contorno + FBX (usa o exportador do Mundo 1)
  exports/World02_Gacha_Weapons.fbx · export.json
  textures/W2Weapons_All_{BaseColor,Normal,Roughness}.png
  documentation/preview/01_lineup_front.png · 02_lineup_three_quarter.png · 03_silhouettes.png
```

- **Pipeline:** o mesmo do Mundo 1. O script do Blender reaproveita os blocos, prismas, o afiador de lâminas e os
  materiais pintados (`w1_weapons`, `tf_mats`, `tf_roblox`) e acrescenta anéis, estrelas e penas.
  O `w1_export.run()` passou a receber mundo, armas e arquivo como parâmetros; o padrão continua sendo o Mundo 1.
- **Coleções:** `WORLD_02_GACHA_WEAPONS/<RARIDADE>_<CLASSE>_<NOME>`. As Gêmeas ficam em
  `LEGENDARY_DUAL_SWORDS_GEMEAS_DA_AURORA_ARCANA/SWORD_A` e `SWORD_B`, cada uma com seu próprio Empty e pegada.
- **Pivô:** cada Empty fica na pegada: topo do cabo logo abaixo da guarda; nas lanças, o meio da empunhadura.
  A lâmina aponta para +Z e a face plana para −Y, como no Mundo 1.
- **Rodar de novo:** no Blender, coloque no `sys.path` as pastas de scripts do GoblinThief, das armas do Mundo 1 e
  das armas do Mundo 2. Depois rode `w2_weapons.build()`, `assert not w2_weapons.check()` e `w2_export.run()`.

## Complexidade (medida no export, com o contorno)

Patrulheiro 5.180 · Juramento 4.948 · Dracovórnio 4.348 · Quebra-Escamas 4.244 · Gêmeas A 3.836 / B 4.028 ·
Dragão Celeste 5.416 triângulos (no Mundo 1 foram 3,0 a 6,2 mil). Um atlas de 1024 para as sete malhas.
Contorno de 0,02 stud.

## Roblox Studio

- Asset do grupo 777088137: **75854062809081** (`World02_Gacha_Weapons`, um Model com as 7 MeshParts e a
  SurfaceAppearance de cor, normal e rugosidade).
- **Tools** em `ServerStorage.Assets.Weapons.World2`, no mesmo contrato do Mundo 1:
  - `Handle` = a malha. Sem colisão, `CanQuery` desligado, Massless e não ancorado.
  - Atributos: `DisplayName`, `Rarity`, `Class`, `World = 2`, `Source = "Gacha"`, `AssetId`, `GripOriginal`.
  - `Tool.Grip` = pegada do Blender + `GripHandShift` da classe, igual ao Mundo 1: espada −0,53, greatsword −0,69,
    duplas −0,60/−0,56; lança e adaga sem deslocamento. Girado 90° em Y.
  - **Gêmeas:** `Handle` = espada A (mão direita) e `OffHand` = espada B, com `OffHandGrip`. O `CombatServer` já
    solda a OffHand na mão esquerda, então nenhum código novo foi preciso.
- Vitrine: `Workspace.ArtPreview.World2Weapons` (x = 157–172, ao lado da `World1Weapons`).

## Testes (19/11/2026)

| Teste | Resultado |
|---|---|
| Peças soltas (`check()`) | nenhuma: cada arma é uma peça só |
| Altura mínima da arma em relação ao chão no idle, no andar/correr e nos 4 golpes, comparada com a arma do Mundo 1 da mesma classe | igual ou melhor em todas. Medindo pelo eixo, as lanças ficam a 0,12–0,16 acima do chão, igual à Lança do Vigia. A espada e a greatsword já encostavam no chão em algumas poses no Mundo 1 e encostam menos no Mundo 2 |
| Boneco segurando, idle de frente e correndo pela câmera de jogo | as seis na mão, nas poses da classe |
| Equipar em Play pelo `CombatServer` | as seis aparecem na mão, com World, raridade e classe certos; a OffHand das Gêmeas vai para a mão esquerda |

## Problemas conhecidos e pendências

- **Aura (corrigida em 19/11/2026):** `CombatServer.AURAS[mundo][raridade]` usa o atributo `World` da Tool. As
  Gêmeas (Lendária) têm casca turquesa, fumaça violeta e faíscas rosa **nas duas lâminas** (a `OffHand` também
  recebe aura). A Lança do Dragão Celeste (Mítica) tem casca azul-céu, fumaça azul-profundo e faíscas douradas.
  O Mundo 1 ficou igual. Testado em Play.
- **Dano:** `WeaponDamage` só tem a tabela do Mundo 1. As armas do Mundo 2 não causam dano até os valores do
  Mundo 2 serem definidos (conclusão pela leitura do código; o golpe não foi testado em alvo).
- As teclas de teste 1–6 só trocam entre as armas do Mundo 1. As do Mundo 2 foram equipadas pelo `DevCombat`.
- Não testado: celular, outros jogadores vendo a arma (replicação) e escala nas mãos dos chefes.
- Vistas individuais de frente, lado e detalhe de cada arma não foram feitas: a coleção de frente e em 3/4 cobre a
  aprovação. Dá para gerar se for pedido.
