---
tipo: relatorio-execucao
projeto: Justice League Evolution
task: T09
responsavel: Théo
atualizado_em: 2026-11-26
estado: sistema-pronto-faltam-produtos-robux-e-modelos-P10
tags: [roblox, justice-league-evolution, pets, ovos, t09, sistema-solar/lua, orbita/p4]
orbita: lua
planeta: ["[[Planeta 4 - Monetização]]", "[[Planeta 2 - Core Loop, Onboarding e Retenção]]"]
---

# T09 — Execução de Pets (25–26/11/2026, Claude)

Prompt: [[T09 - Prompt Mestre Claude]] (seções "Atualização do Théo", "Correção: seis pets por ovo" e "Odds v2") ·
Pesquisa: [[T09 - Pets - Evidências e Probabilidades]] · Estudo de rebirths/esteiras: [[14 - YouTube - Eyes e Avengers Evolution - Rebirths, esteiras e progressão]] ·
[[Tasks - Théo]] · [[Contrato de Integração - Back x Front]]

> **Resumo:** 8 ovos (4 por mundo), 48 pets únicos (6 por ovo), chances do painel do Théo, sorteio no servidor,
> duplicatas equipáveis somando, inventário 75 → 125 → 200 → 275, recibos Robux idempotentes e save — tudo testado
> em Play. Place salvo no Team Create **v58**, **sem publicar**. DataStore **simulado** do Studio.
> **Falta:** criar os 5 produtos de Robux (ovos 39/399/49/499 e ampliação 39) e os modelos P10 do Pedro.

## 1. Decisões usadas (fonte)
| Regra | Fonte | Estado |
|---|---|---|
| 4 ovos por mundo (Vitórias barato/caro, Robux 1x/3x); 6 pets por ovo; 48 únicos; sem repetir pet entre ovos | Prompt T09, "Correção" + "Odds v2" | ✅ Théo |
| Chances por ovo (tabela abaixo) | Painel do Théo (imagem, 25/11) = "Odds v2" | ✅ Théo |
| Robux: Gotham 39 (1) / 399 (3 aberturas), Metrópolis 49 / 499; 3x = 3 sorteios independentes, sem sorte extra | Prompt T09 | ✅ Théo |
| Duplicatas podem ser equipadas; cada cópia ocupa 1 slot e soma; MultPet = 1 + soma | Prompt T09 + resposta do Théo | ✅ Théo |
| Inventário 75; ampliações de 39 R$: 125 → 200 → 275 (máx.) | Resposta do Théo (25/11) | ✅ Théo |
| Bônus Comum→Lendário: Gotham +5/+10/+15/+25/+40%; Metrópolis +10/+15/+25/+40/+60% | Proposta da pesquisa, aprovada pelo Théo (25/11) | ✅ Théo |
| **Bônus do Mítico: Gotham +60%, Metrópolis +90%** | Claude, só para testar | 🟡 **proposta, falta aprovar** |
| **Pity** | O Théo disse "sim, garantia na 25ª" (pergunta antiga, antes do Mítico); o prompt depois diz "não incluir pity sem aprovação" | 🟡 **não implementado — decidir** |
| Preços em Vitórias por tempo-alvo (Gotham ≈3 min / 5–10 min; Metrópolis ≈3 min / 8–10 min após chegar) | Prompt T09 | ✅ metas do Théo; preços **medidos** (seção 3) |
| Política Roblox: ovos Robux recusados onde `ArePaidRandomItemsRestricted` | Claude (o Théo não respondeu esta) | 🟡 confirmar se ovos de Vitórias também devem bloquear |
| Nomes/espécies dos 48 pets | P10.1 (Pedro) | ⏳ IDs provisórios estáveis |

## 2. Chances aplicadas (Config = placa = sorteio)
Cada ovo tem um pet por raridade; a chance do pet = a da raridade. Todas as colunas somam 10000 pontos-base (100%).

| Raridade | G Vitórias barato | G Vitórias caro | G Robux 39 | G Robux 399 (por abertura ×3) | M Vitórias barato | M Vitórias caro | M Robux 49 | M Robux 499 (por abertura ×3) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Comum | 50% | 35% | 28% | 12% | 45% | 30% | 24% | 8% |
| Incomum | 25% | 25% | 24% | 18% | 25% | 25% | 23% | 16% |
| Raro | 14% | 18% | 20% | 22% | 16% | 20% | 20% | 22% |
| Épico | 7% | 12% | 14% | 20% | 8% | 14% | 16% | 20% |
| Lendário | 3% | 7% | 9% | 16% | 4% | 7% | 10% | 19% |
| Mítico | 1% | 3% | 5% | 12% | 2% | 4% | 7% | 15% |

