---
tipo: prompt-mestre
projeto: Justice League Evolution
tarefa: T08
atualizado_em: 2026-11-28
status: pronto-para-execucao
tags: [roblox, justice-league-evolution, T08, abismo, prompt-mestre]
---

# T08 — Prompt conciso: Abismo cooperativo

## Missão

Implemente T08 no Justice League Evolution (Roblox): uma atividade de desafio co-op inspirada na estrutura do Abismo Espiral de Genshin Impact, integrada ao combate e à progressão que JLE já possui.

**Nicho:** jogadores de Roblox que gostam de evolução +1, combate direto e desafios curtos com amigos.  
**Fantasia:** ser um herói da Liga e superar, junto de outros jogadores, provas dimensionais cada vez mais difíceis.  
**Promessa:** entrar pelo portal, entender o objetivo em segundos, lutar com o próprio herói e sair com um resultado claro de domínio/progresso.

O diferencial é a fantasia de super-herói em coop, não a quantidade de sistemas. Cada jogador controla **um único personagem**; um grupo pode ter vários jogadores, cada qual com seu próprio boneco. Não criar time de quatro personagens por jogador, reserva ou troca durante a câmara.

## Antes de implementar

Leia o Design, o contrato Back x Front, as tasks de T08, os handoffs e Config/save atuais; inspecione o que já existe no Studio. Consulte no vault Vídeos Úteis as notas de pesquisa e a Auditoria de fontes de 28/11, em especial Jay #03/#07 (fantasia, loop e primeiro minuto), Tap #02 (feedback), Jaymeal #09 (funil), referências +1 #11–#14 (padrões qualitativos) e Tizzy #15 (caso autorrelatado de escopo/UX). Separe fato observado, opinião de criador e hipótese. Não diga que viu um original se só leu sua nota.

Verifique também T04/T05/T03/T07/T09, P06/P08 e o estado real de CombatService, StageService, inimigos, heróis, moedas e progressão. Reutilize sistemas existentes; não duplique serviços para acelerar.

## Design a entregar

Adapte do Abismo de Genshin apenas a estrutura útil: sequência de pisos/câmaras, ondas e chefes, critérios opcionais de desempenho, modificador de ciclo, recordes, recompensas e replay. Não copie nomes, personagens, arte, mapa, áudio, código, equipes, troca de personagens nem reações elementais. Faça uma proposta pequena para o lançamento: quantidade de câmaras, desbloqueios, duração, ondas, objetivos, bônus e recompensas. **Não presuma 12 pisos** nem transforme números ainda não aprovados em decisão.

Mantenha o loop curto: **reunir grupo → iniciar → combater → receber resultado → seguir, repetir ou sair**. Mostre objetivo, ameaça, progresso e próxima ação imediatamente; evite espera, tutorial longo e cutscene que interrompa o grupo. Feedback de golpes, perigos, ondas e clear deve ser legível sem som, funcionar em celular e não cobrir telegraphs. Priorize controles e efeitos simples para mobile.

Balanceie solo e coop com dados reais do JLE. A conclusão principal deve ser viável sem Robux, pet raro, herói final ou bônus sazonal. Estrelas/recordes podem premiar otimização, sem bloquear o avanço principal. Não introduza moeda ou sistema de bênçãos sem uso claro. Verifique impactos em Força, Vitórias, rebirths, mundos, ranking e limites numéricos. Resets podem renovar ciclo e recordes sazonais; não apague clears permanentes sem decisão aprovada.

## Integração segura

- Confirme o limite de participantes em Config/Design; o registro atual sugere 1–4, mas trate como valor a verificar.
- Uma sessão isolada por grupo; servidor controla membros, inimigos, HP, ondas, tempo, vitória, estrelas e prêmios.
- Cliente envia apenas intenções/IDs validados. Salvar clear e recompensa de forma idempotente; retry, saída ou remote repetido não duplica prêmio.
- Configure câmaras, waves, requisitos, modificadores e recompensas em Config. Preserve APIs e schema existentes.
- Não publique o jogo.

## Funil e prova de pronto

Registre no padrão T12: portal/entrada → grupo pronto → início → avanço por câmara/onda → clear ou falha → resultado/recompensa → retry, próxima câmara, saída ou abandono. Use IDs técnicos mínimos; não grave dados pessoais. Diferencie abandono de derrota.

No Studio, demonstre uma sessão completa solo e outra co-op: entrada válida, combate e avanço de onda, resultado correto, progresso salvo, retry limpo, grupo isolado de outra sessão e UI utilizável em celular. Inclua evidências e marque cada critério como PASSOU, FALHOU ou NÃO TESTADO; não declare pronto o que não foi jogado.

Atualize tasks, handoff e Obsidian com decisões, arquivos alterados, fontes, evidências e débitos. Entregue a proposta de design, integração, resultados de playtest e lacunas restantes. Se economia, reset ou escopo depender de uma escolha ainda não aprovada, apresente uma proposta concreta em vez de gravar a hipótese como fato.

