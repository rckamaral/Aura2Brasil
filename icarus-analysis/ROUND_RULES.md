# ICARUS — Regras de rodada e objetivo (rascunho)

**Estado:** PROPOSTA. Todo número é **EXEMPLO** (convenção do V2) até validação em playtest. Nada aqui foi testado ou balanceado.
**Base aprovada:** 5v5; primeiro a 13; troca de lados após 12; rodada de 100 s; dois locais de objetivo; economia individual; servidor autoritativo; hitscan (D-005); preparação de Ultimate universal (D-006).
**Resolve (como proposta):** D-05 de `GAP_ANALYSIS.md` e as pendências de rodada do doc 01 (V2).

## 1. Máquina de estados da rodada (servidor)

| Estado | Entrada | Saída |
|---|---|---|
| `PREP` (compra) | Início da rodada | Fim do cronômetro de compra |
| `LIVE` | Fim da preparação | Instalação iniciada, eliminação total ou tempo esgotado |
| `PLANTING` | Atacante com o dispositivo inicia a instalação | Concluída → `POST_PLANT`; interrompida → `LIVE` |
| `POST_PLANT` | Instalação concluída | Detonação, desativação ou eliminação dos defensores |
| `DEFUSING` | Defensor inicia a desativação | Concluída, interrompida → `POST_PLANT`, ou detonação |
| `ROUND_END` | Condição de vitória | Fim do intervalo de resultado → próxima `PREP` |

Transições só ocorrem por decisão do servidor, com ID de evento e sequência (doc 11).

## 2. Tempos (EXEMPLO)

| Parâmetro | Valor EXEMPLO | Observação |
|---|---|---|
| Fase de compra | 30 s | Jogadores congelados na zona de spawn |
| Rodada (`LIVE`) | 100 s (aprovado) | Cronômetro pré-instalação |
| Instalação | 4 s | Canalização; interrompida por movimento, dano letal ou troca de arma |
| Pós-instalação | 40 s | Cronômetro próprio; **não** acrescenta tempo ao de 100 s |
| Desativação | 7 s | Canalização; progresso zera se interrompida |
| Intervalo de resultado | 6 s | Mostra placar e créditos |

Instalar com o cronômetro de 100 s quase zerado: se a instalação **começou** antes do fim, ela pode concluir (o servidor congela o cronômetro de 100 s enquanto a canalização estiver ativa). Se não começou, o tempo esgotado dá vitória à defesa (V2-06).

## 3. Condições de vitória da rodada

| Situação | Resultado |
|---|---|
| Dispositivo detona | Ataque |
| Dispositivo desativado | Defesa |
| Eliminação total dos defensores antes da instalação | Ataque |
| Eliminação total dos defensores **após** a instalação | Ataque (a detonação é inevitável, pois não há quem desative e não existe reviver) |
| Eliminação total do ataque **antes** da instalação | Defesa |
| Eliminação total do ataque **após** a instalação | **Não** encerra; defesa precisa desativar antes da detonação |
| Tempo de 100 s esgotado sem instalação iniciada | Defesa |
| Todos morrem no mesmo tick (sem instalação) | Defesa (EXEMPLO; ordem do servidor decide "simultâneo") |
| Todos morrem no mesmo tick (após instalação) | Ataque, se a detonação for inevitável |

Regra de simultaneidade: "mesmo tick" usa a ordem de eventos do servidor (doc 11); supressão em empate continua prevalecendo para habilidades.

## 4. Dispositivo objetivo
- **Portador:** um jogador do ataque recebe o dispositivo no início da rodada (escolha aleatória entre vivos, EXEMPLO). Ao morrer, o dispositivo cai e qualquer atacante pode pegá-lo. Defensores não pegam.
- **Locais:** dois locais de instalação por mapa. Instalar só dentro do volume do local (validado no servidor, metadados de mapa).
- **Visibilidade:** a instalação gera aviso sonoro global e marcador no mapa tático para ambas as equipes, sem posição exata do instalador antes da conclusão (EXEMPLO a validar).
- **Uma instalação por rodada.** Dispositivo destruído por outros meios: não proposto.
- **Defensor desativa de qualquer lado**; um desativador por vez; interrupção zera o progresso.

## 5. Fim de rodada e limpeza de estado (servidor)
Ao entrar em `ROUND_END`, de forma atômica:
- Dispositivos implantados, fumaças, zonas, barreiras e sensores são removidos.
- Habilidades em preparação/canalização são canceladas **sem devolver carga** (carga já consumida).
- Cargas de habilidades gratuitas renovam na próxima `PREP`.
- Carga de Ultimate é preservada (aprovado: mantém ao morrer); reseta na troca de lados.
- Armas e coletes sobrevivem conforme regra de economia (a definir no item 2).

