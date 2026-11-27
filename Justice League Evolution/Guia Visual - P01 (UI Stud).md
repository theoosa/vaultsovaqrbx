---
tipo: guia-visual
projeto: Justice League Evolution
task: P01
responsavel: Pedro
atualizado_em: 2026-11-25
status: em-andamento
tags: [roblox, justice-league-evolution, guia-visual, ui, stud, p01]
---

# Guia visual — P01 (em andamento)

Hub: [[Projeto - Justice League Evolution]] · [[Tasks - Pedro]] · [[Tasks - Théo]] (T17.1 segue este guia)

## ✅ Decidido (Pedro, 23/11)
- **Fonte:** Fredoka One (`Enum.Font.FredokaOne`) em todo o jogo. Texto branco + `UIStroke` preto com `LineJoinMode = Bevel` (preenche os buracos entre letras).
- **Materiais:** não entram no guia. Os objetos vêm prontos do Blender; o Claude só recomenda material se algum asset pedir.
- **Botões:** base = a UI **"Fuja Diabete"** do Pedro no Figma (⚠️ NÃO EDITAR esse arquivo, só consultar), somando o estilo **stud**.
- **Paleta:** ✅ **Quadrinho pop** (escolhida 25/11) — papel de gibi e cores chapadas.

## 🎨 Paleta — Quadrinho pop
| Uso | Cores |
|---|---|
| **UI base** | Creme/papel `#FFF4D6` (painéis) · Amarelo `#FCBF49` (**Força**) · Azul `#1D4ED8` (**Vitórias**) · Vermelho `#D62828` (**multiplicador, vida, perigo**) · Roxo `#7B2CBF` (**Rebirth**, raros) |
| **Gotham** | `#2B2D42` noite · `#8D99AE` concreto · `#EF8354` luz de poste · `#5E548E` roxo sombra · `#FFE66D` janelas/sinal |
| **Metrópolis** | `#A8DADC` céu · `#F1FAEE` prédios claros · `#457B9D` vidro/aço · `#E63946` vermelho Superman · `#F4A261` pôr do sol |
| **Contorno/texto** | Texto branco + contorno preto `#111111` (padrão de todos os textos) |

- Fundo do painel: ✅ **escuro `#2B2D42`** (Pedro escolheu após o teste, 25/11). Creme não é usado no painel.
- **Estilo de UI, ícones e objetos:** ⏳ classificação a partir da imagem de referência do Pedro (categorias abaixo).

## 🖼️ Referências de UI no Figma (só leitura)

### "Fuja Diabetes" (UI do Pedro — ⚠️ NÃO EDITAR) → base dos nossos botões
Botão "RETRY" com ícone de seta:
- Retângulo **arredondado** com **contorno preto grosso** em volta de tudo.
- **Degradê vertical** (rosa em cima → roxo embaixo).
- **Textura de pontinhos/losangos** tipo retícula de gibi (halftone), mais forte embaixo e sumindo em cima.
- **Faixas de brilho diagonais** (reflexo de vidro) atravessando o botão.
- **"Lábio" mais escuro embaixo** que dá volume de botão apertável.
- Texto e ícone **brancos, grossos e arredondados**, com contorno preto e sombra deslocada para baixo.

### Stud Style Shop UI (Community, grátis) → estrutura de painéis
- **Header** em bloco com textura de stud (ciano) + **botão X** vermelho no mesmo estilo de bloco ao lado.
- **Painel** escuro (azul-ardósia), com studs **só** nos blocos coloridos (header, cards, botões).
- **Cards** de oferta em cores saturadas (amarelo, magenta, laranja), cada um com textura stud, bisel claro por dentro e **faixa de sombra embaixo**.
- **Botão de preço** verde com ícone de Robux, sobreposto no canto do card.
- **Botões laterais** quadrados (engrenagem etc.) no mesmo bloco stud.
- Ícones grandes estilo adesivo — ⚠️ **não é o estilo de ícone do Pedro** (referência própria virá por imagem).

