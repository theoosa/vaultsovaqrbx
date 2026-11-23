---
tipo: documentacao-tecnica
projeto: Justice League Evolution
atualizado_em: 2026-11-22
status: adotado
tags: [roblox, justice-league-evolution, integracao, codigo, ui, mapa, sistema-solar/lua, orbita/p7]
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]"]
---

# Contrato de Integração — Back (Théo) x Front (Pedro)

Hub: [[Projeto - Justice League Evolution]] · Tasks: [[Tasks - Théo]] · [[Tasks - Pedro]]

> **Referência para a IA de cada um.** A do Pedro monta mapa e UI usando estes nomes; a do Théo faz os sistemas lerem e
> escreverem neles. Assim as duas partes se encaixam sem ninguém precisar combinar nada. Se a IA precisar mudar um nome,
> ela atualiza esta nota antes de mudar no Studio.

## Regras
1. **O servidor manda em tudo** (força, vitórias, compras, dano). A UI só **mostra** e **pede**.
2. **Todo número fica no `ReplicatedStorage.Shared.Config`** (estações, etapas, heróis, pets, preços). A UI lê os
   textos e os preços dali. Nada de número escrito à mão em label.
3. O Pedro pode montar a UI com **valores falsos** enquanto os sistemas não existem: basta setar os atributos na mão
   em Play.

## T01.2 — ReplicatedStorage.Shared.Config
A configuração central fica em ReplicatedStorage.Shared.Config; ela é a fonte dos números de treino, rebirth, mundos, etapas, heróis, pets, ovos, preços e recompensas. A estrutura, os IDs e os valores v0 estão na nota [[T01.2 - Config v0 e Handoff para Claude]].

IDs de etapa são globais: Etapa01–Etapa15 em Gotham e Etapa16–Etapa30 em Metrópolis. Heróis usam os IDs do Config como ModelName. Os dez IDs de pets são provisórios até P10.1 escolher espécies; não gerar modelos com nomes antigos. O servidor deve ler preços, gates, bônus e chances do Config, sem duplicar números em scripts ou labels. Os valores de economia são hipóteses a calibrar em playtest.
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
│   ├── Estacoes.Estacao01..07      (Model; Part "Zona" — ver "Zonas de treino (T02)" abaixo)
│   ├── LojaHerois / LojaPets       (Part "Prompt")
│   └── PortalMundo2                (Part "Toque")
└── Etapas.Etapa01..Etapa15         (Model)
    ├── Muro        (Part opaca + SurfaceGui com Número e Força recomendada; CanCollide até a entrada)
    ├── Entrada     (Part invisível; o toque inicia a etapa)
    ├── Spawns.S1..S4   (Parts invisíveis; onde nascem os inimigos)
    ├── SpawnChefe  (só nas etapas 05, 10, 15)
    └── PadVitorias (Part; aparece quando a etapa é limpa)
