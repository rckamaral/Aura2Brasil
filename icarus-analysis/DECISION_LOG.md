# ICARUS — DECISION_LOG

Registro de decisões expressas do responsável. Só entra aqui o que foi confirmado por ele; recomendações do assistente só valem quando o responsável as aceita (D-003).

## D-001 — Elenco do protótipo: 6 personagens com 1 Controlador
- **Data:** 2026-12-14
- **Estado:** APROVADA
- **Decisão:** elenco de **6 personagens com 1 Controlador**: 2 Duelistas + 1 Controlador + 2 Iniciadores + 1 Sentinela.
- **Resolve:** C-01 (`GAP_ANALYSIS.md`). O valor "8" do doc 02 fica descartado.

## D-002 — Controlador do protótipo: Controlador 1 (manipulador de fumaça)
- **Data:** 2026-12-14
- **Estado:** APROVADA
- **Decisão:** o Controlador do protótipo é o **Controlador 1 (fumaça)**.
- **Consequências:**
  - O **Controlador 2 (territorial)**, incluindo a **Zona de Supressão**, fica **fora do protótipo**. Seus textos permanecem na documentação como material de referência para uma fase posterior; o escopo dele não foi descartado.
  - Contradições C-05, C-06 e C-08 (Zona, taxonomia de supressão) deixam de bloquear o protótipo, mas continuam abertas para a fase posterior.
  - Permanecem relevantes: C-03 (custo do E), C-09 (fumaça × geometria) e a matriz de cronômetros de interferência.

## D-003 — Aceitação em bloco das propostas
- **Data:** 2026-12-14
- **Estado:** APROVADA, com a interpretação e os limites abaixo.
- **Decisão do responsável (palavras dele):** "todas as 'propostas' vc pode fazer como aceita, eu aceito tudo".
- **Interpretação aplicada pelo assistente:** todo item marcado **PROPOSTA** no pacote (docs 00–07) passa a **APROVADA**, e as recomendações do assistente em `GAP_ANALYSIS.md`, `TECHNICAL_PROPOSAL.md` e `PROTOTYPE_PLAN.md` passam a **APROVADAS como plano de trabalho**.
- **Limites (continuam abertos, porque aprovar não elimina o problema):**
  1. **Itens PENDENTES** não viram aprovados: engine, stack, tick rate, anticheat, números de armas, dano, economia, mapas, matchmaking, monetização, etc. Aprovar a proposta de uma comparação de engines não é escolher uma engine.
  2. **Propostas que se contradizem** não podem ser aprovadas ao mesmo tempo. Dependem de uma escolha: **C-03** (E do Controlador 1: duas cargas gratuitas × custo alto) e **C-04** (Duelista 1: habilidades todas compradas × aquisição mista; custo do Dash).
  3. **Aprovado não é validado.** Valores numéricos aprovados como proposta continuam sujeitos a playtest e telemetria; nada foi testado nem balanceado.
  4. **Falta conteúdo, não só aprovação:** kits dos 2 Iniciadores e do Sentinela, nomes, números e regras ainda inexistentes.
- **Itens agora tratados como APROVADOS (resumo, ver docs originais para o texto):** estrutura de partida (5v5, 13 rodadas, troca após 12, 100 s, 2 locais), economia individual com pedido de arma, combate base (100 HP, colete leve/pesado, sem regen), 4 funções, estrutura de kit (3 normais + Ultimate), seleção simultânea sem repetir na equipe, 6 categorias de utilitário com limite de 2, arsenal compartilhado de 12–15 armas, princípios de rede e segurança (servidor autoritativo), sincronização de Ultimate, pipeline de auditoria e direção artística.
- **Recomendações do assistente agora aprovadas como plano:** spike técnico comparativo de engines antes de escolher (decisão final da engine continua do responsável após ver resultados), vertical slice sem habilidades primeiro (P2), ordem de habilidades de P3 (Dash, fumaça, dispositivo destrutível) e regras de jogo independentes da engine.

## Pendências anteriores
As quatro pendências listadas aqui antes (C-03, C-04, C-02 e autorização do P1) foram resolvidas por delegação em D-004.

## D-004 — Aprovação dos itens pendentes (delegação ao assistente)
- **Data:** 2026-12-14
- **Estado:** APROVADA, com a interpretação abaixo. Revogável a qualquer momento pelo responsável.
- **Decisão do responsável (palavras dele):** "aprovo tudo, propostas e pendentes".
- **Interpretação aplicada:** pendência sem conteúdo não pode ser "aprovada" (não há o que aprovar). Então: (a) onde o assistente tem recomendação, ela passa a APROVADA; (b) onde o valor deve vir de dados, a definição fica **delegada ao processo já aprovado** (spike, playtest, telemetria), com registro neste log.
- **Resoluções por delegação (assistente recomendou, responsável aprovou em bloco):**
  - **C-03 (E do Controlador 1):** duas cargas **gratuitas** por rodada, como no texto detalhado do doc 02. "Custo alto" no doc 07 fica descartado. Q e C permanecem comprados (custo alto).
  - **C-04 (Duelista 1):** as 3 habilidades normais são **compradas**, como diz o texto do kit. Custos numéricos continuam pendentes de playtest.
  - **C-02 (seleção com 6 personagens):** regra mantida como está. O problema (5 de 6; Sentinela quase obrigatório) é registrado e reavaliado quando o elenco crescer ou nos primeiros playtests.
  - **Início do P1:** spike técnico comparativo **autorizado**. Engines a avaliar: Unreal Engine 5 e Unity (as do doc 06). Stack própria não será avaliada, a menos que o responsável peça.
