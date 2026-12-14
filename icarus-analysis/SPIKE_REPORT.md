# ICARUS — Relatório do spike técnico P1 (parcial)

**Data:** 2026-12-14 | **Estado:** RELATÓRIO PARCIAL. Não contém recomendação de engine. | **Gate G1:** NÃO atendido (ver seção 7).
**Base:** `PROTOTYPE_PLAN.md` (P1) e `TECHNICAL_PROPOSAL.md` (seção 7). Todos os parâmetros de teste são valores de **exemplo**, não decisões de design.

## 1. Resumo

- Foram executadas **quatro** medições da mesma lógica de netcode: simulação de referência em Python, núcleo C# em .NET 8, núcleo C# dentro do Unity 6000.7.0f1 (Editor) e o mesmo núcleo em um **build Windows com backend Mono** do Unity.
- **A lógica é consistente entre as execuções C#:** 52 de 52 campos de lógica foram idênticos no .NET, no Editor e no build. Isso valida o port, não o desenho do netcode.
- **A lógica não é gargalo no Unity:** no build, o servidor gasta em média 7–9 µs por tick (cerca de 0,05% do orçamento de 16.667 µs) e no pior tick medido 0,9 ms (cerca de 5%).
- **O Unreal Engine 5 não foi testado.** Nenhuma biblioteca de rede de nenhuma engine foi avaliada. Esforço, tempo de iteração, tamanho de build e licença não foram medidos.
- **Conclusão:** o critério de aceite do P1 ("cada candidata com as métricas registradas pelo mesmo método; nenhuma recomendação sem dados") **não foi cumprido**. Portanto **não há recomendação de engine**. A decisão (G1) segue do responsável e depende do que a seção 8 lista.

## 2. O que foi executado

| # | Execução | Ambiente | O que mede |
|---|---|---|---|
| 1 | `icarus-spike/netcode_reference_sim.py` (Python) | container de nuvem | lógica; define o cenário |
| 2 | `icarus-spike/unity/Harness` (.NET 8) | container de nuvem, Xeon 4 núcleos lógicos | mesma lógica em C#, fora do Unity |
| 3 | Unity **Editor** 6000.7.0f1, Mono | Windows 11, Ryzen 5 5500 (12 núcleos lógicos), 7,9 GB RAM | mesma lógica dentro do Editor |
| 4 | Unity **build Windows Player**, Mono, `-batchmode -nographics` | mesma máquina do item 3 | mesma lógica no Player, sem Editor |

Cenário comum (parâmetros de teste do `RUNBOOK.md`): 10 jogadores sintéticos, arena plana 40 × 40 m, 60 Hz, 60 s por execução, 3 sementes por perfil, 4 perfis de rede (RTT/jitter/perda: 0/0/0%, 50/5/0%, 100/20/1%, 150/30/3%), rebobinamento máximo de 12 ticks, interpolação de 6 ticks, fila de comandos de 5, 3 comandos por pacote, fumaça esférica de raio 3 m, barreira destrutível testada por comparação de ticks.

Arquivos de resultado: `icarus-spike/results/reference_sim.json`, `icarus-spike/unity/results/harness_dotnet.json`, `icarus-spike/results/unity_editor_run1.json`, `icarus-spike/results/unity_build_mono_run1.json`.

## 3. Resultados de netcode (idênticos nas execuções 2, 3 e 4)

Médias de 3 sementes de 60 s. "Ticks sem comando" e "descartes" são somas dos 10 jogadores por execução (36.000 ticks de jogador).

| Perfil | Correção média | Correção p95 | Correção máx. | Correções > 10 cm | Ticks sem comando | Descartes de fila | Acerto com rewind | Acerto sem rewind | Tiros no limite de rewind |
|---|---|---|---|---|---|---|---|---|---|
| ideal | 0 | 0 | 0 | 0% | 0 | 0 | 100% | 66,5% | 0 |
| 50 ms | 0,00001 m | 0 | 0,083 m | 0% | 26 | 0 | 100% | 48,7% | 0 |
| 100 ms | 0,0019 m | 0 | 0,250 m | 0,03% | 419 (1,2%) | 302 | 99,9% | 38,9% | 351 |
| 150 ms | 0,0113 m | 0,083 m | 0,333 m | 1,80% | 1.967 (5,5%) | 1.120 | 85,1% | 36,7% | 369 |

Demais métricas (iguais nos 4 perfis, salvo onde indicado):
- **Barreira destrutível** (2.000 casos): o servidor discorda do que o atirador viu em **44,25%** dos casos sem rebobinar o objeto e em **7,7%** com rebobinamento limitado a 12 ticks.
- **Posições inimigas retidas pela fumaça:** 14,1–14,6% com as 3 sementes das execuções C#. Com 16 sementes de 30 s, Python e C# deram 16,4–16,5% e 17,5–17,6%. O valor depende muito da semente, então trate-o como ordem de grandeza.
- **Banda:** cerca de 43 kbps por cliente. É o tamanho **modelado** do snapshot (16 + 14 × entidades), **não** foi medida em socket.
- **Segurança:** 4 de 4 aprovados (magnitude forjada limitada, duplicata descartada, fora de ordem aplicada por sequência, comando antigo descartado).