Ovo 3x: P(ao menos 1 Mítico) = 1 − (1 − p)³ → Gotham 31,85%, Metrópolis 38,59% por compra.

## 3. Preços em Vitórias — medidos
Robô de "rota normal" em Play (cliente real: anda, treina clicando 4/s na melhor estação, luta as etapas em sequência
enquanto a próxima é viável, pega o pad da última, compra o próximo herói e faz rebirth quando dá). Sem Robux, sem
passes, sem boosts. Conta zerada (Força 0, Vitórias 0, R0, só o Robin grátis).

| Mundo | Vitórias ganhas acumuladas | Preço | Quando o robô alcança |
|---|---|---:|---|
| Gotham | 1 (0:29) · 4 (1:35) · **10 (2:51)** · 49 (5:00) · 88 (6:51) · **186 (8:37)** · 796 (11:22) | barato **10** · caro **100** | 2:51 · 8:37 |
| Metrópolis (desde a chegada) | 0,93 M (1:50) · **3,26 M (2:51)** · 17,8 M (4:51) · **245 M (7:24)** · 814 M (10:07) | barato **3.000.000** · caro **250.000.000** | 2:51 · 7:24 |

- Gotham, marcos do robô: etapa 1 aos 0:24; R1 1:36; Batgirl + R2 3:00; etapa 5 aos 4:52; Nightwing 4:57; Batwoman + R3 6:40; etapa 6 + R4 8:37; etapa 8 + Red Hood 11:28.
- **Chegada em Metrópolis foi simulada** (não dá para rodar Gotham inteira de 30–45 min nesta sessão): R8, os 12 heróis de Gotham com Batman 32× equipado, etapa 15 vencida, Força = recomendada da etapa 15, 0 Vitórias. O robô é mais rápido que um jogador (não lê telas, anda reto): o caro de Metrópolis em 7:24 no robô deve cair em ~8–10 min para uma pessoa. **Reconferir com playtest humano.**
- Observação: o caminho até um mundo novo ainda não existe no jogo (portal/troca de `Mundo` do perfil sem dono, ver T05 §6); na medição o `Mundo` foi trocado pelo debug.

## 4. O que mudou no place
| Instância | O que é |
|---|---|
| `Shared.Config` | `Config.Pets` (6 raridades, bônus por mundo, inventário, cooldown) e `Config.Eggs` (`List`/`All` com os 8 ovos e pools em pontos-base). `Eggs.ById` mantém só os 2 ovos baratos (a loja P07.2 lê assim); `Pets.OddsByRarity` devolve, no cliente, as chances do ovo barato do mundo do jogador |
| `Shared.PetRules` (novo) | Regras puras: validar ovo, sorteio por pesos, chances, MultPet, capacidade, equipar melhores |
| `Server.PetService` + `PetBootstrap` (novos) | Servidor: abrir ovo, recibos Robux, ampliação, equipar/desequipar/melhores, apagar, ovos do lobby, política, `PetDebug` (só Studio) |
| `Server.ProfileSchema` | campo `AmpliacoesInventario` (0–3) |
| `Shared.RemoteNames` + `Remotes` | novos: `EquiparMelhoresPets`, `ApagarPet`, `AmpliarInventario` |
| `StarterPlayerScripts.PetFollowClient` (novo) | desenha os pets equipados seguindo cada jogador |
| `ReplicatedStorage.Assets.Pets.<PetId>` | 48 cachorros-cubo **cinza** provisórios (tamanho cresce com a raridade; `Placeholder = true`) |
| `Workspace.Mundos.Mundo1/2.Lobby.Ovos.<EggId>` | 8 ovos provisórios (pedestal + ovo cinza + prompt E + placa com todas as chances e bônus) |