### Como juntamos as duas para o Justice League Evolution
- **Botão-base** = estrutura do "Fuja Diabetes" (arredondado, degradê, brilho diagonal, lábio escuro, contorno preto) com a **textura de stud no lugar da retícula** (✅ só studs).
- **Painéis** = estrutura da Stud Shop: header em bloco stud + X no mesmo estilo, studs só nos blocos coloridos.
- **Cores dos blocos** saem da paleta Quadrinho pop: Força amarelo, Vitórias azul, Rebirth roxo, perigo/fechar vermelho; botão de compra/confirmar fica a decidir.
- **Fundo do painel:** ✅ escuro (`#2B2D42`).

## ✅ Classificação de estilo (referências do Pedro, 25/11)
Imagens em `Referencias/`: ![[ref-ui-menu-icones.png]] ![[ref-ui-barra-nivel.png]] ![[ref-objetos-estacoes.png]] ![[ref-ui-painel-mundos.png]]

**Textura:** ✅ **só studs** (nada de retícula de gibi), como no Figma da comunidade e no vídeo.

### 1. UI — Stud-Inspired + Beveled + Cartoon Mobile Game UI (+ Rounded Display Typography)
- **Stud-Inspired / Embossed pattern:** studs em relevo como textura de todos os blocos coloridos (botões, cards, header); painel de fundo liso e escuro.
- **Beveled:** cada bloco tem borda interna mais clara em cima e mais escura embaixo + contorno escuro grosso — parece peça física.
- **Cartoon Mobile Game:** botões grandes e quadrados para dedo, cores saturadas por função, ícone **vazando para fora** do botão, rótulo sobreposto na base do botão, badges ("!", "93%") no canto.
- **Rounded Display Typography:** texto branco gordo arredondado com contorno escuro (= Fredoka One); números enormes nos contadores ao lado de um ícone.
- Padrões observados: contador = ícone grande + número gigante sem caixa; barra de progresso com ícone sobreposto à esquerda; botões de ação lado a lado em cores diferentes; painel com header claro stud + X vermelho stud; cards com imagem de fundo + botão verde "atual" e botão roxo/escurecido "bloqueado".
- *Glossy Arcade* só aparece de leve (reflexo diagonal no header) — não é o principal.

### 2. Ícones — Glossy Cartoon Icons + Exaggerated Cartoon Shapes + Mobile Game Icon Design
- Objetos **gordinhos e arredondados**, proporções exageradas (pergaminho, mochila, braço musculoso, troféu).
- **Contorno escuro grosso** (azul-marinho/preto) em volta de tudo, sombreado suave em 2–3 tons + brilho branco: aparência de 3D ilustrado, não de adesivo chapado.
- **Fofura:** coisas com carinha (chama com olhos, gato) — combina com pets e todas as idades.
- Legíveis em tamanho pequeno; silhueta lê sem cor.
- ⚠️ Diferente dos ícones da Stud Shop da comunidade (mais adesivo/flat).

### 3. Objetos 3D — Stylized Low Poly + Geometric + Modular
- **Bloco/voxel estilo Roblox:** formas de caixa, quinas retas, pouquíssimos polígonos (boneco de teste, alvo, robô).
- **Geometric:** tudo construído de cubos e cilindros simples; detalhe vem da **cor e das faixas** (listras amarelo/preto, vermelho/branco), não da malha.
- **Modular:** estações montadas com as mesmas peças (base com cerca/mureta, pedestal, pilar), trocando cor e objeto central por tier.
- Cores saturadas e chapadas; chão com studs; brilho/partículas só em tier alto.
- Não é mid poly nem cartoon arredondado: é **blocky**.

