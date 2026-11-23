---
tipo: balanceamento
projeto: Fight a Goblin (SOVAQ Studios)
definido_por: Théo
versao: W1-1.0
atualizado_em: 2026-11-19
tags: [roblox, armas, dano, dps, balanceamento, mundo-1, sistema-solar/lua, orbita/p2]
orbita: lua
planeta: ["[[Planeta 2 - Core Loop, Onboarding e Retenção]]"]
---

# Balanceamento: Dano das Armas do Mundo 1 (versão W1-1.0)

> Valores **definidos pelo Théo**. Fonte única no jogo: `ReplicatedStorage.Combat.WeaponDamage`.
> **Raridade** define o dano. **Classe** define só a animação. Reputação não mexe em dano.

## Dano por arma
| Arma | Raridade | Classe | Dano/golpe | Combo (4) | DPS teórico |
|---|---|---|---:|---:|---:|
| Lâmina do Sucateiro | Comum | Espada | 10 | 40 | 25 |
| Presa do Covil | Incomum | Adaga | 12 | 48 | 30 |
| Lança do Vigia | Rara | Lança | 14 | 56 | 35 |
| Gêmeas da Pilhagem | Épica | Espada dupla | 17 | 68 | 42,5 |
| Quebra-Portões | Lendária | Greatsword | 21 | 84 | 52,5 |
| Juramento da Horda | Mítica | Espada | 25 | 100 | 62,5 |
| Arma do chefão final (nome a definir) | Única | Única | 30 | 120 | 75 |
| Arma craftável (nome a definir) | Craftável | a definir | 36 | 144 | 90 |

DPS = combo ÷ 1,6 s.

## Tempo do combo (igual nas 5 classes)
- 4 eventos de dano por combo, **0,40 s** entre golpes, combo de **1,6 s**. Fica em `CombatTuning.BASIC_INTERVAL`.
- Os impactos caem em 0,085 · 0,485 · 0,885 · 1,285 s, no momento em que a lâmina acerta na animação. O prompt original citava 0,20/0,60/1,00/1,40 s; o intervalo de 0,40 s é o mesmo, só o ponto de contato da coreografia foi mantido.
- O último golpe não tem multiplicador.
- Histórico: 0,50 s (protótipo) → 0,45 s → **0,40 s** (Théo, 2026-11-19).

## Como o dano funciona no jogo
- No impacto, o cliente avisa o servidor (`Combat.BasicHit`). O **servidor** calcula o dano pela arma que ele mesmo equipou, porque o cliente não manda nem dano nem arma.
- O servidor confere o alvo (tag `CombatTarget`, vivo, até ~13,5 studs) e a cadência mínima (80% de 0,40 s, uma folga para a latência).
- É 1 evento por golpe: as espadas duplas dão 17, não 34. Um spam de eventos no mesmo instante vira 1 dano.
- Trocar de arma vale a partir do golpe seguinte, porque o servidor lê a arma na hora.
- A vida do alvo é o Humanoid do servidor, que replica para todos os jogadores.

## Testado em Play (2026-11-19, com 0,40 s)
- Goblin Thief (180 HP) com a arma Comum: 18 golpes de 10, ~0,40 s entre golpes, morto em **6,90 s** (teórico 6,8 s). O evento de morte disparou 1 vez.
- Combo real de 4 golpes com cada arma do gacha: 40 · 48 · 56 · 68 · 84 · 100 ✔.
- Proteções (testadas com 0,45 s; a lógica é a mesma): 5 eventos no mesmo instante = 1 dano; alvo sem tag = 0; a ~37 studs = 0; argumentos inválidos ignorados.
- **Não testado:** as armas Única e Craftável (ainda não existem como asset), várias pessoas batendo no mesmo chefe e celular.

## Golpes e tempo sem parar para derrotar cada chefe
Formato: golpes / segundos. Em **negrito**, a arma de referência de cada chefe.

| Chefe | HP | Comum | Incomum | Rara | Épica | Lendária | Mítica | Única | Craftável |
|---|---:|---|---|---|---|---|---|---|---|
| Thief | 180 | **18 / 6,9** | 15 / 5,7 | 13 / 4,9 | 11 / 4,1 | 9 / 3,3 | 8 / 2,9 | 6 / 2,1 | 5 / 1,7 |
| Hunter | 300 | **30 / 11,7** | 25 / 9,7 | 22 / 8,5 | 18 / 6,9 | 15 / 5,7 | 12 / 4,5 | 10 / 3,7 | 9 / 3,3 |
| Shaman | 480 | 48 / 18,9 | **40 / 15,7** | 35 / 13,7 | 29 / 11,3 | 23 / 8,9 | 20 / 7,7 | 16 / 6,1 | 14 / 5,3 |
| Trapmaster | 750 | 75 / 29,7 | 63 / 24,9 | **54 / 21,3** | 45 / 17,7 | 36 / 14,1 | 30 / 11,7 | 25 / 9,7 | 21 / 8,1 |
| Brute | 1.100 | 110 / 43,7 | 92 / 36,5 | 79 / 31,3 | **65 / 25,7** | 53 / 20,9 | 44 / 17,3 | 37 / 14,5 | 31 / 12,1 |
| Warlord | 1.700 | 170 / 67,7 | 142 / 56,5 | 122 / 48,5 | 100 / 39,7 | **81 / 32,1** | 68 / 26,9 | 57 / 22,5 | 48 / 18,9 |
| King | 2.600 | 260 / 103,7 | 217 / 86,5 | 186 / 74,1 | 153 / 60,9 | 124 / 49,3 | **104 / 41,3** | 87 / 34,5 | 73 / 28,9 |

Leitura:
- **Com a arma de referência**, a luta sobe aos poucos: 6,9 → 11,7 → 15,7 → 21,3 → 25,7 → 32,1 → 41,3 s, sem salto brusco.
- **Os 3 primeiros chefes** caem em menos de 19 s até com a arma Comum, então ficam acessíveis sem depender do gacha.
- **Gargalo possível:** quem chegar ao Warlord (68 s) ou ao King (104 s) ainda com a arma Comum. É longo, mas não bloqueia. Vale reavaliar quando existirem as recompensas da progressão.
- Esses números são **sem parar de atacar**. Com ~85% de tempo atacando, ficam iguais às durações do [[Balanceamento - Chefes Mundo 1]].

## Reputação e primeiros 20 minutos
- **Ainda não existem** sistema de reputação, missões, recompensas nem odds do gacha (no código e no Obsidian). Nada foi inventado.
- O dano não depende de reputação nem de classe: não há multiplicador escondido.
- A experiência dos primeiros 20 minutos só pode ser avaliada quando reputação e recompensas existirem.

## Pendências
- Nome, modelo e classe da arma Única (chefão final) e da Craftável.
- Especial e Nuke continuam com **números cosméticos**: sem dano real.
- Escala de vida para várias pessoas no mesmo chefe: a propor.
- Morte do chefe, recompensa e respawn automático: virão junto com a recompensa e a reputação.

## Relacionados
- [[Balanceamento - Chefes Mundo 1]]
- [[Visão geral - Mundos e Armas]]
