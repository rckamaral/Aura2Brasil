# ICARUS — Matchmaking, ranqueamento e progressão (rascunho)

**Estado:** PROPOSTA. Valores EXEMPLO. As simulações abaixo usam um modelo de brinquedo (habilidade verdadeira conhecida, resultado por curva logística) e **não preveem comportamento real**. Calibrar com dados reais exige uma base de jogadores e telemetria.
**Base:** regras de rodada, abandono e remake (`ROUND_RULES.md`), auditoria e recurso (doc 12 do V2), autoridade do servidor, privacidade proporcional. Monetização continua pendente; **não presumir pay-to-win**.
**Dependências:** o backend (contas, serviço de filas, persistência) não foi escolhido (T-10). Nada aqui o decide.
**Ferramenta:** `icarus-tools/matchmaking_sim.py`; resultados em `results/matchmaking_sim.md`.

## 1. Filas
| Fila | Descrição | Estado |
|---|---|---|
| Não ranqueada | Partida 5v5 sem efeito em rank; permite grupos mistos | PROPOSTA |
| Ranqueada | Mesmas regras, afeta rank; restrições de grupo | PROPOSTA |
| Sala personalizada / treino | Partida privada sem rank | **PENDENTE** (modos alternativos não foram aprovados) |

## 2. Modelo de rating
- **MMR oculto por jogador** com incerteza (Elo com incerteza no estilo de Glicko, simplificado): sobe ou desce conforme o resultado e o rating esperado dos times.
- **Rating do time** = média do MMR dos 5 jogadores; equipes formadas para equilibrar a soma.
- **Entrada de dados:** vitória/derrota e uma pequena parcela pelo saldo de rodadas (EXEMPLO). **Desempenho individual (abates etc.) fora do cálculo**, para não incentivar estatística em detrimento do objetivo.
- **Rank visível:** 8 divisões com 3 subníveis cada (EXEMPLO; nomes visuais pendentes) mais um topo por posição. O MMR não é exibido.
- **Colocação:** 5 partidas com incerteza alta; sem rank visível até concluir.
- **Temporadas:** 3 meses (EXEMPLO), com reinício parcial (puxa o MMR 30% para a média).
- **Inatividade:** incerteza aumenta com o tempo parado; rank não cai por inatividade nesta versão.

## 3. Busca de partida (proposta)
- Janela inicial de ±75 pontos de MMR, crescendo 25 pontos a cada 10 s de espera até ±400 (EXEMPLO).
- **Região:** escolhe a região que minimize o pior ping do grupo; **limite de ping de aviso** (EXEMPLO 80 ms) e de exclusão (EXEMPLO 150 ms) por jogador.
- **Grupos:** até 5; em ranqueada, limite de diferença de MMR entre membros do grupo (EXEMPLO ±1 divisão para 3 ou mais) e grupos de 4 ou 5 enfrentam preferencialmente grupos semelhantes (PROPOSTA a validar com população).
- **Confirmação de partida:** 15 s para aceitar; recusa ou timeout gera penalidade leve de fila.
- **Preenchimento (backfill):** permitido em não ranqueada; em ranqueada só antes da 3ª rodada (EXEMPLO).

## 4. Resultados das simulações
## Experimento 1: convergência do rating (2.000 jogadores; habilidade verdadeira ~ N(1500, 250))

| Partidas por jogador | Correlação rating × habilidade | Erro absoluto médio (pontos) |
|---|---|---|
| 0 | 0.00 | 202 |
| 5 | 0.30 | 193 |
| 10 | 0.38 | 188 |
| 20 | 0.50 | 176 |
| 30 | 0.58 | 167 |
| 50 | 0.66 | 153 |

Sensibilidade ao fator K (correlação após 10 / 30 partidas):

- K×2.2: 0.38 / 0.58
- K×4.0: 0.38 / 0.58
- K×6.0: 0.38 / 0.56
- K×9.0: 0.36 / 0.57

## Experimento 2: fila vs população simultânea (janela inicial ±75, +25 a cada 10 s, teto ±400)

| Jogadores simultâneos | Partidas formadas | Espera mediana (s) | Espera p90 (s) | Dispersão média dos 10 (pontos) | Diferença média entre times (pontos) | Vantagem média do favorito (p.p.) | Ainda na fila |
|---|---|---|---|---|---|---|---|
| 100 | 64 | 175 | 575 | 400 | 8 | 1.2 | 7 |
| 300 | 189 | 90 | 265 | 261 | 6 | 0.9 | 17 |
| 1000 | 675 | 35 | 110 | 176 | 4 | 0.5 | 30 |
| 3000 | 1999 | 10 | 45 | 143 | 3 | 0.5 | 26 |
| 10000 | 6638 | 5 | 15 | 128 | 3 | 0.5 | 38 |

