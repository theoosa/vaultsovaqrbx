---
tipo: design-de-sistema
projeto: Fight a Goblin (SOVAQ Studios)
sistema: Nuke
definido_por: Théo
atualizado_em: 2026-11-16
tags: [roblox, combate, nuke, armas, onboarding, game-feel, multiplayer, sistema-solar/lua, orbita/p2]
orbita: lua
planeta: ["[[Planeta 2 - Core Loop, Onboarding e Retenção]]", "[[Planeta 3 - Game Feel]]"]
---

# Mecânica: NUKE

> **O sistema inédito do jogo.** É o "summoning do Incremental Piece" do Fight a Goblin (ver [[00 - Conhecimento Consolidado]]).
> Esta nota separa **fatos definidos pelo Théo** de **propostas do Claude ainda não aprovadas**. Só fatos entram sem aprovação.

## ✅ Fatos (definidos pelo Théo)

### Armas e dano
- Todos os goblins são **chefões**.
- O dano depende da **arma**, que é graduada por **raridade** e pelo **mundo** de origem. Uma arma do mundo 3 é melhor que uma do mundo 1.
- Arma melhor = mais dano **e** stats melhores = **maior chance de Nuke**.
- Origem das armas: ver [[Visão geral - Mundos e Armas]].

### Os 3 ataques de cada arma
1. **Ataque básico:** um slash comum.
2. **Ataque especial:** pré-definido pela arma. Sai depois de **N ataques básicos** (ex.: 3), e N varia por arma.
3. **Nuke:** quando o especial carrega, existe uma **chance de vir um Nuke no lugar do especial** (ex.: lendária = 30%).

### O Nuke
- Animação especial na tela escrito **NUKE**.
- O jogo pede uma **sequência curta de toques/cliques**. **Vale tocar em qualquer lugar da tela.** É de propósito muito fácil, para todo mundo conseguir.
- **Quantidade de toques:** varia com a **arma**, os **buffs** colocados nela, a **trait** e o **pet**.
- **Janela de 5 s para tocar.** Se o jogador não tocar nesse tempo, **o Nuke se perde**.
- **Dano:** **3x é o mínimo fixo**. Acima disso, o multiplicador aumenta com a qualidade da **arma**, da **trait**, do **pet** e dos **buffs** da arma.
- **Estilo:** muito animado e bonito, inspirado na estética de Persona (arte própria), para impressionar o jogador.
- **O jogador precisa ver um Nuke nos primeiros 60 segundos de jogo.**

### Sorteio
- O sorteio do Nuke acontece **em todo ataque especial** (respeitando o cooldown).

### Nuke garantido no início (mecânica escondida)
- Sorte não garante os 60 s, então existe uma regra **escondida**: o **2º ou 3º ataque especial** da vida de cada jogador (**ainda vai ser decidido qual**) **é sempre Nuke**, ignorando sorte, buffs e tudo mais.
- Isso faz parte de um **tutorial interativo** dos primeiros 60 s.

### Cooldown
- O Nuke tem **tempo de recarga base de 10 s**, contado **a partir do último Nuke**.
- O cooldown pode ser reduzido por **buffs do ferreiro** (mundo 1) e por **traits/passivas** (mundo 2).
  - Exemplo do Théo: passiva lendária com **−15% no cooldown do Nuke**.

### Multiplayer
- Em servidor público, **todo mundo pode bater no mesmo chefe**.
- Em servidor privado, o jogador pode bater sozinho.
- O jogo vai **incentivar ao máximo jogar em multiplayer**.

## Fluxo do combate (montado a partir dos fatos)
```
Básico → Básico → Básico (barra do especial enche; N depende da arma)
        └─► Nuke fora do cooldown?
              ├─ não → ATAQUE ESPECIAL da arma
              └─ sim → é o especial garantido do tutorial (2º ou 3º da vida)? → NUKE
                       senão, servidor sorteia: rand < nukeChance ?
                    ├─ não → ATAQUE ESPECIAL da arma
                    └─ sim → NUKE: splash "NUKE" → 5 s para tocar (qualquer lugar, N toques)
                              ├─ não tocou → Nuke perdido
                              └─ tocou → impacto (≥3x, mais com arma/trait/pet/buffs) → cooldown de 10 s começa
```

## Técnico (Roblox)
- **O servidor decide** o sorteio, o cooldown e o dano. O cliente só anima e avisa que os toques foram feitos.
- Rate-limit dos ataques no servidor (anti-exploit).
- Stats das armas em um ModuleScript em ReplicatedStorage (dados), lógica no ServerScriptService.
- Funil de onboarding com `AnalyticsService`: entrou → 1º golpe → 1º Nuke → 1º kill.

## ❓ Ainda não definido
- O Nuke garantido do tutorial é no **2º ou no 3º** ataque especial?
- Tabela de chance de Nuke por raridade (só a lendária = 30% foi definida; **vai ser construída**).
- Quantos toques a arma base pede, e quanto cada fonte (buff, trait, pet) muda isso.
- Quanto cada fonte aumenta o multiplicador acima de 3x.

## 💡 Propostas do Claude (NÃO aprovadas)
Ficam aqui só como registro. Não valem como design até o Théo aprovar.
- Chance base por raridade: Comum 3%, Incomum 6%, Rara 12%, Épica 20%, Lendária 30%, Mítica 40%.
- Som subindo de tom a cada toque (Dó-Ré-Mi, [[02 - Tap - Psicologia Nintendo aplicada ao Roblox]]).
- Poção barata de "+chance de Nuke" e boost de novato incluindo +chance de Nuke.

## Relacionados
- [[Protótipo de Combate - Técnico]] (implementação visual da fase 1)
- [[Visão geral - Mundos e Armas]]
- [[00 - Conhecimento Consolidado]]
- [[02 - Tap - Psicologia Nintendo aplicada ao Roblox]]
- [[03 - Jay - Como faria 100k no Roblox do zero]]
