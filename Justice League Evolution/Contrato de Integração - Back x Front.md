---
tipo: documentacao-tecnica
projeto: Justice League Evolution
atualizado_em: 2026-11-25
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

> [!important] 28/11 — Jogo em inglês. Todo texto que o jogador vê é em **inglês** (Power, Wins, Stage, Boss, World…). Os nomes internos (remotes, atributos, pastas) continuam em português e **não mudaram**. Texto novo de UI: escrever em inglês e deixar `AutoLocalize` ligado. Ver [[Idioma - Jogo em inglês 28-11]].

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
| `HeroiMultiplicador` | number | 1.1 | multiplicador do herói atual aplicado ao treino (T07) |
| `MultTotal` | number | 24 | HUD ("x24") |

Heróis e pets possuídos: `Player.Inventario.Herois` e `Player.Inventario.Pets` (Folders com BoolValue/StringValue,
replicados).

## Remotes (`ReplicatedStorage.Remotes`)
| Nome | Direção | Payload | O que faz |
|---|---|---|---|
| `Treinar` | C → S | — | clique de treino (o servidor limita a taxa) |
| `Rebirth` | C → S | — | pede o rebirth; o servidor valida |
| `ComprarHeroi` | C → S | heroiId | compra/equipa; o servidor valida e lê preço/requisitos do Config |
| `AbrirOvo` | C → S | ovoId, qtd | abre ovo(s); a resposta vem em `ResultadoOvo` |
| `ResultadoOvo` | S → C | {petId, raridade} | a UI roda a animação de suspense |
| `EquiparPet` | C → S | petId, bool | |
| `PegarVitorias` | C → S | — | pad da etapa (o servidor confere se a etapa foi limpa). **Implementado (T05, 25/11):** pedido com argumento é recusado; limite de 1 a cada 0,5 s; só paga com a etapa limpa e o personagem em cima do `PadVitorias` (pisar no pad também paga) |
| `EtapaEstado` | S → C | ver "Etapas (T05)" | **novo (T05, 25/11):** estado da corrida e dos inimigos, enviado **só ao dono** |
| `Atacar` | C → S | — | **novo (T04, 25/11):** ataque manual. Pedido com argumento é recusado; o servidor aceita no máximo 1 a cada 0,25 s (`ManualAttackMinIntervalSeconds`, provisório). O auto-ataque não usa remote |
| `AtaqueAcerto` | S → C | {canal, ganho, alvos = {{id, dano, vida, derrotado}}} | feedback de ataque válido, **só ao dono** (número de dano e flash; sem combo) |
| `Notificar` | S → C | {texto, tipo} | toast: "Etapa 5 limpa!", "Novo herói!" |
| `ChefeVida` | S → C | {nome, vida, max} | barra de vida do chefe |
| `ResgatarPresente` | C → S | `"Play05"`…`"Play60"` \| `"Diaria"` \| `"Grupo"` \| `"Codigo:XYZ"` | **T10 (26/11):** presentes por tempo, diária, grupo (like/favorito não são verificáveis: a tela pede, só o grupo conta) e códigos |
| `ResgatarCodigo` | C → S (RemoteFunction) | codigo → `(ok, mensagem)` | **T10 (26/11):** resgate de código; maiúsculas/espaços ignorados |
| `IrParaMundo` | C → S | número do mundo (1..`Config.Worlds.Count`) | **Viagem (26/11, testada no Studio):** o servidor recusa pedido malformado (sem toast) e o mundo sem acesso (toast "🔒 … pede N rebirth(s) e a etapa N"). Limite: 1 pedido/s. Se o pedido for aceito: encerra a corrida, muda só `Mundo`, leva ao `Lobby.Spawn` daquele mundo, toast "🌆 Bem-vindo a …!" e salva. Recusa também com compra do pad 2× pendente (implementado, **não exercitado**). DataStore real **não testado** |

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

**Spawn por mundo (26/11):**
- O servidor leva o jogador a `Mundos.Mundo<n>.Lobby.Spawn` ao entrar no jogo, ao renascer e ao viajar.
- Hoje os dois são provisórios: `SpawnLocation` invisível, `Enabled = false`, `Placeholder = true`. Gotham fica em (0, 0, 0) e Metrópolis em (0, 0, −70).
- **Pedro:** pode mover ou trocar o visual, desde que mantenha o nome `Spawn` e `Enabled = false`, para o Roblox não sortear entre eles.
- A etapa só começa no mundo ativo (`Mundo`).
- O `PortalMundo2` ainda não existe no mapa. Quando existir, deve chamar o mesmo caminho (`IrParaMundo`).