## Receita da UI stud (resumo do vídeo de referência)
Fonte: [Kingkade 3D — How To Make Stud GUI In Roblox Studio](https://www.youtube.com/watch?v=vitiAMlaupQ) (11 min).

Ideia central: **studs só no topo (header) e nos botões/ícones**, nunca no painel inteiro — studs demais fica poluído.

1. **Painel (Frame):** azul bem escuro (não preto puro), `BackgroundTransparency ≈ 0.15`, `UIStroke` preto espessura 5.
2. **Header (ImageLabel com textura de stud):** Toolbox → 2D assets → "studs" → copiar Asset ID.
   - `ScaleType = Tile` + `TileSize = {0,100},{0,100}` → a textura repete em vez de esticar.
   - Altura ≈ 3 studs, largura total do painel, `ZIndex = 2`.
   - `UIGradient` com `Rotation = 90` (de baixo para cima): cor base embaixo → tom mais claro em cima.
   - `UIStroke` **Inner** (`ApplyStrokeMode/BorderStrokePosition = Inner`), espessura 5, numa versão **mais clara** da cor (brilho/bisel).
3. **Sombra do header:** duplicar o header, tirar a imagem, descer um pouco (mesmo topo, base mais baixa), cor **um pouco mais escura** (pode puxar para azul), `UIStroke` preto Outer 5, ZIndex abaixo do header.
4. **Título:** TextLabel `ZIndex = 3`, Fredoka One, `TextScaled`, fundo transparente, texto branco, `UIStroke` 5 com junção Bevel.
5. **Card/botão de compra:** copiar header + sombra, trocar a cor; `ImageButton` com a mesma textura stud (Tile), `UIGradient` + `UIStroke`, preço e nome em TextLabel (stroke 3–4). Colocar ícone do item.
6. **Organização:** agrupar cada card num Frame próprio → duplicar (Ctrl+D) para os próximos. Para uma tela nova, duplicar o painel inteiro e trocar cor/título.
7. Preço e valores **vêm do script/Config**, não escritos à mão (regra do [[Contrato de Integração - Back x Front]]).

## Falta para fechar o P01
- [x] Escolher a paleta (Quadrinho pop, 25/11)
- [x] Classificar estilos de UI/ícones/objetos com a imagem de referência (25/11)
- [x] Textura: só studs (25/11)
- [x] Analisar a UI "Fuja Diabetes" (somente leitura) e definir o botão-base stud (25/11)
- [x] Testar painel creme vs. escuro → **escuro** (25/11)
- [x] Exemplo de UI: HUD v2 + tela de Rebirth no Studio (25/11)
- [ ] Exemplo de mapa e modelo seguindo o guia, legível no celular (critério do P01)

## 📐 Proporções e acabamento (estudo dos vídeos Venom/Avengers Evolution, 25/11)
- **UI pequena:** botões do menu ≈ 10% da altura da tela (72×68 px numa tela de 720 px). Nada maior que isso no HUD; o mundo tem que aparecer.
- **Menu à esquerda** em grade 2 colunas (Loja larga em cima), contador de Vitórias logo abaixo, sem caixa.
- **Barra de progresso embaixo, no centro**, com ícone sobreposto à esquerda, "Multiplicador: xN" pequeno em cima à esquerda (amarelo) e "Rebirth N" em cima à direita.
- **Contorno preto fino (2 px)**, cantos pouco arredondados (5 px), **studs pequenos (16 px)**, brilho claro fino em cima e **lábio escuro de 5 px embaixo** dentro do bloco (não sombra separada).
- **Texto** Fredoka One branco com contorno preto 2 px; rótulo do botão **sobreposto na base** do bloco; selos ("!", "27%") no canto.
- **Painéis:** fundo escuro `#2B2D42`, contorno preto 3 px, header stud azul `#457B9D` com ícone + título à esquerda, **X rosa pequeno** dentro do header; conteúdo em blocos stud; botão de ação verde `#2BB673` e botão Robux amarelo lado a lado. Abre com um "pop" (escala 0,7 → 1).
- Receita técnica: textura `rbxassetid://3014551673`, `ScaleType = Tile`, `TileSize = 16×16`, `ImageTransparency = 0.15`, `UICorner 5`, `UIStroke` preto 2, `Labio` = cor × 0,62, `Brilho` = cor clareada 55%.

## 🧱 UIKit — padrão final (v3, 25/11): cópia do Figma "Roblox Stud Style Shop UI (Community)" com a nossa paleta
Pedido do Pedro: UI igual à da comunidade no Figma, só trocando as cores. Tudo é gerado pelo módulo **`ReplicatedStorage.Shared.UIKit`** (também serve em runtime para criar cards).
- **Bloco (receita do Figma):** quina **reta** (sem arredondar), contorno preto 3 px, degradê vertical cor clara → cor escura, textura de studs por cima, **borda interna de 3 px na cor clara**, **lábio** escuro de 6 px embaixo, 2 faixas de brilho diagonal.
- **Pares de cor (claro → escuro):** azul `#5C9DFF→#1D4ED8` · amarelo `#FFD86B→#E39B12` · vermelho `#FF6B6B→#C21F1F` · roxo `#B67CFF→#6A1FB0` · laranja `#FFAE7A→#D95F2B` · verde `#46FF6E→#1E953C` (comprar) · céu `#7CC6EE→#2F6E93` (header) · rosa `#FF6FD8→#B0249A`.
- **Painel:** header stud céu largo + **X vermelho separado** do mesmo tamanho ao lado, fundo `#2B2D42` com contorno preto 4 px, conteúdo em cards stud, abre com "pop".
- **Texto:** Fredoka One branco, contorno preto 3 px e **sombra projetada** (cópia preta 3 px abaixo), como o "SHOP" do Figma.
- **Funções:** `UIKit.bloco`, `UIKit.painel`, `UIKit.texto`, `UIKit.preco`, `UIKit.icone`, `UIKit.pop`, `UIKit.feedback`, `UIKit.ligarEscala`.
- ⏳ **Textura de studs:** hoje usa `rbxassetid://3014551673` (provisória). A nossa, igual à do Figma (stud quadrado com bisel), está em `Referencias/stud_tile.png`: **subir no Roblox (Asset Manager → Import) e trocar `UIKit.STUD`** — o Roblox não aceitou envio automático.

### Ajustes 25/11 (tarde)
- **Degradê mais forte:** `UIKit.gradiente(claro, escuro)` — claro em cima, meio em 45%, e a ponta de baixo escurece mais 22% (`UIKit.FORCA_DEGRADE = 0.78`; menor = mais forte). A **borda clara interna continua igual**.
- **Brilho animado:** as 2 faixas diagonais de cada bloco atravessam da esquerda para a direita e voltam ao lugar a cada ~3,5 s (`UIKit.BRILHO_INTERVALO`), em onda pela tela, só com a tela aberta (`UIKit.ligarBrilho`).

## 🎨 Ícones finais (27/11)
Gerados com a IA de imagem do Figma (arquivo **JLE - Ícones UI**) no estilo Glossy Cartoon: contorno azul-marinho grosso, formas gordinhas, sombreado em 3 tons e brilho branco. Fundo removido, 512 px. PNGs em `D:\CASA\Documents\+1 Justice League Evolution\Icones UI`. No código: `UIKit.ICONES.<nome>` e `UIKit.icone(pai, "<nome>", ...)`.

| Ícone | Uso | Asset ID |
|---|---|---|
| trofeu | Vitórias, 2x Vitórias | 99051332532763 |
| loja | botão/título Loja | 80528294272895 |
| herois | Heróis (máscara genérica, sem logo de herói real) | 100601902228583 |
| rebirth | Rebirth | 119748002865995 |
| pets | Pets (cachorrinho) | 89973163629364 |
| presentes | Presentes (caixa ciano, contrasta com o botão magenta) | 96081398333786 |
| codigos | Códigos | 114299572142333 |
| mundos | Mundos | 108264843870287 |
| forca | barra de Força, 2x Força | 90749988931894 |
| ovo | aba de ovos, animação de abrir ovo | 71881402965498 |
| estrela | aba Ofertas | 108150056743438 |
| passe | aba Passes | 128902723927274 |
| diamante | preço (Robux) | 123835091906810 |
| pacote | baú — reservado (ainda sem uso) | 93847279635787 |

Ainda em emoji: pets por raridade (🐱🦊🐺🦇🐉) até os modelos dos pets ficarem prontos.
