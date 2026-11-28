---
tipo: tasks
projeto: Justice League Evolution
responsavel: Pedro
papel: front-end, interface, mapa, modelos
atualizado_em: 2026-11-22
tags: [roblox, justice-league-evolution, tasks, sistema-solar/lua, orbita/p6]
orbita: lua
planeta: ["[[Planeta 6 - Métricas e Processo]]", "[[Planeta 7 - Produção - Arte e Técnica]]"]
---

# Tasks — Pedro

Hub: [[Projeto - Justice League Evolution]] · Design: [[Design - Core Loop e Sistemas]] · Contrato: [[Contrato de Integração - Back x Front]] · [[Tasks - Théo]] · [[Cronograma - Testers 25-11 e Lançamento 26-11]]

## Como trabalhar neste quadro
- Cada checkbox é um entregável verificável; marque quando o critério **Pronto quando** for atendido.
- Use nomes de pastas, partes, telas e IDs exatamente como no Contrato/Config. Registre bloqueios e dependências junto à tarefa.
- **Théo cria e entrega os prompts e a especificação visual** em T17; Pedro gera e finaliza interface, mapa e modelos.
- Nenhum entregável foi removido. As subtarefas tornam a ordem e a conclusão fáceis de acompanhar.

## Domingo 22/11 — linguagem visual

### P01 · Guia visual e preparação
- [x] P01.1 Definir paleta, fontes, materiais, ícones e regras de silhueta da DC.
- [ ] P01.2 Definir estilo consistente para UI, mapas, heróis, inimigos e pets.
- [ ] P01.3 Conferir legibilidade, desempenho móvel e classificação para todas as idades.
- [ ] P01.4 Registrar referências e checklist visual para aplicar em cada ativo.
**Pronto quando:** um exemplo de UI, mapa e modelo segue o mesmo guia e é legível em celular.

## Segunda 23/11 — Gotham jogável e HUD

### P02 · Lobby de Gotham
- [ ] P02.1 Bloquear layout e rotas de circulação do lobby.
- [ ] P02.2 Construir cenário noturno com becos, telhados, docas e Arkham ao fundo.
- [ ] P02.3 Construir sete estações de treino, distintas por tier.
- [ ] P02.4 Adicionar pontos de loja de heróis/pets, ranking e portal do Abismo.
- [ ] P02.5 Adicionar portal de Metrópolis fechado e entregar estrutura com nomes do Contrato.
**Pronto quando:** jogador encontra estações, lojas e portais sem ficar preso; peças de interação estão nomeadas.

### P03 · Etapas de Gotham (1–15)
- [ ] P03.1 Montar primeiro a etapa 1 completa como modelo repetível.
- [ ] P03.2 Construir arenas e muros opacos com número e Força recomendada.
- [ ] P03.3 Criar pontos de spawn para inimigos e pad de Vitórias conforme Contrato.
- [ ] P03.4 Construir arenas de chefe para etapas 5, 10 e 15.
- [ ] P03.5 Replicar layout e variar cenografia até etapa 15 sem alterar nomes de integração.
- [ ] P03.6 Testar entradas, colisão, rotas e espaços de combate.
**Pronto quando:** as 15 arenas estão acessíveis e o código encontra cada ponto esperado.

