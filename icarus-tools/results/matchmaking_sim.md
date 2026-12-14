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
