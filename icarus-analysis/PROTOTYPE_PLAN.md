# ICARUS — PROTOTYPE_PLAN

**Status:** PROPOSTA de plano incremental. Nada aqui está aprovado. **Não iniciar nenhuma fase sem autorização expressa do responsável** (`CLAUDE_INSTRUCTIONS.md`). Todo número de aceite abaixo é **PROPOSTA a calibrar**: não há baseline medido.

## Princípios
- Vertical slice pequeno e mensurável: movimento, tiro, servidor autoritativo, uma arena de teste, instrumentação (fase C do fluxo original).
- Habilidades e progressão só depois.
- Cada incremento tem critério de aceite, testes e registro de resultados reais.
- Regras de jogo desacopladas da engine sempre que viável.

## P0 — Decisões prévias (sem código)
Entradas do responsável (ver `GAP_ANALYSIS.md`, seção 7):
- Elenco do protótipo (C-01/C-02).
- Escopo do slice; plataforma-alvo; equipe, orçamento e prazo.
- Autorizar o spike de engine.
**Saída:** registro de decisões com estado APROVADA.

## P1 — Spike técnico comparativo (timeboxed)
Objetivo: dados para escolher engine e abordagem de rede. Descartável.

Cenário (igual em cada candidata): servidor headless; 10 clientes (reais ou simulados); movimento com previsão e reconciliação; hit-scan com rebobinamento de jogadores e de **um objeto dinâmico**; uma fumaça opaca com visibilidade validada no servidor; simulador de perda/jitter/latência.

Medições: CPU e memória por partida; banda por cliente; divergência de posição pós-reconciliação; atraso de entrada ao tiro; tempo de iteração; tamanho de build; esforço estimado.
**Saída:** relatório com resultados reais e recomendação. A decisão é do responsável.
**Critério de aceite (PROPOSTA):** cada candidata tem as métricas registradas com o mesmo método; nenhuma recomendação sem dados.

## P2 — Vertical slice mínimo (após a escolha)
Escopo:
1. Movimento FPS autoritativo com previsão (andar, correr, agachar, pular).
2. Uma ou duas armas de teste (valores provisórios, marcados como placeholder) com recuo por seed, dano por região, penalidade em movimento.
3. Arena de teste (blockout) com colisão e materiais mínimos.
4. Partida 5v5 mínima: rodada com tempo, vida, morte, fim de rodada. **Sem economia, sem habilidades.**
5. Instrumentação: logs de eventos com ID global + sequência, métricas de rede, replay básico a partir de log.
6. Ferramentas: simulador de rede, bots ou clientes sintéticos.

Critérios de aceite (PROPOSTA, valores a definir após P1):
- Cliente nunca é fonte de dano/posição final (teste de adulteração de comando).
- Comandos duplicados descartados (teste automatizado).
- Reconciliação sem teleporte visível em perfis de rede definidos.
- Lag comp validado em cenários determinísticos (tiro em alvo móvel, com latência simulada).
- Replay reproduz a partida a partir do log.
- Relatório de métricas arquivado.

## P3 — Primeiras habilidades (somente após P2 aprovado)
Ordem sugerida, **recomendação**, por ser a que mais testa a arquitetura:
1. **Dash (Duelista 1):** movimento previsto e reconciliado.
2. **Fumaça (Controlador 1, Q ou E):** visibilidade no servidor, fumaça/geometria (decisão C-09 antes), destruição antes de ativar.
3. **Uma habilidade de dispositivo destrutível** (ex.: Sensor): estado dinâmico no lag comp e relevância (alerta sem posição).
Adiar: **Zona de Supressão**, Drone, Visão de precisão, interferência. Dependem da taxonomia aprovada (C-08).

Critérios: máquina de estados por habilidade com tabela de testes; cargas consumidas nos marcos definidos; devolução de carga em posição inválida.

## P4 — Economia, mais armas e segundo mapa
Só com economia e arsenal definidos pelo responsável (D-02, D-03). Balanceamento por telemetria e playtest, com registro das mudanças.

## P5 — Integração, playtests e meta de produção
Sistemas de conta, matchmaking, ranque, anticheat, UI completa e auditoria humana entram aqui ou depois, conforme decisão.

## Plano de testes (transversal)

| Tipo | Escopo |
|---|---|
| Unitário | Regras de jogo independentes de engine: economia, cargas, estados de habilidade, ordenação de eventos. |
| Simulação | Partidas com bots/clientes sintéticos sob perfis de rede. |
| Regressão de rede | Replays determinísticos de cenários difíceis. |
| Segurança | Comandos forjados, duplicados, fora de ordem; vazamento de relevância. |
| Playtest | Roteiros e telemetria; nunca declarar "balanceado" sem dados registrados. |

## Equipe e papéis (a definir pelo responsável)
Funções mínimas prováveis: programação de gameplay/rede, programação de servidor/ferramentas, design de jogo, arte técnica/level design, QA. A documentação não informa quem existe. **Pendente.**

## Cronograma e orçamento
Não estimo prazos sem equipe, engine e experiência. Proponho estimar **P1** assim que a equipe for conhecida; os demais prazos saem dos dados de P1/P2.

## Pontos de decisão (gates)
- **G0:** responsável aprova escopo, elenco e autoriza P1.
- **G1:** resultados do P1 revisados; engine escolhida pelo responsável.
- **G2:** P2 atende aos critérios; autoriza habilidades.
- **G3:** resultados de P3 e playtest autorizam avançar à produção.

## Pedido ao responsável
Para eu seguir: confirme (1) o elenco (6 ou 7, quais), (2) se o spike de engine pode começar e em que tecnologias, (3) equipe/experiência disponíveis, e (4) se a Zona de Supressão fica fora do protótipo inicial. Sem isso permaneço em análise.