Concordância entre Python e C#: com 16 sementes × 30 s, acerto com rebobinamento 100 / 100 / 99,9 / 86,5% (Python) contra 100 / 100 / 99,9 / 86,6% (C#); sem rebobinar, diferenças de até 1,4 ponto percentual. O gerador de números aleatórios é diferente, então os valores não são idênticos.

## 4. Custo de CPU e memória da lógica do servidor

Tempo de CPU da lógica do servidor por tick (thread única, sem sockets, sem física e sem overhead da engine). Orçamento do tick a 60 Hz: 16.667 µs.

| Perfil | Média no build | Média no Editor | Média no .NET | Pico no build | Pico no Editor | Pico no .NET |
|---|---|---|---|---|---|---|
| ideal | 6,9 µs | 8,4 µs | 4,8 µs | 598 µs | 4.052 µs | 121 µs |
| 50 ms | 8,1 µs | 10,1 µs | 4,7 µs | 701 µs | 4.142 µs | 41 µs |
| 100 ms | 8,6 µs | 9,4 µs | 5,7 µs | 657 µs | 3.811 µs | 77 µs |
| 150 ms | 8,8 µs | 9,3 µs | 2,2 µs | 895 µs | 4.129 µs | 52 µs |

Leitura:
- O pico do Editor (cerca de 4 ms) cai para menos de 0,9 ms no build, então boa parte dele era overhead do Editor.
- O Mono é mais lento que o .NET 8. As máquinas e os processadores são diferentes, então a diferença não pode ser atribuída só ao runtime.
- **Memória:** 0,8–1,1 MB (build), 5,6–6,3 MB (Editor), 20,8 MB (.NET). Cada runtime mede o heap de um jeito, então esses números **não são comparáveis**.
- Um único tick de pico não diz nada sobre a causa. Não foi investigado se é coleta de lixo ou aquecimento.

## 5. Achados que importam para o desenho

Estes pontos vêm dos dados, mas valem só para o modelo simplificado do spike.
1. **Rebobinar o objeto dinâmico é necessário:** sem isso a barreira destrutível gerou 44% de discordância contra 7,7% com rebobinamento. O resto vem do limite de 12 ticks.
2. **150 ms de RTT é o ponto fraco no modelo:** 5,5% dos ticks sem comando, 1.120 descartes de fila, 85% de acerto com rebobinamento e 1,8% de correções acima de 10 cm. Os valores de fila (5), buffer e limite de rebobinamento são de teste e são os primeiros candidatos a ajuste.
3. **Sem rebobinamento o acerto cai para 37–66%** no modelo, o que confirma a necessidade da compensação de latência.
4. **O filtro de visibilidade é barato nesta escala** (esfera e 10 jogadores). Não existe ainda geometria de mapa, então o custo real depende da regra C-09 (fumaça e geometria), que está em aberto.

## 6. Limitações (leia antes de usar qualquer número)

- **Mede só a lógica**, com rede simulada **em processo**. Não há sockets, serialização, camada de transporte nem biblioteca de rede de nenhuma engine (Netcode for GameObjects, Netcode for Entities, Fish-Net, Photon ou replicação do Unreal).
- **O "acerto com rewind" é alto por construção:** o ponto de mira vem do histórico do próprio servidor. O número mede sobretudo o limite de rebobinamento e a rejeição de origem, não a precisão em jogo real.
- A "barreira" é um teste estatístico de comparação de ticks, **não** uma simulação espacial de objeto.
- Autor único: o modelo, o código Python e o código C# foram escritos pelo mesmo autor. A concordância entre eles mostra que o port é fiel, **não** que o modelo representa um jogo real.
- Uma versão do Unity (6000.7.0f1), só backend **Mono** (não IL2CPP), só alvo Windows Player, sem o alvo *Dedicated Server*.
- 10 jogadores, 1 partida, thread única. Não há física, animação, mapa, habilidades, anticheat, carga de várias partidas nem rede real.
- Sem GPU no build headless (`Null Device`), o que é esperado.
- O Editor roda com overhead; use o build como referência.
- **Unreal Engine 5: nada foi feito.** A máquina informa 7,9 GB de RAM, o que pode inviabilizar o Editor do Unreal.

## 7. Situação frente ao critério do P1 (`PROTOTYPE_PLAN.md`)

