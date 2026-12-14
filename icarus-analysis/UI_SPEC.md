# ICARUS — Especificação de interface (rascunho)

**Estado:** PROPOSTA. Wireframes de baixa fidelidade; cores, fontes e textos são provisórios. Nada foi testado com jogadores.
**Base:** doc 09 do V2 (lista de telas e requisitos), pilares de legibilidade e acessibilidade, preparação universal de Ultimate (D-006), economia e pedido de arma (`WEAPONS_AND_ECONOMY.md`), regras de rodada (`ROUND_RULES.md`), mapa tático (C1.E e Mapa de Ecos).
**Originalidade:** layout e linguagem visual próprios; não reproduzir HUD ou telas de outros jogos.
**Arquivos:** `icarus-tools/ui_wireframes.py` e `results/ui_hud|ui_buy|ui_select|ui_tactical.(svg|png)`.

## 1. Princípios
1. **Informação só do servidor:** o cliente só mostra o que o servidor autoriza (nada de posição inimiga que a regra de informação não permita).
2. **Legibilidade antes de espetáculo:** nenhum efeito pode esconder inimigos, tiros ou informação essencial.
3. **Estado nunca só por cor:** toda informação crítica combina cor, forma, texto ou som.
4. **Consistência entre HUD, minimapa, mapa tático e áudio** para a mesma informação compartilhada.
5. **Acessibilidade desde o início** (seção 6), não como acréscimo.
6. **Telemetria mínima** (seção 8).

## 2. HUD de combate
![HUD](../icarus-tools/results/ui_hud.png)

| Elemento | Conteúdo | Prioridade | Regras |
|---|---|---|---|
| Placar e relógio (topo central) | Placar das duas equipes, relógio da rodada, estado do objetivo | Alta | Relógio congela durante canalização de instalação (`ROUND_RULES.md`); estados: não instalado, instalando, instalado (contagem), desativando |
| Faixa de alerta (sob o placar) | Eventos críticos: instalação concluída, desativação, dispositivo interferido pelo adversário | Alta | Uma mensagem por vez; fila curta; duração de 4 s (EXEMPLO) |
| Vida e colete (inferior esquerdo) | Valores numéricos e barras; colete com durabilidade | Alta | Colete esgotado muda de forma, não só de cor |
| Habilidades (inferior centro) | 4 espaços Q, E, C, X com cargas (pontos) e estados: pronta, sem carga, interferida, em preparação, bloqueada | Alta | Preço não aparece em partida; X mostra "pronta" ou anel de progresso **sem pontuação detalhada** (aprovado) |
| Arma e munição (inferior direito) | Nome, carregador/reserva, estado de recarga | Alta | Recarga mostra barra e som |
| Créditos | Saldo individual | Média | Visível em compra e no placar; discreto em combate |
| Aliados (esquerda) | Estado vivo/morto por aliado e se a Ultimate está pronta | Média | Sem posição exata e sem vida dos aliados (PROPOSTA a validar) |
| Minimapa (superior esquerdo) | Aliados, locais, alertas compartilhados | Média | Só informação autorizada; setores aproximados, nunca posição exata de inimigos não revelados |
| Registro de abates (superior direito) | Quem eliminou quem e com qual arma | Média | Máx. 5 linhas; some em 6 s (EXEMPLO) |
| Marcadores de dano | Anel direcional ao redor da mira | Alta | Opção de intensidade; indicadores diferentes para dano de colete e de vida |
| Alertas de dispositivo/habilidade | Lateral direita: "dispositivo interferido", "supressão" (futuro) | Média | Não cobrir o centro da tela |
| Preparação de Ultimate | Barra de progresso central baixa com símbolo; rótulo de interrupção | Alta | Segue as interrupções do doc 05 (V2); estados: preparando, interrompida (queda de energia), concluída |

**Estados especiais:** morto (espectador dos aliados), desconectado/reconectando (cartão de reconexão, estado reconciliado com o servidor), fim de rodada (resumo curto de créditos), pausa técnica.
**Não incluir:** pontos detalhados da Ultimate, posição exata de inimigos não revelados, saldos de créditos de aliados (a economia é individual).

## 3. Telas de partida

### 3.1 Seleção de personagem
![Seleção](../icarus-tools/results/ui_select.png)
- Elementos: cartões dos 6 personagens (função, ícone, 4 habilidades), equipe com 5 espaços, cronômetro, botão de confirmar, composição sugerida (opcional).
- Regras: personagem **não repete na equipe**; já escolhido pelos aliados aparece desabilitado com texto; seleção simultânea: se dois aliados confirmam o mesmo personagem no mesmo instante, **vale a ordem do servidor** e o outro volta à seleção com aviso (PROPOSTA); quem não escolhe até o fim recebe o primeiro disponível (PROPOSTA); o mesmo personagem pode existir nas duas equipes.
- Estados: escolhendo, confirmado, indisponível, tempo esgotado, erro de rede.

### 3.2 Compra
![Compra](../icarus-tools/results/ui_buy.png)
- Categorias: pistolas, submetralhadoras, rifles, precisão, escopetas, metralhadoras, coletes, habilidades, utilitários.
- Elementos: cartões de arma (preço, barras de dano, cadência, alcance), detalhes vindos da tabela do servidor, equipamento atual, saldo, desfazer última compra (só em `PREP`), pedido de arma a aliado (aceitar/recusar).
- Regras: compras só em `PREP`; o servidor valida preço, saldo, limites (2 utilitários) e inventário; pedido de arma: um ativo por jogador, aliado aceita ou recusa, **sem transferir créditos**; ao aceitar, a arma é descartada ao lado do solicitante (`WEAPONS_AND_ECONOMY.md`).
- Nota: as barras do wireframe são ilustrativas; os valores vêm de `weapons.json`.