- **Continuam sem definição (o assistente não inventa):** equipe, experiência e orçamento; kits dos 2 Iniciadores e do Sentinela; todos os valores numéricos; engine final (sai do spike); tick rate; anticheat; mapas; economia numérica; arsenal nominal.

## D-005 — Armas de fogo comuns usam hitscan
- **Data:** 2026-12-14 | **Estado:** APROVADA
- **Decisão do responsável:** "Hitscan".
- **Alcance:** armas de fogo comuns. Projétil só como exceção justificada em proposta futura. Resolve V2-07.
- **Consequência técnica:** lag comp por rebobinamento instantâneo; sem simulação de balística.

## D-006 — Preparação de Ultimate é universal
- **Data:** 2026-12-14 | **Estado:** APROVADA
- **Decisão do responsável:** "preparação universal".
- **Alcance:** toda Ultimate passa pela fase de preparação descrita no doc 05 do V2 (holograma no pulso, interrupções definidas). Resolve V2-03.
- **Consequência pendente:** a Zona de Neblina do Controlador 1 ("ativação imediata") precisa ganhar fase de preparação; duração e interações ficam como EXEMPLO em `ROUND_RULES.md` e no kit do Controlador 1.

## D-007 — As aprovações do log prevalecem sobre o V2
- **Data:** 2026-12-14 | **Estado:** APROVADA
- **Decisão do responsável:** "mantenha as aprovações".
- **Alcance:** D-001 a D-006 continuam válidas, apesar de o V2 declarar tudo como proposta.

## D-008 — Ordem de trabalho
- **Data:** 2026-12-14 | **Estado:** APROVADA
- **Decisão do responsável:** começar pelas regras de rodada. Entregue como `ROUND_RULES.md` (PROPOSTA, valores EXEMPLO), conforme D-003.

## D-009 — Próximo bloco: armas e economia
- **Data:** 2026-12-14 | **Estado:** APROVADA (ordem de trabalho)
- **Decisão do responsável:** "siga para armas e economia". Entregue como `WEAPONS_AND_ECONOMY.md` (PROPOSTA, valores EXEMPLO).

## D-010 — Próximo bloco: utilitários e personagens
- **Data:** 2026-12-14 | **Estado:** APROVADA (ordem de trabalho)
- **Decisão do responsável:** "siga para utilitários e personagens". Entregue como `UTILITIES_AND_CHARACTERS.md` (PROPOSTA, valores EXEMPLO).

## D-011 — Próximo bloco: mapa de blockout
- **Data:** 2026-12-14 | **Estado:** APROVADA (ordem de trabalho)
- **Decisão do responsável:** "siga para o mapa de blockout". Entregue como `MAP_01_BLOCKOUT.md` (PROPOSTA, valores EXEMPLO).

## D-012 — Próximo bloco: interface e matchmaking
- **Data:** 2026-12-14 | **Estado:** APROVADA (ordem de trabalho)
- **Decisão do responsável:** "siga para interface e matchmaking". Entregue como `UI_SPEC.md` e `MATCHMAKING_AND_PROGRESSION.md` (PROPOSTA, valores EXEMPLO).

## D-013 — Próximo bloco: especificações e testes
- **Data:** 2026-12-14 | **Estado:** APROVADA (ordem de trabalho)
- **Decisão do responsável:** "siga para especificações e testes". Entregue como `IMPLEMENTATION_SPEC.md`, `TEST_PLAN.md` e a referência executável em `icarus-tools/rules_ref` com 45 testes.

## D-014 — Duas regras de rodada aprovadas
- **Data:** 2026-12-14 | **Estado:** APROVADA
- **Decisão do responsável:** "aprovo as duas".
- **RR11:** se o relógio pós-instalação zera com a desativação em andamento, **a detonação prevalece**.
- **RR15:** qualquer atacante vivo pode pegar o dispositivo caído; defensores não.
- **Também registrado:** o responsável executará o spike de engines em máquina própria (P1), seguindo `icarus-spike/RUNBOOK.md`.

## D-015 — Equipe, candidatas e próximo passo do spike
- **Data:** 2026-12-14 | **Estado:** INFORMAÇÃO / APROVADA pelo responsável
- **Informado pelo responsável:** a equipe é **uma pessoa (o responsável) e o assistente de IA**. Unreal Engine 5 **continua candidato** (junto com o Unity). Não há preferência por biblioteca de rede ("não sei"). O responsável considera que a RAM da máquina (7,9 GB) basta porque o jogo será leve.
- **Observação do assistente (não é decisão):** o requisito de RAM do **Editor** do Unreal não é o mesmo do jogo. Se o Editor travar ou a compilação falhar por memória, isso entra no spike como dado de esforço e tempo de iteração.
- **Aprovado pelo responsável:** escrever o código inicial do spike para Unreal C++ (`icarus-spike/unreal/`).
- **Impacto:** equipe de uma pessoa pesa nos critérios de esforço e tempo de iteração do comparativo (`SPIKE_REPORT.md`, seção 9). Nenhuma engine foi escolhida.
