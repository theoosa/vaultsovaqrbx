---
tipo: cronograma
projeto: Justice League Evolution
atualizado_em: 2026-11-22
tags: [roblox, justice-league-evolution, cronograma, lancamento, sistema-solar/lua, orbita/p5]
orbita: lua
planeta: ["[[Planeta 5 - Marketing e Lançamento]]", "[[Planeta 6 - Métricas e Processo]]"]
---

# Roteiro de execução — testers 25/11 e lançamento 26/11

Hub: [[Projeto - Justice League Evolution]] · Design: [[Design - Core Loop e Sistemas]] ·
Quadro Théo: [[Tasks - Théo]] · Quadro Pedro: [[Tasks - Pedro]] ·
Contrato: [[Contrato de Integração - Back x Front]]

## Como ler

- Os códigos Txx e Pxx identificam tasks grandes; os passos pequenos ficam nos quadros dos responsáveis.
- T = Théo: back-end, mecânicas, animação, prompts e sistema inovador.
- P = Pedro: interface, mapa, modelos e arte.
- A divisão segue as forças combinadas: Théo escreve prompts e sistemas; Pedro produz UI/mapas/modelos.
- Todos os entregáveis permanecem no escopo de lançamento.

## Agenda diária

| Data | Théo | Pedro | Marco conjunto |
|---|---|---|---|
| **Dom 22** | T01 base/Config/save e lacunas do contrato; iniciar T17 prompts de personagens/inimigos | P01 guia visual, ler contrato e validar o estilo com um asset piloto | Pastas, IDs, nomes e guia visual alinhados |
| **Seg 23** | T02 treino · T03 rebirth · T04 combate · T16.1–T16.2 definir e documentar o sistema inovador | P02 lobby de Gotham · P03 etapas 1–15 · P04 HUD/notificações/barra de chefe | Entrar → treinar → ganhar Força → lutar; Gotham tem bloco integrado |
| **Ter 24** | T05 etapas/Vitórias · T06 animações · T07 heróis · T08 Abismo · concluir T17 prompts de heróis e inimigos · T16.3 implementar | P05 24 personagens · P06 inimigos/chefes · P07 lojas/ovo/rebirth · P08 mapa/UI do Abismo | Gotham jogável até o chefe da etapa 15; modelos plugam nos IDs do Config |
| **Qua 25 — manhã** | T09 pets · T10 recompensas · T11 monetização · T12 analytics · T16.4 integrar/testar · T17.4 prompts dos pets após P10.1 | P09 Metrópolis · P10 dez pets (P10.1 define espécies; Théo escreve prompts; Pedro modela) · P11 telas de retorno/Robux · P15 visual do sistema inovador · P16 conferência integrada de assets | Dois mundos, Abismo, sistema inovador e telas no mesmo build |
| **Qua 25 — tarde** | T13 preparar build e acompanhar testers | P12 playtest visual com Théo | Testers jogam o fluxo; cada defeito fica reproduzível |
| **Qua 25 — noite** | Começar T14 pelos defeitos de save, combate e progresso | P14 corrigir visual/layout | Lista de defeitos com dono e estado |
| **Qui 26** | Fechar T14 · T15 admin abuse · publicar | P13 página do jogo · fechar P14 e revisão final | Build testado, página pronta, evento ensaiado e lançamento |

## Passagens entre as partes

1. **Contrato:** T01.1 fecha os nomes/payloads ausentes e atualiza o contrato. P01.2 lê a atualização antes de criar nomes.
2. **Lobby e primeira etapa:** Pedro entrega primeiro spawn, uma estação, Etapa01 e HUD de teste; Théo integra sem esperar o mapa inteiro.
3. **Modelos:** T17 entrega prompts/fichas por lote; Pedro gera/modela e entrega pelo ID do Config; Théo valida o rig real.
4. **Sistema inovador:** Théo fecha brief e fronteira em T16.1/T16.2; Pedro só executa P15 com esse brief.
5. **Pet names:** Pedro lista dez espécies em P10.1; Théo escreve prompts T17.4; Pedro produz P10.2/P10.3.
6. **Tester build:** P16 confere nomes, pastas e modelos; T13 verifica os sistemas integrados.
7. **Defeitos:** cada registro contém passo, esperado, observado, dispositivo, responsável e estado.
8. **Publicação:** não publicar um build diferente do testado; depois de publicar, conferir um servidor real.

## Marcos verificáveis

- **Segunda 23 à noite:** treino, rebirth e combate básicos funcionam com dados do servidor; lobby e Etapa01 abrem com nomes do contrato.
- **Terça 24 à noite:** Gotham funciona do spawn ao pad/boss; personagens, chefes e Abismo conectados; T16 definido e em implementação.
- **Quarta 25 antes dos testers:** Metrópolis 16–30, dez pets, Abismo, sistema inovador, recompensas e analytics no build; fluxo completo testado internamente.
- **Quarta 25 após testers:** defeitos registrados e com responsável; correções sem apagar conteúdo.
- **Quinta 26:** build testado publicado; página ao vivo e sessão confirmada; admin abuse ensaiado e executado.

## Tarefas que destravam outras

- **T01.1** precisa fechar os pontos de integração em aberto antes de código/UI conectados.
- **P01.5** prova o estilo; então **T17** pode gerar lotes de prompts.
- **T16.1/T16.2** são pré-requisito de **P15**.
- **P10.1 → T17.4 → P10.2/P10.3** é a sequência para os dez pets.
- **P16 + T13** são o portão do build de testers; ambos conferem a integração de suas áreas.

## Sem cortes

Théo confirmou que o prazo é curto, mas o escopo completo será entregue. A agenda organiza ordem, dependências e handoffs; não transforma entregáveis em opcionais.

## Depois do lançamento

- **Update 1 (~1 semana):** novo ciclo do Abismo, modificador e novidades.
- **Update 2 (~2 semanas):** Mundo 3 e admin abuse.
- Medir diariamente PTR, sessão média, D1, conversão e funil de analytics.
