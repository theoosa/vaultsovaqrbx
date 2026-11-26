# Progressão do JLE: relatório de decisão (26/11/2026)

Status: **CANDIDATO**. A recomendação vigente está na **seção 11** (metas por conteúdo); a seção 5 ficou como histórico. Nada foi aplicado no Config, no place ou no Obsidian. Este relatório aguarda a aprovação do Théo.

## 1. Verdade ativa (Config do place, exportado em `config_ativo.json`)

**Treino**

- Ganho/s = 2,5 × Mundo (1 / 2,5) × Estação × Rebirth × Herói × Pets × Boost.
- Clique = ganho/s × 0,25, com teto de 4 cliques/s.

**Rebirth**

- Requisito: 110 × 4ⁿ.
- Multiplicador: 3ⁿ.

**Estações**

- Escada global de 1 / 4 / 10 / 20 / 35 / 50×.
- Gates de rebirth em R0 / 1 / 2 / 3 / 5 / 7.
- Estação de grupo: 2×.

**Etapas**

- Rec = 100 × 2,5ⁿ⁻¹.
- Vitórias = 2,5ⁿ⁻¹.
- A corrida é sequencial, o pad paga uma vez por corrida, e a entrada em Metrópolis exige R1 + etapa 15.

**Combate**

- Dano = máx(F × 0,1; 5).
- Inimigo normal: 0,3 × Rec (2 waves × 4 inimigos). Chefe: 3 × Rec.

## 2. Divergências encontradas

| Tema | Config | Obsidian / decisões | Impacto |
|---|---|---|---|
| Gates das estações | 0/1/2/3/5/7 | Auditoria e Design: 0/2/8/14/20/26. O prompt atual diz "não definidos" | Com o Config ativo, todas as estações abrem até o R7 (23:41) e o resto do jogo fica sem marco de estação |
| Estação inicial e grupo | 1× e grupo 2× | Design §Marcos: começa em 2× e grupo 4× | Muda o 1º rebirth em cerca de 2× |
| Auto-ataque | Existe no código (0,65 s) | O prompt atual diz que não há combate automático | A simulação usa o código (auto + clique) |
| Duração de Metrópolis | — | Não definida | Proposta: cerca de 50–60 min (total de cerca de 100 min) |
| Estações por mundo | Uma escada global | O painel pede uma escada separada por mundo | Precisa da estrutura nova (item 6) |

## 3. Metodologia e limites

**Simulação**

- `sim.js` é determinístico e lê o `config_ativo.json`. Os candidatos entram só como *override*, sem cópia manual de números.
- Reproduz:
  - a ordem real do loop: treino → corrida → pad → heróis → ovos → rebirth → mundo;
  - o ganho de Força por golpe no combate;
  - os slots de pet 1/2/3;
  - os ovos por quantis fixos, sem sorteio aleatório.

**Calibração contra o robô que jogou no Studio em 25/11** (`calibrate.js`)

| Marco | Robô no Studio | Simulação |
|---|---|---|
| R1 | 96 s | 96 s |
| R2 | 180 s | 174 s |
| R3 | 400 s | 288 s |
| R4 | 517 s | 531 s |
| Etapa 3 | 165 s | 168 s |
| Etapa 6 | 512 s | 404 s |

- Em Metrópolis, os rebirths ficam a ±30% do robô.
- As Vitórias num instante fixo podem errar até 5× perto de limiares de etapa, porque um degrau a mais ou a menos muda o pad.

**Limites**

- O jogador simulado é um robô de política fixa: treina até 60% do Rec da próxima etapa (teto de 5 min) e avança na corrida enquanto a luta estimada for ≤ 25 s.
- Não modela erro humano, AFK, eventos, códigos, diário nem poções.

**Busca e função de erro**

- Busca determinística em grade: `optimize.js` (A e B) e `refine.js` (151.200 simulações).
- A função de erro está documentada no cabeçalho de `optimize.js`. Os termos são:
  - 1º rebirth: 60 s;
  - Gotham: 40 min;
  - total: 100 min;
  - etapa 6 até 10 min;
  - razão entre ciclos de 0,8 a 1,6;
  - paredes: até 6 min em Gotham e 10 min em Metrópolis;
  - pulos de etapas;
  - última estação aberta antes de sair do mundo;
  - salto de treino na entrada de Metrópolis ≤ 3×;
  - precisão: requisito < 1e15;
  - parcela de treino de 35–65%;
  - estações espalhadas pelo mundo.
