---
tipo: hub
orbita: projeto
projeto: Justice League Evolution
equipe: [Théo, Pedro]
atualizado_em: 2026-11-22
lancamento: 2026-11-26
testers: 2026-11-25
tags: [roblox, justice-league-evolution, sistema-solar/projeto, hub]
---

# 🛰️ Projeto — Justice League Evolution

Jogo novo, **separado do [[Projeto - Fight a Goblin]]**. Nenhuma decisão de um vale para o outro. Mapa do vault:
[[Sistema Solar Roblox]].

**Premissa:** um incremental simulator do gênero "+1 Evolution" com os **heróis oficiais da DC** (licença obtida pelo
Théo em 22/11/2026). O jogador treina para ganhar Força, vence etapas para ganhar Vitórias e usa as vitórias para virar
os heróis da Liga da Justiça.

**Em uma frase (Jay #07):** *"Treine, derrote vilões nas etapas, ganhe vitórias e desbloqueie os heróis da Liga."*

## 📌 Notas do projeto
| Nota | O que tem |
|---|---|
| [[Design - Core Loop e Sistemas]] | Core loop, treino, etapas, vitórias, rebirth, heróis, pets, ganchos, monetização, balanceamento v0 |
| [[Economia e Fórmulas - Config v0]] | Pesquisa dos concorrentes, diagnóstico das curvas e proposta de fórmulas para Config |
| [[T01.2 - Config v0 e Handoff para Claude]] | Config implementado no Studio, valores v0, tabelas e instruções de verificação |
| [[Contrato de Integração - Back x Front]] | Nomes de atributos, remotes, pastas do mapa e telas, para os dois trabalharem em paralelo |
| [[Tasks - Théo]] | Back-end, mecânicas, animação, sistema inovador |
| [[T02 - Fórmula de Treino e Handoff para Claude]] | Fórmula e handoff testável para a task T02 — Treino |
| [[T04 - Prompt Mestre de Combate v2]] | Prompt vigente para Claude: decisões, fontes permitidas, integração, execução e aceite de T04 |
| [[T05 - Prompt Mestre de Etapas e Recompensas]] | Prompt vigente para construir 30 etapas, sessões privadas, inimigos placeholder, Vitórias e integração real com T04 |
| [[T04 - Prompt Mestre de Combate]] | Estudo de referências, decisões e prompt v1 mantido como histórico |
| [[T04 - Combate - Execução 25-11]] | Execução de T04 em 25/11: lógica pura (1ª) e combate ligado à T05 com auto + manual, testes com 2 jogadores e ritmo medido (2ª, seção 10) |
| [[T05 - Etapas - Execução 25-11]] | Execução de T05 em 25/11: 30 etapas, corridas privadas testadas com 2 jogadores, pad de Vitórias, API para a T04, lacunas |
| [[Regra de trabalho - Obsidian como segundo cérebro]] | Regra geral: consultar o vault antes e registrar atividades, decisões e aprendizados depois | 
| [[Tasks - Pedro]] | Interface, mapa, modelos de personagem |
| [[Cronograma - Testers 25-11 e Lançamento 26-11]] | Dia a dia, pontos de checagem, riscos, plano de updates |
| [[Descrição da Página do Jogo]] | Texto da página Roblox em inglês e português, com versão curta e referências |
| [[11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer)]] | Estudo dos jogos de referência: loop, ganchos, monetização, mercado |
| [[15 - YouTube - Tizzy - 4 jogos virais e o fracasso de Boats Go Boom]] | Pós-mortem usado para filtrar escopo, clareza de câmara e teste em celular no Abismo |

## Como usar os quadros de trabalho

- Abra [[Tasks - Théo]] ou [[Tasks - Pedro]] conforme o responsável. Os IDs Txx/Pxx são os sistemas; cada subtarefa numerada é uma entrega concreta.
- Marque cada caixa apenas quando o critério **Pronto quando** daquele sistema estiver atendido. Anote bloqueio e dependência na própria tarefa.
- Théo escreve prompts e especificações de geração (T17); Pedro usa esses pacotes para produzir UI, mapas e modelos. IDs/nome de ativos seguem o Contrato.
- Use o [[Cronograma - Testers 25-11 e Lançamento 26-11]] para sequência e marcos. Ele não substitui os checklists nem remove escopo.
## ✅ Decidido (pelo Théo, 22/11)
- Nome: **Justice League Evolution**, com **licença da DC já comprada**. A DC **não precisa aprovar** assets, thumbnail
  nem página, e não há restrição de monetização (22/11).
- **2 mundos** no lançamento, **15 etapas** cada.
- Treino em **mini estações** liberadas por **rebirth**. O treino dá **Força**.
- Cada etapa começa num **muro opaco com o número e a Força recomendada**. Dentro: **2 waves de 4 inimigos (8 por
  etapa)**. **Chefes sozinhos nas etapas 5, 10 e 15.**