### P04 · HUD e feedback visual
> 25/11: HUD, Rebirth, Loja Robux, Heróis, Pets, Abertura de ovo, Presentes, Códigos, Mundos, Notificações e Barra do chefe no padrão **UIKit v3** (Figma da comunidade + nossa paleta). Ver [[Guia Visual - P01 (UI Stud)]].
- [x] P04.1 Criar HUD permanente para Força, Vitórias, Rebirth e multiplicador. *(25/11, v2 no estilo Venom/Avengers — `StarterGui.HUD`: menu 2×3 à esquerda, Vitórias, barra de Força embaixo enchendo até o `RebirthRequisito`, "%" no botão Rebirth. Lê `Forca`/`Vitorias`/`Rebirths`/`MultTotal`/`RebirthRequisito`; testado em Play)*
- [x] P04.2 Criar sistema visual de notificações/toasts. *(25/11 — `StarterGui.Notificacoes`, ouve `Remotes.Notificar`; até 3 toasts, cor por tipo; testado com mensagem real do HeroService)*
- [x] P04.3 Criar barra de vida e nome do chefe. *(25/11 — `StarterGui.BarraChefe`, ouve `Remotes.ChefeVida {nome, vida, max}`, some com vida 0)*
- [x] P04.4 Adicionar estados de hover, clique e feedback visual dos botões. *(hover cresce 6%, clique encolhe 8%; botões do menu abrem a tela do Contrato se ela existir)*
- [ ] P04.5 Ajustar escala e disposição para celular primeiro e desktop depois. *(UIScale automática pela altura da tela, base 720 px; ⏳ falta testar no Device Emulator e num celular de verdade)*
- ⏳ Ícones do HUD são **emoji provisórios** (`Icone.Placeholder`): trocar pelos ícones finais no estilo Glossy Cartoon.
- 🔧 **Para o Théo:** `TrainingClient` alterado em 1 linha — `FindFirstChild("HUD")` → `WaitForChild("HUD", 5)`. Antes ele procurava o HUD cedo demais e sempre criava o placeholder. Agora usa `HUD.BotaoTreinar` (ImageButton stud).
**Pronto quando:** valores legíveis atualizam por atributos/remotes e telas não cobrem controles essenciais no celular.

## Terça 24/11 — personagens, lojas e Abismo

### P05 · 24 modelos de personagens jogáveis
- [ ] P05.1 Receber de Théo a lista final, prompts, IDs e checklist em T17.2/T17.5.
- [ ] P05.2 Criar os 12 modelos de Gotham, um por um, sem duplicar personagem no mesmo mundo.
- [ ] P05.3 Criar os 12 modelos de Metrópolis, um por um, sem duplicar personagem no mesmo mundo.
- [ ] P05.4 Garantir que modelo/arquivo use o ID do Config e rig R15 ou formato acordado.
- [ ] P05.5 Verificar escala, Humanoid/partes necessárias, textura e troca para avatar.
- [ ] P05.6 Tratar The Darkest Knight sem terror explícito, mantendo apresentação apropriada a todas as idades.
**Pronto quando:** 24 entradas distintas correspondem à lista do Design e são utilizáveis pelo sistema de heróis.

### P06 · Inimigos e seis chefes
- [ ] P06.1 Gerar famílias de inimigos de gangue para Gotham com prompts T17.3.
- [ ] P06.2 Gerar Pinguim, Charada e Coringa como chefes de Gotham.
- [ ] P06.3 Gerar inimigos de LexCorp, robôs e alienígenas para Metrópolis.
- [ ] P06.4 Gerar Lex Luthor com armadura, Metallo e Brainiac como chefes.
- [ ] P06.5 Nomear por mundo/ID; configurar rig R15, Humanoid e HumanoidRootPart.
- [ ] P06.6 Testar escala, colisão, silhueta e reutilização nos encontros do Abismo.
**Pronto quando:** todos os modelos necessários aos dois mundos e Abismo são encontrados pelo ID e podem ser spawnados.