### 3.3 Mapa tático
![Mapa tático](../icarus-tools/results/ui_tactical.png)
- Usado por Fumaça remota (C1.E) e Mapa de Ecos; seleção de posição com círculo do tamanho da área; verde/azul para válida, vermelho para inválida **com ícone ou padrão adicional**.
- O cliente mostra uma previsão de validade usando os mesmos metadados do mapa; **o servidor decide**. Se discordar, a carga é devolvida e uma mensagem explica ("posição inválida").
- Fecha com Esc e devolve a carga; movimentação reduzida enquanto aberto (EXEMPLO a validar).

### 3.4 Placar e economia
- Placar com estatísticas visíveis aos aliados; créditos próprios; **nada de saldo de aliados**.
- Colunas: jogador, personagem, abates, mortes, assistências, créditos (próprio), estado da Ultimate (pronta/não).

## 4. Telas fora da partida
| Tela | Elementos principais | Estados/erros | Dados do servidor |
|---|---|---|---|
| Inicialização/login | Entrada de conta, versão, atualização, termos e privacidade | Falha de rede, conta suspensa (com recurso), manutenção | Sessão, versão exigida |
| Menu principal | Jogar, personagens, perfil, histórico, configurações, estado da temporada | Servidor indisponível, evento ativo | Perfil, rank visível, temporada |
| Grupo/sala | Convites, lista, líder, modo, região, estado de prontidão | Convite expirado, grupo incompatível por regra de rank | Grupo, regras de elegibilidade |
| Fila e busca | Tempo em fila, estimativa, região, cancelar | Sem partidas, ping alto, penalidade de abandono ativa | Ticket de fila, estimativa |
| Confirmação de partida | Aceitar em 15 s (EXEMPLO) | Recusa ou timeout gera penalidade leve (ver matchmaking) | Proposta de partida |
| Carregamento | Mapa, equipes, dicas, progresso | Falha de alocação de servidor | Dados de partida |
| Resultado | Placar final, mudança de rank, estatísticas, recompensas, denunciar jogador | Partida invalidada (remake) | Resultado assinado pelo servidor |
| Histórico/estatísticas | Lista de partidas, filtros, desempenho por personagem e arma | Dados atrasados, retenção limitada | Histórico (retenção pendente) |
| Perfil e configurações | Conta, privacidade, controles, vídeo, áudio, rede | Conflito de atalhos | Preferências |
| Acessibilidade | Seção 6 | — | Local |
| Espectador/replay | **Pendente**: depende da aprovação do recurso; sem modo definido | — | — |

## 5. Comunicação
- **Pings contextuais** (alvo, local, perigo) com ícone e som; limite de uso por tempo contra spam.
- **Texto de equipe e todos** (todos opcional): filtro de ofensas, bloqueio persistente por jogador, denúncia a partir do placar e do resultado.
- **Voz de equipe:** push-to-talk e voz aberta; silenciar por jogador; **sem gravação por padrão**; moderação, retenção e consentimento ficam **pendentes de decisão e de consulta jurídica**.
- Informação compartilhada por habilidades é a mesma no HUD, minimapa e áudio.

## 6. Acessibilidade (requisitos propostos)
| Requisito | Detalhe | Como testar |
|---|---|---|
| Daltonismo | 3 modos pré-definidos e cores de equipe configuráveis; estado sempre com forma ou texto | Simulação de protanopia, deuteranopia e tritanopia em capturas |
| Escala da interface | 75% a 150% | Verificar sobreposição em 1280×720 e 4K |
| Remapeamento | Todas as ações, incluindo habilidades; alternar ou segurar | Conflito de teclas detectado |
| Legendas visuais de som | Indicadores direcionais para tiros, passos e alertas (pendente: balanceamento com audição) | Teste com jogadores surdos ou com audição reduzida |
| Redução de efeitos | Reduz brilho, distorção e partículas de Ultimates sem esconder informação | Comparação de capturas |
| Contraste e mira | Mira configurável (cor, espessura, contorno) | Teste em mapas claros e escuros |
| Mixagem | Volumes por categoria (voz, passos, armas, habilidades, interface) | Perfis salvos |
| Tamanho e velocidade do texto | Chat e legendas ajustáveis | Verificação visual |

## 7. Onboarding
- Tutorial de movimento, tiro e recuo em um campo de treino.
- Partida contra bots para rodada e economia (**bots exigem decisão de design e engenharia**, pendente).
- Dicas contextuais de habilidades na seleção e na compra.

## 8. Telemetria de interface (mínima)
Eventos: abertura de telas, compras, uso do mapa tático, fila e abandono, configurações de acessibilidade usadas (agregadas). **Não coletar** conteúdo de chat nem teclas digitadas; retenção e anonimização pendentes (R-23).

## 9. Itens que continuam sem definição
Idiomas e localização (o primeiro idioma não foi informado); plataformas de entrada além de mouse e teclado; modo espectador e replay; moderação de voz; arte final e identidade visual; resolução e proporção mínimas; tela de loja e cosméticos (monetização pendente).

## 10. Perguntas (não bloqueiam o próximo bloco)
1. Quais idiomas no lançamento? (pt-BR é o único presumido para a documentação.)
2. A tela mostra a vida dos aliados, ou só vivo/morto como proposto?
3. Haverá espectador/replay na primeira versão?
