---
tipo: balanceamento
projeto: Fight a Goblin (SOVAQ Studios)
definido_por: Théo
versao: W1-1.0
atualizado_em: 2026-11-19
tags: [roblox, chefes, hp, balanceamento, mundo-1, sistema-solar/lua, orbita/p2]
orbita: lua
planeta: ["[[Planeta 2 - Core Loop, Onboarding e Retenção]]"]
---

# Balanceamento: Chefes do Mundo 1 (versão W1-1.0)

> Valores **definidos pelo Théo**. Fonte única no jogo: `ReplicatedStorage.Combat.BossConfig`.
> Mudar um valor = nova versão, com motivo e comparação com a anterior. Não rebalancear sozinho quando o dano das armas mudar.

## HP oficial (solo)
| Ordem | Chefe | BossId | HP | Arma de referência | Duração estimada |
|---:|---|---|---:|---|---:|
| 1 | Goblin Thief | W1_Thief | 180 | Comum (10) | 8,5 s |
| 2 | Goblin Hunter | W1_Hunter | 300 | Comum (10) | 14,1 s |
| 3 | Goblin Shaman | W1_Shaman | 480 | Incomum (12) | 18,8 s |
| 4 | Goblin Trapmaster | W1_Trapmaster | 750 | Rara (14) | 25,2 s |
| 5 | Goblin Brute | W1_Brute | 1.100 | Épica (17) | 30,4 s |
| 6 | Goblin Warlord | W1_Warlord | 1.700 | Lendária (21) | 38,1 s |
| 7 | Goblin King | W1_King | 2.600 | Mítica (25) | 48,9 s |

Estimativa = HP ÷ (dano ÷ 0,40 s × 85% de tempo atacando).
**Medido em Play:** só o Thief, com a arma Comum e sem parar de atacar: 6,90 s (18 golpes). Os outros chefes ainda não têm modelo ou luta de verdade.
Os nomes acima são provisórios: o Théo define o nome e o modelo de cada chefe quando todos os modelos do Mundo 1 estiverem prontos. Recompensa e reputação ainda vão ser feitas.

## Tempo de ataque
- **0,40 s entre golpes** (definido pelo Théo em 2026-11-19; antes 0,50 s e depois 0,45 s). Combo de 4 golpes = 1,6 s.
- Fica em `ReplicatedStorage.Combat.CombatTuning.BASIC_INTERVAL`. É igual para as 5 classes.

## Dano por golpe (referência usada no balanceamento)
Comum 10 · Incomum 12 · Rara 14 · Épica 17 · Lendária 21 · Mítica 25 · Única 30 (drop do Goblin King) · Craftável 36.
Mesmo dano e mesmo tempo nas 5 classes.

## Regras
- O HP é da luta inteira. Troca de fase **não** recupera vida nem soma HP.
- Sem regeneração de vida.
- Arma de referência é só referência: não impede ninguém de lutar.
- Multiplayer: ainda **sem escala**. A regra de escala vai ser proposta separadamente, para aprovação.

## Histórico
| Versão | Data | Motivo |
|---|---|---|
| W1-1.0 | 2026-11-19 | tabela oficial inicial |

## Relacionados
- [[Visão geral - Mundos e Armas]]
- [[Protótipo de Combate - Técnico]]
