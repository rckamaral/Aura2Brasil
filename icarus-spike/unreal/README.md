# ICARUS P1 — código inicial do spike em Unreal Engine 5 (C++)

**Estado:** PROPOSTA / DESCARTÁVEL. Parâmetros de teste do `RUNBOOK.md`, não decisões de design.

## O que é e o que NÃO é
- É o mesmo cenário do spike do Unity (10 clientes sintéticos + servidor autoritativo; previsão e reconciliação; descarte de duplicatas; hitscan com rebobinamento de jogadores e barreira; fumaça com filtro de visibilidade; testes de segurança), em **C++**, com os mesmos números de semente.
- Roda **dentro do Unreal**: visualização ao vivo (HUD) e benchmark que grava o JSON no formato de `results_template.json`.
- **NÃO avalia a replicação do Unreal** (replicação nativa, Iris, Mover/CharacterMovement em rede) nem sockets reais. A rede é simulada em processo. Mede a lógica e o custo dela em C++ dentro do Unreal.
- `esforco`, `build` e `licenca_*` ficam `null`: só você mede/preenche.

## Verificação feita (e o que NÃO foi verificado)
| Item | Situação |
|---|---|
| `SpikeCore/IcarusSpikeCore.h` (núcleo C++17, sem Unreal) | **Verificado.** Compila com `g++ -Wall -Wextra -Wshadow -Wconversion` sem avisos e roda o cenário completo (60 s × 3 sementes × 4 perfis) |
| Resultado do núcleo C++ vs build Unity (Mono) | **52 de 52 campos de lógica idênticos**; 4/4 testes de segurança aprovados |
| Módulo Unreal (`IcarusSpike.cpp`, `IcarusSpikeRunner`, `IcarusSpikeGameMode`, `IcarusSpikeHUD`, `.Build.cs`) | **Nunca compilado, nem contra um Unreal falso.** Escrito de memória da API do UE5. Pode ter erros de nome/assinatura que dependem da versão da engine |
| HUD ao vivo | Nunca visto rodando |
| Compilação com MSVC | Não testada (só g++); o cabeçalho do núcleo desliga alguns avisos do MSVC por precaução |

Se der erro de compilação, copie as mensagens de erro (janela **Output Log** do Unreal ou **Lista de Erros** do Visual Studio) e me mande: eu corrijo.

## Pré-requisitos (Windows)
1. **Epic Games Launcher** com uma conta Epic e o **Unreal Engine 5** instalado (use a versão estável mais recente; anote a versão).
2. **Visual Studio 2022 Community** com as cargas **"Desenvolvimento para desktop com .NET"** e **"Desenvolvimento de jogos com C++"** (inclua o Windows SDK). Sem ele o Unreal não compila código C++.
3. **Espaço em disco e RAM:** a engine e o Visual Studio ocupam dezenas de GB, e o primeiro build é demorado. Sua máquina tem 7,9 GB de RAM, abaixo do recomendado pela Epic. Se o Editor travar, se faltar memória na compilação ou se o build levar muito tempo, **registre isso**: é um dado do spike (esforço e tempo de iteração).
4. **Verifique os termos de licença do Unreal na data** e anote em `licenca_*` do JSON.

