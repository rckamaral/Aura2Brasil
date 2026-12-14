# ICARUS — Mapa 01: Estação Perihélio (blockout, rascunho)

**Estado:** PROPOSTA. Nome e layout provisórios; todos os valores são **EXEMPLO**. Nada foi jogado nem balanceado: os números abaixo vêm de uma análise geométrica automática (`icarus-tools/map_analyzer.py`) sobre uma grade 2D de 1 m, sem alturas e sem o raio do jogador.
**Base aprovada:** 5v5 ataque/defesa, dois locais de instalação, rodada de 100 s, troca de lados, objetivos e tempos em `ROUND_RULES.md`, armas em `WEAPONS_AND_ECONOMY.md`, habilidades em `UTILITIES_AND_CHARACTERS.md`.
**Arquivos:** `icarus-tools/data/map01.json` (fonte), `map_analyzer.py`, `results/map01.svg` e `map01.png` (planta), `results/map01_report.md`.
**Originalidade:** layout, nomes e tema (estação de pesquisa solar) criados do zero; sem cópia de mapas de outros jogos (a revisão de originalidade por um humano continua necessária, R-30).

## 1. Conceito
Estação de pesquisa solar com atrio central e dois sítios na face leste. Mapa de 100 × 72 m, sem alturas nesta versão. Princípios do doc 08 (V2): rotas alternativas, linhas de visão variadas, coberturas com propósito, espaço para fumaças e reconhecimento. Assimetria deliberada: o sítio A é alcançado por uma rota longa e uma curta; o sítio B tem uma única entrada para o ataque e a Praça B é maior e mais aberta.

## 2. Planta
![Planta do blockout](../icarus-tools/results/map01.png)

Legenda: azul = spawns; bege = áreas de reunião (Átrio, Praças, Cruzamento); cinza = rotas; laranja = entradas dos sítios; verde = sítios; tracejado = volume de instalação; cinza-escuro = cobertura sólida.

## 3. Zonas (dimensões em m)
| Zona | Tipo | Largura × altura |
|---|---|---|
| Spawn Ataque | spawn | 14 × 20 |
| Spawn Defesa | spawn | 13 × 16 |
| Passagem Norte | route | 5 × 18 |
| Corredor Solar (rota longa A) | route | 30 × 6 |
| Praça A | hub | 14 × 18 |
| Entrada A Longa | entry | 6 × 6 |
| Entrada A Curta | entry | 6 × 3 |
| Sítio A (Anel Solar) | site | 18 × 18 |
| Galeria Leste A (acesso da defesa) | route | 4 × 4 |
| Passagem Central | route | 13 × 4 |
| Átrio Central | hub | 24 × 20 |
| Rampa Norte (Átrio → Praça A) | route | 6 × 6 |
| Rampa Sul (Átrio → Praça B) | route | 6 × 6 |
| Cruzamento | hub | 12 × 12 |
| Corredor da Defesa | route | 18 × 4 |
| Dobra A (rotação da defesa) | route | 6 × 6 |
| Dobra B (rotação da defesa) | route | 6 × 6 |
| Passagem Sul | route | 5 × 14 |
| Corredor da Estufa (rota B) | route | 22 × 6 |
| Praça B | hub | 20 × 16 |
| Entrada B | entry | 8 × 6 |
| Sítio B (Câmara de Cultivo) | site | 18 × 18 |
| Galeria Leste B (acesso da defesa) | route | 4 × 4 |

Rotas do ataque até o sítio A: (1) Passagem Norte + Corredor Solar + Praça A, (2) Átrio + Rampa Norte + Praça A, (3) Átrio + Cruzamento + Dobra A (rota de infiltração mais arriscada). Para o sítio B: Passagem Sul + Corredor da Estufa + Praça B, ou Átrio + Rampa Sul. A defesa chega aos sítios por Galeria Leste A e B, e rotaciona pelo Cruzamento e as dobras.

## 4. Resultados da análise (modelo grosseiro)
## Tempos de deslocamento (corrida de EXEMPLO, 5 m/s, sem raio do jogador)

| Ponto | Ataque: distância (m) / tempo (s) | Defesa: distância (m) / tempo (s) |
|---|---|---|
| Entrada A Longa | 69 / 13.7 | 33 / 6.7 |
| Entrada A Curta | 66 / 13.1 | 31 / 6.1 |
| Sítio A (Anel Solar) | 80 / 15.9 | 25 / 4.9 |
| Entrada B | 70 / 14.1 | 37 / 7.3 |
| Sítio B (Câmara de Cultivo) | 84 / 16.8 | 25 / 5.1 |
| Átrio Central | 36 / 7.2 | 52 / 10.3 |
| Cruzamento | 54 / 10.8 | 34 / 6.8 |
| Praça A | 60 / 12.0 | 41 / 8.2 |
| Praça B | 60 / 12.0 | 45 / 9.0 |

## Verificações contra as metas de EXEMPLO

- OK: Ataque chega a Entrada A Longa (s) = 13.7 (alvo EXEMPLO 10–22)
- OK: Ataque chega a Entrada A Curta (s) = 13.1 (alvo EXEMPLO 10–22)
- OK: Ataque chega a Entrada B (s) = 14.1 (alvo EXEMPLO 10–22)
- OK: Defesa chega a Sítio A (Anel Solar) (s) = 4.9 (alvo EXEMPLO 0–9)
- OK: Defesa chega a Sítio B (Câmara de Cultivo) (s) = 5.1 (alvo EXEMPLO 0–9)
- OK: Rotação da defesa entre sítios, menor caminho (s) = 9.7 (alvo EXEMPLO 8–16)
- OK: Entrada A Longa consome 14% dos 100 s (máx. EXEMPLO 25%)
- OK: Entrada B consome 14% dos 100 s (máx. EXEMPLO 25%)

