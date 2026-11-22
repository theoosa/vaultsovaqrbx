---
tipo: tasks
projeto: Justice League Evolution
responsavel: Pedro
papel: interface, mapa, modelos, arte
atualizado_em: 2026-11-22
tags: [roblox, justice-league-evolution, tasks, sistema-solar/lua, orbita/p6]
orbita: lua
planeta: ["[[Planeta 6 - Métricas e Processo]]", "[[Planeta 7 - Produção - Arte e Técnica]]"]
---

# Quadro de execução — Pedro

Hub: [[Projeto - Justice League Evolution]] · Design: [[Design - Core Loop e Sistemas]] ·
Contrato: [[Contrato de Integração - Back x Front]] · Théo: [[Tasks - Théo]] ·
Agenda: [[Cronograma - Testers 25-11 e Lançamento 26-11]]

## Como usar

- Os códigos P01–P16 são fixos e aparecem na agenda. Cada linha abaixo é um passo menor da task.
- Marque [x] e data; feche a task só quando a conferência final passar.
- Use nomes/pastas do contrato. Se faltar um nome, registre em P01.2/T01.1 antes de inventar outro.
- Théo cria prompts e fichas (T17); Pedro gera, modela, ajusta e confere os assets.
- Todas as entregas continuam no lançamento; a divisão abaixo só torna o trabalho compreensível.

## Mapa rápido

| Quando | Código | Resultado | Depende de |
|---|---|---|---|
| Dom 22 | P01 | Guia visual e contrato conferidos | — |
| Seg 23 | P02–P04 | Lobby/pista de Gotham e UI base | P01; T01 |
| Ter 24 | P05–P08 | Modelos, inimigos, telas e Abismo | T17; T01; P02/P03 |
| Qua 25 manhã | P09–P12 | Metrópolis, pets, telas de retorno e playtest | T05–T12 |
| Qua 25 | P15–P16 | Visual do sistema inovador e pacote de assets integrado | T16; T17 |
| Qui 26 | P13–P14 | Página, correções e revisão visual | P12–P16; T13–T14 |

## Domingo 22/11

### P01 · Guia visual e encaixe com o contrato

1. [ ] P01.1 — Guia visual: paleta, formas, materiais, escalas, fontes e ícones.
2. [ ] P01.2 — Ler nomes de atributos/pastas/partes/modelos/telas no contrato; listar lacunas para T01.1, sem criar nomes paralelos.
3. [ ] P01.3 — Definir contraste visual Gotham noturna × Metrópolis clara mantendo identidade comum da DC.
4. [ ] P01.4 — Confirmar legibilidade de texto/controles em celular.
5. [ ] P01.5 — Assim que T17 entregar o prompt piloto, gerar um modelo de prova e ajustar o guia/prompt antes de fazer lote.

**Pronto quando:** guia visual utilizável existe e o modelo piloto segue o estilo e o contrato.

## Segunda 23/11

### P02 · Lobby de Gotham

1. [ ] P02.1 — Bloco navegável com spawn, caminho principal, treino, lojas e portais.
2. [ ] P02.2 — Visual noturno: becos, telhados, docas e Asilo Arkham ao fundo.
3. [ ] P02.3 — Sete estações Estacao01..07, com Zona e atributos Mult/RebirthMin.
4. [ ] P02.4 — Pontos nomeados para loja de heróis, loja de pets, ranking, portal de Metrópolis fechado e portal do Abismo.
5. [ ] P02.5 — Testar spawn e acesso a cada interação sem ponto bloqueado/inacessível.

**Pronto quando:** lobby navegável, sete estações e todos os pontos de interação existem com nomes do contrato.

### P03 · Pista de Gotham — etapas 1–15

