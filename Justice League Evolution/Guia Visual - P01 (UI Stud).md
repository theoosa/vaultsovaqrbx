---
tipo: guia-visual
projeto: Justice League Evolution
task: P01
responsavel: Pedro
atualizado_em: 2026-11-23
status: em-andamento
tags: [roblox, justice-league-evolution, guia-visual, ui, stud, p01]
---

# Guia visual — P01 (em andamento)

Hub: [[Projeto - Justice League Evolution]] · [[Tasks - Pedro]] · [[Tasks - Théo]] (T17.1 segue este guia)

## ✅ Decidido (Pedro, 23/11)
- **Fonte:** Fredoka One (`Enum.Font.FredokaOne`) em todo o jogo. Texto branco + `UIStroke` preto com `LineJoinMode = Bevel` (preenche os buracos entre letras).
- **Materiais:** não entram no guia. Os objetos vêm prontos do Blender; o Claude só recomenda material se algum asset pedir.
- **Botões:** base = a UI **"Fuja Diabete"** do Pedro no Figma (⚠️ NÃO EDITAR esse arquivo, só consultar), somando o estilo **stud**.
- **Paleta:** 3 propostas (Liga clássica, Neon heroico, Quadrinho pop) — ⏳ escolha pendente.
- **Estilo de UI, ícones e objetos:** ⏳ classificação a partir da imagem de referência do Pedro (categorias abaixo).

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
- [ ] Escolher a paleta
- [ ] Classificar estilos de UI/ícones/objetos com a imagem de referência
- [ ] Analisar a UI "Fuja Diabete" (somente leitura) e definir o botão-base stud
- [ ] Exemplo de UI, mapa e modelo seguindo o guia, legível no celular (critério do P01)
