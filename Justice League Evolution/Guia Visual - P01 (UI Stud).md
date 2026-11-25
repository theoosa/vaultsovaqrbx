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

- Fundo do painel: **escuro `#2B2D42` como padrão** (decisão do Pedro, 25/11: os botões e itens já colorem a tela). O creme será testado; se não funcionar no painel, vira cor de um contador ou do botão da loja.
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
- **Botão-base** = estrutura do "Fuja Diabetes" (arredondado, degradê, brilho diagonal, lábio escuro, contorno preto) com a **textura de stud no lugar da retícula**.
- **Painéis** = estrutura da Stud Shop: header em bloco stud + X no mesmo estilo, studs só nos blocos coloridos.
- **Cores dos blocos** saem da paleta Quadrinho pop: Força amarelo, Vitórias azul, Rebirth roxo, perigo/fechar vermelho; botão de compra/confirmar fica a decidir.
- **Fundo do painel:** escuro (`#2B2D42`) como padrão. ⏳ **Testar o creme `#FFF4D6`**; se não ficar bom no painel, usar o creme em um contador do HUD ou no botão da loja.

## Categorias de estilo a classificar
- **UI:** Cartoon Mobile Game · Glossy Arcade · Beveled · Stud-Inspired · Embossed/Raised Pattern · Rounded Display Typography
- **Ícones:** Cartoon Illustration · Stylized 2D · Glossy Cartoon · 3D Illustrated · Exaggerated Cartoon Shapes · Mobile Game Icon Design
- **Objetos 3D:** Stylized Low Poly · Stylized Mid Poly · Cartoon 3D Props · Geometric · Modular · Stylized Game Asset Design
       
Só estilo artístico; paleta, luz, materiais e técnica são decididos com o Pedro.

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
- [ ] Classificar estilos de UI/ícones/objetos com a imagem de referência
- [x] Analisar a UI "Fuja Diabetes" (somente leitura) e definir o botão-base stud (25/11)
- [ ] Testar painel creme vs. escuro no primeiro exemplo
- [ ] Exemplo de UI, mapa e modelo seguindo o guia, legível no celular (critério do P01)