1. [ ] P03.1 — Template: muro opaco com número/Força recomendada, Entrada, arena, spawns S1..S4 e PadVitorias.
2. [ ] P03.2 — Completar Etapa01 como referência visual e de espaço.
3. [ ] P03.3 — Replicar Etapa02..Etapa15 mantendo hierarquia e nomes.
4. [ ] P03.4 — Arenas de chefe em Etapas05/10/15 e SpawnChefe apenas nelas.
5. [ ] P03.5 — Espaço de luta permite ler inimigos, chefe e barra sem obstruções.
6. [ ] P03.6 — Conferir nomes e posição de cada muro, entrada, spawn e pad contra contrato.

**Pronto quando:** as 15 etapas existem, as três arenas de chefe estão prontas e o mapa usa os nomes corretos.

### P04 · HUD, notificações e barra de chefe

1. [ ] P04.1 — HUD: Força, Vitórias, Rebirths e Mult sempre visíveis.
2. [ ] P04.2 — Notificações: reservar estados de sucesso, aviso e erro.
3. [ ] P04.3 — Barra de chefe: nome, vida atual e máxima.
4. [ ] P04.4 — Ligar aos atributos/eventos do contrato; usar dados falsos identificados enquanto backend não existir.
5. [ ] P04.5 — Conferir toque, hover, texto longo, números grandes e resolução mobile.

**Pronto quando:** HUD, toasts e barra atualizam com dados de teste e cabem em celular.

## Terça 24/11

### P05 · Modelos dos 24 personagens

**Regra comum:** seguir prompt T17 e arte oficial da versão listada; rig R15, escala coerente, nome/ID igual ao Config e sem personagem duplicado no mesmo mundo.

#### Gotham — 12 modelos

1. [ ] P05.01 — Robin (Damian Wayne)
2. [ ] P05.02 — Batgirl (Barbara Gordon)
3. [ ] P05.03 — Nightwing (Dick Grayson)
4. [ ] P05.04 — Batwoman (Kate Kane)
5. [ ] P05.05 — Red Hood (Jason Todd)
6. [ ] P05.06 — Catwoman (Selina Kyle)
7. [ ] P05.07 — Harley Quinn, versão anti-heroína
8. [ ] P05.08 — Green Arrow, traje base
9. [ ] P05.09 — Flash (Barry Allen)
10. [ ] P05.10 — Mulher-Maravilha, traje base
11. [ ] P05.11 — Superman, traje clássico
12. [ ] P05.12 — Batman (Bruce Wayne), traje clássico

#### Metrópolis — 12 modelos

13. [ ] P05.13 — Supergirl (Kara Zor-El)
14. [ ] P05.14 — Shazam (Billy Batson)
15. [ ] P05.15 — Lanterna Verde (Hal Jordan)
16. [ ] P05.16 — Aquaman (Arthur Curry)
17. [ ] P05.17 — Cyborg (Victor Stone)
18. [ ] P05.18 — Martian Manhunter (J’onn J’onzz)
19. [ ] P05.19 — Canário Negro (Dinah Lance)
20. [ ] P05.20 — Green Arrow, armadura Dawn of DC
21. [ ] P05.21 — Wally West na Cadeira de Mobius
22. [ ] P05.22 — Mulher-Maravilha, armadura da Águia Dourada
23. [ ] P05.23 — Superman, traje preto de regeneração
24. [ ] P05.24 — Batman: The Darkest Knight
   - Exceção jogável aprovada por Théo. Suavizar terror explícito; sem sangue/gore.
25. [ ] P05.25 — Pacote conferido
   - Conferir modelo/ID, rig, escala e PrimaryPart/RootPart.
   - Conferir os cinco visuais evoluídos do Mundo 2; cada personagem aparece uma vez por mundo.

**Pronto quando:** 24 modelos entram no jogo usando os IDs do Config e sem erros de rig.

### P06 · Inimigos e chefes