### Etapas (T05, implementado em 25/11)
Detalhes, testes e lacunas em [[T05 - Etapas - Execução 25-11]].
- **No place hoje:** pista graybox com `Placeholder = true` nos 30 Models, nos nomes acima. Mundo 1 em x = 0, Mundo 2
  em x = 220, a partir de z = 30, 64 studs por etapa. **Peça extra obrigatória:** `Area` (Part invisível,
  `CanCollide/CanTouch/CanQuery = false`) cobrindo a etapa inteira, incluindo o `Muro`. O servidor usa essa região para
  detectar abandono. Ao trocar pelo mapa do Pedro (P03/P09), basta manter os nomes e a `Area`.
- **Muro:** no servidor fica `CanCollide = false`. O `StageClient` deixa sólidos, **só para aquele jogador**, os muros
  à frente da etapa permitida. A placa (`Muro.Placa.Texto`) é preenchida pelo servidor com o número e a Força do Config.
- **PadVitorias (25/11):** visível no fim de cada etapa, com BillboardGui `Premio` > TextLabel `Texto` = "+X Vitórias!" vindo do Config (escrito pelo servidor). O cliente do dono acende o pad quando a etapa está limpa. O Pedro pode trocar a aparência mantendo o nome `PadVitorias`.
- **Entrada / PadVitorias:** Parts invisíveis. O servidor confere a **posição** do personagem a cada 0,1 s; o cliente não
  inicia nada. O `PadVitorias` fica invisível no servidor e o cliente do dono o mostra quando a etapa está limpa.
- **Inimigos privados:** o servidor não cria inimigos no Workspace. O cliente do dono desenha os modelos em
  `Workspace.EtapaLocal` (pasta local, não replica) a partir de `ReplicatedStorage.Assets` (ver "Modelos").
- **`EtapaEstado` (S → C, só ao dono):**
  - `{ tipo = "sessao", sessionId, mundo, etapa, etapaLocal, wave, waves, chefe, estado ("active"|"claimable"), premio, inimigos = { { id, chefe, nome, modelo, cframe, vida, max } } }`
  - `{ tipo = "vida", sessionId, id, vida, max, derrotado }`
  - `{ tipo = "fim", motivo ("coletou"|"morte"|"respawn"|"abandono"), sessionId, vitorias? }`
- **`ChefeVida`** é enviado ao dono quando o chefe nasce e a cada dano.
- **Toasts da T05 (`Notificar`):** `sucesso` "✅ Etapa 1 limpa! Pegue 1 Vitórias no pad ou arrisque a Etapa 2." ·
  `sucesso` "🏆 +3 Vitórias! (Etapa 2)" · `aviso` "Você caiu! Nada foi perdido: sua Força e suas Vitórias continuam." ·
  `aviso` "Você saiu da etapa. A corrida acabou sem prêmio."
- **API do servidor (T04):** `StageService.getCombatSnapshot(player)` e
  `StageService.applyEnemyDamage(player, sessionId, enemyId, amount)` (ver a nota da T05).

### Combate (T04, implementado em 25/11)
Detalhes, ritmo medido e testes na seção 10 de [[T04 - Combate - Execução 25-11]].
- **Config.Combat (provisórios aprovados pelo Théo):** `AttackIntervalSeconds = 0.65` (auto), `AttackRadius = 2`,
  `ManualAttackMinIntervalSeconds = 0.25` (provisório; 0,65 foi medido e revertido em 25/11 até o playtest da curva inicial), `StrengthGainPerHitEvent = 0.625`; combo não faz parte do design, e `ComboAffectsGameplay` é campo legado para remoção no place.
  `DamagePerHitPerStrength = 0.1`.
- **Servidor:** `ServerScriptService.Server.CombatService`. Auto-ataque por proximidade (alcance = `AttackRadius` +
  hitbox do inimigo, medido em 3D a partir da raiz do personagem) e ataque manual pelo `Atacar`. Todo ataque é em área,
  com dano = Força antes do golpe × 0,1, aplicado só pelo `StageService`. Cada ataque que acerta dá **uma vez**
  +0,625 de Força × multiplicador da esteira válida (×1 fora dela).
