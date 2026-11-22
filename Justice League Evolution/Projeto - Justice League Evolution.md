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
| [[Contrato de Integração - Back x Front]] | Nomes de atributos, remotes, pastas do mapa e telas, para os dois trabalharem em paralelo |
| [[Tasks - Théo]] | Back-end, mecânicas, animação, prompts, sistema inovador |
| [[Tasks - Pedro]] | Interface, mapa, modelos de personagem |
| [[Cronograma - Testers 25-11 e Lançamento 26-11]] | Dia a dia, pontos de corte de escopo, riscos, plano de updates |
| [[11 - YouTube - Gênero +1 Evolution (Venom, Avengers, Slayer)]] | Estudo dos jogos de referência: loop, ganchos, monetização, mercado |

## ✅ Decidido (pelo Théo, 22/11)
- Nome: **Justice League Evolution**, com licença da DC.
- **2 mundos** no lançamento, **15 etapas** cada.
- Treino em **mini estações** liberadas por **rebirth**. O treino dá **Força**.
- Cada etapa começa num **muro opaco com o número e a Força recomendada**. Dentro: **4 inimigos em 2 waves**.
  **Chefes sozinhos nas etapas 5, 10 e 15.**
- **Vitórias: só vale a maior etapa** (não acumulam entre as etapas).
- **Rebirth:** zera a Força, multiplicador de treino, libera estações e o Mundo 2.
- **Personagens da DC** comprados com vitórias, com **multiplicador de Força**. **Pets** comprados com vitórias.
- **Testers na quarta 25/11, lançamento na quinta 26/11.** Divisão 50/50: Théo no back, Pedro no front.

## 💡 Propostas do Claude (não aprovadas)
Tudo que está marcado com 💡 no [[Design - Core Loop e Sistemas]]: o pad "pegar agora ou arriscar", as fórmulas de
balanceamento, a compra de heróis em sequência, os ganchos de retenção, os passes e produtos, e as três ideias de
sistema inovador.

## ❓ Perguntas em aberto (para o Théo)
1. **4 inimigos no total (2 + 2) ou 4 por wave?**
2. **Morrer numa etapa** perde a recompensa da corrida ou entrega a última etapa limpa?
3. **Etapas por jogador ou compartilhadas** com o servidor todo?
4. **Quais heróis, vilões e pets o contrato libera**, e a DC precisa aprovar os assets, a thumbnail e a página antes
   de publicar? Há limite para gacha ou venda por Robux?
5. **Temas dos mundos** (ex.: Metrópolis e Gotham)?
6. **Qual é o sistema inovador?** (prazo: segunda 23/11)
7. **Nome no Roblox:** "+1 Justice League Evolution" para entrar na busca do gênero, ou só "Justice League Evolution"?
8. **Faixa etária** (o gênero é 9+; a DC pode exigir outra).

## 🎯 Checklist do vault aplicado ao projeto
- [ ] **Fantasia no nome e na thumbnail** (Tap #01): herói da DC + número subindo. A licença é o diferencial que nenhum
  dos 20+ concorrentes do gênero tem (#11, Tap #04).
- [ ] **1ª vitória em < 60 s** e escada 60 s → 5 min → 30 min → D1 (Jay #07).
- [ ] **Sempre um presente a minutos de distância** (tempo de jogo, diária, códigos) (#11).
- [ ] **Suspense** no muro (recomendado vs. sua Força), no pad "pegar ou arriscar" e na abertura de ovo (Tap #02).
- [ ] **Game feel:** números de dano, hit-stop, pitch subindo no combo, teste sem som (Tap #02, #05).
- [ ] **Produtos baratos e recompráveis + starter pack de 72 h** (Tap #02).
- [ ] **Vídeo de gameplay na página + 10 thumbs testadas com ads**, objetivo "Plays" (Tap #01, skum #08).
- [ ] **Funil no AnalyticsService** (Jaymeal #09).
- [ ] **Plano de updates semanal + admin abuse** (#11). Natal chegando: um update com tema de fim de ano (Tap #04).