- O recomendado é o ótimo da busca, arredondado para números legíveis. O arredondamento mudou o erro de 4,29 para 5,84.

## 4. Comparação (F2P, 3 cliques/s, pets plausíveis)

Três escadas × três rebirths (`node compare.js`):

| Cenário | 1º rebirth | Etapa 6 | Fim de Gotham | Metrópolis | Total | Rebirths finais | Maior ciclo | Razão entre ciclos | Treino G/M | Erro |
|---|---|---|---|---|---|---|---|---|---|---|
| ATIVO (Config hoje) | 1:38 | 6:46 | 44:10 | 46:39 | 90:55 | 19 | 8:29 | 0,18–2,61 | 4% / 4% | — |
| Painel + rebirth 3× / 1,6× | 1:38 | 11:43 | 62:59 | 147:23 | 210:28 | 24 | 22:06 | 0,28–2,15 | 18% / 55% | 13,3 |
| Painel + rebirth 2,5× / 1,45× | 1:11 | 10:03 | 47:24 | 98:45 | 146:16 | 29 | 15:48 | 0,19–1,74 | 19% / 50% | 8,0 |
| Escada ativa por mundo + 2,5× / 1,45× | 1:11 | 9:23 | 42:36 | 52:31 | 95:13 | 30 | 6:47 | 0,21–1,61 | 10% / 28% | 9,8 |
| **RECOMENDADO** | **1:11** | **10:03** | **46:13** | **51:43** | **98:02** | **30** | **5:57** | **0,20–1,61** | **17% / 27%** | **5,8** |
| Recomendado + rebirth 4× / 3× (ativo) | 1:38 | 9:59 | 50:34 | 46:40 | 97:20 | 19 | 8:30 | 0,18–2,60 | 6% / 4% | 42,0 |

**Leitura**

- **O rebirth ativo (requisito 4ⁿ, multiplicador 3ⁿ) é o maior problema.** O requisito cresce mais rápido que as etapas (2,5ⁿ), então cada rebirth pula etapas e o treino cai para cerca de 5% do tempo. Isso vale mesmo com a escada nova.
- **A escada do painel (16–80× em Metrópolis) é curta demais** para os requisitos de Metrópolis, que crescem ×2,5 por etapa. Metrópolis passa de 1h40.

## 5. Recomendação única (candidato)

**Rebirth**

- Requisito: **60 × 2,5ⁿ**. Fica igual ao crescimento das etapas, então cada rebirth vale cerca de uma etapa.
- Multiplicador: **1,45ⁿ**. Troca a fórmula (1 + 0·n) × 3ⁿ por Base 1, PerRebirth 0, Growth 1,45.

**Estações**

Cada estação vale só no mundo dela. A M1 abre ao entrar em Metrópolis.

| | E1 | E2 | E3 | E4 | E5 | E6 |
|---|---|---|---|---|---|---|
| Gotham | 1× (R0) | 2× (R2) | 3,5× (R5) | 7× (R8) | 13× (R11) | 25× (R13) |
| Metrópolis | 16× (ao entrar) | 35× (R17) | 75× (R20) | 170× (R23) | 375× (R25) | 800× (R27) |

- **Grupo:** 2× fora da escada, como hoje. Entrou só como comparação.
- **Ao entrar em Metrópolis**, a estação cai de 25× para 16×, mas o mundo multiplica por 2,5. O treino efetivo sobe 1,6×.

**Linha do tempo simulada** (F2P base):

| Marco | Tempo |
|---|---|
| R1 | 1:11 |
| Etapa 6 (R5) | 10:03 |
| Etapa 10 | 23:12 |
| Etapa 15 / entrada em Metrópolis (R15) | 46:13 |
| Etapa 20 | 55:34 |
| Etapa 25 | 73:08 |
| Etapa 30 (R29–30) | 98:02 |

- Os ciclos de rebirth crescem de 1:11 até 5:09 em Gotham e de 1:03 até 5:57 em Metrópolis.
- Os marcos de estação ficam espalhados: 2:22, 7:49, 16:04, 27:24, 36:21 | 49:03, 55:40, 65:14, 73:14, 81:59.

**Erros residuais contra as metas**

- 1º rebirth em 1:11 contra a meta de 1:00. É o piso imposto pelo tempo da 1ª etapa somado ao treino.
- Gotham em 46 min contra a meta de 30–45 min: fica 1 min acima do teto.
- O ciclo cai de 5:09 para 1:03 na entrada de Metrópolis (razão 0,20). É **estrutural**: a corrida sequencial recomeça curta no mundo novo. Nenhum número de estação ou rebirth tira essa queda sem criar parede depois.
- A parcela de treino fica em 17% em Gotham e 27% em Metrópolis, contra a meta de 35–65%. Também é estrutural: a corrida sequencial custa cerca de 19 s por etapa e domina o tempo.

