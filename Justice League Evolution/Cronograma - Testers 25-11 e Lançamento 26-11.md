---
tipo: cronograma
projeto: Justice League Evolution
atualizado_em: 2026-11-22
tags: [roblox, justice-league-evolution, cronograma, lancamento, sistema-solar/lua, orbita/p5]
orbita: lua
planeta: ["[[Planeta 5 - Marketing e Lançamento]]", "[[Planeta 6 - Métricas e Processo]]"]
---

# Cronograma — Testers quarta 25/11, lançamento quinta 26/11

Hub: [[Projeto - Justice League Evolution]] · [[Tasks - Théo]] · [[Tasks - Pedro]]

Divisão **50/50** (~43 h cada). O Théo puxa back-end, mecânicas, animação, prompts e o sistema inovador. O Pedro puxa
interface, mapa e modelos de personagem.

| Dia | Théo | Pedro | Marco do dia |
|---|---|---|---|
| **Dom 22** (noite) | T01 contrato · T02 prompts · T03 base + save | P01 contrato · P02 guia de estilo | Nomes fechados, prompts entregues |
| **Seg 23** | T04 treino · T05 rebirth · T06 combate · **T17 discutir o sistema inovador** | P03 lobby M1 · P04 HUD · P05 etapa 1 → pista M1 | **Treinar → Força → rebirth funciona** |
| **Ter 24** | T07 etapas · T08 animações · T09 heróis | P05 fim da pista M1 · P06 heróis · P07 inimigos/chefes · P08 lojas | **Mundo 1 jogável do começo ao fim** |
| **Qua 25** manhã | T10 pets · T11 ganchos · T12 monetização · T13 funil | P09 Mundo 2 · P11 telas de presentes/códigos | Os 2 mundos dentro |
| **Qua 25** tarde | T14 playtest · **build para os testers** | P12 playtest | 🧪 **Testers jogando** (ex.: 17h) |
| **Qua 25** noite | Correções · T19 thumbnails | Correções | Lista de bugs fechada |
| **Qui 26** | T15 correções + publicar · T16 admin abuse | P13 página do jogo · P14 correções | 🚀 **Lançamento** |

## Pontos de checagem (sem cortes: escopo completo ✅ 22/11)
O Théo decidiu **não cortar nada**: o lançamento sai completo. Os pontos de checagem servem para os dois se ajudarem,
não para tirar feature.
- **Segunda à noite:** treino + rebirth funcionando e lobby do Mundo 1 montado. Quem estiver adiantado puxa uma task
  do outro.
- **Terça à noite:** Mundo 1 jogável do começo ao fim.
- **Quarta, antes dos testers:** build completo; depois disso, só correção.
- **Sistema inovador e Dungeon:** entram na agenda quando forem fechados (T17/T18, T20/P15). Anotar as horas aqui.

## Riscos
1. **Aprovação da DC:** se o contrato exige aprovar modelos, thumbnails ou página antes de publicar, isso pode
   **atrasar a quinta**. Confirmar o prazo de resposta deles **segunda cedo**.
2. **Prazo curto com escopo completo:** a saída é paralelizar bem. O [[Contrato de Integração - Back x Front]] evita
   que um espere o outro, e os prompts do Théo (T02) aceleram os modelos do Pedro.
3. **Save de dados:** é a única coisa que não se corrige depois do lançamento sem perder progresso dos jogadores.
   Testar sair e voltar, e dois servidores ao mesmo tempo, antes dos testers.

## Depois do lançamento (o gênero morre sem update, #11)
- **Update 1 (~1 semana):** Dungeon (se não entrar no lançamento) + tag no nome ("[UPD🦇]").
- **Update 2 (~2 semanas):** Mundo 3 + admin abuse no dia.
- Medir todo dia: PTR, sessão média (referência: 15,8 min no Venom), D1, conversão e o funil do T13 (Jay #03).
