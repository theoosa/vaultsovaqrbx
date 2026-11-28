---
tipo: execucao
projeto: Justice League Evolution
atualizado_em: 2026-11-28
tags: [roblox, justice-league-evolution, idioma, ingles, localizacao]
---

# Jogo em inglês como língua original (28/11/2026)

> [!info] Pedido do Théo
> Tudo o que o jogador vê em inglês (UI, mensagens, heróis, chefes, inimigos, auras, mapa), pronto para a tradução automática do Roblox.
> Feito no Studio, testado no Play e **salvo no Team Create (versão 81, 28/11), não publicado**.

## O que mudou
- **Só o texto visível.** Os nomes internos continuam em português: remotes, atributos (`Vitorias`, `Forca`, `EtapaMax`…), pastas, IDs e as chaves do perfil. Assim o save e o contrato com o Pedro não mudam.
- **Vocabulário:** Força → **Power** · Vitórias → **Wins** · Etapa → **Stage** · Chefe → **Boss** · Mundo → **World** · Estação → **Station** · Ovo → **Egg** · Presentes → **Gifts** · Códigos → **Codes** · Loja → **Shop** · Resgatar → **Redeem/Claim**.
- **Config:**
  - Metrópolis → **Metropolis**.
  - Chefes: **Penguin, Riddler, Joker, Lex Luthor (Armor)**, Metallo, Brainiac.
  - Heróis com os nomes canônicos em inglês: Green Lantern (Hal Jordan), Martian Manhunter (J'onn J'onzz), Black Canary (Dinah Lance), Superman (Classic / Black Recovery Suit), Batman (Classic), Green Arrow (Dawn of DC Armor), Wally West (Mobius Chair), Wonder Woman (Golden Eagle Armor).
  - Raridades: Common → Secret.
  - Ovos: "Gotham Basic/Premium/Robux/Robux 3x Egg".
  - Pets: "Rare Pet (Gotham Basic Egg)".
  - Rankings: "Strongest" e "Most Wins".
- **Auras:** Oracle's Signal, Scarlet Flame, Feline Shadow, Emerald Gale, Lasso of Truth, Dark Knight, Shazam's Lightning, Atlantean Tide, Martian Mind, Dawn Arrow, Golden Eagle Wings, Endless Night.
- **Inimigos comuns:** "Gotham Thug" (Mundo 1) e "LexCorp Robot" (Mundo 2). O nome só serve para uma UI futura; hoje os inimigos mostram só a barra de vida.
- **Números no padrão inglês:** milhar com vírgula (1,000) e decimal com ponto (×1.5).
- **Scripts do servidor:** 10 traduzidos (heróis, galeria, pets, presentes/códigos/diária, ranking, mundos, auras, etapas, rebirth, mensagens de save).
- **Telas do Pedro (só o texto, sem layout nem lógica):** HUD, Rebirth, Heróis, Pets, Abertura de ovo, Presentes, Códigos, Mundos, Barra de chefe. Mais 209 textos fixos no StarterGui e no mapa.
- **Placas das estações:** refeitas a partir do Config. Estavam desatualizadas (1/2/4/10/20/35/50×) e agora mostram "Gotham · Station 4 / 3.5× · 5 rebirths".
- As mensagens de log (`warn`) e os comentários continuam em português: o jogador não vê.

## Testado no Play (DataStore simulado)
- Varredura de todo texto do PlayerGui (todas as telas abertas uma a uma), do mapa, dos prompts e dos humanoides: **nenhum português encontrado**.
- Mensagens conferidas: compra de herói, herói fora de ordem, nova aura, rebirth sem Força, Metrópolis bloqueada, ovo, código inválido e válido, diária bloqueada, presente não pronto, aura bloqueada.
- Sem erros no console.

## Tradução automática do Roblox
- Do lado do código: todas as GUIs estão com `AutoLocalize` ligado (nenhuma desligada). Os textos ficam em TextLabel/TextButton, que a captura automática do Roblox lê.
- **Falta no Creator Dashboard (Théo):** Localization → definir o **idioma de origem = English**, ligar a **captura automática de texto** e a **tradução automática** para os idiomas desejados (ex.: Português).
- Frases com números ("You need 60 Power for Rebirth 1") entram como várias entradas na tabela de tradução. Funciona, mas gera mais linhas. Se ficar grande, dá para passar essas mensagens para `LocalizationService` com parâmetros.
- O título, a descrição e as thumbnails da página são do Pedro (P13); conferir se estão em inglês.
