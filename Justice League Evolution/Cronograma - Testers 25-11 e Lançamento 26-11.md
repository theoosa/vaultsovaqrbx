---
tipo: cronograma
projeto: Justice League Evolution
atualizado_em: 2026-11-22
tags: [roblox, justice-league-evolution, cronograma, lancamento, sistema-solar/lua, orbita/p5]
orbita: lua
planeta: ["[[Planeta 5 - Marketing e Lançamento]]", "[[Planeta 6 - Métricas e Processo]]"]
---

# Cronograma — testers quarta 25/11, lançamento quinta 26/11

Hub: [[Projeto - Justice League Evolution]] · [[Tasks - Théo]] · [[Tasks - Pedro]] · [[Contrato de Integração - Back x Front]]

A divisão é **50/50 por área e entregas**. Théo lidera back-end, mecânicas, animações, desenho do sistema inovador e prompts. Pedro lidera UI, mapas e modelos, produzindo os ativos a partir dos prompts e especificações de Théo. Ambos integram e verificam o encaixe das suas entregas.

| Dia | Théo | Pedro | Marco / dependência |
|---|---|---|---|
| **Dom 22** | T01 fundação/config/save; T17.1–T17.3 guia e prompts iniciais | P01 guia visual | Place, nomes e padrão visual definidos |
| **Seg 23** | T02 treino; T03 rebirth; T04 combate | P02 lobby; P03 etapa 1 e estrutura Gotham; P04 HUD | Treinar → ganhar Força → rebirth; Gotham começa integrada |
| **Ter 24** | T05 etapas; T06 animações; T07 heróis; T08 Abismo; T16.1–T16.2 fechar proposta e especificação | P05 heróis; P06 inimigos/chefes; P07 lojas/rebirth/ovos; P08 Abismo; P03 concluir etapas 1–15 | Gotham jogável; conteúdos do Abismo e sistema inovador especificados |
| **Qua 25 — manhã** | T09 pets; T10 recompensas/códigos; T11 monetização; T12 analytics; T16.3–T16.4 integração | P09 Metrópolis; P10 pets; P11 telas; P15 visual do sistema inovador; P16 conferir integração | T17.4 prompts de pets após P10.1; ambos os mundos, pets, Abismo e inovação integrados |
| **Qua 25 — tarde** | T13 fluxo completo, persistência, segurança e build | P12 playtest visual e corrigir bloqueadores | 🧪 Build completa entregue aos testers |
| **Qui 26** | T14 triagem/correções/publicação; T15 admin abuse | P13 página; P14 correções visuais | 🚀 Publicação e verificação da experiência pública |

## Como executar sem perder tarefas

- Os IDs Txx/Pxx apontam para checklists detalhados nos quadros. A tabela diária é sequência e marco, não substitui subtarefas nem critérios de aceite.
- T17.4 depende da lista de espécies em P10.1; combinar IDs antes de gerar os pets.
- T16 permanece no escopo de lançamento: primeiro fechar conceito e critérios (T16.1–T16.2), depois integrar sistema e visual (T16.3–T16.4/P15).
- As dependências entre back e front são resolvidas pelo [[Contrato de Integração - Back x Front]] e registradas no item correspondente; não marcar uma tarefa como concluída com placeholder ou interface desconectada.
- Sem cortes: manter todos os entregáveis dos quadros. Se surgir bloqueio, anotar responsável, impacto e próxima ação para reorganizar execução mantendo o escopo.

## Pontos de checagem

- **Segunda à noite:** treino/rebirth operantes e lobby de Gotham pronto para integração.
- **Terça à noite:** Gotham completa; Abismo e sistema inovador especificados e em implementação.
- **Quarta antes dos testers:** dois mundos, Abismo, pets, telas, analytics, monetização e sistema inovador integrados; build de teste pronta.
- **Quinta:** priorizar falhas que bloqueiem progressão, dados, compras ou entrada; publicar e conferir a versão pública.

## Riscos de integração

1. **Persistência:** verificar sair/voltar, falha de carregamento e sessão duplicada antes dos testers.
2. **Contrato:** ambas as IAs usam nomes, remotes, atributos e caminhos do [[Contrato de Integração - Back x Front]].
3. **Ativos faltantes:** Pedro registra IDs/listas e pendências em P16; Théo entrega prompts e especificações por T17.
4. **Escopo:** nenhum sistema do quadro é descartado. Se a agenda apertar, tornar visível o bloqueio e reordenar trabalho entre os dois.

## Depois do lançamento

- **Update 1 (~1 semana):** novo ciclo do Abismo com modificador e novidades.
- **Update 2 (~2 semanas):** Mundo 3 e evento ao vivo de admin abuse.
- Acompanhar diariamente PTR, sessão média, D1, conversão e eventos do funil T12.