## 6. Sensibilidade (`node sensitivity.js`)

| Perfil | 1º rebirth | Fim de Gotham | Metrópolis | Total |
|---|---|---|---|---|
| F2P sem pets | 1:11 | 49:12 | 62:52 | 112:10 |
| F2P com pets plausíveis (base) | 1:11 | 46:13 | 51:43 | 98:02 |
| Sorte alta (topo 3% dos ovos) | 1:11 | 44:21 | 47:44 | 92:12 |
| Sem clicar | 1:14 | 51:01 | 61:01 | 112:07 |
| 4 cliques/s | 1:10 | 45:25 | 50:10 | 95:41 |
| Grupo 2× (comparação) | 0:30 | 45:29 | 51:43 | 97:18 |
| Boost 2× sempre (comparação) | 1:09 | 42:30 | 44:23 | 86:59 |

- A faixa total vai de 87 a 112 min. Nenhum perfil quebra a curva.
- No Config ativo, pets, cliques e boost quase não mudam nada (cerca de 91 min em todos os perfis). Isso mostra que o rebirth 4ⁿ / 3ⁿ apaga o valor de pets e de boost. É mais um motivo para trocar.

## 7. Robustez numérica

- **Maior requisito:** 5,2e13 no R30. Fica abaixo de 2⁵³ (cerca de 9e15) e abaixo do limite inteiro do OrderedDataStore.
- **Multiplicador de rebirth no R30:** 1,45³⁰ ≈ 70 mil.
- **Ganho/s no fim:** cerca de 3e11.
- **Formatação na UI:** HUDController, RebirthController e UIKit já abreviam até Dc (1e33). O maior número previsto aparece como "52T".
- **Ranking:** os valores são inteiros dentro do limite.
- **Risco:** se a curva seguir para um Mundo 3 com o mesmo ×2,5 por etapa, o requisito passa de 1e15 por volta do R34. Vai precisar de escala logarítmica no ranking ou de um teto antes disso.

## 8. Síntese de referências

**Venom Evolution** (referência principal): notas 12 e 13 dos Vídeos Úteis.

- **Observação**
  - 06:07–07:13: o "campo de treino 3×" aparece separado do bônus da forma.
  - 28:38–29:17: o Mundo 2 é mais demorado e o jogador recorre à esteira paga.
  - Nota 13, 04:12–04:57: esteiras 8× e 10× com requisito de 22 evoluções.
  - Nota 13, 05:08–11:20: o jogador alterna treino, evolução e etapas.
- **Princípio:** a estação é um degrau separado do herói e é liberada por contagem de rebirth/evolução. O gargalo alterna entre poder e Vitórias.
- **Risco:** os boosts e as esteiras pagas dos vídeos contaminam os números.
- **Adaptação no JLE:** escada própria por mundo, com gate em rebirth. O pad de Robux fica fora da curva base.

**Avengers Evolution** (fzVqdexAAAE): nota Codex, mais o Consolidado §Rebirth.

- **Observação**
  - 10:53–11:00: aos 10 rebirths, abre a estação ×50, que dá rebirths quase imediatos no começo do ciclo.
  - 14:18–16:00: saltos para 400× e 600×; o próximo marco é 30.
  - O poder recomendado das etapas sobe cerca de ×3–6 por etapa (210 → 700 → 4,4k → 18k…).
  - As recompensas sobem cerca de ×2–3.
- **Princípio:** o rebirth é fraco (+1×) e as estações dão os saltos. Cada marco de estação acelera o começo do ciclo seguinte.
- **Risco:** no Avengers o rebirth linear funciona porque as estações são enormes (900×). O JLE tem só 6 estações por mundo.
- **Adaptação:** rebirth geométrico suave (1,45ⁿ) mais estações em marcos. Cada estação nova encurta visivelmente o ciclo seguinte. Na simulação, os ciclos dão um passo e voltam a crescer depois de cada estação.

**Anime Eyes** (kulnzTLqVoA e lL1H1mQBn68)

- **Observação**
  - 05:00: 45 rebirths.
  - 15:00: 220–298 rebirths, com números em Sp/Td.