- **Etapas individuais:** os seus inimigos só aparecem para você.
- **Morrer não tira nada e não dá nada:** volta ao lobby como estava.
- **Abismo:** modo cooperativo opcional, inspirado no **Abismo Espiral do Genshin Impact**. **Recicla os inimigos e
  chefes das etapas.**
- **Sistema inovador:** vai ser implementado; o desenho ainda será discutido.
- **Sem cortes de escopo:** o lançamento sai completo, mesmo com o prazo curto.
- **O Abismo entra no lançamento** (26/11).
- **Personagens jogáveis:** 12 por mundo (24 no lançamento). Gotham vai do Robin ao Batman clássico; Metrópolis vai
  da Supergirl ao **The Darkest Knight**. Lista completa no Design, seção 5.
- **Mundos:** 1 = **Gotham City** (capangas e gangues; chefes Pinguim, Charada e Coringa). 2 = **Metrópolis** (LexCorp,
  robôs e alienígenas; chefes Lex Luthor com armadura, Metallo e Brainiac). Detalhes no Design, seção 0.
- **Nome no Roblox: "+1 Justice League Evolution"** (entra na busca do gênero). A tag de update vai na frente, ex.:
  "[UPD🦇] +1 Justice League Evolution".
- **Faixa etária: todas as idades.** Combate cartunesco: sem sangue, e o inimigo some com efeito ao morrer. O rótulo
  final sai do questionário de maturidade do Roblox, que precisa ser respondido com sinceridade.
- **Vitórias: só vale a maior etapa** (não acumulam entre as etapas).
- **Rebirth:** zera a Força, multiplicador de treino, libera estações e o Mundo 2.
- **Personagens da DC** comprados com vitórias, com **multiplicador de Força**. **Pets** comprados com vitórias.
- **Testers na quarta 25/11, lançamento na quinta 26/11.** Divisão 50/50: Théo no back, Pedro no front.

## 💡 Padrões adotados (a IA aplica, ajusta no playtest)
Tudo que está marcado com 💡 no [[Design - Core Loop e Sistemas]]: o pad "pegar agora ou arriscar", as fórmulas de
balanceamento, a compra de heróis em sequência, os ganchos de retenção, os passes e produtos, os pets, o Abismo e o
Contrato de Integração. As ideias de sistema inovador continuam só como ideias (o desenho é do Théo).

## ❓ Perguntas em aberto (para o Théo)
1. **Sistema inovador:** a definir.

## 🎯 Checklist do vault aplicado ao projeto
- [ ] **Fantasia no nome e na thumbnail** (Tap #01): herói da DC + número subindo. A licença é o diferencial que nenhum
  dos 20+ concorrentes do gênero tem (#11, Tap #04).
- [ ] **1ª vitória em < 60 s** e escada 60 s → 5 min → 30 min → D1 (Jay #07).
- [ ] **Sempre um presente a minutos de distância** (tempo de jogo, diária, códigos) (#11).
- [ ] **Suspense** no muro (recomendado vs. sua Força), no pad "pegar ou arriscar" e na abertura de ovo (Tap #02).
- [ ] **Game feel:** números de dano, hit-stop, pitch subindo no combo, teste sem som (Tap #02, #05).
- [ ] **Produtos baratos e recompráveis + starter pack de 72 h** (Tap #02).
- [ ] **Vídeo de gameplay na página + 10 thumbs testadas com ads**, objetivo "Plays" (Tap #01, skum #08).
- [x] **Funil no AnalyticsService** (Jaymeal #09). Implementado em 28/11; falta conferir no View Events publicado: [[T12 - Analytics - Execução 28-11]].
- [ ] **Plano de updates semanal + admin abuse** (#11). Natal chegando: um update com tema de fim de ano (Tap #04).










## T07 — execução
- Prompt mestre consolidado: [[T07 - Prompt Mestre Claude]].


## T09 — Pets
- Pesquisa de odds, análise dos vídeos e proposta do sistema: [[T09 - Pets - Evidências e Probabilidades]].
- Prompt de implementação para Claude: [[T09 - Prompt Mestre Claude]].
## T12 — Analytics
- Prompt: [[T12 - Prompt Mestre Claude]] · pesquisa: [[T12 - Analytics e funil - Pesquisa]] · execução: [[T12 - Analytics - Execução 28-11]] · guia dos funis: [[Funil de Progresso - Guia de leitura e conserto]].
## T08 — Abismo
- Prompt: [[T08 - Prompt Mestre Abismo]] · pesquisa: [[T08 - Abismo - Pesquisa]] · execução: [[T08 - Abismo - Execução 28-11]].
