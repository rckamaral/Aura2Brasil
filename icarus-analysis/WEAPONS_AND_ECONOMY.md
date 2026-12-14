# ICARUS — Armas e economia (rascunho)

**Estado:** PROPOSTA. **Todos os números são EXEMPLO** até playtest. Nomes e fabricantes são fictícios e provisórios (não revisados quanto a marca; ver R-30). Nada aqui foi testado em jogo nem balanceado.
**Base aprovada:** arsenal compartilhado de 12–15 armas; hitscan (D-005); 100 HP; colete leve e pesado; dano por região; sem regeneração; economia individual sem transferência; pedido de arma ao aliado; recuo aprendível; penalidade forte em movimento; regras de rodada em `ROUND_RULES.md`.
**Arquivos de dados e ferramentas:** `icarus-tools/data/weapons.json`, `weapons_ttk.py`, `economy_sim.py`, `results/`.

## 1. Arsenal proposto (13 armas)

| Arma | Fabricante (fictício) | Classe | Preço | Dano torso/cabeça/membro | Pellets | Cadência (rpm) | Carregador / reserva | Recarga (s) | Desvio parado (°) | Recuo V/H (°/tiro) | Penetração | Vel. mov. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lume | Halcyon Works | pistola | 0 | 26/78/20 | 1 | 360 | 12 / 36 | 1.6 | 0.35 | 0.9/0.3 | 1 | 1.0 |
| Fagulha | Halcyon Works | pistola | 350 | 18/45/14 | 1 | 750 | 24 / 72 | 1.9 | 0.6 | 0.7/0.5 | 0 | 1.0 |
| Corvo | Kestrel Ordnance | pistola | 700 | 44/110/33 | 1 | 220 | 7 / 21 | 2.2 | 0.4 | 2.2/0.4 | 1 | 1.0 |
| Vespa | Nimbus Dynamics | submetralhadora | 1000 | 22/55/17 | 1 | 800 | 30 / 90 | 2.0 | 0.8 | 0.6/0.7 | 0 | 1.0 |
| Ráfaga | Nimbus Dynamics | submetralhadora | 1400 | 27/67/21 | 1 | 650 | 35 / 105 | 2.3 | 0.7 | 0.7/0.6 | 1 | 0.97 |
| Carcará | Tarsis | rifle | 1700 | 28/84/21 | 1 | 560 | 25 / 75 | 2.4 | 0.5 | 0.9/0.7 | 1 | 0.95 |
| Falcão | Orbis Arms | rifle | 2400 | 32/96/24 | 1 | 600 | 30 / 90 | 2.5 | 0.4 | 1.0/0.8 | 2 | 0.93 |
| Tempestade | Orbis Arms | rifle | 2900 | 38/118/29 | 1 | 430 | 20 / 60 | 2.7 | 0.35 | 1.5/0.6 | 2 | 0.9 |
| Agulha | Vektra | precisao | 2600 | 55/165/42 | 1 | 180 | 10 / 30 | 2.8 | 0.15 | 2.0/0.3 | 2 | 0.9 |
| Sentença | Vektra | precisao | 4200 | 100/250/65 | 1 | 45 | 5 / 15 | 3.4 | 0.05 | 3.0/0.2 | 3 | 0.8 |
| Estrondo | Kestrel Ordnance | escopeta | 1100 | 9/18/7 | 8 | 75 | 6 / 24 | 3.3 | 5.0 | 3.0/0.5 | 0 | 0.95 |
| Rajada | Kestrel Ordnance | escopeta | 1900 | 7/14/5 | 6 | 240 | 8 / 32 | 3.0 | 6.0 | 2.0/0.8 | 0 | 0.93 |
| Muralha | Tarsis | metralhadora | 3200 | 30/90/23 | 1 | 720 | 80 / 160 | 5.2 | 0.6 | 0.8/1.0 | 3 | 0.85 |

Classes de penetração (0–3) e materiais (fino/médio/espesso) estão em `weapons.json` (EXEMPLO). Escopetas: dano por pelota, com fração esperada de acertos por distância. A Muralha estabiliza o desvio após 0,6 s de fogo contínuo (EXEMPLO). Sentença e Agulha: zoom e tempo de mira pendentes.

### Estados de precisão (aprovado o conceito; valores EXEMPLO)
Multiplicador do desvio: parado 1,0; agachado 0,7; andando devagar 1,8; correndo 4,0; no ar 5,0.

### Recuo
Cada arma terá padrão aprendível e determinístico por semente, replicável no servidor. Os valores acima são só magnitudes médias; os padrões por tiro são trabalho de ajuste na engine, depois do spike.