## Passo a passo
1. No Epic Games Launcher, abra o **Unreal Engine** (aba da biblioteca) e clique em **Launch**.
2. Em **Games**, escolha **Blank**. Em *Project Defaults* marque **C++** (não Blueprint), desmarque *Starter Content*, nome do projeto **`IcarusSpike`** (exatamente assim), pasta por exemplo `C:\Users\erick\UnrealProjects`. Clique em **Create**. O Unreal cria o projeto, compila e abre.
3. **Feche o Unreal Editor** e o Visual Studio, se abriu.
4. Baixe o repositório (ZIP da branch `claude/compassionate-ramanujan-v4epc8`) e copie **todo o conteúdo** da pasta `icarus-spike\unreal\Source\IcarusSpike\` para `C:\Users\erick\UnrealProjects\IcarusSpike\Source\IcarusSpike\`, substituindo os arquivos que já existem. A pasta `SpikeCore` vem junto.
5. Clique com o botão direito em `IcarusSpike.uproject` → **Generate Visual Studio project files**.
6. Dê dois cliques em `IcarusSpike.uproject`. Se perguntar "Missing modules... rebuild?", clique **Yes**. Espere compilar (pode levar vários minutos). Se falhar, me mande os erros.
7. No Editor: **Edit → Project Settings → Maps & Modes → Default GameMode** e escolha **IcarusSpikeGameMode**.
8. Clique em **Play** (Alt+P). A visualização aparece. Clique dentro da janela do jogo para dar foco ao teclado.
   - Teclas: **1–4** trocam o perfil de rede, **R** reinicia com outra semente, **P** pausa, **B** roda o benchmark completo (≈1 s) e grava `Saved\IcarusSpike\unreal.json` dentro da pasta do projeto.
   - Quadrado cheio = posição real no servidor (vermelho = time A, azul = time B); contorno verde = posição **prevista** do cliente 0; contorno cinza = inimigos recebidos pelo cliente 0; círculo = fumaça.

## Medição por linha de comando (sem janela)
Feche o Editor e rode no PowerShell (ajuste a versão do Unreal no caminho):
```powershell
& "C:\Program Files\Epic Games\UE_5.X\Engine\Binaries\Win64\UnrealEditor-Cmd.exe" "C:\Users\erick\UnrealProjects\IcarusSpike\IcarusSpike.uproject" -IcarusSpikeRun -IcarusSpikeOut="C:\Users\erick\IcarusBuild\unreal_editor.json" -nullrhi -unattended -nosplash -NoSound -stdout
```
Isso roda no binário **com editor** (configuração Development Editor), equivalente à medição do Editor do Unity: mais lento que um jogo empacotado.

Para o equivalente do build do Unity: **Platforms → Windows → Package Project**, escolha uma pasta (por exemplo `C:\Users\erick\UnrealBuild`, **não** `C:\Windows`) e rode o `.exe` gerado com:
```powershell
Start-Process -Wait -FilePath "C:\Users\erick\UnrealBuild\Windows\IcarusSpike.exe" -ArgumentList "-IcarusSpikeRun","-IcarusSpikeOut=C:\Users\erick\IcarusBuild\unreal_package.json","-nullrhi","-unattended","-nosplash","-NoSound"
```
Se o empacotamento reclamar de falta de mapa, salve o nível atual (File → Save Current Level As) e defina-o em **Project Settings → Maps & Modes → Game Default Map**. Parâmetros opcionais: `-IcarusSpikeSeconds=60 -IcarusSpikeSeeds=3`.

Depois me mande o conteúdo do JSON (abra no Bloco de Notas, Ctrl+A, Ctrl+C).

## Estrutura
```
Source/IcarusSpike/
  SpikeCore/IcarusSpikeCore.h   núcleo C++17 puro (mesma lógica do Core C# do Unity)
  IcarusSpike.cpp               módulo; executa o benchmark se houver -IcarusSpikeRun
  IcarusSpikeRunner.*           monta o ambiente, roda e grava o JSON
  IcarusSpikeGameMode.*         GameMode sem pawn, com o HUD
  IcarusSpikeHUD.*              visualização ao vivo (desenho 2D no HUD)
Harness/main.cpp                console que compila o MESMO núcleo fora do Unreal (verificação)
results/harness_cpp.json        resultado do harness no container de nuvem
```
Para reproduzir o harness (Linux/macOS com g++):
```bash
g++ -std=c++17 -O2 Harness/main.cpp -o harness && ./harness --seconds 60 --seeds 3 --out results/harness_cpp.json
```

## Diferenças em relação ao port C#
- O núcleo C++ tem a mesma lógica, o mesmo gerador (SplitMix64) e as mesmas sementes, por isso os contadores batem com o Unity.
- `memoria_servidor_mb` é o crescimento da memória física **do processo** (o Unity mede o heap gerenciado), então **não é comparável** entre engines.
- Tempo de CPU: lógica do servidor, thread única, sem sockets e sem overhead da engine.