### P07 · Lojas, rebirth e abertura de ovos
- [x] P07.1 Construir loja de heróis com próximo desbloqueio em destaque e estados bloqueado/comprável/possuído/equipado. *(25/11 — `StarterGui.LojaHerois`: abas Gotham/Metrópolis, 12 cards por mundo vindos de `Config.Heroes`, estados EQUIPADO/EQUIPAR/PRÓXIMO/BLOQUEADO, clique → `ComprarHeroi`)*
- [x] P07.2 Construir loja de pets com ovos, custo, raridades e estado de compra. *(25/11 — `StarterGui.LojaPets`: ovo do mundo atual + chances do Config, inventário com equipar via `EquiparPet`, slots de `SlotsPet`)*
- [x] P07.3 Construir animação de ovo: suspense, tremer, rachar e revelar resultado. *(25/11 — `StarterGui.AberturaOvo`, disparada por `ResultadoOvo`; aceita fila de vários resultados)*
- [x] P07.4 Construir painel de rebirth com requisito e comparação antes/depois. *(25/11 — `StarterGui.Rebirth` + `RebirthController` (abrir/fechar/atualizar). Lê `Rebirths`, `MultRebirth`, `MultRebirthProximo`, `Forca`, `RebirthRequisito` do RebirthService; botão chama `Remotes.Rebirth`. "Pular Rebirth" espera o produto de Robux (T11). ⚠️ Théo: conferir — o painel mostrou x1 → x3 no rebirth 0→1, o Design diz 1+n = x2)*
- [ ] P07.5 Ligar atualização de tela aos eventos/atributos definidos no Contrato.
**Pronto quando:** cada tela mostra dados reais e reflete compra, equipar, rebirth e resultado de ovo.

### P08 · Abismo: mapa e interface
- [ ] P08.1 Construir arena reutilizável por andar/câmara e arena de chefe.
- [ ] P08.2 Criar lobby/entrada de grupo, convites e estado da fila.
- [ ] P08.3 Criar HUD do Abismo com andar, câmara e cronômetro.
- [ ] P08.4 Criar apresentação de modificador semanal e estrelas de 1–3.
- [ ] P08.5 Criar resultado, ranking e loja da moeda do Abismo.
- [ ] P08.6 Checar layout para jogador solo e grupo no celular.
**Pronto quando:** UI acompanha entrada, progresso, resultado e recompensa do fluxo cooperativo.
➕ 28/11: o Claude deixou um portal stud com vórtice espiral, uma arena e uma UI **provisórios** (sem matchmaking: só convite). Contrato e nomes em [[T08 - Abismo - Execução 28-11]] §3.

## Quarta 25/11 — Metrópolis, pets e telas de retenção

### P09 · Metrópolis (lobby + etapas 16–30)
- [ ] P09.1 Construir lobby claro/moderno com arranha-céus e LexCorp.
- [ ] P09.2 Criar estações/portal adequados à progressão do segundo mundo.
- [ ] P09.3 Construir arenas 16–30 com muros, spawns e pads nos nomes do Contrato.
- [ ] P09.4 Diferenciar visualmente etapas de chefe 20, 25 e 30.
- [ ] P09.5 Validar circulação, colisões, pontos de spawn e acessibilidade móvel.
**Pronto quando:** Mundo 2 possui lobby e 15 etapas navegáveis e conectadas ao sistema.

### P10 · Dez modelos de pets
- [ ] P10.1 Definir e registrar a lista de dez espécies/IDs para aprovação de Théo antes da geração.
- [ ] P10.2 Receber prompts e especificações de Théo (T17.4/T17.5).
- [ ] P10.3 Produzir cinco pets do Mundo 1.
- [ ] P10.4 Produzir cinco pets do Mundo 2.
- [ ] P10.5 Configurar escala, `PrimaryPart`, nome/ID e aparência legível em jogo.
- [ ] P10.6 Testar seguir/equipar visualmente junto ao avatar.
**Pronto quando:** dez pets distintos correspondem aos IDs do Config e podem ser exibidos sem colisão visual incômoda.