- **Cliente:** `StarterPlayerScripts.CombatClient`. PC = clique esquerdo no mundo; celular = botão "ATACAR"
  (ContextActionService, ação `JLE_Atacar`, só aparece durante a corrida) e toque rápido no mundo; controle = R2 ou X.
  Se o Pedro fizer um botão próprio no HUD (P04), basta ele chamar `Remotes.Atacar:FireServer()` uma vez por toque.
- **Regra aprovada (Théo, 25/11):** não haverá combo nem variação de dano. Cada personagem repete uma única animação de ataque a cada golpe; dano usa a Força atual × `DamagePerHitPerStrength`.
- **Feedback para a UI do Pedro:** `AtaqueAcerto` deve trazer `canal`, `ganho` e os `alvos`
  atingidos. O `CombatClient` atual ainda mostra o contador legado “COMBO xN”; remover o contador/estado e o campo `combo` do payload no place. Manter número de dano/flash; T06 fará uma animação de ataque por personagem repetida a cada golpe.

### Heróis (T07, implementação de servidor em 25/11; Play pendente)
- `ComprarHeroi:FireServer(heroId)` recebe somente o ID do Config. Se o jogador já possui o herói, o pedido equipa sem custo; caso contrário, o servidor valida perfil carregado, mundo/etapa, compra sequencial dentro do mundo e saldo de Vitórias antes de descontar e equipar.
- Compra é reivindicada uma vez por ID (`DataService.claimOnce`); depois de compra/equipamento, perfil e multiplicador são replicados e `DataService.saveNow` tenta persistir. O cooldown vem de `Config.Heroes.RequestCooldownSeconds` (0,35 s nesta implementação).
- O multiplicador de treino vem de `Config.Heroes.ById[HeroiAtual].StrengthMultiplier`; o servidor atualiza `HeroiMultiplicador`, `MultTotal` e `ForcaPorSegundo` via `PlayerState`. Força e dano de combate não são multiplicados por herói.
- Place ainda sem modelos de heróis P05 em `ReplicatedStorage.Assets`; a troca visual do avatar e reconexão precisam de integração/playtest. Não tratar esta nota como task concluída.
- **Atualização 25/11 (v55):** servidor testado em Play (compra, ordem, duplicata, spam, treino, persistência simulada).
  **A etapa NÃO bloqueia compra** (só saldo, ordem no mundo, mundo liberado e `Available`). Os 24 heróis estão disponíveis
  (Metrópolis 40× → 500×). **Para a loja do Pedro (`LojaHeroisController`):** a linha 57 ainda pinta o preço de cinza por
  `etapa >= RequiredStage - 1` (tirar essa condição), e o multiplicador usa `%.1f` (×500 aparece "x500.0"; ×1.5 precisa de
  1 casa, inteiros sem casa). Modelos P05 continuam no formato `Herois.<HeroiId>` descrito abaixo, para fechar a T07.3.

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
- **Para a UI (só leitura):** atributos no `Player` — `Forca`, `Rebirths`, `Mundo`, `Vitorias`, `EtapaMax`, `HeroiAtual`, `HeroiMultiplicador`,
  `Revives`, `SegundosJogados` (contador dos presentes), `Boost_<id>` (segundos restantes), `DadosCarregados`,
  `EstacaoAtual`, `ForcaPorSegundo`, `SemSave`.
- **Inventário:** `Player.Inventario.Herois.<heroId>` (BoolValue) e `Player.Inventario.Pets.<uid>` (StringValue = PetId,
  Attribute `Equipado`).
- **Remotes:** os 10 do Contrato já existem em `ReplicatedStorage.Remotes`; a lista fica em
  `ReplicatedStorage.Shared.RemoteNames`. A UI manda só intenção/ID, nunca preço, saldo ou prêmio.
- **Para os sistemas do servidor:** `DataService.waitForProfile`, `getData`, `claimOnce(player, id, apply)`,
  `addBoost`, `boostRemaining`, `saveNow`, `replicate` e o evento `ProfileLoaded`.

### Rebirth (T03, implementado em 23/11)
O cliente só manda `Remotes.Rebirth` **sem argumentos** (pedido com argumento é recusado). O servidor valida tudo no
perfil e responde por atributos no `Player` + toast em `Notificar`. Os atributos são **só para exibir**: o servidor
nunca lê de volta, e todos são derivados do Config + `Rebirths`/`EtapaMax` do perfil (nada disso é salvo à parte).

**Atributos novos da T03** (publicados por `ServerScriptService.Server.RebirthService`):