- **Princípio:** muitos rebirths rápidos com auto-rebirth e escala numérica extrema.
- **Risco:** o jogador deixa de perceber cada mundo. A própria nota Codex recomenda moderar.
- **Adaptação:** 30 rebirths em cerca de 100 min, com números até "T".

**Slayer Evolution** (nota 11)

- **Observação:** 10 zonas de treino, 17 etapas, recompensa diária e chefe de mundo com hora marcada.
- **Princípio:** muitas zonas curtas e motivos para voltar.
- **Risco:** zonas demais diluem cada marco.
- **Adaptação:** 6 estações por mundo. O chefe e o diário ficam com o T10.

**Fora do Roblox**

- **Cookie Clicker:** o prestígio cresce com a raiz cúbica do total produzido. Cada nível custa cerca de n³ trilhões ([wiki](https://cookieclicker.wiki.gg/wiki/Prestige)).
  - Princípio: o custo de cada reset cresce mais rápido que a recompensa, o que alonga os ciclos de propósito.
  - Adaptação: requisito ×2,5 contra multiplicador ×1,45 por rebirth. O ciclo cresce cerca de 10% por rebirth até a próxima estação.
- **Melvor Idle / RuneScape:** a XP por nível dobra a cada 7 níveis, cerca de +10% por nível, e o nível 99 pede 13.034.431 XP ([Melvor wiki](https://testwiki.melvoridle.com/w/Exp_table), [OSRS wiki](https://oldschool.runescape.wiki/w/Experience_table)).
  - Princípio: crescimento constante e pequeno por passo dá um ritmo previsível.
  - Adaptação: é o mesmo crescimento de cerca de 10% por ciclo do recomendado.
- **Kongregate, "The Math of Idle Games" (Pecorella):** a parte III trata de ciclos de prestígio ([I](https://gamedeveloper.com/design/the-math-of-idle-games-part-i), [III](https://gamedeveloper.com/design/the-math-of-idle-games-part-iii)). Na GDC 2016 sugere mudar regras no prestígio, não só acelerar ([slides](https://www.slideshare.net/slideshow/quest-for-progress-gdc-europe-2016/65405507)).
  - Adaptação: a mecânica distinta do item 9.
- **Hades, Pacto de Punição:** o jogador escolhe dificuldades que dão recompensas melhores ([Hades Wiki](https://hades.fandom.com/wiki/Heat), [RPG Site](https://rpgsite.net/feature/10287-hades-pact-of-punishment-heat-modifiers-and-how-to-maximize-your-rewards)). Já está coberto pelas cartas com contras do Abismo, então **não proponho duplicar**.

## 9. Mecânica distinta (proposta, não implementada)

**"Patrulha Rápida": atalho de corrida por domínio.**

- **Regra:** a corrida pode começar direto na etapa mais alta que o jogador "domina", isto é, em que a Força dele é ≥ 3× o Rec. Não precisa refazer as etapas fáceis. O pad continua pagando uma vez por corrida, só a última etapa limpa.
- **Não é multiplicador:** muda o *tempo* da corrida, não o ganho.
- **Ataca os dois erros estruturais da simulação:**
  - a parcela de treino baixa (17–27%), porque hoje cerca de 19 s por etapa repetida dominam o tempo;
  - a queda do ciclo na entrada de Metrópolis.
- **Simulado com os números recomendados** (opção `patrulha` no `sim.js`, desligada por padrão):

  | | Fim de Gotham | Metrópolis | Total | Treino G/M | Razão entre ciclos | Erro |
  |---|---|---|---|---|---|---|
  | Sem Patrulha | 46:13 | 51:43 | 98:02 | 17% / 27% | 0,20–1,61 | 5,84 |
  | Com Patrulha | 23:21 | 28:51 | 52:19 | 34% / 48% | 0,62–1,61 | 3,20 |

  Ela resolve a parcela de treino e a queda de ciclo, mas **corta o jogo pela metade**. Se aprovada, a curva precisa ser recalibrada (requisito/escada mais íngremes) numa nova busca.
- **Contra:** perde o "aquecimento" das etapas fáceis e muda o ritmo que o Théo aprovou para a corrida sequencial.

**Pergunta ao Théo:** vale desenvolver?

## 10. O que muda no place se aprovado

1. **Config.Training.Stations:** 12 entradas com `Mundo` e `MinRebirths`, mais a estação de grupo.
2. **Config.Rebirth:** First 60, Growth 2,5. RebirthMult com Base 1, PerRebirth 0, Growth 1,45.
3. **TrainingServer e RebirthRules:** filtrar estações por `data.Mundo`.
4. **Atributos `ProximaEstacao*`:** calcular a próxima estação por mundo.
5. **Depois:** rodar a simulação de novo, fazer um playtest controlado no Studio e no máximo uma rodada de correção.
6. **Fora do escopo:** não publicar e não mexer no Obsidian.

## 11. Metas por conteúdo (Théo, 26/11): substitui a recomendação da seção 5

**Metas.** Cada tempo é medido só dentro do próprio conteúdo. Os tempos não são acumulados.

| Conteúdo | Meta |
|---|---|
| Gotham, da etapa 1 à 15 | ~40 min |
| Metrópolis, do início da 1ª etapa de Metrópolis até concluir a 15 dela | ~60 min |
| Abismo, da entrada até a condição de conclusão | ~3 h |

A soma estimada da campanha é de ~4 h.

**Método.**

- A função de erro agora usa um termo `metro`: 4·ln²(t_Metrópolis / 60 min), no lugar do antigo termo `total`.
- O relógio de Metrópolis começa no início da 1ª corrida no mundo (`firstRunT` no `sim.js`).
- O estado de entrada em Metrópolis é o que a própria simulação deixa ao fim de Gotham: R15, heróis até 18×, pets de Gotham e Vitórias.
- `refine5.js` rodou 86.400 simulações. As variantes arredondadas estão em `variants.js`.

### Recomendação única (candidato)

**Rebirth.**

- Requisito: 60 × 2,5ⁿ.
- Multiplicador: 1,45ⁿ (Base 1, PerRebirth 0, Growth 1,45).

**Estações.** Cada estação vale só no próprio mundo.

| | E1 | E2 | E3 | E4 | E5 | E6 |
|---|---|---|---|---|---|---|
| Gotham | 1× (R0) | 2× (R2) | 3,5× (R5) | 7× (R8) | 13× (R11) | 25× (R13) |
| Metrópolis | 10× (ao entrar) | 25× (R19) | 55× (R21) | 120× (R23) | 280× (R25) | 650× (R27) |

### Resultado por conteúdo (F2P, 3 cliques/s, pets plausíveis)

| Conteúdo | Simulado | Meta | Rebirths |
|---|---|---|---|
| Gotham | **46:13** | ~40 min | R0 → R14 |
| Metrópolis (desde a 1ª etapa) | **58:52** | ~60 min | R15 → R30 |
| Abismo | **não simulado (bloqueio, ver abaixo)** | ~3 h | — |
| Soma estimada | 46 + 59 + 180 (meta) ≈ **4 h 05** | ~4 h | — |

### Sensibilidade por perfil

| Perfil | Gotham | Metrópolis |
|---|---|---|
| F2P sem pets | 49:12 | 77:59 |
| F2P com pets plausíveis (base) | 46:13 | 59:41 |
| Sorte alta | 44:21 | 53:08 |
| Sem clicar | 51:01 | 74:56 |
| 4 cliques/s | 45:25 | 57:08 |
| Grupo 2× (comparação) | 45:29 | 59:41 |
| Boost 2× (comparação) | 42:30 | 47:32 |

Nesta tabela, Metrópolis é medida desde a troca de mundo, que fica ~50 s antes da 1ª etapa.

### Erros residuais e conflitos

- **Gotham tem um piso de ~42 min com a corrida sequencial.**
  - Com estações até 120×, Gotham cai só para 42:27, e o treino vira ~10% do tempo.
  - O motivo é o custo de refazer as etapas: ~19 s por etapa, somando Σk sobre as 15 etapas.
  - Chegar a 40 min exige mudar a corrida: Patrulha Rápida, etapas mais curtas ou pulos.
  - Recomendo manter 46 min, que preserva ~17% de treino. É uma decisão do Théo.
- **Entrada em Metrópolis.**
  - A estação mostrada cai de 25× para 10×, mas o mundo multiplica por 2,5, então o ganho efetivo fica igual.
  - A UI pode parecer uma perda. Sugestão: o painel da estação mostra o ganho efetivo, ou Metrópolis começa em 12–16×. Com 16×, Metrópolis cai para ~52 min.
- **O ciclo de rebirth cai na entrada de Metrópolis** (razão 0,26), porque a corrida recomeça curta. Isso é estrutural, como explicado na seção 5.
- **A 2ª estação de Metrópolis só abre aos ~13 min dentro do mundo** (R19). O intervalo ideal pela meta seria ~10 min.

### Abismo: bloqueio de design

- **O que o Design define (§10):** "Andares (ex.: 12), cada um com 3 câmaras", 1–3 estrelas por cronômetro, ciclo semanal com modificador e grupo de 1–4.
- **O que está em aberto:**
  - O número 12 é um exemplo, não um valor aprovado.
  - Não existe definição de "Abismo completo".
  - O reset semanal conflita com a ideia de "completo".
  - A T08 não foi implementada.
- **Proposta de condição mensurável (não aprovada):**
  - O Abismo está completo quando o jogador vence todas as câmaras de todos os andares ao menos uma vez, com ≥1 estrela, sozinho e em rota F2P.
  - O progresso de conclusão fica salvo e não é afetado pelo reset semanal. O reset afeta só estrelas, ranking e modificador.
  - Ainda faltam definir: número de andares e câmaras, cronômetro e vida das câmaras.
- **Decisão numérica que vem junto:**
  - Se o Abismo crescer pela Força e pelos rebirths, 3 h a mais em ciclos de ~6 min dão ~30 rebirths extras.
  - O requisito chegaria a ≈ 5e13 × 2,5³⁰ ≈ 5e25, acima de 2⁵³ (~9e15) e do limite inteiro do ranking.
  - **Opção A:** o Abismo tem progressão própria (cartas, moeda do Abismo, estrelas), com a vida das câmaras atrelada à Força do fim de Metrópolis.
  - **Opção B:** a Força continua crescendo, com save e ranking em escala logarítmica.

**Nota.** A busca anterior desta seção usou uma leitura errada da meta: 20 min para Metrópolis, como tempo acumulado. Os scripts `refine2/3/4.js` e a viabilidade com Patrulha ficam como estudo: com Patrulha, Metrópolis chega a ~17 min.

## 12. Aplicação (26/11, aprovado pelo Théo)

**O que mudou no place (versão 63, salvo e não publicado):**

| Script | Mudança |
|---|---|
| Config | `Config.Rebirth`: requisito 60 × 2,5ⁿ e multiplicador de treino 1,45ⁿ. `Training.Stations` ganhou 13 entradas: o grupo (sem mundo) e 6 por mundo, com o campo `Mundo`. As zonas do mapa não mudaram: o par (StationId, Mundo da zona) escolhe a entrada. |
| TrainingFormula | Novas `stationInWorld` e `findStation(cfg, id, mundo)`. |
| TrainingServer | Procura a estação pelo mundo da zona e confere esse mundo. |
| RebirthRules | `nextStation` e `stationsUnlockedAt` filtram pelo mundo. |
| RebirthService | Publica `ProximaEstacao*` do mundo atual e republica quando o estado muda. Os avisos de multiplicador mostram até 2 casas e sufixo. |

**Simulação com o Config exportado do Studio** (`config_aplicado_2611.json`):

| Perfil | Gotham | Metrópolis (da 1ª etapa até a 15) |
|---|---|---|
| Base | 46:13 | 58:52 |
| Sem pets | 49:12 | 76:33 |
| Sorte alta | 44:21 | 52:33 |

É igual ao candidato aprovado.

**Playtest controlado (Play no Studio, perfil simulado):**

- O treino só vale na zona do mundo atual.
- **Gotham:**
  - E03 bloqueada no R0 e liberada no R2, com 10,51/s (2,5 × 2 × 2,1025).
  - E07 liberada no R13.
- **Metrópolis:**
  - E01 com 10× no R15, a 16.459/s (= 2,5 × 2,5 × 10 × 263,34).
  - E03 bloqueada até o R19.
- **Próxima estação:** `ProximaEstacao*` segue o mundo: R2 2× → R5 3,5× → R8 7×; em Metrópolis, R19 25× → R21 55×; no fim, 0.
- **Rebirth:** passa com 60 de Força, depois pede 150 e recusa 149. O aviso de estação nova aparece só no mundo certo.
- **Console:** sem erros.

**A única rodada de correção:** os avisos arredondavam o multiplicador ("×1 (antes ×1)", e 3,5× virava "4×"). Agora aparecem como ×1,45, 3,5× e ×1,16K. Repeti o teste depois da correção.

**Pendências:**

- **Viagem entre mundos:** sem dono, como já estava registrado nas Tasks. Nenhum script do servidor muda `data.Mundo`, e o remote `IrParaMundo`, que a tela Mundos do Pedro espera, não existe. Sem isso, as estações de Metrópolis não valem em jogo real. O teste acima forçou `Mundo = 2` pelo debug.
- **Abismo:** continua com o bloqueio de design da seção 11.
