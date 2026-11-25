---
tipo: auditoria-de-progressao
projeto: Justice League Evolution
atualizado_em: 2026-11-25
tags: [roblox, justice-league-evolution, progressao, rebirth, maquinas, videos, balanceamento]
---

# Auditoria da progressão — curva, rebirths e máquinas

> [!important] Decisão mais recente do Théo
> O primeiro rebirth deve acontecer muito rápido, em torno de 1 minuto. A meta antiga de 5–8 minutos está superada e não deve guiar a configuração.
>
> Desbloqueios das máquinas permanentes: primeira em 0 rebirths, segunda em 2, depois passos de aproximadamente 6 rebirths: **0, 2, 8, 14, 20, 26**. Isso fixa os requisitos, não os multiplicadores de cada máquina. A decisão mais recente registra estação inicial 2× e estação opcional de grupo 4×. A máquina de grupo é separada; conferir os multiplicadores das máquinas permanentes no Config/place.
>
> Os vídeos servem para observar ritmo, apresentação e estrutura. Não copiar fórmulas nem números: a curva deve refletir o JLE, seus personagens, etapas, recompensas, máquinas e duração de mundo.

## 1. Conclusões

1. O primeiro rebirth foi intencionalmente reduzido para cerca de 1 minuto, registrado em 23/11. A referência antiga de 5–8 min está obsoleta.
2. A progressão começa acessível e recompensadora; depois, cada ciclo deve exigir mais tempo de forma perceptível. Uma máquina nova não deve apagar todo o aumento de dificuldade.
3. A escada de máquinas permanentes é 0/2/8/14/20/26 rebirths. O próximo marco deve aparecer claramente no lobby.
4. A configuração histórica de requisito ×4 e multiplicador de treino ×3 por rebirth aumenta o custo nominal de cada ciclo em apenas cerca de 4/3 = 1,33×, antes dos demais bônus. Isso, sozinho, pode ser suave demais para o pedido de aumentar bastante.
5. Não escolher um novo fator no papel sem simular máquinas, heróis, pets, vitórias e mundo juntos. A simulação de 23/11 não valida a escada atual.
6. A meta registrada para Gotham é 30–45 min, com os primeiros ~10 min acessíveis. A simulação antiga estimou 56–59 min até a Etapa 15 e 1h58–2h02 até a Etapa 30, mas não representa toda a configuração atual; é diagnóstico, não previsão final.
7. Metrópolis ainda não tem meta final recente confirmada nesta auditoria. Medir sem inferir duração pelos concorrentes.

## 2. Regras internas e evidência

| Elemento | Estado | Uso |
|---|---|---|
| Primeiro rebirth | Decisão do Théo: ~1 min; simulação de 23/11 com primeiro requisito 110 | Preservar no onboarding |
| Crescimento do requisito | Histórico: ×4 por rebirth | Reavaliar na simulação |
| Multiplicador de rebirth | Histórico: geométrico ×3 (1, 3, 9, 27…) | Reavaliar com os demais bônus |
| Requisitos das máquinas permanentes | Decisão: 0, 2, depois intervalos de ~6 rebirths | Usar 0/2/8/14/20/26 |
| Multiplicadores por máquina | Ainda precisam ser reconciliados com Config/place | Não associar valores sem conferir |
| Estação inicial / de grupo | Design mais recente: 2× / 4× | Bônus de grupo opcional e separado |
| Gotham | Meta registrada: 30–45 min; dificuldade começa a subir perto das etapas 6–7 | Validar em simulação e playtest |
| Etapas | 15 por mundo; chefes em 5, 10 e 15; 30 no total | Simular uma por uma |
| Combate T04 v29 | 15 s etapa normal e 18,9 s chefe em auto na Força recomendada, sem deslocamento | Separar combate de treino e caminhada |
| Pets/boosts | Ausentes na simulação histórica de rebirth | Criar cenários separados |

### Requisitos para a próxima simulação

| Rebirths necessários | Marco |
|---:|---|
| 0 | Máquina inicial |
| 2 | Segunda máquina |
| 8 | Terceira máquina |
| 14 | Quarta máquina |
| 20 | Quinta máquina |
| 26 | Sexta máquina |

A escada define apenas quando cada máquina permanente abre. Os multiplicadores de treino de cada máquina ainda precisam ser lidos no Config/place. O Design mais recente registra estação inicial 2× e estação de grupo opcional 4×; o bônus de grupo não é um degrau desta escada.