```
O Mundo 2 é igual, com `Etapa16..Etapa30` (numeração contínua, igual ao balanceamento).

### Zonas de treino (T02, implementado em 22/11)
- A `Zona` de cada estação é uma **Part invisível** (`Anchored`, `CanCollide = false`) que cobre a área onde o jogador
  fica para treinar. Precisa ter:
  - a **tag `TrainingZone`** (CollectionService);
  - o Attribute **`StationId`** (`"Station01"` … `"Station07"`, igual ao Config);
  - o Attribute **`Mundo`** (`1` ou `2`).
- O multiplicador e o requisito de rebirth **vêm só do Config**, nunca de atributo do mapa.
- Hoje existem zonas **placeholder** (caixas cinza/azuis em `Workspace.Mundos.Mundo1/2.Lobby.Estacoes`, com o Attribute
  `Placeholder = true`). Quando o Pedro montar o lobby de verdade, basta manter `Zona` com a tag e os dois atributos.
- Atributos extras que o servidor publica no `Player`: **`EstacaoAtual`** (string; `""` fora de estação válida) e
  **`ForcaPorSegundo`** (number). A `Forca` é publicada com fração; **a UI arredonda na exibição**.
- Botão de treino no celular: se existir `StarterGui.HUD.BotaoTreinar` (GuiButton), o treino usa ele. Senão, aparece
  um botão placeholder "TREINAR".
- `Remotes.Treinar` (C → S) **não leva nenhum argumento**; pedido com argumento é rejeitado.

### Save (T01, implementado em 23/11)
Detalhes completos em [[T01.3-T01.6 - Save e Dados do Jogador]].
- **Para a UI (só leitura):** atributos no `Player` — `Forca`, `Rebirths`, `Mundo`, `Vitorias`, `EtapaMax`, `HeroiAtual`,
  `Revives`, `SegundosJogados` (contador dos presentes), `Boost_<id>` (segundos restantes), `DadosCarregados`,
  `EstacaoAtual`, `ForcaPorSegundo`, `SemSave`.
- **Inventário:** `Player.Inventario.Herois.<heroId>` (BoolValue) e `Player.Inventario.Pets.<uid>` (StringValue = PetId,
  Attribute `Equipado`).
- **Remotes:** os 10 do Contrato já existem em `ReplicatedStorage.Remotes`; a lista fica em
  `ReplicatedStorage.Shared.RemoteNames`. A UI manda só intenção/ID, nunca preço, saldo ou prêmio.
- **Para os sistemas do servidor:** `DataService.waitForProfile`, `getData`, `claimOnce(player, id, apply)`,
  `addBoost`, `boostRemaining`, `saveNow`, `replicate` e o evento `ProfileLoaded`.

## Modelos (`ServerStorage.Assets`) — o Pedro entrega, o Théo spawna
- `Herois.<HeroiId>`: modelo R15 (ou HumanoidDescription) com o mesmo nome do Config.
- `Inimigos.Mundo1.<id>` e `Chefes.Mundo1.<id>`: rigs R15 com Humanoid, `HumanoidRootPart` e a altura padrão do
  Roblox. As animações do Théo usam esse rig.
- `Pets.<petId>`: modelo pequeno com `PrimaryPart`.

## UI (`StarterGui`) — o Pedro faz, o Théo liga
`HUD` (Força, Vitórias, Rebirth, Mult) · `LojaHerois` · `LojaPets` + `AberturaOvo` · `Rebirth` · `Presentes` ·
`Codigos` · `BarraChefe` · `Notificacoes`. Cada tela tem um `ModuleScript` com `abrir()`/`fechar()`/`atualizar(dados)`,
que o código do Théo chama.

## Fluxo de trabalho e lacunas

- A decomposição de trabalho fica em [[Tasks - Théo]] (T01–T17) e [[Tasks - Pedro]] (P01–P16); a ordem por dia fica no [[Cronograma - Testers 25-11 e Lançamento 26-11]]. Cada subtarefa tem critério de pronto no respectivo quadro.
- Théo é responsável por prompts e especificações de geração (T17); Pedro produz UI, mapas e modelos com esses pacotes (P05, P06, P10). IDs e nomes de saída devem coincidir com Config e este contrato.
- T01.4/T01.5 inclui campos persistentes ainda não enumerados no esquema original: inventário de pets e heróis, pets equipados, códigos/presentes resgatados e progresso/recompensas do Abismo. Definir tipos e migração junto ao Config antes de conectar os sistemas.
- O contrato original não enumera remotes/campos para ataque, compra de pets, códigos, grupo/fila/estado/resultado do Abismo e eventos de analytics. Théo deve especificar as assinaturas e validações do servidor em T01.3/T08/T09/T10/T12 antes de Pedro conectar as telas correspondentes. Atualizar este contrato com os nomes escolhidos, evitando implementações paralelas incompatíveis.
- Passagem: produtor declara tarefa pronta com IDs/nomes finais; consumidor integra usando o contrato e registra qualquer divergência como bloqueio, sem inventar nomes silenciosamente.

