# ICARUS — Plano de testes e critérios de aceite

**Estado:** PROPOSTA. Cobre o que a documentação define hoje. Itens que dependem de engine, rede real ou jogadores estão marcados como **não executáveis ainda**. Nenhum resultado de jogo foi medido; os únicos resultados reais são os de `icarus-tools/results/tests.txt`.

## 1. Resultados reais até agora
| Suíte | Resultado | Onde |
|---|---|---|
| Regras de rodada, partida, economia, Ultimate e contratos de dados | **45 testes, todos passaram** | `icarus-tools/tests/test_rules.py`, `results/tests.txt` |
| Teste de mutação manual (4 defeitos injetados: relógio não congelado na instalação, devolução de carga em interrupção, requisitante pagando pedido de arma, empate pré-instalação para o ataque) | **4 de 4 detectados** por testes distintos | executado nesta sessão |
| Simulação de rede de referência | Executada (60 s × 3 sementes × 4 perfis) | `icarus-spike/results/` |
| Verificador de conteúdo | Passou | `icarus-tools/results/content_check.md` |
| Análise do mapa | Passou nas metas de EXEMPLO | `icarus-tools/results/map01_report.md` |

Como executar: `cd icarus-tools && python3 -I -W ignore -m unittest discover -s tests -v`.

## 2. Pirâmide de testes proposta
| Nível | O que cobre | Ferramenta (stack-agnóstico) | Estado |
|---|---|---|---|
| Esquema/dados | Armas, habilidades, utilitários, mapas | Validação por esquema em CI | Feito (DT01–DT06) |
| Unidade (regras) | Rodada, partida, economia, Ultimate, rating | Testes do núcleo sem engine | Feito para a referência; reescrever contra o núcleo real |
| Propriedade/aleatório | Invariantes: créditos nunca negativos nem acima do teto; sequência de eventos sempre termina | Geração de partidas aleatórias | **A fazer** |
| Integração servidor | Comandos → estado → eventos; reconexão | Servidor headless + clientes sintéticos | Não executável (sem engine) |
| Rede | Perda, jitter, latência, duplicata, fora de ordem | Simulador de rede | Lógica validada na referência; engine pendente |
| Segurança | Comando forjado, duplicado, fora de fase; vazamento de informação | Fuzzing de comandos + inspeção de snapshots | Parcial (forjar/duplicar na referência) |
| Carga | N partidas simultâneas | Clientes sintéticos | Não executável |
| Replay/determinismo | Mesmo log gera mesmo estado | Reprodução de eventos | **A fazer** |
| Legibilidade e acessibilidade | Daltonismo, escala, contraste, remapeamento | Capturas, revisão com jogadores | Não executável |
| Playtest/balanceamento | TTK real, economia, mapa, kits | Sessões com telemetria | Não executável |

## 3. Matriz de rastreabilidade (requisito → teste)
| Requisito (fonte) | Teste |
|---|---|
| Relógio de 100 s congela na instalação (`ROUND_RULES` §2) | RR01 |
| Portador morto interrompe e derruba o dispositivo (§4, 11.2) | RR02, RR15 |
| Eliminação total do ataque após instalação não encerra (§3) | RR03 |
| Último defensor morto após instalação: ataque vence (§3) | RR04 |
| Eliminação simultânea antes da instalação: defesa (§3) | RR05 |
| Desconexão do desativador zera o progresso (§9, 11.6) | RR06 |
| Comando duplicado descartado (doc 11) | RR07, EC09, AB06 |
| Tempo esgotado favorece a defesa (V2-06) | RR08 |
| Eliminação dos defensores antes da instalação: ataque (§3) | RR09 |
| Desativação concluída: defesa (§3) | RR10 |
| Desativação em curso no fim do relógio detona (**proposta nova**) | RR11 |
| Limpeza de fim de rodada; Ultimate cancelada sem devolução (§5, 11.9–11.10) | RR12 |
| Instalação só dentro do volume do sítio (§4) | RR13, DT03, DT04 |
| Só o portador instala (§4) | RR14 |
| Primeiro a 13; troca após 12; prorrogação com +2 (§7) | MT01–MT05 |
| Compras só em preparação; saldo suficiente (§6, `WEAPONS_AND_ECONOMY` §4) | EC01, EC02 |
| Teto de créditos; bônus de derrota limitado (§4) | EC03, EC04 |
| Pedido de arma: doador paga, sem transferência de créditos (aprovado) | EC05, EC06, EC10 |
| Limite de 2 utilitários por rodada (aprovado) | EC07 |
| Equipamento mantido ao sobreviver (§4) | EC08 |
| Recompensas de instalação e desativação (§4) | EC11 |
| Carga de Ultimate consumida na confirmação; devolução só em cancelamento válido (V2 doc 05, D-006) | AB01–AB04, AB07, AB08 |
| Supressão prevalece em empate (doc 06 do V1) | AB05 |
| Dados válidos por esquema; 12–15 armas; 6 categorias; preparação ≤ 5 s | DT01, DT02, DT05 |
| Parâmetros de economia coerentes entre simulador e referência | DT06 |

