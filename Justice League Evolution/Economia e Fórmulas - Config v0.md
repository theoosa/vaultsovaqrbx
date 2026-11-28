---
tipo: design-economia
projeto: Justice League Evolution
atualizado_em: 2026-11-22
tags: [roblox, justice-league-evolution, config, economia, balanceamento]
---

# Economia e fórmulas — preparação do Config v0

> **Estado:** Config v0 implementado no Studio e documentado em [[T01.2 - Config v0 e Handoff para Claude]]. A curva ×2,5 pareada foi escolhida para o primeiro playtest. Todos os valores de economia ainda são hipóteses; a pesquisa dos concorrentes não comprova tabelas ou fórmulas internas. Não copiar conteúdo protegido dos concorrentes.

## Pesquisa: o que os jogos ensinam

### +1 Venom Evolution

O ciclo público é treino em máquinas → força/nível → derrotar waves e limpar etapas → recolher Wins → evolução. As evoluções pedem **dois requisitos distintos** (Level e Wins) e aumentam multiplicadores de treino; o jogador precisa comparar se está faltando treino ou vitórias. As etapas têm recompensas diferentes e a estratégia é limpar a etapa mais alta que consegue vencer com consistência. [Página Roblox](https://www.roblox.com/games/116448925875915/1-Venom-Evolution) · [guia sobre as recompensas das etapas](https://progameguides.com/roblox/complete-1-venom-evolution-beginners-guide-roblox/) · [guia das evoluções](https://bloxron.com/1-venom-evolution/evolutions)

**Aplicável aqui:** separar requisitos de Força e Vitórias; mostrar claramente qual recurso está faltando; recompensar avanço por etapa; fazer o jogador voltar ao treino com um próximo objetivo visível. O detalhe reportado de multiplicadores x2 por forma é uma referência observada, não evidência de que devamos copiar a curva.

### +1 Avengers Evolution

A descrição pública resume +1 Strength por clique, força tornando ataques mais fortes, desbloqueio de heróis e mundos ao derrotar inimigos, Wins, pets, títulos e rebirth. [histórico da descrição](https://baseplate.tools/en/games/10773620119)

**Aplicável aqui:** deixar a relação Força → dano intuitiva e dar progressão paralela por heróis, pets e rebirth. A descrição pública não informa custos, HP, curvas nem fórmula de rebirth; não há base para tratar números exatos como referência confirmada.
**Observação visual de gameplay (print enviado pelo Théo, 25/11):** no Mundo 1, a primeira melhoria é `+1/clique`; a parede de melhorias sobe em degraus visíveis de ganho (`+2`, `+4`, `+9`, `+20`, `+48`, `+120`, `+300`, `+800`, `+2.2K`, `+6.4K`, `+19K`, `+60K` por clique). Tratar esta leitura como transcrição visual aproximada do print; confirmar rótulos/custos em vídeo ou no jogo antes de usar números exatos.

**Limite da comparação:** o print mostra ganhos de Strength por clique e uma escada de upgrades do Mundo 1. Não mostra a fórmula de multiplicador dos heróis, nem prova como herói aumenta treino. Usar como referência qualitativa de degraus de progressão legíveis/recompensadores; não copiar a sequência diretamente para `StrengthMultiplier` de JLE.

### +1 Slayer Evolution (assumi que é este o “Slayers Evolution” citado)

O jogo atual da Fluxzi descreve clique para Power, 17 etapas, 15 personagens com ataques especiais, 10 zonas de treino, auras multiplicadoras, rebirth, ganhos offline, recompensas diárias e placares. A página menciona também 35 títulos. [página Roblox](https://www.roblox.com/tr/games/74393633879893/1-Slayer-Evolution) · [descrição/catálogo observado](https://newtoplay.com/games/plus-1-slayer-evolution)

**Aplicável aqui:** as zonas de treino criam marcos legíveis; personagem pode ser escolha de estilo e progresso; recompensa diária pode trazer o jogador de volta. Não copiar ataques/personagens, RNG de títulos ou ganhos offline para o escopo sem decisão explícita.

## Diagnóstico do balanceamento escrito no Design

Antes do T01.2, o Design propunha crescimento ×3 de Força e ×2,2 de Vitórias. Isso faria a recompensa crescer mais devagar que a exigência e reduziria a relação entre pagamento e requisito em cada etapa. O Config v0 agora usa ×2,5 para ambas as curvas; a curva pareada mantém essa relação constante matematicamente, mas ainda precisa de playtest para confirmar o ritmo.

Também consta `RebirthReq(n) = 1.000 × 4^n` com multiplicador `1+n`. O requisito quadruplica a cada rebirth e o multiplicador só cresce linearmente; isolado, isso tende a alongar o tempo entre rebirths. A progressão de estações desbloqueadas por rebirth pode compensar, mas precisamos modelar o efeito combinado antes de declarar a curva pronta.

A tabela do Design é uma hipótese útil para iniciar, não uma tabela fechada. Manter todos os valores no Config, medir tempo real por marco e ajustar as curvas como um conjunto.

## Fórmulas candidatas para o Config

### 1. Ganho de treino

```text
ForcaPorTick = BaseForcaPorTick
             × MultEstacao
             × MultRebirth
             × MultHeroi
             × MultPet
             × MultBoost
```

- `BaseForcaPorTick`: ritmo inicial; calibrar para alcançar a primeira vitória em menos de 60 s.
- `MultEstacao`: estação visível e sua exigência de rebirth; sempre mostrar o próximo desbloqueio.
- `MultRebirth`: multiplicador persistente vindo do número de rebirths.
- `MultHeroi`: bônus do herói equipado; posse continua persistente.
- `MultPet`: compor pets equipados de forma controlada. Preferir `1 + soma dos bônus` a multiplicar cada pet entre si, para evitar explosão quando houver vários slots.
- `MultBoost`: bônus temporário, código ou recompensa. Definir explicitamente se cada família acumula ou se só vale o maior.

`Forca` é o valor persistente e serve também para dano. Não multiplicar pets duas vezes no dano se o bônus deles já aumentou Força.

### 2. Dano, vida e duração de etapa

```text
DanoPorGolpe = Forca × CoeficienteDoGolpe × MultCombate
VidaInimigo = ForcaRecomendadaDaEtapa × CoeficienteDoGolpe × GolpesEsperados
```

Usar `GolpesEsperados`/orçamento de vida por tipo de inimigo, wave e chefe. A meta já escrita no Design é que uma etapa no poder recomendado leve aproximadamente **15–20 s**. Com 8 inimigos em duas waves, calibrar HP total e intervalo de ataque para essa duração; nos estágios de chefe, usar orçamento e tempo próprios, pois o chefe substitui os inimigos comuns conforme a regra do jogo. A força recomendada orienta, mas não bloqueia a entrada.

Ajustar junto: intervalo de ataque, dano por combo, HP, velocidade do inimigo, ataques telegráficos e tempo de retorno. A vida não deve ser escolhida independente do DPS real.

### Cenários numéricos iniciais para comparar

| Cenário | Força recomendada | Prêmio de vitórias | Efeito esperado |
|---|---|---|---|
| Atual | `100 × 3^(n−1)` | `1 × 2.2^(n−1)` | Dificuldade acelera mais que o prêmio; risco de grind crescente. |
| **A — escala pareada (minha recomendação inicial)** | `100 × 2.5^(n−1)` | `1 × 2.5^(n−1)` | Mantém estável a relação prêmio/requisito; progressão numérica menos agressiva no Mundo 2. |
| B — escala intensa | `100 × 3^(n−1)` | `1 × 3^(n−1)` | Números crescem rápido; economia proporcional, exige formatação abreviada e teste contra inflação. |

A recomendação é testar **A** primeiro, sem publicar como decisão final. A função de vitória paga a moeda; o alvo de Força mede desafio, então taxas iguais não garantem sozinhas ritmo divertido. Validar custos de heróis/ovos e segundos por clear. Se queremos aumentar a sensação de prêmio nas etapas altas, testar `CrescimentoVitorias` um pouco acima do crescimento de Força, vigiando o custo de compra.
### 3. Crescimento de etapa e vitórias

```text
ForcaRecomendada(n) = ForcaInicial × CrescimentoForca^(n−1)
VitoriasEtapa(n)    = arredondar(BaseVitorias × CrescimentoVitorias^(n−1))
```

- Manter `ForcaInicial` e as duas taxas como parâmetros para comparar no playtest.
- Para evitar que cada estágio piore automaticamente a relação entre esforço e recompensa, começar testando taxas de crescimento próximas; depois ajustar recompensas conforme o tempo de clear e o custo dos desbloqueios.
- `VitoriasEtapa` é o prêmio daquela etapa/run. Dentro de uma corrida, o jogador recebe só o prêmio da etapa mais alta que escolher coletar; os prêmios das etapas anteriores daquela corrida não são somados. As Vitórias já bancadas de corridas anteriores permanecem e acumulam como moeda.
- A UI deve mostrar antes de entrar: Força recomendada, tipo de encontro e quantas Vitórias serão bancadas se coletar ali.

### 4. Rebirth

```text
RebirthReq(n) = ForcaInicialRebirth × CrescimentoReq^(n−1)
MultRebirth(n) = MultBase × CrescimentoMult^n
```

- Manter como requisitos explícitos o total de rebirths, Força necessária e desbloqueios associados.
- Rebirth zera Força; preserva Vitórias, heróis e pets; concede o novo multiplicador permanente.
- Estação e slots de pet liberam nos marcos já propostos no Design (slots extras nos rebirths 2 e 5).
- Escolher o crescimento do requisito junto ao ganho de multiplicador e às estações. A meta antiga de primeiro rebirth em **5–8 min está superada**. Meta atual do Théo: primeiro rebirth muito rápido, perto de **1 min**; depois, os ciclos devem crescer progressivamente e de forma perceptível. Ver [[Progressão - Auditoria completa de curva, rebirths e máquinas]].
- Comparar 3 cenários de curva no Config antes de escolher: (A) requisito ×4 e mult linear, hipótese atual; (B) requisito ×3 e mult ×2; (C) requisito por marcos de etapa, com prêmio de mult tabelado. O C é mais controlável e facilita ajustar o ritmo sem números gigantes.

### 5. Heróis, pets e preços

Usar tabelas explícitas no Config, não calcular preço escondido no script:

```text
Heroi = { Id, Mundo, Ordem, PrecoVitorias, MultForca, Requisito, Modelo }
Pet   = { Id, Mundo, Raridade, BonusTreino, Modelo }
Ovo   = { Id, Mundo, PrecoVitorias, ChancesPorRaridade, Conteudo }
```

- **Atualização (25/11, v43):** Gotham agora usa os **valores explícitos do painel do Théo** (multiplicadores 1,5×, 2×, 2,5×, 3×, 4×, 5×, 7×, 10×, 13×, 18×, 24×, 32× e preços arredondados); a curva 1,08ⁿ abaixo ficou como histórico. Metrópolis aguarda balanceamento. Ver [[T07.1 - Catálogo de Heróis]]. **Robin custa 0** desde a v44 (decisão do Design).
- ~~**Heróis (decisão do Théo, 25/11; implementado no Config em 25/11, v37):**~~ 12 por mundo; multiplicador de treino por posição global `1.08 ^ GlobalOrder` (`Config.Heroes.MultiplierGrowthFactor`) (1,08× no primeiro até ~6,34× no 24º). O incremento percentual é constante, sem reiniciar no Mundo 2. Custos atuais não mudam nesta alteração; medir custo em clears e confrontar com o tempo-alvo do primeiro herói (~3 min) e a curva de dificuldade/recompensa.
- **Pets:** 5 por mundo; bônus menor que herói, com raridade e custo legíveis. Definir limite e regra de composição antes de escolher valores. Evitar que ovos aleatórios sejam obrigatórios para vencer.
- **Decisão do Théo (25/11): duplicatas podem ser equipadas.** Cada cópia ocupa slot; bônus equipados são somados, sem multiplicar pets entre si.
- Continua em aberto se o ovo pode ser comprado repetidamente antes de fechar as chances.
- Em cada mundo, oferecer custo de herói e ovo como escolhas concorrentes: medir se o jogador consegue comprar ambos em ritmo razoável ou se a escolha cria uma espera excessiva.

### 6. Recompensas e preços de loja

```text
PrecoDoDesbloqueio = RecompensaDoEstagioDeReferencia × ClearsEsperados
```

Começar a precificação como **meta de quantidade de runs** (ex.: quantas limpezas da etapa que o jogador provavelmente consegue completar) e converter para Vitórias. Isso mantém heróis, ovos e rebirth relacionados ao ritmo real, em vez de escolher custos sem unidade de tempo.

Configurar separadamente: prêmio de etapa, primeira vitória, diária, presentes por tempo, códigos, bônus de grupo/like/favorito, Abismo e produtos pagos. Todo prêmio precisa de origem, condição, quantidade, limite de resgate, duração e se pode acumular com outros bônus. Não usar recompensa diária para corrigir uma curva base ruim.

## Organização sugerida de `ReplicatedStorage.Shared.Config`

```text
Config
├── Constants
├── Training          -- base, ticks, estações, requisitos, multiplicadores
├── Multipliers       -- categorias, composição e limites
├── Combat            -- intervalo, combos, coeficientes, feedback
├── Rebirth           -- requisitos, multiplicadores, resets, marcos/slots
├── Worlds            -- requisitos e faixa de etapas
├── Stages            -- 30 registros explícitos: recomendação, waves, spawns, prêmio
├── Enemies           -- HP/ataque por família e tier
├── Bosses            -- HP, telegraph, duração-alvo, recompensa
├── Heroes            -- 24 IDs, custos, multiplicadores e modelos
├── Pets              -- 10 IDs, raridades, bônus e modelos
├── Eggs              -- custo, chances, pool e regra de duplicata
├── Rewards           -- tempo, diária, códigos, grupo/like e Abismo
└── Products          -- IDs Roblox e benefícios, quando decididos
```

Cada sistema lê daqui; fórmulas puras ficam em módulos separados e o servidor valida ganhos, compras e resgates.

## Playtest que calibra as fórmulas

Registrar por conta nova: segundos até primeira vitória, cada herói, primeiro rebirth, cada boss e fim de mundo; número de tentativas; tempo por clear; Força e Vitórias ao entrar/sair; estação e multiplicadores usados. Testar jogador que treina muito e jogador que avança cedo. Alvos históricos conflitantes: primeiro rebirth 5–8 min e Mundo 1 45–60 min. Metas atuais: primeiro rebirth perto de 1 min e Gotham em 30–45 min. Ver [[Progressão - Auditoria completa de curva, rebirths e máquinas]].

## Pendências após o Config v0

1. Claude verifica a integração do módulo e testa os marcos no Studio.
2. Théo anota o tempo manual até Força 1000 na nota T02.
3. T02 só fecha depois do save T01 e dessa medição manual.
4. P10.1 escolhe as dez espécies/nomes finais de pets antes da geração dos modelos; os IDs atuais são provisórios.
5. A economia do Abismo e os IDs/preços de produtos Robux serão definidos nas tarefas específicas.




## Estudos novos: Venom Evolution (25/11/2026)

[[12 - YouTube - BayoBlox - Evolui de Noob a Venom]] e [[13 - YouTube - Venom Evolution - Novo Mundo 3]] foram conferidos em transcrições automáticas com timestamps. Evidência: evoluir combina nível e Vitórias; formas mudam visual; treino alterna com etapas. O primeiro fala em formas 4×/8×/32× antes do Mundo 2 e 99× depois; o segundo mostra esteiras 8×/10× em sessão avançada. Não são fórmulas de herói ou custos copiáveis. Proposta limpa de Gotham em [[T07.1 - Catálogo de Heróis]]; não aplicada, Config v37 ainda 1.08^GlobalOrder.
## Atualização: tutorial de entrada e estação de grupo (Théo, 25/11/2026)

- Gotham deve durar cerca de **30–45 min** (alvo novo; substitui 45–60 min).
- Robin é gratuito (preço 0); compra guiada logo após a primeira etapa/Vitória.
- Tutorial por ações na ordem etapa → Robin → treino; orientar Rebirth se elegível; apresentar o primeiro pet quando houver Vitórias suficientes; destacar o próximo herói comprável sem sobrecarregar a tela.
- Recompensa diária, recompensa por tempo e recompensa de grupo são opcionais e não devem bloquear o core loop.
- Nova proposta de treino: estação inicial 2×; estação opcional de grupo 4×. Antes constava 1×/2×; essa hipótese antiga está substituída. Balancear/testar a curva primeiro sem bônus do grupo e medir também o efeito com 4×.
- Dificuldade começa a subir perto das etapas 6–7, gradualmente para nível médio e sem parede; preservar primeiros ~10 min acessíveis.
- Não aumentar a Força base para consertar duração sem simular a curva completa: isso pode reduzir o tempo até clears/rebirth, enquanto os prêmios, preços e Força recomendada determinam também o ritmo.



## Atualização do Théo — T09, 25/11/2026 (vigente)

Esta decisão substitui o plano anterior de um ovo por mundo e quaisquer instruções antigas de T09 que mantenham somente ovos comprados com Vitórias.

- Cada mundo terá quatro ovos: dois comprados com Vitórias (barato/caro) e dois Robux (barato/caro).
- Gotham: ovo Robux barato = 39 Robux por 1 hatch; caro = 399 Robux por 3 hatches.
- Metrópolis: ovo Robux barato = 49 Robux por 1 hatch; caro = 499 Robux por 3 hatches.
- Os pacotes de 399/499 dão três sorteios independentes pelas odds normais do ovo; não concedem sorte ou odds aumentadas.
- Ovos de Vitórias: Gotham, barato acessível em aproximadamente 3 minutos e caro em 5–10 minutos. Metrópolis: iniciar a medição ao chegar no mundo; barato em aproximadamente 3 minutos e caro em cerca de 8–10 minutos (alvo dentro da janela 5–10).
- Preços exatos em Vitórias ainda precisam ser calculados medindo ganhos reais por minuto no Config/Play e ajustando até os tempos observados atingirem as metas. Sem boosts pagos no baseline.
- O Design antigo prevê cinco espécies por mundo; quatro ovos por mundo exigem decidir se os pools compartilham espécies ou se o catálogo cresce. Não ampliar o número de modelos/assets em silêncio.
- Manter a referência de raridades 60/25/10/4/1 apenas como baseline; fechar odds verdadeiras por resultado para cada egg, com cada tabela totalizando 100%. As odds de pagos devem ser divulgadas e cumprir a política Roblox.
- Decisão confirmada do Théo: duplicatas podem ser equipadas; cada cópia usa slot e soma o bônus. Não multiplicar pets entre si.

### Para Claude

Use esta atualização como a instrução mais recente. Quando ela divergir do texto/histórico anterior, prevalece esta atualização. T09 permanece aberta até pools, preços, odds, integração server-side, pagamentos, persistência e testes serem concluídos.

## Correção do Théo — 25/11/2026: seis pets por ovo (vigente)

Decisão explícita do Théo: **cada ovo terá seis pets possíveis no seu pool**. Há quatro ovos por mundo e dois mundos, portanto são **48 entradas de pet em pools de ovos** (6 × 4 × 2). Isso conta resultados dos pools; não presumir sem autorização que sejam 48 espécies/modelos únicos, nem reutilizar espécies entre ovos por conta própria.

Ainda precisam de decisão do Théo ou proposta aprovada: quais espécies/IDs entram em cada pool; se uma espécie pode aparecer em mais de um ovo; raridade de cada um dos seis resultados; chances individuais por ovo; buffs finais por pet/raridade; pity. Não usar a tabela de pesos antiga de cinco raridades como odds finais para seis itens sem definir chance por resultado. Não preencher essas lacunas em silêncio.

Esta correção prevalece sobre qualquer nota anterior que fale em cinco pets por mundo, um pet por raridade, pools compartilhados ou espécie única por ovo. Claude deve consultar o Théo quando uma escolha necessária não estiver registrada.

## Odds v2 — proposta Codex para revisão (25/11/2026)

Nova proposta para os oito pools: seis pets/raridades por ovo (Comum, Incomum, Raro, Épico, Lendário, Mítico), sem modelo repetido. Odds por resultado e pendências de aprovação estão em [[T09 - Pets - Evidências e Probabilidades]]. Não implementar como decisão aprovada antes da revisão do Théo.


## Correção de progressão — máquinas e tempos (25/11/2026)

A sequência de requisitos das máquinas é 0, 2, 8, 14, 20 e 26 rebirths. Esses são marcos de desbloqueio; não atribuir multiplicadores novos sem conferir Config/place. A decisão mais recente de treino registra estação inicial 2× e estação de grupo opcional 4×. A antiga meta de primeiro rebirth em 5–8 min foi substituída por ~1 min. Gotham: alvo atual 30–45 min. A curva completa precisa ser simulada com heróis, máquinas, vitórias e pets. [[Progressão - Auditoria completa de curva, rebirths e máquinas]]

> [!success] Atualização 28/11 — curva aplicada no place v63 (26/11)
> Rebirth `60 × 2,5ⁿ` / treino `1,45ⁿ`; estações por mundo Gotham 1/2/3,5/7/13/25× (R0/2/5/8/11/13) e Metrópolis 10/25/55/120/280/650× (entrada/R19/21/23/25/27). Simulado: Gotham 46 min, Metrópolis 59 min. Os valores antigos desta nota (110 × 4ⁿ, 3ⁿ, escada 0/2/8/14/20/26, 1/4/10/20/35/50×) estão **obsoletos**. Detalhes em [[Progressão - Auditoria completa de curva, rebirths e máquinas]].