## Controle de área (células mais próximas de cada spawn)

Ataque chega primeiro a 43% da área aberta; defesa a 57% (modelo sem posicionamento real; só um indicador).

## Linhas retas abertas mais longas (m, na grade)

| Comprimento (m) | Direção | Início | Fim | Zona aproximada |
|---|---|---|---|---|
| 44 | horizontal | (46,21) | (90,21) | Rampa Norte (Átrio → Praça A) |
| 44 | horizontal | (46,20) | (90,20) | Rampa Norte (Átrio → Praça A) |
| 41 | horizontal | (17,17) | (58,17) | Passagem Norte |
| 41 | horizontal | (17,16) | (58,16) | Passagem Norte |
| 41 | horizontal | (17,15) | (58,15) | Passagem Norte |
| 41 | horizontal | (17,14) | (58,14) | Passagem Norte |

OK: maior linha reta aberta 44 m (limite de EXEMPLO 45 m).

## Larguras das entradas e fumaça

Diâmetro de fumaça de EXEMPLO: 6 m.

| Entrada | Largura (m) | Uma fumaça fecha? |
|---|---|---|
| Entrada A Longa | 6 | sim |
| Entrada A Curta | 3 | sim |
| Galeria Leste A (acesso da defesa) | 4 | sim |
| Rampa Norte (Átrio → Praça A) | 6 | sim |
| Rampa Sul (Átrio → Praça B) | 6 | sim |
| Dobra A (rotação da defesa) | 6 | sim |
| Dobra B (rotação da defesa) | 6 | sim |
| Entrada B | 6 | sim |
| Galeria Leste B (acesso da defesa) | 4 | sim |

- Volume de instalação do sítio A: 12×10 = 120 m² (blocos de cobertura excluídos do cálculo)

- Volume de instalação do sítio B: 12×10 = 120 m² (blocos de cobertura excluídos do cálculo)

## Rotas por sítio (por desenho)

- Sítio A: Corredor Solar (longa), Entrada A Curta (via Rampa Norte), Dobra A (defesa), Galeria Leste A (defesa).
- Sítio B: Corredor da Estufa, Rampa Sul, Dobra B (defesa), Galeria Leste B (defesa).


## 5. O que a análise mudou no desenho (transparência)
A primeira versão tinha uma **linha reta de 94 m do spawn de ataque ao spawn de defesa** (Passagem Central, Átrio, Cruzamento e Corredor da Defesa alinhados). Isso permitiria acertar o spawn rival e foi o principal defeito. Corrigi deslocando corredores e adicionando coberturas sólidas (Parede do Átrio, Muro Baixo, Parede e Bloco do Cruzamento, extensões dos núcleos das praças e do bloco do sítio B). A versão atual passa na meta de EXEMPLO de linha reta máxima de 45 m (maior: 44 m).

## 6. Contrato de mapa (doc 15, V2): o que está e o que falta
| Item | Estado |
|---|---|
| Geometria e rotas | Proposta nesta versão (2D) |
| Spawns | Posição proposta; proteção e regras de spawn pendentes |
| Objetivos | Dois volumes de instalação de 12 × 10 m; locais em `ROUND_RULES.md` |
| Materiais e penetração | Pendente (precisa de mapa de materiais por superfície; classes em `weapons.json`) |
| Visibilidade e fumaça | Entradas com 3–6 m de largura (uma fumaça de 3 m de raio fecha qualquer entrada) |
| Áudio | Pendente (reverberação, oclusão) |
| Alturas | Pendente (a análise é 2D) |
| Pontos válidos de habilidade | **Proposta:** proibir implantação em spawns e a menos de 2 m dos volumes de instalação (EXEMPLO); o restante do chão aberto é válido |
| Desempenho | Pendente (precisa de engine) |
| Equilíbrio por lado | Só indicador geométrico; exige playtest |

## 7. Leitura crítica
- **Defesa muito favorecida em tempo:** a defesa chega aos sítios em ~5 s e o ataque em ~14–16 s. Pode ser desejável, mas a proposta é conferir em playtest se a defesa pode cobrir ambos os sítios sem rotação (a rotação leva ~10 s).
- **Fumaça forte demais?** Todas as entradas são fechadas por uma única fumaça do Controlador 1. Com três fumaças ele sela um sítio inteiro. Pode ser dominante; revisar largura das entradas ou o raio da fumaça.
- **Átrio dominante:** o Átrio é a maior área aberta e controla as duas rampas; o Mapa de Ecos do Iniciador 1 e o Sonar tendem a ser fortes ali.
- **Limitações:** sem alturas, sem raio do jogador, sem portas, sem iluminação, tempos com velocidade única, nenhum teste com jogadores reais.

## 8. Próximos passos propostos
1. Revisar a planta e dizer o que mudar (tema, sítios, rotas).
2. Após o spike de engine, construir o blockout 3D e as ferramentas de validação (material, visibilidade, pontos válidos).
3. Playtest com bots e depois com pessoas; coletar mapas de calor e tempos de contato.
4. Registrar toda mudança de layout como proposta.

## 9. Perguntas (não bloqueiam o próximo bloco)
- Quer alturas (andares ou rampas) no primeiro mapa, ou mantemos plano para o primeiro playtest?
- O tema "estação de pesquisa solar" e os nomes provisórios servem?
