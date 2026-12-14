# ICARUS — Roteiro para o conteúdo que falta

Responde à sua lista do que "ainda falta desenvolver". **Tudo o que eu redigir será PROPOSTA**, e valores numéricos entram como **EXEMPLO** (convenção do V2) até serem validados em playtest. Você já aprovou propostas em bloco (D-003). Mesmo assim, cada rascunho será registrado como proposta para você ver o que foi escolhido.

## Limites que precisam ficar claros
1. **"Balanceamento" não se fecha no papel.** Posso entregar uma tabela inicial coerente (dano, cadência, tempo para eliminar, custo) mais um simulador para checar números, mas "balanceado" só existe com playtest e telemetria. Nada será declarado validado antes disso.
2. **"Arquitetura técnica definitiva" depende do spike.** Engine, tick rate e netcode saem das medições do P1, que ainda não rodou nas engines. Até lá entrego arquitetura recomendada, não definitiva.
3. **Matchmaking e ranqueamento dependem de base de jogadores.** Posso especificar o modelo, mas parâmetros só se calibram com dados reais.

## Itens, dependências e o que eu faria

| # | Item | Depende de | O que eu entrego (PROPOSTA) | Validação |
|---|---|---|---|---|
| 0 | **Regras da rodada e do objetivo** (não está na sua lista, mas bloqueia tudo): tempos de compra, instalação, desativação, pós-instalação, empate, prorrogação, abandono | Nada | Máquina de estados da rodada e tabela de tempos de EXEMPLO | Simulação + arena cinza |
| 1 | **Armas** (12–15, atributos) | Item 0, decisão hitscan × projétil | Classes, lista nominal original, tabela de parâmetros, metas de tempo para eliminar, simulador de dano/TTK | Playtest, telemetria |
| 2 | **Economia** (preços, recompensas) | Item 1 | Tabela de crédito inicial, ganhos, custos, bônus de derrota e regras de reset; simulador de saldos por rodada | Simulação de 24+ rodadas, depois playtest |
| 3 | **Utilitários** (catálogo) | Kits, item 1 | Fichas para as 6 categorias, matriz de sobreposição com habilidades de kit | Revisão de contrajogo, playtest |
| 4 | **Personagens faltantes**: 2 Iniciadores e 1 Sentinela, com kits completos | Utilitários (para não duplicar) e kits existentes | 3 kits no contrato de 15 itens do doc 15, desenhados para ter contrajogo a Controlador 1 e Duelistas | Casos-limite, playtest |
| 5 | **Mapas** (rotas, objetivos) | Armas (alcances), item 0, fumaça × geometria | Layout de blockout de 1 mapa com tempos de rotação, spawns e dois locais de objetivo; contrato de mapa | Blockout jogável, métricas de lado |
| 6 | **Interface** (telas) | Economia, kits | Especificação por tela e fluxo (login a resultado), HUD, acessibilidade | Teste de usabilidade e legibilidade |
| 7 | **Matchmaking, ranque, progressão** | Base de jogadores, backend | Modelo e regras, adiado para depois do vertical slice | Dados reais |
| 8 | **Arquitetura técnica** | Resultado do P1 | Versão recomendada (já em `TECHNICAL_PROPOSAL.md`), definitiva após o P1 | Medições |
| 9 | **Especificação de implementação e testes** | Cada item acima | Modelos dos contratos (habilidade, arma, mapa), plano de testes por sistema e critérios de aceite | Executado no M2 em diante |

## Ordem recomendada
0 → 1 → 2 → (4 e 3 em paralelo) → 5 → 6 → 9 → 7. O item 8 avança quando o P1 rodar nas engines.

Primeiros dois blocos propostos para eu redigir: **regras de rodada/objetivo (0)** e **armas + economia (1–2)**, porque desbloqueiam mapa, kits e interface.

## Decisões que preciso de você antes de redigir
- **Hitscan ou projétil** nas armas? Minha recomendação: hitscan nas armas de fogo comuns, projétil só em casos especiais. Isso reduz a complexidade de rede e fica coerente com a base 5v5 competitiva.
- **Preparação de Ultimate universal ou só para algumas?** (V2-03).
- **O V2 reverte suas aprovações?** (seção 2 do `V2_DELTA_ANALYSIS.md`).
