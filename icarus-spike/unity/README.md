# ICARUS P1 — código inicial do spike em Unity (C#)

**Estado:** PROPOSTA / DESCARTÁVEL. Parâmetros de teste do `RUNBOOK.md`, não decisões de design.

## O que é e o que NÃO é
- É o cenário do spike (10 clientes sintéticos + servidor autoritativo; previsão e reconciliação; descarte de duplicatas; tiro hitscan com rebobinamento de jogadores e barreira; fumaça com filtro de visibilidade; testes de segurança) escrito em C# e portado da referência Python.
- Roda **dentro do Unity**, com uma visualização ao vivo e um benchmark que grava o JSON no formato de `results_template.json`.
- **NÃO avalia o netcode do Unity** (Netcode for GameObjects/Entities, Fish-Net, Photon) nem sockets reais. A rede é simulada em processo. Ele mede a lógica e o custo dela no runtime do Unity (Mono/IL2CPP). Avaliar uma biblioteca de rede exige portar este núcleo para ela.
- `esforco` e `build` do JSON ficam `null`: só você mede (horas, tamanho de build, tempo de iteração). Licença também: confira os termos na data e preencha `licenca_*`.

## Estrutura
```
Assets/IcarusSpike/
  Core/      lógica pura (sem UnityEngine), compartilhada com o harness .NET
  Runtime/   SpikeLiveView (visualização + botão de benchmark), SpikeBenchmark, modo headless
  Editor/    menu ICARUS/Spike e ponto de entrada -executeMethod
Harness/     console .NET 8 que compila o MESMO Core fora do Unity
```

## Como rodar no Unity
1. Instale o **Unity Hub** e um Editor (**Unity 6 LTS** ou **2022.3 LTS**). Para uso pessoal a página oficial indica gratuito; confira os termos.
2. Crie um projeto novo (qualquer template 3D).
3. Copie a pasta `Assets/IcarusSpike` deste repositório para a pasta `Assets` do projeto.
4. Abra uma cena vazia e dê **Play**. O componente se cria sozinho e mostra a arena vista de cima:
   - quadrado cheio = posição real no servidor (vermelho = time A, azul = time B);
   - contorno verde = posição **prevista** do cliente 0 (afasta-se do quadrado quando há correção);
   - contorno cinza = inimigos recebidos pelo cliente 0 (somem atrás da fumaça, o círculo cinza);
   - botões trocam o perfil de rede (ideal, 50, 100, 150 ms) e reiniciam com outra semente.
5. **Benchmark:** botão "Rodar benchmark e salvar JSON" (60 s × 3 sementes × 4 perfis, bem mais rápido que tempo real). O caminho do arquivo aparece no painel. Ou use o menu **ICARUS ▸ Spike ▸ Rodar benchmark** (salva `results/unity_editor.json` na pasta do projeto).

## Medição de verdade
O Editor adiciona overhead. Para números que valham: faça um **build** (Mono e, se possível, IL2CPP; idealmente alvo *Dedicated Server*) e rode:
```
./Servidor -batchmode -nographics -icarus-spike -spike-out resultados/unity.json -spike-seconds 60 -spike-seeds 3
```
Em modo batch no Editor:
```
Unity -batchmode -nographics -quit -projectPath <projeto> -executeMethod Icarus.Spike.Editor.SpikeBatch.Run -spikeOut results/unity.json
```
Depois: `python3 -I compare_results.py results/ue5.json results/unity.json` (veja o `RUNBOOK.md`).

## Verificação feita (e o que NÃO foi verificado)
| Item | Situação |
|---|---|
| `Core/` compila e roda no .NET 8 (`Harness/`) | **Verificado.** 60 s × 3 sementes × 4 perfis executados; 4/4 testes de segurança passaram |
| Resultados do C# vs referência Python | **Comparados.** Com 16 sementes × 30 s concordam: acerto com rebobinamento 100 / 100 / 99,9 / 86,6% (C#) contra 100 / 100 / 99,9 / 86,5% (Python); retidas pela fumaça 17,6% contra 16,5%. RNG diferente, então os valores não são idênticos. Com só 3 sementes, as posições retidas diferiram (14,3% contra 20,7%) por variância das trajetórias |
| `Runtime/` e `Editor/` (camada Unity) | **Compilam apenas contra um Unity FALSO** escrito por mim de memória, para checar sintaxe e tipos. **Nunca foram compilados nem executados no Unity real.** Podem ter erros de API; me mande a mensagem exata do Console |
| Camada Unity no Unity 6.7 real | **Compilou sem erro** e a visualização ao vivo rodou (confirmado pelo usuário em print). O botão de benchmark falhou na 1ª versão (`SystemInfo` chamado fora da thread principal); corrigido, ainda sem nova confirmação |
| `.asmdef` | Escritos à mão, não abertos no Unity |
| Visualização ao vivo | Nunca vista rodando; o layout IMGUI pode precisar de ajuste |
| `FindObjectOfType` | Pode gerar aviso de "obsoleto" no Unity 6; não impede a compilação |

## Diferenças em relação à referência Python
- RNG próprio (SplitMix64): mesma semente dá a mesma sequência no .NET e no Unity, mas não a do Python.
- Escolha do alvo do tiro por sorteio com rejeição (a referência usava `rng.choice`).
- `Sanitize` trata NaN/Infinito como (0,0); a referência não tratava.
- O tempo de CPU é só da lógica do servidor, em thread única, sem sockets e sem overhead da engine; não representa um servidor dedicado real.