**Leitura (com os limites do modelo):**
1. **O rating converge devagar em 5v5.** Cada partida traz pouca informação sobre cada indivíduo. Com 30 partidas a correlação rating × habilidade ficou em ~0,58 e com 50 em ~0,66; **variar o fator K quase não mudou isso**. Para convergir mais rápido seria preciso mais informação por partida (por exemplo, desempenho individual ou saldo de rodadas), o que traz o risco de incentivar estatísticas em detrimento do objetivo. Decisão para o responsável.
2. **Há um piso de população por região.** Com ~100 jogadores simultâneos, a espera mediana chega a ~175 s (p90 ~575 s) e a dispersão de habilidade dos 10 jogadores a ~400 pontos. Com ~1.000, a espera mediana é ~35 s e a dispersão ~176. Com 3.000 ou mais, a espera é ~10 s e a dispersão ~143. **Abaixo de ~1.000 simultâneos por região a qualidade de partida e o tempo de fila degradam**; isso pesa no plano de lançamento regional.
3. A vantagem média do favorito entre times ficou baixa (<1,5 p.p.), mas isso só mede a diferença de rating entre equipes, não a diferença individual dentro delas.

## 5. Penalidades e integridade (alinhado ao doc 12 do V2)
- **Abandono:** o servidor registra desconexão sem reconexão dentro da janela (`ROUND_RULES.md` §9). Escalonamento de EXEMPLO em 7 dias: 1ª ocorrência aviso; 2ª restrição de fila de 10 min; 3ª de 30 min; 4ª ou mais de 2 h. São **restrições preventivas revisáveis** (doc 03/12), não penalidade definitiva; **banimentos definitivos exigem decisão humana** e o processo de recurso.
- **Nada é "culpa" automática:** quedas de servidor (por fim de infraestrutura) não punem; remake invalida sem alterar rank.
- **Anti-boosting e conluio:** o log de auditoria (pedidos de arma, eventos de rodada, grupos) alimenta detecção; sinais viram alerta para investigação, não punição automática.
- **Smurfs:** incerteza alta nas primeiras partidas e subida rápida; **sem exigir telefone ou documento** nesta proposta (decisão de privacidade vs fraude fica ao responsável).
- **Denúncias:** a partir do placar e do resultado; política de denúncias falsas pendente (doc 12).

## 6. Progressão (não competitiva)
- **Nível de conta** por experiência de participação e partidas concluídas (EXEMPLO), sem efeito em gameplay.
- **Recompensas:** apenas cosméticos e identidade (títulos, cartões, adesivos), sem armas, habilidades ou vantagens (PROPOSTA coerente com "não presumir pay-to-win").
- **Personagens:** os 6 do protótipo ficam **todos disponíveis desde o início** (PROPOSTA), pois a seleção já oferece poucas opções.
- **Maestria de personagem:** cosmética, opcional.
- **Monetização:** pendente. Não depende de nada aqui, mas qualquer loja precisa respeitar que cosméticos não alteram hitbox, silhueta competitiva nem identificação de habilidades (doc 10 do V2).

## 7. Serviços e contratos (esboço, sem escolher tecnologia)
Estados de um jogador na fila: `Ocioso → NaFila → PartidaEncontrada → Aceitando → AlocandoServidor → Carregando → EmPartida → PosPartida`, com saídas por cancelamento, recusa, timeout e falha de alocação (voltam a `NaFila` com prioridade, sem penalidade de abandono).
- **Entradas do serviço:** ticket de fila (id da conta, grupo, região, ping medido, MMR, modo).
- **Saídas:** proposta de partida, servidor alocado, tokens de entrada assinados com expiração.
- **Resultado:** o **servidor de jogo** envia o resultado **assinado**; o serviço de rating o aplica **de forma idempotente** (chave por id de partida) e **transacional**; resultados duplicados são ignorados.
- **Anti-cheat e auditoria:** o resultado só vale se a partida não estiver sinalizada; o log técnico é separado do de rating.
- **Dados mantidos (mínimos):** id da conta, MMR e incerteza, histórico de partidas (retenção a definir), região e ping. **Sem** conteúdo de chat nem de voz por padrão.

## 8. Testes propostos
1. Unitários do cálculo de rating (casos: vitória esperada, derrota esperada, grupos desiguais, abandono, remake).
2. Idempotência: o mesmo resultado enviado 2 vezes altera o rating uma vez.
3. Simulação de fila com populações de 100 a 10.000 e distribuições de habilidade variadas; revisar limites de janela.
4. Falha de alocação, queda do serviço e retomada da fila.
5. Teste de integridade: resultado sem assinatura do servidor de jogo é rejeitado.
6. Testes de privacidade: nenhuma consulta retorna dados fora da necessidade funcional.

## 9. Itens que continuam sem definição
Nomes e visual dos ranks; população-alvo e regiões do lançamento; política de denúncias e moderação; tamanho de grupo na ranqueada por região; limites de ping definitivos; recompensas concretas; economia de cosméticos; torneios e formato competitivo; espectador; requisitos legais por mercado (LGPD, GDPR, menores).

## 10. Perguntas (não bloqueiam o próximo bloco)
1. O rating pode usar o saldo de rodadas (e, se quiser, desempenho individual com peso baixo) para convergir mais rápido, ou prefere somente vitória e derrota?
2. Qual é a população esperada por região no lançamento? Isso decide se vale ter filas separadas por região.
3. Aceita todos os personagens liberados desde o início e progressão só cosmética?