1. [ ] P06.1 — Gotham: rig base de capanga e variações de gangue.
2. [ ] P06.2 — Gotham: Pinguim.
3. [ ] P06.3 — Gotham: Charada.
4. [ ] P06.4 — Gotham: Coringa.
5. [ ] P06.5 — Metrópolis: capanga LexCorp.
6. [ ] P06.6 — Metrópolis: robô.
7. [ ] P06.7 — Metrópolis: alienígena.
8. [ ] P06.8 — Metrópolis: Lex Luthor com armadura.
9. [ ] P06.9 — Metrópolis: Metallo.
10. [ ] P06.10 — Metrópolis: Brainiac.
11. [ ] P06.11 — Conferir Humanoid, HumanoidRootPart, escala e nomes de Config.
12. [ ] P06.12 — Conferir que o Abismo pode reusar esses mesmos modelos sem cópias.

**Pronto quando:** inimigos comuns e seis chefes estão compatíveis com o spawner e com a reutilização no Abismo.

### P07 · Lojas, rebirth e abertura de ovos

1. [ ] P07.1 — Loja de heróis: próximo da sequência em destaque, custo, multiplicador, comprar/equipar.
2. [ ] P07.2 — Loja de pets: ovos, custo, raridade/chances, pets possuídos/equipados.
3. [ ] P07.3 — Rebirth: requisito, situação atual e visual antes → depois.
4. [ ] P07.4 — Ovo: animação tremer → rachar → revelar; UI mostra o resultado que o servidor enviar, sem sortear localmente.
5. [ ] P07.5 — Estados de loading, falta de Vitórias, bloqueado, equipado, sucesso e erro.
6. [ ] P07.6 — Testar cada estado com dados falsos e nomes do contrato.

**Pronto quando:** quatro fluxos de UI estão navegáveis e respondem aos estados previstos.

### P08 · Mapa e UI do Abismo

1. [ ] P08.1 — Portal visual identifica modo cooperativo opcional.
2. [ ] P08.2 — Criar layout dos andares/câmaras com espaço para waves e inimigos reciclados.
3. [ ] P08.3 — Criar arenas de chefe sem obstruir ataques/barra.
4. [ ] P08.4 — UI de party: criar, convidar, entrar, sair e ver membros.
5. [ ] P08.5 — UI de fila/entrada e espera de grupo.
6. [ ] P08.6 — Tela durante a câmara: cronômetro, andar, modificador e estado do grupo.
7. [ ] P08.7 — Resultado: tempo, estrelas, Vitórias/moeda e seguir/sair.
8. [ ] P08.8 — Ranking semanal e loja de moeda.
9. [ ] P08.9 — Testar PC/celular e revisar sobreposição de controles.

**Pronto quando:** mapa e telas cobrem grupo, fila, câmara, resultado, ranking e loja.

## Quarta 25/11 — manhã e testers

### P09 · Metrópolis — lobby e etapas 16–30

1. [ ] P09.1 — Lobby navegável com spawn, caminho, estações e portais do contrato.
2. [ ] P09.2 — Visual claro/moderno com arranha-céus, avenidas, LexCorp e tecnologia alienígena.
3. [ ] P09.3 — Estações com atributos/multiplicadores do Mundo 2.
4. [ ] P09.4 — Etapa16..Etapa30 com muro, Força recomendada, entrada, spawns e pad.
5. [ ] P09.5 — Arenas de chefe 20/25/30 para Lex, Metallo e Brainiac, sem waves.
6. [ ] P09.6 — Conferir circulação e todos os nomes de partes/Models.

**Pronto quando:** Metrópolis é navegável e suas 15 etapas seguem o contrato e o balanceamento.

### P10 · Pets — dez modelos, cinco por mundo

1. [ ] P10.1 — Fechar uma lista de dez espécies reconhecíveis: cinco por mundo; enviar nomes a Théo para fichas T17.4.
2. [ ] P10.2 — Modelar pets Gotham 1–5.
3. [ ] P10.3 — Modelar pets Metrópolis 1–5.
4. [ ] P10.4 — Ajustar escala pequena e PrimaryPart.
5. [ ] P10.5 — Conferir IDs/nome do Config e pasta Pets.
6. [ ] P10.6 — Ver cada pet na animação de revelação do ovo.

