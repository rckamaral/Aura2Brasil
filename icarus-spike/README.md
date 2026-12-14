# ICARUS — P1 Spike de engines

**Estado do P1: PARCIAL.** Autorizado em `DECISION_LOG.md` (D-004).
Nada aqui escolhe engine, tick rate ou netcode: todos os parâmetros são valores de teste.

## O que NÃO foi feito
- **Unreal Engine 5 e Unity não foram avaliadas.** Este ambiente não consegue instalá-las: o proxy bloqueia `unity.com`, `download.unity3d.com` e `cdn.unrealengine.com` (HTTP 403), e os editores exigem conta/licença e GPU. Não há nenhuma métrica de engine neste diretório.

## O que foi feito
`netcode_reference_sim.py` é uma simulação de referência **independente de engine** (Python, determinística, 10 clientes simulados). Ela valida a lógica que as duas engines precisarão reproduzir e fixa os critérios de comparação.

Comando: `python3 -I netcode_reference_sim.py --seconds 60 --seeds 3` (resultado bruto em `results/reference_sim.json`).

Cobre: movimento com previsão e reconciliação, comandos com ID de sequência (duplicata/ordem/atraso), tiro com rebobinamento (lag comp), barreira destrutível como objeto dinâmico, fumaça esférica e filtragem de visibilidade no servidor.

### Parâmetros de teste (não são decisões)
Servidor e snapshots a 60 Hz; velocidade 5 m/s; interpolação de 6 ticks (100 ms); rebobinamento máximo de 12 ticks (200 ms); tolerância de origem do tiro 0,5 m; redundância de 3 comandos por pacote. Perfis de rede (RTT/jitter/perda): ideal; 50 ms/5/0%; 100 ms/20/1%; 150 ms/30/3%. Médias de 3 sementes de 60 s.

### Resultados (simulação, não engine)

| Perfil | Correção média / p95 / máx (m) | Correções >10 cm | Acerto c/ lag comp | Acerto sem lag comp | Tiros no limite do rebobinamento |
|---|---|---|---|---|---|
| ideal | 0 / 0 / 0 | 0% | 100% | 68% | 0 de 385 |
| 50 ms | 0 / 0 / 0,08 | 0% | 100% | 51% | 0 de 385 |
| 100 ms | 0,002 / 0 / 0,19 | 0,05% | 99,8% | 42% | ~359 de 381 |
| 150 ms | 0,011 / 0,08 / 0,36 | 1,8% | 86% | 38% | ~375 de 378 |

- **Barreira destrutível:** sem rebobinar o estado do objeto, o servidor discordou do que o atirador viu em 865 de 2000 casos (43%). Com rebobinamento, 132 (6,6%), todos por causa do limite de 200 ms.
- **Segurança de comando:** passou nos 4 testes (magnitude forjada limitada, duplicata descartada, fora de ordem aplicada por sequência, sequência antiga tardia descartada).
- **Visibilidade:** o servidor reteve cerca de 21% das posições inimigas por causa da fumaça (com tolerância de 150 ms). Cada snapshot ficou em ~80 bytes (estimativa por contagem de campos, ~41 kbps por cliente a 60 Hz).

### O que isso mostra e o que não mostra
- Mostra: (1) lag comp sem estado dinâmico quebra o acordo entre cliente e servidor; (2) o limite de rebobinamento interage com RTT e interpolação, e com 100 ms de RTT mais 100 ms de interpolação o limite de 200 ms já fica no extremo; (3) a filtragem de visibilidade no servidor é viável em lógica simples.
- **Não** mostra: desempenho de CPU de servidor real (os tempos em Python não são representativos), qualidade do netcode de nenhuma engine, física real, nem a fumaça com geometria de mapa (decisão C-09 pendente).
- O acerto "com lag comp" é alto por construção (o alvo da mira vem do mesmo histórico). O valor do teste está na comparação com/sem rebobinamento e na sensibilidade ao limite, não no percentual absoluto.

## Protocolo para as engines (a executar em máquina com licença)
Implementar o mesmo cenário em cada candidata e registrar na tabela abaixo:
1. Servidor headless com 10 clientes (reais ou sintéticos).
2. Movimento FPS com previsão/reconciliação, mesmos perfis de rede.
3. Tiro hit-scan com rebobinamento de jogadores e de uma barreira destrutível.
4. Fumaça esférica com visibilidade validada no servidor e filtragem de relevância.
5. Mesmos testes de comando forjado/duplicado/fora de ordem.

| Métrica | Unreal Engine 5 | Unity (e camada de rede escolhida) |
|---|---|---|
| CPU do servidor por partida (núcleos, tick) | — | — |
| Memória do servidor | — | — |
| Banda por cliente | — | — |
| Correção p95 e máx (mesmos perfis) | — | — |
| Acerto com/sem lag comp, concordância da barreira | — | — |
| Esforço para estender movimento (Dash) | — | — |
| Tempo de iteração do desenvolvedor | — | — |
| Tamanho do build de servidor e de cliente | — | — |
| Versão, licença/custo verificados | — | — |

Preencher só com números medidos. Em Unity é preciso registrar qual biblioteca de rede foi usada.
