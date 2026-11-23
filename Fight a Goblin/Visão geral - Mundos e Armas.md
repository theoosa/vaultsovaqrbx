---
tipo: design-de-jogo
projeto: Fight a Goblin (SOVAQ Studios)
definido_por: Théo
atualizado_em: 2026-11-17
tags: [roblox, mundos, armas, progressao, crafting, multiplayer, sistema-solar/lua, orbita/p2]
orbita: lua
planeta: ["[[Planeta 2 - Core Loop, Onboarding e Retenção]]"]
---

# Visão geral: Mundos e Armas

> Só **fatos definidos pelo Théo**. Opiniões do Claude ficam no chat até serem aprovadas.

## Classes de arma (5)
Espada · Lança · Espada dupla · Greatsword · Adaga.
- Cada classe tem uma **animação de ataque básico diferente**, mas **mesmos tempos e mesmo dano**: muda só a aparência.
  O objetivo é deixar o jogo mais bonito sem complicar a jogabilidade.

## Armas por mundo (8)
- **6 de gacha** + **1 craftável** + **1 drop do chefão final**, cada uma com modelo próprio.
- Cada mundo tem **temática própria**, aplicada às armas.
- **Quem faz:** Théo modela as armas de **chefão e craft**. Se não couberem numa das 5 classes, ficam com a classe **"única"**.
  O Claude modela as **6 de gacha** de cada mundo.
- **Temáticas:** Mundo 1 = **Reino Goblin**. Mundo 2 = **RPG clássico** (dragões, magos, cavaleiros...).

## Origem das armas
| Origem | O que vem |
|---|---|
| **Giro / gacha** | armas mais básicas |
| **Loja** | algumas armas (inclui armas de dev) |
| **Drop de chefão** | as armas melhores do jogo |
| **Crafting** | as **melhores de verdade**: a arma craftável de cada mundo |

### Arma craftável do mundo
- Matar o chefão de cada mundo **várias vezes** para juntar determinados drops (materiais e armas).
- Com a quantidade certa de **materiais + armas**, o jogador crafta a **arma craftável daquele mundo**.

## Mundos (4 no lançamento)
Cada mundo tem **uma mecânica diferente**.

| Mundo | Mecânica | Status |
|---|---|---|
| 1 | **Ferreiro:** conectar materiais na arma (referência: artefatos do Genshin Impact, matérias do Final Fantasy VII) para ganhar estilos de buff. | definido |
| 2 | **Traits / passivas** na arma, com prós e contras. Ex.: "arma gigante" = muito mais dano, mas −10% a −15% de velocidade de ataque. | provável ("acho que vai ser") |
| 3 | **Máquina de crafting** | provável, ainda não fechado |
| 4 | — | não definido |

## Calendário de lançamento
- **Lançamento:** previsto para 22/11.
- **Update de Neve:** no **mesmo dia do lançamento ou no dia seguinte**. Traz:
  - **Mundo de neve** (novo mundo)
  - **Dungeon** (sistema novo)
- (Detalhes do mundo de neve e da dungeon ainda não definidos.)

## Multiplayer
- Servidor público: todos podem bater no mesmo chefe. Servidor privado: dá para jogar sozinho.
- O jogo vai **incentivar ao máximo o multiplayer**.

## Pets
- **O jogo vai ter pets.**
- O pet influencia o Nuke: quantidade de toques e multiplicador de dano.
- (Como se consegue pets e o que mais eles fazem: ainda não definido.)

## Ligações com o Nuke
- Arma melhor (raridade + mundo) = mais dano e mais chance de Nuke.
- Buffs do ferreiro e traits podem **reduzir o cooldown do Nuke** (base 10 s, contado do último Nuke). Ex.: passiva lendária −15%.
- Arma, buffs, trait e pet mudam a **quantidade de toques** do Nuke e aumentam o **multiplicador acima do mínimo de 3x**.

## Relacionados
- [[Mecânica - Nuke]]
- [[00 - Conhecimento Consolidado]]