**Pronto quando:** dez modelos estão nomeados, organizados e legíveis na tela do ovo.

### P11 · Presentes, códigos, diária e Robux

1. [ ] P11.1 — Presentes: mostrar recompensa atual e contador do próximo marco.
2. [ ] P11.2 — Códigos: campo, botão, sucesso, inválido e já usado.
3. [ ] P11.3 — Diária: sete dias, item de hoje, coletado e indisponível.
4. [ ] P11.4 — Loja Robux: passes/produtos do Design; mostrar preço/estado retornado pelo catálogo.
5. [ ] P11.5 — Conferir celular sem cobrir HUD/combate.

**Pronto quando:** quatro telas cobrem sucesso/erro/indisponível em desktop e celular.

### P12 · Playtest visual com Théo

1. [ ] P12.1 — Revisar Gotham do spawn ao chefe da Etapa15.
2. [ ] P12.2 — Revisar Metrópolis etapas16–30 e chefes.
3. [ ] P12.3 — Equipar e revisar os 24 modelos; focar Wally/cadeira, asas douradas, Arrow blindado, Superman preto e Darkest Knight.
4. [ ] P12.4 — Revisar HUD, lojas, ovo, rebirth, presentes, códigos, diária, Robux e Abismo.
5. [ ] P12.5 — Rodar em celular e corrigir falhas visuais reproduzíveis.

**Pronto quando:** cada falha visual tem reprodução/correção registrada e nenhuma esconde informação/controle.

### P15 · Interface/visual do sistema inovador

1. [ ] P15.1 — Ler brief aprovado T16.1/T16.2.
2. [ ] P15.2 — Produzir apenas os mapas/modelos/telas/efeitos exigidos pelo brief.
3. [ ] P15.3 — Usar nomes do contrato e entregar ao Théo.
4. [ ] P15.4 — Integrar e testar no fluxo real.

**Pronto quando:** parte visual está conectada e utilizável no jogo.

### P16 · Conferência integrada dos assets

1. [ ] P16.1 — Conferir os 24 modelos de personagens contra a lista do Design e Config.
2. [ ] P16.2 — Conferir os dez pets e todos os modelos comuns/chefes.
3. [ ] P16.3 — Conferir nomes, pastas e PrimaryParts do contrato.
4. [ ] P16.4 — Confirmar que Abismo reutiliza modelos existentes.
5. [ ] P16.5 — Enviar lista de faltas/alterações para Théo antes do build de testers.

**Pronto quando:** todo asset previsto existe no caminho certo ou tem defeito específico registrado para correção.

## Quinta 26/11 — lançamento

### P13 · Página do jogo

1. [ ] P13.1 — Preparar nome, descrição e metadados com a fantasia aprovada.
2. [ ] P13.2 — Criar ícone que leia em tamanho pequeno.
3. [ ] P13.3 — Criar dez thumbnails com herói reconhecível e ação/número.
4. [ ] P13.4 — Montar vídeo que mostre treino, muro, luta, Vitórias, personagem e evolução.
5. [ ] P13.5 — Conferir página em desktop e celular.

**Pronto quando:** título, descrição, ícone, dez thumbnails e vídeo estão anexados à página.

### P14 · Correções dos testers e revisão visual

1. [ ] P14.1 — Agrupar feedback por mundo/personagem/tela/Abismo.
2. [ ] P14.2 — Corrigir defeitos visuais reportados.
3. [ ] P14.3 — Revisar modelos/animações afetados após a correção.
4. [ ] P14.4 — Conferir que nomes do contrato não mudaram.
5. [ ] P14.5 — Registrar cada item como corrigido ou com reprodução e diagnóstico.

**Pronto quando:** nenhum defeito visual bloqueador fica sem correção ou diagnóstico para Théo.
