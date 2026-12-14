# ICARUS — Especificação de implementação (independente de engine)

**Estado:** PROPOSTA. Descreve **o que** o sistema deve fazer e **como verificar**, sem escolher engine, linguagem, backend ou anti-cheat (T-01, T-10, T-09 continuam pendentes). Valores numéricos são EXEMPLO.
**Fontes:** `ROUND_RULES.md`, `WEAPONS_AND_ECONOMY.md`, `UTILITIES_AND_CHARACTERS.md`, `MAP_01_BLOCKOUT.md`, `UI_SPEC.md`, `MATCHMAKING_AND_PROGRESSION.md`, `TECHNICAL_PROPOSAL.md`, docs 11 e 15 do V2.
**Referência executável:** `icarus-tools/rules_ref/core.py` + `icarus-tools/tests/test_rules.py` (45 testes). É um **oráculo descartável**, não código de produção. Uma implementação futura deve reproduzir seus comportamentos ou propor mudança de regra.

## 1. Princípios
1. **Núcleo de regras separado da engine.** Regras de rodada, economia, habilidades e rating vivem em um módulo sem dependência de renderização, testável em milissegundos.
2. **Servidor decide.** O cliente envia comandos com ID e recebe estado; nunca resultados.
3. **Determinismo e reprodutibilidade.** Mesmos comandos na mesma ordem produzem o mesmo estado (base de replay e de investigação).
4. **Dados, não código.** Armas, habilidades, utilitários e mapas são arquivos validados por esquema (`icarus-tools/schemas/`), lidos pelo servidor.
5. **Idempotência.** Todo comando crítico tem ID único; repetição não altera estado (`CommandLog` na referência).
6. **Auditável.** Todo evento relevante é registrado com ID global e sequência individual (doc 11).

## 2. Módulos e responsabilidades
| Módulo | Responsabilidade | Depende de | Referência/teste |
|---|---|---|---|
| Rede (transporte) | Comandos, snapshots, reconexão, perda/jitter | Engine/stack (pendente) | `icarus-spike/` (lógica) |
| Movimento | Simulação determinística + previsão | Rede | Spike; Dash/Slide em P3 |
| Armas e dano | Hitscan, rebobinamento, dano por região, colete | Dados de armas, histórico | `weapons_ttk.py`; testes de lag comp no P2 |
| Habilidades e dispositivos | Máquina de estados por habilidade/dispositivo, cargas, interferência | Dados, taxonomia (C-08) | `Ult`, `order_events`; AB01–AB08 |
| Rodada e objetivo | Estados, tempos, vitória, limpeza | Habilidades | `Round`; RR01–RR15 |
| Partida | Placar, lados, prorrogação | Rodada | `Match`; MT01–MT05 |
| Economia | Créditos, compras, pedido de arma, recompensas | Dados | `Economy`; EC01–EC11 |
| Visibilidade/relevância | Fumaça, linha de visão, filtro de informação | Mapa, dispositivos | Spike (lógica); testes de vazamento |
| Mapa e metadados | Zonas, volumes de instalação, pontos válidos | Dados de mapa | DT03–DT04; `map_analyzer.py` |
| Auditoria/log | Eventos append-only encadeados | Todos | Testes de integridade (a escrever) |
| Matchmaking e rating | Fila, formação, rating, resultado assinado | Backend (pendente) | `matchmaking_sim.py` |
| Cliente (UI/HUD) | Apresentação e entrada | Rede | `UI_SPEC.md` |

## 3. Ordem de processamento por tick no servidor (proposta)
1. Receber pacotes; descartar duplicatas por ID; ordenar por sequência.
2. Validar comandos (fase da rodada, saldo, cargas, posição válida, cadência).
3. Aplicar movimento e estados (inclui canalizações e preparação de Ultimate).
4. Atualizar dispositivos, fumaças e efeitos (duração, interferência, destruição).
5. Resolver tiros (hitscan com rebobinamento, penetração, dano e colete).
6. Resolver mortes do tick **em lote** (simultaneidade) e então o objetivo e o fim de rodada.
7. Emitir eventos autoritativos (ID global, sequência, tick).
8. Filtrar relevância e enviar snapshots.
9. Gravar log de auditoria.

Eventos do mesmo tick são ordenados por regra única; **supressão prevalece em empate** (`order_events`).