## 2. Colete e cura (EXEMPLO)
| Item | Preço | Durabilidade | Absorção (corpo/membros) | Absorção (cabeça) |
|---|---|---|---|---|
| Colete leve | 400 | 30 | 50% | 25% |
| Colete pesado | 900 | 60 | 66% | 33% |

Mecânica: o colete absorve a fração indicada do dano de cada tiro e perde a mesma quantidade de durabilidade; esgotado, deixa de absorver. Cura: **não proposta nesta rodada** (pendente; não inventei fontes nem números).

## 3. Resultados do cálculo analítico de TTK (20 m, todos os tiros acertam a região)
| Arma | Classe | Preço | Torso sem colete (tiros / s) | Torso colete leve | Torso colete pesado | Cabeça sem colete | Cabeça colete pesado |
|---|---|---|---|---|---|---|---|
| Lume | pistola | 0 | 4 / 0.50 | 5 / 0.67 | 7 / 1.00 | 2 / 0.17 | 2 / 0.17 |
| Fagulha | pistola | 350 | 8 / 0.56 | 10 / 0.72 | 12 / 0.88 | 3 / 0.16 | 5 / 0.32 |
| Corvo | pistola | 700 | 3 / 0.55 | 4 / 0.82 | 5 / 1.09 | 2 / 0.27 | 2 / 0.27 |
| Vespa | submetralhadora | 1000 | 7 / 0.45 | 8 / 0.53 | 10 / 0.68 | 3 / 0.15 | 4 / 0.23 |
| Ráfaga | submetralhadora | 1400 | 5 / 0.37 | 7 / 0.55 | 8 / 0.65 | 2 / 0.09 | 3 / 0.18 |
| Carcará | rifle | 1700 | 4 / 0.32 | 5 / 0.43 | 6 / 0.54 | 2 / 0.11 | 2 / 0.11 |
| Falcão | rifle | 2400 | 4 / 0.30 | 5 / 0.40 | 5 / 0.40 | 2 / 0.10 | 2 / 0.10 |
| Tempestade | rifle | 2900 | 3 / 0.28 | 4 / 0.42 | 5 / 0.56 | 1 / 0.00 | 2 / 0.14 |
| Agulha | precisao | 2600 | 2 / 0.33 | 3 / 0.67 | 3 / 0.67 | 1 / 0.00 | 1 / 0.00 |
| Sentença | precisao | 4200 | 1 / 0.00 | 2 / 1.33 | 2 / 1.33 | 1 / 0.00 | 1 / 0.00 |
| Estrondo | escopeta | 1100 | 12 / 8.80 | 15 / 11.20 | 19 / 14.40 | 6 / 4.00 | 9 / 6.40 |
| Rajada | escopeta | 1900 | 23 / 5.50 | 30 / 7.25 | 37 / 9.00 | 12 / 2.75 | 17 / 4.00 |
| Muralha | metralhadora | 3200 | 4 / 0.25 | 5 / 0.33 | 6 / 0.42 | 2 / 0.08 | 2 / 0.08 |

Verificações automáticas (`results/ttk.md`) e o que fazer com elas:
- **Nenhuma arma mata com 1 tiro de torso sem colete, exceto a Sentença** (por desenho). Contra colete, a Sentença precisa de 2 tiros.
- **Tempestade mata na cabeça com 1 tiro sem colete a 20 m** (letalidade de cabeça depende da arma). Intencional; revisar em playtest.
- **REVISAR (ordem de custo × TTK):** Fagulha, Corvo, Ráfaga, Tempestade e Sentença têm TTK de torso pior que a arma mais barata da classe com colete leve. Isso é aceitável só se o ganho vier de outro atributo (cabeça, penetração, alcance, desvio, cadência). A Fagulha está fraca para 350 créditos; a Ráfaga e a Tempestade precisam de ajuste ou justificativa.
- **Achado de desenho:** a **Muralha tem o menor TTK de torso entre as armas de linha (0,25 s a 20 m)** e custa menos que a Sentença; só é contida por velocidade (0,85), recarga de 5,2 s e preço. Risco de arma dominante; revisar primeiro.
- **Achado de desenho:** o colete pesado (900) quase não muda o TTK do Falcão em relação ao leve (5 tiros nos dois); fica pouco atraente. Rever durabilidade e absorção.
- Escopetas são inúteis acima de ~20 m (intencional, EXEMPLO).

