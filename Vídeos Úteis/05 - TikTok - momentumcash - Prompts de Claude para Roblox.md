---
tipo: estudo-de-video
canal: "@momentumcash (TikTok)"
formato: 20 clipes curtos (8–26 s), todos no formato "Tell your Claude agent to..."
estudado_em: 2026-11-21
fonte_transcricao: legendas automáticas do TikTok (eng-US, tradução automática)
tags: [roblox, claude, workflow, sfx, game-feel, ux, loja, thumbnails, marketing, performance, ideias, sistema-solar/cometa, orbita/p3]
orbita: cometa
planeta: ["[[Planeta 3 - Game Feel]]", "[[Planeta 7 - Produção - Arte e Técnica]]", "[[Planeta 5 - Marketing e Lançamento]]"]
---

# @momentumcash — Prompts de Claude para Roblox (20 clipes)

> **Tese geral:** cada clipe é um prompt pronto pra dar ao agente Claude. O valor está na **ideia de auditoria** por trás
> de cada prompt, não no prompt em si. É conteúdo de "isca" pro Discord dele: sem números, sem caso real. Trate como
> **checklist de auditorias**, não como prova.

## Som (game feel)
- **Pitch aleatório:** variar o pitch de todo hit, passo e pickup entre **0,92 e 1,08**, pra o mesmo som nunca tocar
  igual duas vezes e não cansar. (vt.tiktok.com/ZSpEPxJcP)
- **Auditoria de sound design:** achar sons altos demais, irritantes ou fora do estilo do jogo, gerar substitutos no
  **ElevenLabs** e depois equilibrar volume, pitch e EQ pra tudo soar como o mesmo jogo. (ZSpEPyQ4E)
  - ⚠️ Conflita em parte com o Tap (#02), que diz que IA não resolve SFX. Síntese: IA pode **gerar candidatos**, mas
    a curadoria e o balanceamento são à mão.

## Feedback visual
- **Teste da criança de 8 anos sem som:** simular uma criança jogando **com o som desligado** e listar os eventos que
  ela não percebe. Cada um precisa de feedback visual. (ZSpEP39rb)
- **Toda ação precisa de resposta:** achar compras, upgrades e tarefas completas sem feedback visual claro. (ZSpEPofm1)

## Identidade visual / "cara de IA"
- **Teste do jogador de 16 anos cético:** simular um adolescente que acha que todo jogo é feito por IA e apontar o que
  entrega isso: UI genérica, estilos de arte inconsistentes, modelos 3D que não combinam com a estética. Corrigir os
  piores até o jogo parecer **intencional, com identidade própria**. (ZSpEP3DGR)

## Loja e UI de monetização
- **Lição do cardápio de fast food:** hierarquia visual, posicionamento de produto e escolhas simples. Auditar a loja
  atrás de layouts confusos, escolhas demais e itens difíceis de comparar. O jogador tem que entender **o que o item
  faz, quanto custa e por que ele quer**. (ZSpE5JbXY)
- Mesma ideia com **lojas de jogos mobile de sucesso**: o valor de cada produto tem que ser entendido na hora.
  (ZSpE5Bjq2)
- **Debate de 3 agentes** sobre monetização, estudando *Blox Fruits*, *Steal a Brainrot* e *Dress to Impress*, saindo
  com **3 features concretas** pra construir. (ZSpEPGRvq)

## Thumbnails e marketing
- **Psicologia de thumbnail do MrBeast:** estudar os 20 thumbnails mais vistos dele (lacuna de curiosidade, contraste
  visual, reação facial) e cruzar com os top jogos do gênero. Gerar 5 conceitos, rankear por clicabilidade e produzir
  os 3 melhores. (ZSpE5NFr2)
- Variante: estudar os **top 20 jogos do gênero**, entender por que as thumbs convertem e gerar 3 originais no ChatGPT.
  (ZSpE5LHg5)
- **Marketing orgânico "que jogo é esse?":** vídeos virais que **escondem o nome do jogo** pra lotar os comentários de
  "qual jogo é esse?". Recriar formatos virais com **um personagem reconhecível do seu jogo**, testar hooks e dobrar a
  aposta no que gera mais comentários. (ZSpEPga9w)

## Ideias e tendências
- **Sequestrar tendências antes de estourarem:** pesquisar TikToks em alta, jogos indie da Steam e memes que **ainda
  não têm um jogo popular no Roblox**, transformar em algo construível em **48 h** e rankear por busca, demanda,
  concorrência e facilidade. (ZSpEPWgC3)
- **Empregos incomuns:** pesquisar 15 profissões reais, achar a tarefa mais estressante, engraçada ou satisfatória de
  cada uma e virar 5 conceitos multiplayer. (ZSpEPCdsd)
- **Estudar vídeos do YouTube em escala:** achar repos no GitHub pra transcrever vídeos, estudar os top 20 sobre dev
  Roblox, retenção, loops, UI, monetização e diversão, e aplicar no jogo. (ZSpE5NL6y) → é exatamente o que este vault faz.

## Pipeline de arte com IA
- **Blueprint antes do modelo 3D:** dar 3 referências (hero shot, vista explodida, turnaround 360°), documentar
  dimensões exatas, contagem de peças, cores, materiais e partes móveis, e **construir a partir do blueprint, não das
  imagens**. (ZSpEP5ydL) — o mesmo conselho aparece no @oddblockstudios, ver [[10 - TikTok - Vários - UI, 3D, animação e live ops]].
- **Crítico de animação:** gerar animações no Blender, um agente crítico revisa **quadro a quadro** (movimento duro,
  pose estranha, timing ruim, transição artificial), o Claude corrige keyframes e curvas, e repete até passar.
  (ZSpEPGXrX)

## Performance
- **Checklist pra celular fraco:** FPS, memória, efeitos e UI **durante gameplay real**, priorizando os piores. (ZSpE5dR5K)
- **Top 10 modelos mais pesados** e como otimizar sem mudar a aparência. (ZSpE5koB6)

## Processo do próprio agente
- **Logs → regras:** toda semana, ler os logs de cada run, achar cada vez que o agente quebrou um script ou foi corrigido
  e transformar em **uma regra de uma linha** no CLAUDE.md. (ZSpEPQ3tX)

## Insights acionáveis
- [ ] Pitch aleatório 0,92–1,08 em hits, passos e pickups.
- [ ] Teste "sem som": todo evento importante precisa de feedback visual.
- [ ] Teste "isso é IA?": UI, arte e modelos com um estilo coerente só.
- [ ] Loja: cada item mostra o que faz, o preço e o motivo, sem excesso de escolha.
- [ ] Performance testada em celular fraco durante combate real.
- [ ] Blueprint numérico antes de cada modelo; crítico quadro a quadro nas animações.
- [ ] Vídeos orgânicos com personagem reconhecível + hook de curiosidade.

## Relacionados
- [[00 - Conhecimento Consolidado]]
- [[02 - Tap - Psicologia Nintendo aplicada ao Roblox]] (feedback, SFX)
- [[06 - TikTok - lihfolk - Modelos com IA e thumbnails de alto CTR]]
