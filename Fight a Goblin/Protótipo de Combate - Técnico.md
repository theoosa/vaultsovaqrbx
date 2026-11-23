---
tipo: documentacao-tecnica
projeto: Fight a Goblin (SOVAQ Studios)
fase: 1 — protótipo visual do combate
atualizado_em: 2026-11-16
place: "Lute contra um Goblin" (placeId 98446777448097)
tags: [roblox, combate, prototipo, nuke, animacao, vfx, camera, sistema-solar/lua, status/revisar, orbita/p7]
orbita: lua
planeta: ["[[Planeta 7 - Produção - Arte e Técnica]]", "[[Planeta 3 - Game Feel]]"]
status: revisar
---

> [!warning] Precisa de revisão (desatualizada)
> Esta nota descreve a fase 1 (16/11): "tudo só no cliente", dano cosmético, "sem combo fixo" e 0,5 s entre golpes. Depois disso vieram o dano no servidor (`Combat.BasicHit`), o combo de 4 golpes e os 0,40 s (ver [[Balanceamento - Dano das Armas Mundo 1]]). **Sugestão:** acrescentar uma seção "Estado atual" e manter o resto como histórico.

# Protótipo de Combate — documentação técnica

> O que foi **implementado e testado no Studio** nesta fase: ataque básico, especial da Katana Lendária (Mundo 3) e a cinemática do NUKE.
> **Não implementado (de propósito):** dano real, raridade, chance do Nuke, progressão, inventário, traits, IA do chefe. Todos os números de dano são **cosméticos**.
> Regras de design: [[Mecânica - Nuke]] · [[Visão geral - Mundos e Armas]]

## Controles
| Ação | PC | Celular | Controle |
|---|---|---|---|
| Ataque básico (1 clique = 1 slash) | clique esquerdo em qualquer lugar | toque em qualquer lugar do mundo | R2 |
| Especial (só teste) | **Q** | botão "DEV · ESPECIAL" | — |
| NUKE (só teste) | **N** | botão "DEV · NUKE" | — |
| Trocar de arma (só teste) | **B** abre o seletor; clique na arma | botão "DEV · ARMAS" | — |
| Toques do NUKE | clique em qualquer lugar | toque em qualquer lugar | R2 |

Os controles DEV só aparecem no Studio ou para o dono do jogo. **Remover antes do lançamento.**
O seletor de armas lista todas as Tools de `ServerStorage.Assets.Weapons` (o servidor publica a lista no atributo
`Catalog` do remote `EquipWeapon`) e mostra sempre a arma que está na mão: nome, raridade, classe e mundo.
**Atenção:** o remote `EquipWeapon` e as teclas 1–6 funcionam para qualquer jogador num servidor ao vivo.
Fechar isso antes do lançamento.

## Onde está cada coisa (Roblox Studio)
| Caminho | O que é |
|---|---|
| `ReplicatedStorage.Combat.WeaponProfiles` | configuração por arma (animações, cores, sons, câmera, especial) |
| `ReplicatedStorage.Combat.Assets.Katana` | modelo da katana (Parts + `SlashTrail`) |
| `ServerScriptService.CombatServer` | equipa a arma na mão direita de cada personagem |
| `StarterPlayerScripts.CombatClient` | ponto de entrada no cliente; monta o contexto |
| `…CombatClient.CombatInputController` | único ouvinte de clique/toque; manda para básico ou NUKE |
| `…CombatClient.BasicAttackController` | 1 clique = 1 slash; fila leve (máx. 4) |
| `…CombatClient.ProceduralAnimator` + `CombatPoses` | poses procedurais (placeholder das animações) + hit-stop |
| `…CombatClient.CameraPunchController` | micro-zoom, tremida e modo cinemático reutilizável |
| `…CombatClient.CombatAudioController` | 3 camadas de som + escala DÓ-RÉ-MI-FÁ-SOL-LÁ-SI-DÓ |
| `…CombatClient.CombatVFXController` | arcos de corte, impacto, números, ondas, pilar, cratera |
| `…CombatClient.SpecialAttackController` | especiais por arma (`sequences.CrescentMoon`) |
| `…CombatClient.NukeSequenceController` | cinemática do NUKE |
| `…CombatClient.CombatTestController` | controles DEV + gancho de depuração (só Studio) |
| `Workspace.GoblinBoss` | goblin chefe feito com Parts a partir da foto; tag `CombatTarget` |

## Como funciona
### Ataque básico
`CLIQUE → SLASH → MICRO-ZOOM → SOM SUBINDO`
- Cada clique aceito vira **exatamente um** slash. As 4 variações (horizontal, diagonal descendo, diagonal subindo, vertical) só alternam o desenho; não existe combo fixo.
- O jogador vira para o chefe e dá um passo à frente se estiver perto (até 22 studs).
- Cada slash tem um arco em meia-lua em 3 camadas (núcleo branco, brilho ciano, sombra azul) que segue o arco real da lâmina, mais o trail da espada.
- Câmera: empurrão rápido em direção à lâmina (+ FOV −3) e volta suave. Ela **não substitui** a câmera do Roblox: roda logo depois dela e só desloca, então nunca fica presa.
- Acerto: flash branco no goblin, faíscas, estrela de impacto, tremida do goblin, hit-stop de 0,045 s e número de dano cosmético.
- Som: a nota sobe a cada slash seguido e volta ao DÓ depois de 1,2 s sem atacar. Sem SoundIds, a etiqueta DEV mostra a nota atual.