| Item exigido | Situação |
|---|---|
| Servidor headless com 10 clientes | Simulado em processo; no Unity rodou como Player headless. **Parcial** |
| Movimento com previsão e reconciliação | Lógica medida. **Parcial** (sem engine de movimento nem Dash) |
| Hit-scan com rebobinamento de jogadores e de um objeto dinâmico | Lógica medida; objeto = teste de ticks. **Parcial** |
| Fumaça opaca com visibilidade validada no servidor | Lógica medida (esfera). **Parcial** |
| Simulador de perda/jitter/latência | Feito, em processo. **Cumprido** |
| CPU e memória por partida | CPU da lógica medida; memória não comparável. **Parcial** |
| Banda por cliente | Modelada, não medida. **Parcial** |
| Divergência pós-reconciliação | Medida. **Cumprido** |
| Atraso de entrada ao tiro | **Não medido** |
| Tempo de iteração, tamanho de build, esforço | **Não medidos** |
| Mesmo método em **cada** candidata | **Não cumprido** (só o Unity foi executado; Unreal não) |
| Recomendação baseada em dados | **Não emitida** |

## 8. O que falta para fechar o P1

| # | Pendência | Quem pode fazer | Observação |
|---|---|---|---|
| 1 | Portar e executar o mesmo cenário no Unreal Engine 5 | assistente escreveu o código inicial (`icarus-spike/unreal/`, núcleo C++ verificado: 52/52 campos iguais ao build Unity); o responsável compila e executa | **Módulo Unreal nunca compilado.** RAM de 7,9 GB é um risco para o Editor; o responsável decidiu tentar assim mesmo (D-015) |
| 2 | Avaliar ao menos uma biblioteca de rede por engine (por exemplo Netcode for GameObjects ou Fish-Net no Unity; replicação nativa no Unreal) | desenvolvedor, com o código do spike como base | É o que de fato informa sobre previsão, reconciliação e rebobinamento prontos ou a escrever |
| 3 | Preencher esforço e build (`esforco`, `build`): horas por etapa, tempo de iteração, tamanho de build (tamanho da pasta `IcarusBuild`) | responsável | Dado que só quem executa conhece |
| 4 | Verificar termos de licença e preços de cada engine **na data** e preencher `licenca_*` | responsável | O Unity Hub avisou mudança de termos em 30 de junho de 2026 |
| 5 | Informar equipe, experiência por linguagem/engine e orçamento | responsável | Pesa na escolha e nunca foi informado |
| 6 | Medir também IL2CPP e o alvo Dedicated Server, e repetir em máquina com mais memória | responsável | Opcional |
| 7 | Medir atraso de entrada ao tiro e banda com sockets reais | desenvolvedor | Exige a biblioteca de rede do item 2 |

## 9. Como a recomendação será construída (PROPOSTA)

Sem valores-limite, porque não existe baseline que os justifique. Quando os itens 1–5 estiverem registrados, comparo as engines nestas dimensões e mostro os dados lado a lado:
1. Segurança do comando (4 testes), divergência e acerto com rebobinamento nos 4 perfis.
2. Custo de CPU e memória por partida, compatível com o orçamento de servidor (a definir com o responsável).
3. Esforço e tempo de iteração para a equipe real.
4. O que cada biblioteca de rede entrega pronto e o que exige escrever.
5. Licença e custo.
Os pesos de cada dimensão são **decisão do responsável**. Nenhuma engine é escolhida por mim.

## 10. Problemas encontrados no próprio código do spike

- Primeira versão do botão de benchmark falhou no Unity: `SystemInfo` foi chamado dentro de uma thread de segundo plano, o que o Unity proíbe. **Corrigido**, e o benchmark rodou depois no Editor e no build.
- A visualização ao vivo ficou com texto sobreposto porque a cena não tem câmera para limpar a tela. **Corrigido** no repositório (fundo pintado a cada quadro); o responsável pode ainda ter a versão anterior.
- Aviso de método obsoleto (`FindObjectOfType`): trocado por `FindAnyObjectByType`.
- A camada de Unity foi verificada contra um Unity falso escrito por mim, e só depois no Unity real, onde o primeiro erro real apareceu na execução do benchmark.

## 11. Como reproduzir

- Python: `python3 -I icarus-spike/netcode_reference_sim.py --seconds 60 --seeds 3`
- .NET 8: `dotnet run -c Release -- --seconds 60 --seeds 3 --out resultado.json` dentro de `icarus-spike/unity/Harness`
- Unity (Editor): copiar `icarus-spike/unity/Assets/IcarusSpike` para `Assets`, dar Play e usar o botão de benchmark
- Unity (build Windows, Mono): `Icarus FPS.exe -batchmode -nographics -icarus-spike -spike-out resultado.json`
- Comparação de arquivos: `python3 -I icarus-spike/compare_results.py ue5.json unity.json`

## 12. Perguntas ao responsável (não bloqueiam o relatório)

Respondidas pelo responsável (D-015): equipe = o responsável e o assistente de IA; vai tentar o Unreal na mesma máquina; sem preferência de biblioteca de rede; o Unreal continua candidato.
Ainda em aberto:
1. Orçamento (servidores, licenças, anticheat).
2. Linguagens e engines que o responsável já domina.
3. Qual biblioteca de rede avaliar no Unity e no Unreal.
