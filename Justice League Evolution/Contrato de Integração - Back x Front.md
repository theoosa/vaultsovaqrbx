---
tipo: documentacao-tecnica
projeto: Justice League Evolution
atualizado_em: 2026-11-22
status: proposta
tags: [roblox, justice-league-evolution, integracao, codigo, ui, mapa, sistema-solar/lua, orbita/p7]
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
---

# Contrato de Integração — Back (Théo) x Front (Pedro)

Hub: [[Projeto - Justice League Evolution]] · Tasks: [[Tasks - Théo]] · [[Tasks - Pedro]]

> 💡 Proposta do Claude para os dois trabalharem **em paralelo sem um esperar o outro**. O Pedro monta mapa e UI usando
> estes nomes; o Théo faz os sistemas lerem e escreverem neles. **Combinem e fechem os nomes no domingo (22/11).**
> Mudou um nome? Atualize esta nota antes de mudar no Studio.

## Regras
1. **O servidor manda em tudo** (força, vitórias, compras, dano). A UI só **mostra** e **pede**.
2. **Todo número fica no `ReplicatedStorage.Shared.Config`** (estações, etapas, heróis, pets, preços). A UI lê os
   textos e os preços dali. Nada de número escrito à mão em label.
3. O Pedro pode montar a UI com **valores falsos** enquanto os sistemas não existem: basta setar os atributos na mão
   em Play.

## Dados do jogador (Atributos no `Player`, replicados pelo servidor)
| Atributo | Tipo | Exemplo | Quem usa |
|---|---|---|---|
| `Forca` | number | 12.500 | HUD, muro (comparar com o recomendado) |
| `Vitorias` | number | 340 | HUD, lojas |
| `Rebirths` | number | 3 | HUD, estações bloqueadas |
| `Mundo` | number | 1 | portal, HUD |
| `EtapaMax` | number | 7 | mapa (muros já vencidos), rebirth |
| `HeroiAtual` | string | "Batman" | botão da loja "Equipado" |
| `MultTotal` | number | 24 | HUD ("x24") |

Heróis e pets possuídos: `Player.Inventario.Herois` e `Player.Inventario.Pets` (Folders com BoolValue/StringValue,
replicados).

## Remotes (`ReplicatedStorage.Remotes`)
| Nome | Direção | Payload | O que faz |
|---|---|---|---|
| `Treinar` | C → S | — | clique de treino (o servidor limita a taxa) |
| `Rebirth` | C → S | — | pede o rebirth; o servidor valida |
| `ComprarHeroi` | C → S | heroiId | compra/equipa |
| `AbrirOvo` | C → S | ovoId, qtd | abre ovo(s); a resposta vem em `ResultadoOvo` |
| `ResultadoOvo` | S → C | {petId, raridade} | a UI roda a animação de suspense |
| `EquiparPet` | C → S | petId, bool | |
| `PegarVitorias` | C → S | — | pad da etapa (o servidor confere se a etapa foi limpa) |
| `Notificar` | S → C | {texto, tipo} | toast: "Etapa 5 limpa!", "Novo herói!" |
| `ChefeVida` | S → C | {nome, vida, max} | barra de vida do chefe |
| `ResgatarPresente` | C → S | presenteId | presentes por tempo, diária, like/favorito |

## Mapa (`Workspace`) — o Pedro monta, o Théo lê
```
Workspace.Mundos.Mundo1
├── Lobby
│   ├── Spawn                       (SpawnLocation)
│   ├── Estacoes.Estacao01..07      (Model; Part "Zona" com Attribute Mult e RebirthMin)
│   ├── LojaHerois / LojaPets       (Part "Prompt")
│   └── PortalMundo2                (Part "Toque")
└── Etapas.Etapa01..Etapa15         (Model)
    ├── Muro        (Part opaca + SurfaceGui com Número e Força recomendada; CanCollide até a entrada)
    ├── Entrada     (Part invisível; o toque inicia a etapa)
    ├── Spawns.S1..S4   (Parts invisíveis; onde nascem os inimigos)
    ├── SpawnChefe  (só nas etapas 05, 10, 15)
    └── PadVitorias (Part; aparece quando a etapa é limpa)
```
O Mundo 2 é igual, com `Etapa16..Etapa30` **ou** `Etapa01..15` + Attribute `Mundo = 2` (fechar no domingo ❓).

## Modelos (`ServerStorage.Assets`) — o Pedro entrega, o Théo spawna
- `Herois.<HeroiId>`: modelo R15 (ou HumanoidDescription) com o mesmo nome do Config.
- `Inimigos.Mundo1.<id>` e `Chefes.Mundo1.<id>`: rigs R15 com Humanoid, `HumanoidRootPart` e a altura padrão do
  Roblox. As animações do Théo usam esse rig.
- `Pets.<petId>`: modelo pequeno com `PrimaryPart`.

## UI (`StarterGui`) — o Pedro faz, o Théo liga
`HUD` (Força, Vitórias, Rebirth, Mult) · `LojaHerois` · `LojaPets` + `AberturaOvo` · `Rebirth` · `Presentes` ·
`Codigos` · `BarraChefe` · `Notificacoes`. Cada tela tem um `ModuleScript` com `abrir()`/`fechar()`/`atualizar(dados)`,
que o código do Théo chama.