## 3. Curva de tempo: requisitos

O primeiro ciclo deve ser quase imediato. Depois, registrar o tempo de cada ciclo e o acumulado, a máquina disponível, herói, pet, força necessária e etapa alcançada. Requisito matemático sozinho não prova ritmo.

A relação histórica requisito ×4 / multiplicador ×3 resulta em aproximadamente +33% de custo efetivo por ciclo antes dos outros multiplicadores. Uma nova máquina pode causar o salto inverso e tornar os rebirths seguintes quase instantâneos. Os multiplicadores por máquina ainda não foram confirmados nesta auditoria, então não se deve simular usando a antiga lista como se fosse vigente. A simulação precisa mostrar esses vales e calibrar para que:

- o primeiro rebirth permaneça perto de 1 min;
- ciclos seguintes aumentem progressivamente e com crescimento perceptível;
- máquina nova seja uma recompensa forte, sem eliminar a dificuldade dos ciclos seguintes;
- os marcos 2, 8, 14, 20 e 26 sejam percebidos;
- primeiros ~10 min tenham metas frequentes, treino, vitórias e compras;
- Gotham continue perto da meta vigente de 30–45 min, salvo nova decisão do Théo;
- Metrópolis tenha sua própria curva depois da recalibração da base de força.

### Saída da próxima simulação

Gerar uma linha por etapa e por rebirth com: tempo acumulado e do ciclo; etapa/chefe máximo; rebirth e requisito seguinte; força do perfil versus recomendada; treino, combate e deslocamento separados; máquina atual e próxima; heróis; vitórias ganhas/gastas; pets e boosts; momento em que a razão força/recomendação começa a cair; tempo até Gotham e Metrópolis.

Rodar ao menos três perfis: auto/parado, clique manual razoável e clique máximo teórico. Mostrar separadamente máquina de grupo e boosts pagos. O clique máximo não representa ritmo normal.

## 4. Evidências dos vídeos úteis com timestamps

Gravações editadas pulam períodos de farm e podem mostrar pets, Robux, eventos e automação. Os timestamps indicam marcos visíveis, não duração real de sessão nem fórmula interna.