## 4. Contratos de dados
Esquemas em `icarus-tools/schemas/` (`weapon`, `utility`, `ability`, `map`) e um validador mínimo sem dependências. Os dados atuais passam (DT01–DT06). Regras de validação:
- Armas: 12–15, ids únicos, classes fechadas, campos numéricos com limites.
- Habilidades: slots Q/E/C/X; Ultimate com `prep_s` entre 0 e 5 (D-006); aquisição `compra`, `gratuita` ou `carga`.
- Utilitários: exatamente as 6 categorias aprovadas; interações em paredes, fumaças, barreiras e dispositivos.
- Mapa: zonas dentro dos limites; volumes de instalação dentro dos sítios.
- Valores de economia no simulador devem coincidir com os da referência (DT06).

## 5. Eventos de servidor (contrato mínimo)
Todos com: `event_id` global, `seq` por origem, `tick`, `match_id`, `round_id`, `actor`, `payload`.
| Grupo | Eventos |
|---|---|
| Rodada | `RoundStarted`, `BuyPhaseEnded`, `RoundEnded(winner, reason)`, `OvertimeStarted`, `MatchEnded` |
| Objetivo | `PlantStarted/Interrupted/Completed`, `DefuseStarted/Interrupted/Completed`, `DeviceDropped`, `DevicePickedUp` |
| Economia | `PurchaseRequested/Accepted/Rejected`, `WeaponRequested/Delivered/Declined` |
| Habilidade | `AbilityRequested/Validated/Started/Completed/Interrupted`, `ChargeConsumed/Refunded` |
| Dispositivo | `DeviceDeployed/Damaged/Destroyed/Interfered/ReactivationWarning/Reactivated` |
| Combate | `ShotFired`, `HitRegistered`, `DamageApplied`, `PlayerKilled` |
| Conexão | `PlayerDisconnected/Reconnected` |

## 6. Máquinas de estado
### 6.1 Rodada (implementada na referência)
`PREP → LIVE → PLANTING → POST_PLANT → DEFUSING → ROUND_END`, com retornos `PLANTING → LIVE` (interrupção) e `DEFUSING → POST_PLANT` (interrupção, progresso zera). Regras: o relógio de 100 s **congela** durante a instalação; a detonação prevalece se o relógio de 40 s e a desativação zerarem no mesmo passo; mortes do mesmo passo são simultâneas.

### 6.2 Ativação de Ultimate (implementada)
`IDLE → PREPARING → DONE | INTERRUPTED`. A carga é consumida **na confirmação do servidor**; posição inválida e bloqueio antes do início **não consomem**; interrupção depois **não devolve**; fim de rodada cancela sem devolver; comando duplicado é descartado.

### 6.3 Dispositivo implantado (a implementar)
`Implantado → Ativo → (Interferido ⇄ Ativo) → Expirado | Destruído`. Interferência: uma por implantação; aviso de 1 s antes de reativar; fumaça interferida fica transparente e o cronômetro continua.

## 7. Requisitos não funcionais (metas **a definir** após o spike)
Desempenho de servidor (CPU/memória por partida), banda por cliente, tick rate, latência máxima de reconciliação, tamanho de build, tempo de carregamento. **Nenhum valor é proposto aqui**, para não inventar metas sem dados do P1.

## 8. Propostas de mudança surgidas na especificação (as duas primeiras foram aprovadas em D-014)
| Regra atual | Problema | Alteração sugerida | Impactos | Riscos/testes |
|---|---|---|---|---|
| `ROUND_RULES.md` não diz o que ocorre se o relógio pós-instalação zera com a desativação em andamento | Ambiguidade; assimetria com a instalação (que congela o relógio de 100 s) | **A detonação prevalece** (RR11) | HUD, tensão do último segundo; defuse tardio impossível | RR11; playtest |
| Dispositivo cai ao morrer o portador, sem regra de recolhimento | Faltava definição | Qualquer atacante vivo pode pegar; defensor não (RR15) | HUD de objetivo | RR15 |
| Mesmo ID de comando reaproveitado por jogadores diferentes | Colisão de IDs | IDs escopados por jogador e sessão | Protocolo | Teste de colisão no P2 |

## 9. O que ainda não pode ser especificado de forma definitiva
Engine, linguagem, protocolo binário, tick rate, formato de replay, anti-cheat, backend, banco de dados, hospedagem, pipeline de build e distribuição. Dependem do spike de engines (T-01) e de equipe e orçamento.

## 10. Perguntas (não bloqueiam o próximo passo)
1. Aprova a detonação prevalecer quando a desativação ainda está em andamento no fim do relógio (RR11)?
2. Aprova que qualquer atacante vivo possa pegar o dispositivo caído (RR15)?