| Atributo | Tipo | Significado | Origem | Atualiza quando |
|---|---|---|---|---|
| `RebirthRequisito` | number | Força necessária para o **próximo** rebirth (R0 → 110, R1 → 440, R2 → 1.760…) | `Config.Rebirth`: `FirstRequiredStrength × RequirementGrowth^Rebirths` | perfil carregado; rebirth feito; `refreshProgression` (T05) |
| `MultRebirth` | number | Multiplicador de treino **atual** dado pelos rebirths (1, 3, 9, 27…) | `TrainingFormula.rebirthMultiplier` (mesma fórmula do treino, `Config.Rebirth.TrainingMultiplier`) | idem |
| `MultRebirthProximo` | number | Multiplicador que o jogador **terá depois** do próximo rebirth (para a tela de confirmação: "×3 → ×9") | mesma fórmula com `Rebirths + 1` | idem |
| `SlotsPet` | number | Quantos pets podem ficar equipados agora (1; 2 a partir do R2; 3 a partir do R5) | `RebirthRules.petSlots` (`Config.Pets.BaseSlots` + `BonusSlotsByRebirth`) — a mesma regra que o save e a T09 usam | idem |
| `ProximaEstacaoRebirths` | number | Rebirths exigidos pela próxima estação ainda bloqueada (1, 2, 3, 5, 7). **0 = todas liberadas** | `Config.Training.Stations[].MinRebirths` (a estação de grupo não entra) | idem |
| `ProximaEstacaoMult` | number | Multiplicador dessa próxima estação (4, 10, 20, 35, 50). **0 = todas liberadas** | `Config.Training.Stations[].Multiplier` | idem |
| `Mundo2Liberado` | boolean | Metrópolis acessível: `Rebirths >= 1` **e** `EtapaMax >= 15`, em qualquer ordem | `RebirthRules.canAccessWorld` com `Config.Worlds.ByNumber[2].Unlock` | idem (o código publica `Mundo<n>Liberado` para cada mundo n ≥ 2; no lançamento só existe o 2) |

Os atributos que já existiam continuam iguais (`Forca`, `Rebirths`, `Mundo`, `EtapaMax`…). Depois de um rebirth,
todos atualizam **na hora**, no mesmo passo do servidor: `Forca = 0`, `Rebirths + 1`, os sete acima, `EstacaoAtual`,
`ForcaPorSegundo` e `MultTotal`.

**`MultTotal` (já estava no Contrato) — o que o código publica hoje:**
- `MultTotal = Rebirth × Herói × Pets × Boost` (`TrainingFormula.playerMultiplier`). **Não inclui o Mundo nem a
  Estação.** Publicado pelo `TrainingServer` quando o perfil carrega, a cada 0,25 s (`AttributePublishInterval`) e na hora
  depois de um rebirth.
- **T07 em implementação (25/11):** `HeroService` deriva o multiplicador do herói equipado pelo Config e o publica como `HeroiMultiplicador`; o treino recebe a mudança via `PlayerState.changed`. A validação em Play ainda está pendente.
- Pets permanecem neutros (T09 ainda não foi implementada). O boost de presente atual (2× Vitórias) não é de treino e não entra.

**`ForcaPorSegundo` — taxa efetiva de treino:** Força por segundo que o jogador ganha **agora**, parado, com todos os
fatores: `Base × Mundo × Estação × Rebirth × Herói × Pets × Boost`. Vale **0 fora de uma estação válida**. Um clique aceito
vale `ForcaPorSegundo × 0,25`. Mesma frequência de publicação do `MultTotal`.

> ⚠️ **`MultTotal`, como está implementado, NÃO é o multiplicador completo do treino.** Ele não inclui Mundo nem
> Estação. Exemplo com o Config atual: R1 (×3) numa estação 4× em Gotham treina a **30 Força/s** (×12 sobre a base),
> mas `MultTotal` mostra **×3**. Em Metrópolis (Mundo 2,5×), a mesma situação dá **75 Força/s** (×30), e
> `MultTotal` continua ×3. Nenhum HUD real consome `MultTotal` hoje (o `StarterGui.HUD` da P04 ainda não existe; o
> `DevHUD_Provisorio` só de Studio lê `ForcaPorSegundo`). **A lógica não foi alterada (23/11)**; a apresentação será
> decidida quando o HUD do Pedro for integrado.