### Especial — Katana Lendária (Mundo 3): "Corte da Lua Crescente"
1. **Antecipação (0,5 s):** agacha, puxa a lâmina para trás, energia converge, anel dourado no chão, câmera baixa e lateral.
2. **Execução:** dash até o chefe + giro completo com 3 meias-luas (azul/dourado), câmera alta.
3. **Impacto:** corte seco de câmera, hit-stop, lua crescente gigante vertical sobre o chefe, onda de choque e 3 números.
4. **Recuperação:** pose final e volta suave para a câmera de jogo. Total ≈ 1,8 s.

### NUKE
1. **Ativação:** hit-stop, mundo dessaturado, banner diagonal vermelho/preto/branco com as letras N-U-K-E em caixas, recorte com o **avatar do próprio jogador**.
2. **Toques:** o banner vira uma etiqueta no topo; 3 círculos guia aparecem; **qualquer toque na tela conta**; barra de 5 s. Cada toque faz um corte vermelho, carrega a espada e sobe uma nota.
3. **Sem toques em 5 s:** "NUKE PERDIDO..." e volta ao jogo (regra do design).
4. **Pose final:** espada erguida, pilar de energia vermelho, câmera baixa olhando para cima.
5. **Golpe:** dash, impact frame (tela preta com linhas vermelhas e "NUKE"), flash, plano aberto, meia-lua gigante vermelha/branca/preta, cratera com pedras, 2 ondas de choque, número grande + "NUKE ×3.0" (cosmético).
6. **Volta:** UI some, cores voltam, câmera volta ao jogo.

## Como adicionar uma arma nova
1. Crie o modelo em `ReplicatedStorage.Combat.Assets` com `PrimaryPart` = cabo, uma Part `Blade` e um `Trail` chamado `SlashTrail` (attachments `TrailBase`/`TrailTip`).
2. Copie o perfil em `WeaponProfiles` e troque `id`, `modelName`, cores (`vfx`), sons (`sfx`), câmera e `special.sequence`.
3. Para um especial com identidade própria, escreva uma função nova em `SpecialAttackController.sequences` (use `CrescentMoon` como modelo).
4. Quando existirem animações reais, coloque os AnimationIds em `animations` e troque o track procedural por `AnimationTrack`, mantendo os mesmos eventos de tempo (início do corte, impacto, fim do trail). Os efeitos não dependem da animação.

## Assets que precisam ser criados à mão
**Animações (Animation Editor, R15)** — por arma:
- 4 slashes básicos (horizontal, diagonal ↓, diagonal ↑, vertical), ~0,26 s cada
- Especial: antecipação (0,5 s), giro com dash (0,32 s), recuperação (0,45 s)
- NUKE: pose de ativação, 3 cortes rápidos dos toques, pose com a espada erguida, golpe final vertical

**Sons (SoundIds em `WeaponProfiles.sfx`):**
- `slash` — corte de espada (camada A, timbre fixo)
- `tone` — acento tonal curto, afinado em DÓ (camada B; o código sobe o pitch)
- `impact` — impacto curto (camada C)
- `specialCharge`, `specialStrike`
- `nukeActivate`, `nukeTap` (afinado em DÓ), `nukeStrike`

**Opcional:** textura própria para o arco de corte e as faíscas (hoje são Parts Neon e a textura padrão do Roblox).

## Limitações conhecidas
- **Tudo é só no cliente.** Os outros jogadores veem a katana, mas não as poses, os VFX nem a tremida do goblin. O multiplayer vai precisar de um RemoteEvent para repassar o golpe.
- **Poses procedurais são placeholder,** não são animação final. O avatar usa o sistema novo de juntas (AnimationConstraint); o animador escreve no `Transform` depois do Animator do Roblox. **Não ancore o personagem**, senão ele para de animar.
- O hit-stop congela a pose, mas não pausa as tweens dos VFX.
- Fila do básico: até 4 cliques em espera. Um spam instantâneo maior (velocidade de autoclicker) descarta o excesso, mas conta (`stats.dropped`).
- O toque no **celular** (`TouchTapInWorld`) foi implementado, mas **não foi testado em aparelho/emulador** nesta fase. Mouse foi testado com cliques reais.
- O goblin está em z ≈ +11,8, virado para o spawn (posição ajustada no Studio depois da criação). O código encontra o chefe pela tag, em qualquer posição.

## Testado no Studio (2026-11-16)
- 8 cliques ≈ 6/s → 8 slashes; FOV 70→67→70; câmera volta ao Custom; estado volta a idle.
- Especial completo (≈ 1,8 s): estado, câmera, FOV, WalkSpeed e âncora restaurados; o básico funciona depois.
- NUKE com 3 toques → `done`; sem toques → `lost` após 5 s; cliques reais do mouse durante o NUKE viram toques (0 slashes); depois do NUKE, cliques voltam a dar slash.
- Morrer no meio do NUKE: tudo limpo e a arma reequipada no respawn.