## 4. Economia proposta (EXEMPLO)
| Parâmetro | Valor |
|---|---|
| Crédito inicial (início de cada metade) | 1.000 |
| Máximo de créditos | 8.000 |
| Vitória de rodada (cada jogador) | 2.200 |
| Derrota: base | 1.300 |
| Bônus por derrotas seguidas | +250 por derrota anterior seguida, até 4 (máx. 2.300) |
| Eliminação (individual) | 150 |
| Instalação do dispositivo (cada atacante vivo ou morto) | 150 |
| Desativação (só o desativador) | 150 |
| Equipamento | Armas e colete são mantidos se o jogador sobreviver; perdidos ao morrer |
| Reset | No início de cada metade e na prorrogação (valor da prorrogação a definir) |
| Faixas de preço de habilidade | baixo 150 · médio 300 · alto 500 |
Compra completa de referência: Falcão (2.400) + colete pesado (900) + habilidades (~500) = 3.800.

Preços de habilidades por faixa: Controlador 1: Q alto, C alto, E gratuito (D-004). Duelista 1 (todas compradas, D-004): atribuição por faixa fica para o bloco de kits. Duelista 2: preços ainda não definidos.

### Regras de compra e entrega
- Compras só em `PREP` (`ROUND_RULES.md`).
- **Pedido de arma:** o jogador solicita uma arma específica a um aliado; o aliado aceita ou recusa. Se aceitar, **ele paga e a arma é entregue por descarte no chão ao lado do solicitante**, que a pega. Sem transferência de créditos (aprovado). O aliado mantém sua própria compra (a arma pedida é uma compra adicional). Limites propostos: um pedido ativo por jogador; o servidor valida preço, créditos e inventário; todos os eventos têm ID e entram no log de auditoria (detecção de conluio e boosting).
- **Descarte e coleta:** qualquer arma pode ser descartada e coletada por aliados; adversários coletam armas do chão do mesmo jeito (EXEMPLO a validar).
- **Inventário:** uma arma primária, uma secundária (pistola, Lume por padrão), colete, utilitários (até 2 por rodada, aprovado) e habilidades.

## 5. Resultados do simulador de economia
Modelo de brinquedo (resultado da rodada é uma curva logística assumida sobre a vantagem de equipamento; política de compra simplificada; não prevê comportamento real).

```
partidas=3000 duracao media=21.2 rodadas
vencer a pistola -> vencer partida: 56.5%
perdeu a pistola e chegou a >=3 'full' em ate 11 rodadas: 100.0% das partidas; mediana de rodadas ate la = 3.0
fracao media de jogadores em compra completa por rodada (r1..r13): 0.00, 0.00, 0.60, 0.61, 0.64, 0.66, 0.70, 0.70, 0.72, 0.72, 0.72, 0.73, 0.00
custo da compra completa=3800; recompensa vitoria=2200; derrota 1a=1300, 5a seguida=2300
```

Leitura (limitada): com estes valores, o time que perde a pistola chega a compra completa em cerca de 3 rodadas; a vitória na pistola eleva a chance de vencer a partida a ~57% no modelo; na rodada 2 ninguém consegue compra completa (decisão de economia/eco clara). Valores anteriores, mais generosos (vitória 3.000, derrota 1.800, abate 300), davam 44% de compra completa já na rodada 2 e 94% a partir da rodada 10, o que apagava a tensão econômica. **Isso mostra consistência interna dos números, não que o jogo está equilibrado.**

## 6. Plano de validação
1. Revisar os REVISAR e os dois achados de desenho (Muralha, colete pesado) em reunião de design.
2. Implementar a tabela em dados (`weapons.json`) lida pelo servidor, sem valores no código.
3. Playtests internos com arena cinza: medir tempo real para eliminar, taxa de compra, dano médio, distância dos confrontos, desempenho por lado (doc 06 do V2).
4. Reajustar por telemetria; cada ajuste entra como proposta de mudança.
5. Teste automatizado: o servidor deve rejeitar compras com créditos insuficientes, duplicatas por ID, descartes inválidos e pedidos de arma fora de `PREP`.

## 7. O que ainda não está definido (e eu não inventei)
Cura (fontes, quantidade, preço); utilitários e preços (próximo bloco); zoom e mira das armas de precisão; padrões de recuo por tiro; sons, animações e VFX; tabela de materiais por mapa; velocidades de movimento por estado (doc 02); armas especiais; valores da prorrogação; política de recompensa por arma (por exemplo, maior recompensa por abate com SMG).

## 8. Mudanças a regras existentes
Nenhuma. Tudo acima preenche pendências ou é proposta nova.

## 9. Perguntas (não bloqueiam o próximo bloco)
- O pedido de arma por descarte (o aliado paga, a arma cai ao lado) é a mecânica desejada?
- Quer que eu ajuste já a Muralha, a Fagulha e o colete pesado, ou prefere deixar para o playtest?