## 5. Testes (Play, DataStore simulado)
| Sub | Teste | Resultado |
|---|---|---|
| T09.1 | 8 ovos somam 10000; 48 pets únicos; nenhum pet em 2 ovos; servidor sem `eggIssues` | ✅ |
| T09.2 | Limites: r=0/4999 → Comum, 5000 → Incomum, 9899 → Lendário, 9900/9999 → Mítico; peso 0 nunca sai; soma 9999 e peso −1 recusados | ✅ |
| T09.2 | 1.000.000 aberturas por ovo (seeds 20251126–20251133): χ² = 6,40 · 2,19 · 4,07 · 4,21 · 6,59 · 1,49 · 8,89 · 3,78 (todos < 11,07, 5% com 5 g.l.); maior desvio 0,11 p.p. | ✅ |
| T09.3 | Remote real: barato cobrou 10 → +1 pet; caro cobrou 100 → +1; Metrópolis fechado, id inválido, `qtd` 2 e 3 argumentos recusados sem mudar nada; spam 10× = 1 cobrança; sem saldo recusado; inventário 75/75 recusado **antes** de cobrar | ✅ |
| T09.3 Robux | Política restrita → recusa; produto 0 → recusa; recibo do ovo 3x (id de teste) → **3 pets**; mesmo recibo de novo → nada a mais; ampliações 75 → 125 → 200 → 275 e para | ✅ (recibo simulado) |
| T09.4 | Pet que não é seu e uid em texto recusados; 1 slot (R0): Lendário +40% → treino 2,5 → **3,5/s**; 2º pet recusado; R5 (3 slots): 3 Lendários **iguais** → MultPet **2,2** e treino 607,5 → **1.336,5/s**; 4º recusado; "equipar melhores" = Mítico + 2 Lendários (2,4×), igual nas 2 vezes; 3 seguidores desenhados | ✅ |
| T09.4 combate | Pets em 2,4× e Força 100 → dano **10**, ganho 0,625 (sem bônus de pet) | ✅ |
| T09.5 | `saveNow` + saída/volta simulada: 5 pets (uids iguais), 3 equipados, 3 ampliações, 5 recibos marcados relidos iguais; apagar pet libera espaço e desequipa | ✅ (simulado) |
| UI | Loja P07.2 do Pedro abre e mostra 50/25/14/7/3/1 do ovo barato; placa do lobby confere com o Config | ✅ (Mítico aparece "Mythic" na loja dele) |

## 6. Pendências
1. **Produtos Robux (5):** ovo Gotham 39, Gotham 3x 399, Metrópolis 49, Metrópolis 3x 499, ampliação 39 — IDs em 0 no
   Config (os ovos Robux avisam "ainda não está à venda"). Criar pelo Open Cloud com OK do Théo e colocar os IDs.
2. **Política:** no Studio, a conta do Théo veio com `ArePaidRandomItemsRestricted = true`, então os ovos Robux ficam
   recusados para ela; o teste de compra real precisa de uma conta/região liberada.
3. **Aprovar:** bônus do Mítico (+60%/+90%) e se haverá pity.
4. **Pedro:** loja P07.2 só mostra o ovo barato e não conhece "Mythic"; precisa listar os 4 ovos (`Config.Eggs.List`),
   os 6 resultados com chance de cada pet e os botões `EquiparMelhoresPets`, `ApagarPet`, `AmpliarInventario`
   (ver Contrato). Modelos P10: 48 pets em `ReplicatedStorage.Assets.Pets.<PetId>` (hoje cachorros-cubo cinza).
5. Repetir a medição de Metrópolis com jogador humano e com uma chegada real (depende do portal de mundos).

## Atualização 26/11 (Théo) — preço do ovo caro de Gotham e produtos Robux criados (place v59)
- **Ovo caro de Gotham = 500 Vitórias** (decisão do Théo; o medido era 100). Barato continua 10. Placa e cobrança conferidas (abrir cobrou 500).
- **Produtos criados via Open Cloud** (ícones provisórios em `GoblinLord/art/produtos/`), IDs no Config:

| Produto | Preço | ProductId |
|---|---:|---:|
| Ovo Robux de Gotham (1 abertura) | 39 | 3736622603 |
| Ovo Robux 3x de Gotham (3 aberturas) | 399 | 3736622611 |
| Ovo Robux de Metrópolis (1 abertura) | 49 | 3736622617 |
| Ovo Robux 3x de Metrópolis (3 aberturas) | 499 | 3736622621 |
| Ampliar Inventário de Pets (até 3×) | 39 | 3736622628 |

- **Testado (Play):** recibos com os IDs reais → +1, +3, +1, +3 pets; recibo repetido não dá nada; ampliação 75 → 125; a janela de
  compra do Roblox abre para o ovo Robux (com a política liberada). Console limpo.
- **Não testado:** clicar em "Comprar" na janela. A conta do Théo vem do PolicyService com `ArePaidRandomItemsRestricted = true`
  no Studio, então os ovos Robux são recusados para ela; testar com uma conta/região liberada (a ampliação de inventário não
  é aleatória e abre normalmente).