## 4. Critérios de aceite por sistema (modelo)
Cada sistema só é "aceito" quando tiver: regras documentadas; estado autoritativo definido; eventos de rede definidos; casos normais e limite; contrajogo e feedback; testes automatizados relevantes; critérios de desempenho; critérios de telemetria e privacidade; **aprovação explícita do responsável** (doc 13 do V2).

| Sistema | Critérios adicionais (propostos) |
|---|---|
| Rodada e partida | Todos os testes RR/MT passam no núcleo real; 10 mil partidas aleatórias sem estado inválido |
| Economia | Nenhum saldo negativo ou acima do teto em 10 mil partidas; idempotência de compras; pedido de arma sem transferência de créditos |
| Habilidades | Para cada habilidade: tabela de casos do contrato de 15 itens, cobrindo cancelamento, destruição, interferência, simultaneidade e reconexão |
| Armas | TTK medido em jogo dentro da faixa de EXEMPLO; tabela lida do servidor; rebobinamento validado em cenário determinístico |
| Rede | Correção p95 e máximo nos perfis de rede dentro de limites definidos **após o spike** |
| Segurança | Nenhuma informação oculta no snapshot do cliente (inspeção automática); comandos forjados rejeitados |
| Mapa | Sem linha reta acima do limite; todos os tempos de chegada dentro da meta; sem posição de instalação inválida |
| Interface | Checklist de acessibilidade (UI_SPEC §6) cumprido; legibilidade validada com jogadores |
| Matchmaking | Idempotência do resultado; assinatura do servidor exigida; simulação de fila revisada com dados reais |

## 5. Testes a escrever em seguida (backlog, em ordem)
1. Propriedade/aleatório do núcleo (invariantes de economia e rodada).
2. Replay determinístico: log de eventos → mesmo estado.
3. Teste de integridade do log de auditoria encadeado.
4. Casos-limite de cada habilidade do Controlador 1, Iniciadores e Sentinela, derivados do contrato.
5. Testes de vazamento de informação em snapshots (Eco Gravado, Lanterna, Sonar, Fio, Mapa de Ecos).
6. Matriz de interação habilidade × habilidade (depende da taxonomia aprovada, C-08).
7. Testes de rede e carga na engine escolhida.

## 6. Entrada e saída de marcos
| Marco (V2) | Entrada | Saída |
|---|---|---|
| M0 | Decisões aprovadas e spike nas engines | Engine escolhida pelo responsável com métricas registradas |
| M1–M2 | Núcleo de regras e testes em CI | Movimento, tiro e servidor autoritativo com critérios de rede atendidos |
| M3 | Regras de rodada e economia no núcleo real | Loop de rodada jogável com HUD mínima |
| M4 | Mapa 01 em blockout 3D | Métricas de tempo, visibilidade e equilíbrio de lado registradas |
| M5–M6 | Kit do Controlador 1 completo | Vertical slice com testes de abuso e telemetria |

## 7. Limitações
A referência prova consistência interna das regras escritas, **não** que as regras são boas para jogar. Nada aqui valida balanceamento, sensação de tiro, legibilidade, desempenho ou segurança em rede real.