**Regras para a integração do HUD (decididas pelo Théo em 23/11):**
- **Tela de Rebirth:** usa `MultRebirth` (bônus permanente atual) e `MultRebirthProximo` (depois do próximo rebirth).
  Não usa `MultTotal`.
- **Ganho atual:** a fonte visual é `ForcaPorSegundo`.
- **Fora de estação:** se `EstacaoAtual == ""` e `ForcaPorSegundo == 0`, a UI orienta o jogador ("Entre numa estação
  para treinar") e **não** destaca "+0/s".
- `MultTotal` não deve ser apresentado como "o multiplicador do treino" enquanto continuar sem Mundo e Estação.

**Proposta registrada para a decisão na integração do HUD (não aplicada):** o "×" do HUD representaria o
multiplicador que realmente afeta o treino naquele momento: `Mundo × Estação × Rebirth × Herói × Pets × Boost`
(R1 + estação 4× em Gotham = ×12 / 30 Força/s; em Metrópolis = ×30 / 75 Força/s). `MultRebirth` continua mostrando à
parte o bônus permanente. Fora de estação válida, o "×" fica escondido ou dá lugar a "Entre numa estação para
treinar" (`ForcaPorSegundo` continua 0). Se for adotada: alinhar o significado de `MultTotal` antes da P04 ligar o
HUD e calcular `MultTotal` e `ForcaPorSegundo` pela **mesma** fórmula (`ForcaPorSegundo = BaseStrengthPerSecond ×
MultTotal`), sem aplicar Mundo ou Estação duas vezes.

**Tela de Rebirth (P04) — o que mostrar com esses dados:** Força atual / `RebirthRequisito`; antes de confirmar,
"a Força volta a 0; Vitórias, heróis, pets e etapas continuam" e `×MultRebirth → ×MultRebirthProximo`; próximo objetivo
com `ProximaEstacaoMult`/`ProximaEstacaoRebirths`. O botão só envia o pedido; quem decide é o servidor. Área de toque
grande (celular).

### Toasts — `Remotes.Notificar` (S → C)
Payload: `{ texto: string, tipo: string }`. A UI (`StarterGui.Notificacoes`) só exibe `texto`, com a cor/ícone do
`tipo`; o servidor já manda o texto pronto em português, com os números vindos do Config. Um rebirth pode gerar vários
toasts seguidos (sucesso + desbloqueios), então a tela deve empilhar ou enfileirar.

| `tipo` | Quando a T03 usa | Exemplo real (testado no Studio) |
|---|---|---|
| `sucesso` | Rebirth feito | "🔁 REBIRTH 1! Treino agora ×3 (antes ×1). Vitórias, heróis, pets e etapas continuam. Próximo rebirth: 440 de Força." |
| `desbloqueio` | Estação, slot de pet ou mundo liberado (o de mundo sai **uma vez só**, quando passa de bloqueado para liberado; não repete em reconexão nem em outro rebirth) | "🏋️ Nova estação liberada: 4× de treino!" · "🐾 Novo slot de pet! Agora você pode equipar 2 pets." · "🌆 Metrópolis liberada! Use o portal no lobby para entrar." |
| `aviso` | Força insuficiente; ou rebirth feito, mas o save imediato falhou (o autosave tenta de novo) | "Você precisa de 440 de Força para o Rebirth 2. Faltam 440." · "Rebirth aplicado. Não deu para salvar agora; o jogo tenta salvar de novo automaticamente." |
| `erro` | Perfil ainda carregando / não confiável; valores do perfil inválidos | "Seu progresso ainda está carregando. Tente de novo em instantes." · "Não foi possível fazer o rebirth agora. Seu progresso está seguro." |
| `info` | Pedido chegou enquanto outro rebirth ainda está sendo processado | "Seu rebirth já está sendo processado." |

Pedidos acima do limite (1 por segundo) e pedidos com argumentos são descartados **sem toast**. Outros sistemas podem
usar os mesmos cinco `tipo` (ou acrescentar um novo, registrando aqui).

**API do servidor para outras tasks:** `RebirthService.canAccessWorld(player, mundo)` (portal do Mundo 2),
`RebirthService.refreshProgression(player)` (a T05 chama depois de subir `EtapaMax`; publica `Mundo2Liberado` e
notifica a liberação) e `RebirthService.petSlots(player)` (T09).


### Regra de compra de heróis (25/11, decisão do Théo)
- Herói **não** é bloqueado por etapa. `RequiredStage` no Config é só referência de preço. Para comprar: saldo, ordem dentro do mundo, mundo liberado e `Available`.
- ~~**Pedro:** a `LojaHeroisController` (linha 57) ainda habilita o botão só com `etapa >= RequiredStage - 1`~~ — resolvido em 27/11: a tela virou inventário e não compra mais.

### Galeria de heróis provisória (T07, 25/11)
Detalhes em [[T07 - Heróis - Execução 25-11]].
- `Workspace.Mundos.Mundo<n>.Lobby.Herois.<HeroId>` (Model, `Placeholder = true`): `Pedestal` com `ProximityPrompt` **"Prompt"**, `Boneco` (R15 cinza) e `Placa` (BillboardGui com TextLabels `Mult`, `Preco`, `Status`).
- **Para o Pedro trocar a aparência sem quebrar nada:** manter o **nome do Model = HeroId**, o `Pedestal.Prompt` e a `Placa` com esses três TextLabels (ou avisar para ajustarmos o `HeroGalleryClient`). O `Boneco` pode ser trocado pelo modelo do P05 à vontade.
- O servidor (`HeroGalleryServer`) escreve `Mult`/`Preco` a partir do Config e liga o prompt a `HeroService.request(player, heroId)` (mesma validação do `ComprarHeroi`). O cliente (`HeroGalleryClient`) escreve o `Status` e o `ActionText` de cada jogador.

## Modelos (`ServerStorage.Assets`) — o Pedro entrega, o Théo spawna
> **Mudança 25/11 (T05):** inimigos e chefes agora ficam em **`ReplicatedStorage.Assets`** (não em `ServerStorage`),
> porque o cliente do dono precisa deles para desenhar os inimigos privados. Heróis e pets continuam como abaixo até as
> tasks deles decidirem.
- `Herois.<HeroiId>`: modelo R15 (ou HumanoidDescription) com o mesmo nome do Config.
- `ReplicatedStorage.Assets.Inimigos.Mundo<n>.<qualquer nome>`: rigs R15 com Humanoid, `HumanoidRootPart` e a altura
  padrão do Roblox. As animações do Théo usam esse rig. Todos os modelos da pasta entram em rodízio pelos spawns S1–S4;
  a hitbox é medida do tamanho do modelo. **Ao entregar, apagar os `*Placeholder` da pasta.**
- `ReplicatedStorage.Assets.Chefes.Mundo<n>.<BossId>`: o nome é o `Id` do chefe no Config (`Penguin`, `Riddler`,
  `Joker`, `LexLuthorArmor`, `Metallo`, `Brainiac`). Se não houver, usa o primeiro modelo da pasta (hoje o
  `ChefePlaceholder`).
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



## Telas da UI (Pedro, 25/11) — padrão UIKit v3
Todas usam `ReplicatedStorage.Shared.UIKit` e têm um `ModuleScript` com `abrir()` / `fechar()` / `atualizar(dados)`. Telas com atributo `Tela = true` abrem uma de cada vez. O menu do HUD abre cada uma pelo nome.

| ScreenGui | Lê | Envia |
|---|---|---|
| `HUD` | `Forca`, `Vitorias`, `Rebirths`, `MultTotal`, `RebirthRequisito` | — (`BotaoTreinar` é usado pelo TrainingClient) |
| `Rebirth` | `Rebirths`, `MultRebirth`, `MultRebirthProximo`, `Forca`, `RebirthRequisito` | `Rebirth` |
| `LojaHerois` (Meus Heróis) | `Config.Heroes`, `Inventario.Herois`, `HeroiAtual` | `ComprarHeroi(heroId)` só para herói já possuído (equipar) |
| `LojaPets` | `Config.Pets/Eggs`, `Inventario.Pets` (+ atributo `Equipado`), `SlotsPet`, `Mundo` | `AbrirOvo(ovoId, 1)`, `EquiparPet(uid, bool)` |
| `AberturaOvo` | `ResultadoOvo {petId, raridade}` (um ou lista) | — |
| `Presentes` | `Config.Rewards.TimePlayed`, `SegundosJogados`, `Presente_<id>` | `ResgatarPresente(id)` / `ResgatarPresente("Diaria")` |
| `Codigos` | — | `ResgatarCodigo` (RemoteFunction) **ou** `ResgatarPresente("Codigo:" .. codigo)` |
| `Mundos` | `Config.Worlds`, `Mundo`, `Rebirths`, `EtapaMax` | `IrParaMundo(n)` (se existir) |
| `LojaRobux` | preços de exemplo | ⏳ `Config.Products` (T11) |
| `Notificacoes` | `Notificar {texto, tipo}` — tipos: sucesso, erro, aviso, info, raro | — |
| `BarraChefe` | `ChefeVida {nome, vida, max}` | — |

### ⏳ Pedidos para o Théo (o que a UI já espera)
1. ✅ **Presentes (T10, 26/11):** o servidor publica `Presente_<id>` (bool), `DiariaDisponivel` (bool), `DiaDiaria` (1..7),
   `DiariaRequerEtapa` (bool: falta vencer a Etapa 1), `GrupoResgatado` (bool) e os boosts em `Boost_Vitorias2x` /
   `Boost_Forca2x` (segundos). O resgate diário é `ResgatarPresente("Diaria")`; o do grupo, `ResgatarPresente("Grupo")`.
   **Para o Pedro:** a tela da diária hoje só recebe `atualizar({diaAtual, diariaDisponivel})`; ler os atributos acima. O botão
   do grupo deve chamar `GroupService:PromptJoinAsync(777088137)` no cliente antes de pedir o resgate (atualiza o cache da
   verificação) e o texto pede "entre no grupo, curta e favorite".
2. ✅ **Códigos (T10, 26/11):** `ResgatarCodigo` (RemoteFunction → `ok, mensagem`) — a tela já usa; `ResgatarPresente("Codigo:XYZ")` também funciona.
- **Ranking (T10.5, 26/11):** `ReplicatedStorage.Ranking.Forca` / `.Vitorias` (StringValue com JSON `[{r, id, nome, v}]`, top 50
  global, atributos `Titulo` e `AtualizadoEm`). Placas provisórias em `Workspace.Mundos.Mundo1.Lobby.Ranking` (`Placeholder`).
3. ✅ **Mundos (26/11):** `IrParaMundo(n)` existe e responde. O botão "IR" da tela `Mundos` foi clicado no Play do Studio: levou a Metrópolis e fechou o painel. Testado com DataStore simulado; DataStore real não testado; place não publicado.
4. **Loja Robux:** IDs dos produtos/passes em `Config.Products`.
5. **Pets:** ~~o servidor de pets (T09) ainda não responde a `AbrirOvo`~~ **respondido desde 26/11 (T09, v58)** — ver abaixo.

### Pets e ovos (T09, servidor pronto em 26/11)
- **Dados (Config):** `Config.Eggs.List` / `Config.Eggs.All[id]` = os **8 ovos** (`Id, DisplayName, WorldNumber, Kind = "Wins"|"Robux",
  PriceWins | PriceRobux, ProductId, Rolls (1 ou 3), Pool = {{PetId, Rarity, Weight}}, WeightTotal = 10000`). Chance de cada pet =
  `Weight / WeightTotal` (use `PetRules.odds(egg)` em `Shared.PetRules`). `Config.Eggs.ById` ficou só com os 2 ovos baratos
  (compatibilidade da loja atual). Raridades: `Config.Pets.RarityOrder` = Common, Uncommon, Rare, Epic, Legendary, **Mythic**;
  nomes em `Config.Pets.RarityNames`. Pet: `Config.Pets.ById[PetId]` (`DisplayName, Rarity, TrainingBonus, EggId, ModelName`).
- **Remotes:** `AbrirOvo(ovoId, 1)` (Vitórias: cobra e sorteia; Robux: abre a compra) · `ResultadoOvo` S→C `{petId, raridade, uid, ovoId}`
  ou **lista de 3** (ovo 3x) · `EquiparPet(uid, bool)` · **novos:** `EquiparMelhoresPets()`, `ApagarPet(uid)`, `AmpliarInventario()`.
- **Atributos no Player:** `PetsMultiplicador`, `PetsQuantidade`, `PetsCapacidade` (75/125/200/275), `PetsEquipadosIds` ("id1,id2"),
  `SlotsPet`. Inventário continua em `Inventario.Pets.<uid>` (StringValue = PetId, atributo `Equipado`).
- **Para a loja P07.2 (Pedro):** mostrar os 4 ovos do mundo com os 6 resultados e a chance de cada um (obrigatório nos ovos Robux,
  antes da compra); incluir Mítico (`M.RARIDADE`/`EMOJI` hoje não têm); botões de equipar melhores, apagar e ampliar.
- **Modelos P10:** `ReplicatedStorage.Assets.Pets.<PetId>` (48; hoje cachorros-cubo cinza `Placeholder = true`). O
  `PetFollowClient` desenha os equipados seguindo o jogador; trocar o modelo não muda código.
- **Ovos no lobby (provisórios):** `Workspace.Mundos.Mundo<n>.Lobby.Ovos.<EggId>` (`Pedestal.Prompt` + `Ovo.Placa.Chances`).
6. **Rebirth:** conferir multiplicador do 1º rebirth (a tela mostra x1 → x3; o Design diz 1 + n = x2).

### Auras (28/11, provisório)
**Estado:** testado no Play do Studio com DataStore simulado; salvo no place v79 (28/11), não publicado. Regra e números em [[Auras - Sistema e Rebalance 28-11]].
- **Config:** `Config.Auras.List` (12, na ordem). Cada aura tem `Id`, `DisplayName`, `HeroId`, `HeroName`, `WorldNumber`, `Order`, `Rarity`, `Multiplier`, `Color`, `Color2` e `Style`. Também há `Config.Auras.RarityNames` e `RarityColors`.
- **Atributos no Player:**
  - `AuraAtual`: id equipado, ou "".
  - `AuraMultiplicador`: número.
  - `AurasLiberadas`: contagem.
  - `MultTotal` já inclui a aura.
- **Pasta:** `Player.Inventario.Auras.<auraId>` (BoolValue), uma por aura liberada.
- **Remotes:**
  - `EquiparAura` (C → S): `auraId`. O servidor valida e responde com toast.
  - `NovaAura` (S → C, só ao dono): `{ id, equipada }` quando uma aura é liberada. Serve para o popup.
- **UI provisória (Claude):** `StarterPlayerScripts.AuraClient` monta em runtime três ScreenGuis, todas com atributo `Provisoria`: `AurasBotao`, `Auras` e `AuraNova`. O Pedro pode apagar o script e fazer a final no padrão das outras telas; só o contrato acima precisa continuar.
- **Efeito no personagem:** pasta `Character.AuraVFX` (atributo `AuraId`), criada pelo servidor. Usa partículas provisórias; um VFX final pode trocar o conteúdo e manter o nome.

### Abismo (T08, 28/11)
Remotes `AbismoAcao` (C→S) / `AbismoEstado` (S→C), atributos `AbyssShards` / `AbyssCycleStars`, `ReplicatedStorage.Ranking.Abismo`, portal `Lobby.AbismoPortal` (ProximityPrompt + `Vortex`), arena opcional `ServerStorage.Abismo.Arena`. Detalhes em [[T08 - Abismo - Execução 28-11]] §3.

### Analytics (T12, 28/11)
- **Só servidor:** o `Server.Analytics` é o único que chama o `AnalyticsService`. **A UI não manda nada:** nenhum remote novo, nenhum evento do cliente.
- **Funil de 1ª jornada (fixo):** 1 ExperienceJoined → 2 FirstStageEntered → 3 FirstStageCleared → 4 FirstVictoryClaimed → 5 FirstTrainingGranted.
- **Funil RobuxOffer:** Prompted → Purchased.
- **Funis de progresso (28/11):** StageProgress 1–30, HeroesGotham 1–12, HeroesMetropolis 1–12 e Rebirths 1–N, mais o `PlayerLeft`. Ver [[Funil de Progresso - Guia de leitura e conserto]].
- **16 eventos custom.** Lista, campos e values em [[T12 - Analytics - Execução 28-11]].
- **Sistema novo:** usar `Analytics.custom(player, Nome, Analytics.fields(...), value?)`, sempre depois do commit no servidor. Antes, registrar o nome no `CUSTOM` do módulo e neste contrato.

### Tela de Heróis vira inventário (Pedro, 27/11)
- A tela `LojaHerois` (título **Meus Heróis**) agora é só **inventário**: mostra apenas os heróis que o jogador já possui (`Inventario.Herois`), com o equipado primeiro e os outros do mais forte para o mais fraco. Contador "Heróis: X/24" e "Equipado: …".
- **A compra de heróis acontece só pelo mapa** (galeria/prompts do `HeroGalleryServer`). Sem abas de mundo e sem preços na tela.
- Clicar num herói possuído chama `ComprarHeroi:FireServer(heroId)`, que no servidor apenas equipa (já possui).
- **Sugestão para o Théo (opcional):** um remote `EquiparHeroi` que só equipa e nunca compra, para deixar a intenção explícita. Se criar, me avisa que eu troco na tela.