### P11 · Presentes, códigos, diária e loja Robux
- [x] P11.1 Criar tela de presentes por tempo com contagem para o próximo prêmio. *(25/11 — `StarterGui.Presentes`, marcos de `Config.Rewards.TimePlayed` + `SegundosJogados`, contagem ao vivo; acende o "!" do HUD)*
- [ ] P11.2 Criar telas de recompensa diária, like/favorito/grupo e estado resgatado.
- [x] P11.3 Criar tela de códigos com entrada, enviar, sucesso e erro. *(25/11 — `StarterGui.Codigos`; ⏳ falta o Théo definir o remote do resgate, ver Contrato)*
- [ ] P11.4 Criar página de loja Robux para passes e produtos aprovados. *(25/11 — visual pronto em `StarterGui.LojaRobux` (cópia do layout do Figma: Pacote inicial + 2 ofertas + abas laterais), abre pelo botão Loja do HUD. ⏳ Preços/produtos de EXEMPLO até a T11 do Théo definir `Config.Products`)*
- [ ] P11.5 Integrar estados às APIs/nomes combinados no Contrato e adaptar ao celular.
**Pronto quando:** telas representam estados reais de disponibilidade, resgate e compra sem prometer recompensa inválida.

### P12 · Playtest visual com Théo
- [ ] P12.1 Percorrer fluxo de jogador novo em PC e celular.
- [ ] P12.2 Conferir escala, legibilidade, botões, transições e feedback sem som.
- [ ] P12.3 Registrar problemas com passos para reproduzir e prioridade.
- [ ] P12.4 Corrigir problemas visuais bloqueadores antes da build de testers.
**Pronto quando:** telas e mapas essenciais podem ser usados sem bloqueio visual nos dispositivos-alvo.

## Sistema inovador

### P15 · Apresentação visual do sistema inovador
- [ ] P15.1 Receber de Théo a especificação final (T16.1/T16.2).
- [ ] P15.2 Produzir tela, mapa ou feedback visual pedido no escopo aprovado.
- [ ] P15.3 Integrar com IDs e eventos definidos no Contrato.
**Pronto quando:** a parte visual acompanha o ciclo real do sistema sem placeholder.

### P16 · Verificação de ativos e integração
- [ ] P16.1 Conferir que cada ativo tem nome igual ao ID do Config/Contrato.
- [ ] P16.2 Conferir modelos, rigs, pontos de spawn, prompts e telas necessários por sistema.
- [ ] P16.3 Listar qualquer ativo ausente e entregar correção ao responsável antes da build.
**Pronto quando:** Théo consegue integrar cada entrega sem renomear ou completar ativos manualmente.

### P18 · Textos em inglês (28/11)
- [x] Claude traduziu os textos das telas e placas existentes (sem mexer em layout ou lógica).
- [ ] Tudo o que for criado daqui para a frente: texto em inglês, `AutoLocalize` ligado. Conferir a página do jogo (P13) em inglês.
Detalhes: [[Idioma - Jogo em inglês 28-11]].

### P17 · Tela final de Auras (28/11)
- [ ] Refazer a tela, o botão e o popup "NOVA AURA!" no padrão das outras telas. A UI provisória do Claude está em `StarterPlayerScripts.AuraClient`.
- [ ] Levar o botão de Auras para o menu do HUD.
Contrato: [[Contrato de Integração - Back x Front#Auras (28/11, provisório)]] · regra e números: [[Auras - Sistema e Rebalance 28-11]].

## Quinta 26/11 — página e lançamento

### P13 · Página do jogo
- [ ] P13.1 Criar ícone e thumbnails com heróis licenciados e leitura do número/progressão.
- [ ] P13.2 Preparar pelo menos dez variações de thumbnail para seleção.
- [ ] P13.3 Capturar/editar vídeo de gameplay representativo do jogo real.
- [ ] P13.4 Revisar título, descrição e imagens na página antes de publicar.
**Pronto quando:** página possui ícone, vídeo, thumbnails e informações consistentes com a build.

### P14 · Correções visuais dos testers
- [ ] P14.1 Coletar feedback visual de testers.
- [ ] P14.2 Reproduzir e priorizar problemas de UI, mapa e modelo.
- [ ] P14.3 Corrigir bloqueadores e validar novamente PC/celular.
**Pronto quando:** correções visuais bloqueadoras foram verificadas na build de lançamento.
