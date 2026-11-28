---
tipo: processo
orbita: lua
planeta: ["[[Planeta 6 - Métricas e Processo]]"]
tags: [sistema-solar/lua, orbita/p6]
---

# Processo padrão: "Claude, veja este vídeo"

Sempre que o Théo pedir para ver um vídeo:

1. **Transcrever:** abrir o vídeo no navegador e ler a transcrição completa (painel "Mostrar transcrição" do YouTube), com capítulos e timestamps.
2. **Analisar:** separar a tese central, os números/casos reais e os conselhos acionáveis. Marcar o que é opinião do autor.
3. **Guardar:** criar uma nota `NN - Canal - Título curto.md` nesta pasta, com frontmatter (canal, url, duração, data, tags), notas por capítulo com timestamps, insights acionáveis e links relacionados.
4. **Consolidar:** atualizar [[00 - Conhecimento Consolidado]] com o que é novo, citando a fonte, e a seção de aplicação no jogo atual da SOVAQ Studios.
5. **Indexar:** adicionar o link da nota em [[Vídeos Úteis]].

**TikTok:** não tem painel de transcrição. Abrir o link no navegador, ler o JSON `#__UNIVERSAL_DATA_FOR_REHYDRATION__`
(`webapp.video-detail` → `itemStruct.video.subtitleInfos`) e baixar a legenda WebVTT (preferir `Source` ASR; MT é
tradução automática). Sem legenda (vídeo só com música, ou carrossel de fotos): pausar em vários tempos e ler o texto da
tela pelos frames. Clipes curtos do mesmo criador viram **uma nota por criador**, com o link de cada dica.

**No grafo (desde 2026-11-21, [[Sistema Solar Roblox]]):** a nota nova continua nesta pasta, com `orbita: cometa`,
a tag `sistema-solar/cometa` e `planeta:` no frontmatter. Ela vira lua (`orbita: lua`, tag `sistema-solar/lua`) quando
outra fonte confirma ou quando traz números e casos reais. No passo 5, adicionar também o link no hub do planeta.

Fila de vídeos: colar os links na nota [[Vídeos Úteis]].

## Auditoria de cobertura de vídeos

Antes de declarar um estudo de vídeo completo, conferir a fonte primária se houver transcrição/legenda, abrir o original, registrar duração e limitações, separar observação de opinião, e atualizar [[Auditoria de fontes dos Vídeos Úteis - 2026-11-28]]. Notas já existentes ajudam a estudar o corpus, mas não significam que todos os originais ou todos os frames foram revistos nesta sessão. “Todos os links possíveis” é uma afirmação impossível: dizer o conjunto concreto que o índice registra e o que foi efetivamente aberto.