## 6. Economia (apenas o que a rodada precisa)
Valores pendentes do item de economia. A rodada define **quando** acontece: créditos concedidos ao entrar em `ROUND_END`; compras só em `PREP`; pedido de arma ao aliado só em `PREP`.

## 7. Prorrogação (EXEMPLO)
- Em 12–12: ciclos de 2 rodadas com troca de lados a cada rodada.
- Vence quem chegar a +2 de diferença após cada ciclo.
- Créditos fixos no início da prorrogação (valor a definir com a economia).
- Sem limite de ciclos na primeira versão; limite e desempate final (por exemplo empate após N ciclos) permanecem pendentes.

## 8. Preparação universal de Ultimate (D-006) e a rodada
- Preparação é canalização com holograma no pulso; interrupções definidas no doc 05 (V2).
- Duração de preparação por Ultimate: EXEMPLO a definir por kit. Regra proposta: **nenhuma preparação ultrapassa 5 s** (EXEMPLO) para caber nos 100 s.
- Não pode ser iniciada durante `PREP` nem em `ROUND_END`.
- **Efeito no Controlador 1:** a Zona de Neblina passa a ter preparação antes da ativação imediata da região. Duração: EXEMPLO 3 s. Isso muda o kit e entra como proposta de mudança (seção 12).

## 9. Desconexão, pausa, abandono e remake (EXEMPLO)
- **Desconexão:** o servidor mantém o jogador no mundo (parado e vulnerável); reconexão reconcilia o estado (doc 11).
- **Janela de reconexão:** 120 s por jogador, sem limite de reconexões.
- **Abandono:** ausência além da janela vira abandono; a partida continua em desvantagem numérica; economia do jogador ausente é congelada.
- **Pausa técnica:** só entre rodadas ou com falha de servidor confirmada; pausa tática não existe na primeira versão (proposta).
- **Remake:** se um servidor falha irrecuperavelmente ou há abandono na primeira metade de uma rodada inicial, a partida é invalidada sem alteração de ranque (regra a detalhar com o item de ranque).
- **Penalidade por abandono:** pertence à política de auditoria (doc 12); não definida aqui.

## 10. Eventos de servidor (contrato)
`RoundStarted`, `BuyPhaseEnded`, `PlantStarted`, `PlantInterrupted`, `PlantCompleted`, `DefuseStarted`, `DefuseInterrupted`, `DefuseCompleted`, `DeviceDropped`, `DevicePickedUp`, `RoundEnded(winner, reason)`, `OvertimeStarted`, `PlayerDisconnected`, `PlayerReconnected`, `MatchEnded`. Todos com ID global, sequência e tick.

## 11. Casos-limite a testar (critérios de aceite propostos)
1. Instalação iniciada no último segundo de `LIVE`: o servidor congela o relógio e conclui.
2. Portador morre durante a instalação: instalação cancelada, dispositivo cai.
3. Eliminação total do ataque com o dispositivo instalado e defensor vivo: rodada continua até detonação ou desativação.
4. Último defensor morre com dispositivo instalado: detonação.
5. Última morte simultânea antes da instalação: defesa vence, ordem do servidor registrada.
6. Desconexão do desativador durante `DEFUSING`: progresso zera; o jogador permanece no mundo.
7. Duplicata do comando de instalar: descartada por ID.
8. Reconexão em meio a `POST_PLANT`: estado do cronômetro e do dispositivo idêntico ao do servidor.
9. Limpeza de fim de rodada: nenhum dispositivo ou efeito persiste.
10. Ultimate em preparação no fim da rodada: cancelada, sem devolução.
Testes automatizados de regra (independentes de engine), depois simulação com bots.

## 12. Propostas de mudança a regras existentes (não aplicadas)
| Regra atual | Problema | Alteração sugerida | Impactos | Riscos/testes |
|---|---|---|---|---|
| Zona de Neblina "ativação imediata" (Controlador 1) | Conflita com preparação universal | Adicionar preparação curta (EXEMPLO 3 s) | Kit do C1, HUD, tempo de rodada | Playtest de ritmo; teste de cancelamento por interrupção |
| Cronômetro de 100 s sem definição de instalação | Instalação tardia ambígua | Congelar o relógio enquanto a canalização está ativa | Servidor, HUD | Caso-limite 1 |

## 13. Perguntas que dependem de você (não bloqueiam o próximo bloco)
- O pós-instalação de 40 s e a instalação de 4 s são ordem de grandeza aceitável, ou prefere começar de outros números?
- Pausa tática: existe na primeira versão ou não?
Se não responder, sigo com os números EXEMPLO e anoto os resultados dos testes.

## 14. Esclarecimentos aprovados (D-014)
- **Desativação em andamento quando o relógio de 40 s zera:** a detonação prevalece (teste RR11).
- **Dispositivo caído:** qualquer atacante vivo pode pegá-lo; defensores não (teste RR15).