### Avengers Evolution — GravyKoalaMan
[Vídeo](https://youtu.be/fzVqdexAAAE)

| Timestamp | Observação | Aplicação ao JLE |
|---|---|---|
| 00:47–01:25 | Tutorial mostra pets e seus bônus | Tornar primeira recompensa permanente legível; não copiar magnitude |
| 01:07–01:23 | Legenda/transcrição menciona rebirth, vitórias preservadas e slot extra; não é validação independente | Mostrar antes/depois e o que persiste |
| 05:54–07:36 | Próximo inimigo exige salto de poder; jogador mira marco de 10 rebirths para estação melhor | Conectar reset a uma meta concreta |
| 07:40–09:29 | Vitórias e poder competem por atenção | Alternar gargalos de moeda e força |
| 10:53–11:00 | Estação 50× aparece no marco 10 | Marco de estação é tangível; JLE usa seus próprios marcos 0/2/8/14/20/26 |
| 12:30 | Mundo 2 depois de avanço em etapas | Portal comunica objetivo de médio prazo |
| 14:18–16:00 | Multiplicadores avançados; vídeo editado | Não inferir duração nem copiar valores |
| 20:00 | Frame próximo ao chefe final e rebirth avançado | Fechar arco com alvo visual |

### Avengers Evolution — JONA
[Vídeo](https://youtu.be/robrZ5G6g-M)

| Timestamp | Observação | Aplicação |
|---|---|---|
| 30:00 | Nível, vitórias, 49 rebirths, pet/ovo e automação visíveis | Manter recursos e reset juntos na UI |
| 32:00 | 54 rebirths e nível no teto do reset | Sinalizar teto e próximo reset claramente |
| 30:00–32:00 | Montagem avançada, sem continuidade suficiente | Não usar como minutos por rebirth |

### +1 Anime Eyes — nValid
[Vídeo](https://youtu.be/kulnzTLqVoA)

| Timestamp | Observação | Aplicação |
|---|---|---|
| 05:00 | Mundo 2/área nova; vários recursos e multiplicadores | Mundo novo como marco visual e de sistema |
| 10:00 | Mundo 3/void, Pets ×83,6 e cerca de 165 rebirths | Conteúdo de longo prazo; números não são metas do JLE |
| 15:00 | Cerca de 298 rebirths e evento/alvo de chefe | Eventos e chefes dão direção ao endgame |

### +1 Anime Eyes — JONA
[Vídeo](https://youtu.be/lL1H1mQBn68)

| Timestamp | Observação | Aplicação |
|---|---|---|
| 05:00 | Level 512, 45 rebirths, Pets ×16,4 | UI sustenta várias camadas de progresso |
| 15:00 | Level 2.273, 220 rebirths, Pets ×55,4; portais/áreas no hub | Hub pode comunicar objetivos permanentes |
| 05:00–15:00 | Sem custos e intervalos internos verificáveis | Não derivar tempo real ou fórmula |

### Venom Evolution — apoio
[Vídeo em português](https://youtu.be/86PHizYsueU) · Análise do Mundo 3: [[13 - YouTube - Venom Evolution - Novo Mundo 3]]

| Timestamp | Observação | Aplicação |
|---|---|---|
| 01:17–02:27 | Forma/personagem exige nível e vitórias | Alternar recursos necessários |
| 02:59–04:27 | Etapas e chefes mostram alvos seguintes | Mostrar alvo/recompensa antes da entrada |
| 05:08–11:20 (Mundo 3) | Às vezes nível basta, mas vitórias limitam | Não deixar força como único gargalo |
| 18:16–24:31 (Mundo 3) | Força recomendada não é sempre bloqueio; chefe antecede abrir mundo | Recomendação pode sinalizar risco |
| 28:38–29:17 (vídeo em português) | Mundo 2 parece mais longo, mas há compra de esteira paga | Separar ritmo orgânico de atalho pago |

A nota [[11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer)]] também registra gargalo alternado: vitórias limitam em um trecho de Venom e nível/força em outro (7:21 e 13:19). Princípio qualitativo, sem copiar valores.

## 5. Tradução das referências para JLE

- Começo curto, com primeira vitória e primeiro rebirth rápidos.
- Recompensas frequentes no início; depois, ciclos mais longos e recompensas de maior impacto.
- Antes/depois do reset deve mostrar força perdida, itens preservados, multiplicador, total de rebirths e próxima máquina.
- Máquinas permanentes nos marcos 0/2/8/14/20/26.
- Vitória, herói, pet, máquina e rebirth podem alternar como gargalo.
- Chefes são espetáculo e marco, sem parede surpresa.
- Portal, próxima máquina, herói e rebirth mostram custo e progresso.
- Referências ajudam a observar estrutura e feedback. Números, odds, pets, criaturas, preços e fórmulas não validam JLE.

## 6. Pendências

- [ ] Simular configuração real atual com máquinas 0/2/8/14/20/26.
- [ ] Conferir multiplicadores, IDs e RebirthMin no place/Config.
- [ ] Incluir multiplicadores atuais dos heróis; simulação antiga pode não refletir o painel de Gotham.
- [ ] Incluir pets equipáveis/duplicatas e bônus aditivos; comparar com cenário sem pets.
- [ ] Incluir gastos de vitórias/ovos e separar cenário de Robux.
- [ ] Calcular tempos até cada rebirth, Etapa 15/Gotham e Etapa 30/Metrópolis.
- [ ] Medir o efeito da estação de grupo 2×.
- [ ] Playtest sem boosts pagos; registrar tempos reais e pontos fáceis/travados.
- [ ] Atualizar [[Economia e Fórmulas - Config v0]], [[T01.2 - Config v0 e Handoff para Claude]] e [[Design - Core Loop e Sistemas]] com os resultados, mantendo o histórico anterior marcado como obsoleto.

## 7. Fontes internas

- [[Design - Core Loop e Sistemas]] — loop, etapas, rebirth, máquinas e metas de Gotham.
- [[Economia e Fórmulas - Config v0]] — composição dos multiplicadores e fórmulas históricas.
- [[T01.2 - Config v0 e Handoff para Claude]] — rebalance de 23/11 e limites da simulação.
- [[14 - YouTube - Eyes e Avengers Evolution - Rebirths, esteiras e progressão]] — timestamps dos quatro vídeos enviados pelo Théo.
- [[12 - YouTube - BayoBlox - Evolui de Noob a Venom]] e [[13 - YouTube - Venom Evolution - Novo Mundo 3]] — observações adicionais com ressalvas.



