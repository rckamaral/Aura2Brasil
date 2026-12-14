# ICARUS — P1: roteiro para executar o spike nas engines

**Quem executa:** o responsável, em máquina com licença das engines. **Estado:** PROPOSTA de protocolo. Nenhum resultado existe ainda; a tabela em branco está em `README.md`.
**Regra:** registre só números medidos. Se algo não foi possível medir, escreva `null` e o motivo. Não estime.

## 0. Antes de começar
Registre em `results_template.json` (campo `ambiente`): sistema operacional, CPU, RAM, GPU, versão de cada engine, biblioteca de rede usada no Unity (ex.: Netcode for Entities, Fish-Net, Photon), versões e **termos de licença verificados na data** (preço, royalties, limites).
Candidatas: **Unreal Engine 5** e **Unity** (as do doc 06; a stack própria não será avaliada, D-004).
Reserve um **tempo fixo igual** para cada engine (sugestão: o mesmo número de dias) e anote o tempo gasto em cada etapa.

## 1. Cenário comum (idêntico nas duas engines)
Os parâmetros abaixo são **de teste**, os mesmos da simulação de referência (`netcode_reference_sim.py`), para que os números sejam comparáveis. Não são decisões de design.

| Item | Valor |
|---|---|
| Jogadores | 10 clientes (reais ou sintéticos) contra 1 servidor dedicado headless |
| Mundo | Arena plana 40 × 40 m, sem obstáculos |
| Taxa de simulação do servidor e de snapshots | 60 Hz (se a engine não suportar, registre a taxa real) |
| Velocidade | 5 m/s; entrada do cliente 1 comando por tick |
| Entrada sintética | A cada 30 ticks, nova direção aleatória (85% movimento, 15% parado); semente fixa por execução (1, 2, 3) |
| Duração | 60 s por execução, 3 sementes por perfil |
| Perfis de rede (RTT / jitter / perda) | ideal 0/0/0%; 50 ms/5 ms/0%; 100 ms/20 ms/1%; 150 ms/30 ms/3% |
| Redundância | Cada pacote do cliente leva os 3 últimos comandos |
| Tiro | A cada 90 ticks por cliente, em um adversário aleatório; hitscan; raio do alvo 0,4 m; interpolação do cliente 6 ticks; rebobinamento máximo 12 ticks |
| Objeto dinâmico | Uma barreira destrutível que bloqueia tiros; destruída em tick fixo; teste de acordo entre o que o atirador viu e o que o servidor decidiu |
| Fumaça | Esfera opaca de raio 3 m no centro (20, 20); teste de linha de visão no servidor; filtro de relevância com tolerância de 9 ticks |
| Segurança | Comando com magnitude forjada, duplicado, fora de ordem e antigo |

## 2. O que implementar (mínimo)
1. Servidor dedicado headless e 10 clientes (podem ser instâncias sintéticas sem render).
2. Movimento com **previsão no cliente e reconciliação** pelo estado do servidor.
3. Comandos com ID de sequência; servidor descarta duplicatas e aplica por ordem.
4. Hitscan com rebobinamento de **jogadores e da barreira**.
5. Fumaça opaca com linha de visão validada no servidor e **filtro de informação** (o cliente não recebe posição de inimigo que não deveria ver).
6. Simulador de rede (latência, jitter, perda, duplicação, reordenação) entre cliente e servidor.

## 3. O que medir (definições iguais à referência)
| Métrica | Definição |
|---|---|
| Correção média, p95 e máxima (m) | Distância entre a posição prevista do cliente imediatamente antes e depois de aplicar cada snapshot; ignore os primeiros 60 snapshots |
| Correções acima de 10 cm (%) | Fração de snapshots com correção > 0,10 m |
| Ticks sem comando no servidor e comandos descartados por fila cheia | Contadores do servidor (fila máxima de 5) |
| Acerto com e sem rebobinamento (%) | Fração de tiros que o atirador viu acertar e que o servidor confirma, com rebobinamento ligado e desligado |
| Tiros no limite de rebobinamento | Quantidade em que o tick de visão foi limitado a 12 ticks |
| Desacordo da barreira com e sem rebobinar o objeto | Fração dos casos em que o servidor discorda do que o atirador viu |
| Posições inimigas retidas pelo filtro (%) | Fração de entradas inimigas não enviadas por fumaça |
| Banda por cliente (kbps) | Medida na camada de rede, snapshot + comandos, por perfil |
| Segurança | Aprovado/reprovado para: magnitude forjada limitada, duplicata descartada, fora de ordem aplicada por sequência, antigo descartado |
| Servidor | CPU (núcleos médios e pico) e memória por partida de 10 jogadores |
| Esforço | Horas para chegar a cada item; linhas de código; dificuldade de estender o movimento para Dash (nota qualitativa justificada) |
| Build | Tamanho do build de servidor e de cliente; tempo de compilação incremental e de iteração (editar e ver o resultado) |

Referência (simulação, **não é engine**): `icarus-spike/results/reference_sim.json`. Serve só para comparar a ordem de grandeza e checar a lógica; as engines podem diferir.

## 4. Como entregar os resultados
1. Preencha uma cópia de `results_template.json` por engine (`results/ue5.json`, `results/unity.json`).
2. Rode `python3 -I compare_results.py results/ue5.json results/unity.json`; ele lista campos faltantes e monta a tabela de comparação.
3. Me envie os dois JSONs (ou o texto da tabela) e quaisquer observações de dificuldade. Eu comparo, aponto problemas e escrevo a recomendação de engine **com os dados registrados**; a decisão continua sendo sua.

## 5. Critérios para a recomendação (propostos)
- Todos os testes de segurança aprovados.
- Correção p95 e acerto com rebobinamento em níveis aceitáveis nos 4 perfis, com a barreira concordando.
- Custo de CPU/banda compatível com o orçamento de servidor (a definir com você após ver os números).
- Esforço e tempo de iteração compatíveis com a equipe.
- Licença e custos compatíveis com o orçamento.
Nenhum limite numérico foi fixado aqui, porque não existe baseline medido.

## 6. Cuidados
- Não compare resultados com tick rates diferentes sem registrar.
- Use a mesma máquina e a mesma carga de fundo nas duas engines.
- Desative trace e gravações pesadas durante a medição de CPU.
- Guarde logs brutos e as sementes usadas.
