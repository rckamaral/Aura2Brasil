# ICARUS — GAP_ANALYSIS

**Fase:** A (leitura e diagnóstico). **Código escrito:** nenhum.
**Base:** `ICARUS_PROJECT_PACKAGE.zip` (README, CLAUDE_INSTRUCTIONS, docs 00–07).
**Convenção:** nada aqui altera a documentação original. Onde há contradição, listo alternativas e uma recomendação; **a recomendação não é decisão aprovada**. Só o responsável pelo projeto aprova.

---

## 1. Resumo do projeto

ICARUS é um FPS tático competitivo 5v5, primeira pessoa, PC. O modelo é instalar/desativar dispositivo (2 locais por mapa), 13 rodadas para vencer, troca de lados após 12, rodada de 100 s, economia individual.

Cada personagem tem 4 habilidades (3 normais + 1 Ultimate) sobre um arsenal compartilhado de 12–15 armas. Há um sistema de auditoria e integridade competitiva muito detalhado no papel. A arquitetura é server-authoritative, mas engine, stack e netcode estão todos pendentes.

## 2. Quadro de estados

| Estado | O que existe no pacote |
|---|---|
| **APROVADA** | **Nenhum item.** Todo o pacote é PROPOSTA ou PENDENTE (README: "escolhas ... são registradas como PROPOSTA"). |
| **PROPOSTA** | Estrutura de partida (5v5, 13 rodadas, 100 s, 2 locais), economia individual, combate base (100 HP, colete leve/pesado, sem regen), 4 funções, estrutura de kit, kits de 4 personagens, 6 categorias de utilitário (limite 2), seleção simultânea, regras de rede/segurança, sincronização de Ultimate, pipeline de auditoria, direção artística, arsenal 12–15. |
| **EM REVISÃO** | Nenhum item marcado explicitamente. Na prática, o elenco (doc 07) e o custo do E do Controlador 1 se comportam como "em revisão". |
| **PENDENTE** | Engine, stack, tick rate, anticheat, números de armas/dano/economia, mapas, modos extras, matchmaking/ranked, UI/acessibilidade, progressão, monetização, equipe/cronograma/orçamento, prazos e retenção da auditoria. |
| **DESCARTADA** | Nenhum item. |

**Consequência prática:** não há nenhum requisito congelado. A primeira ação útil é o responsável aprovar, ajustar ou descartar itens (seção 7).

---

## 3. Contradições e inconsistências

Severidade: **B**loqueante (impede definir escopo/protótipo), **A**lta, **M**édia.

### C-01 — Tamanho e composição do elenco protótipo (B)
- Doc 01: elenco de **6** personagens como protótipo.
- Doc 02: distribuição **2 Duelistas + 1 Controlador (fumaça) + 1 Controlador (territorial) + 2 Iniciadores + 1 Sentinela**.
- **Erro aritmético no próprio doc 02:** ele afirma que isso "soma oito". A soma literal é **2+1+1+2+1 = 7**. O doc 07 registra "7" e também "8 por erro de contagem". O número 8 não deve ser usado.
- A distribuição só soma 6 se houver **um único Controlador**, o que contradiz a existência dos kits detalhados de Controlador 1 e 2.
- **Só 4 kits estão documentados** (Duelista 1, Duelista 2, Controlador 1, Controlador 2). Os 2 Iniciadores e o Sentinela não têm nenhuma habilidade definida.

Alternativas:
- (a) 6 = 2 Duelistas + 1 Controlador + 2 Iniciadores + 1 Sentinela. Cortar um Controlador: o Controlador 2 (Zona de Supressão) é o kit mais complexo e arriscado.
- (b) 7 = manter os dois Controladores e aceitar o escopo maior.
- (c) 6 mantendo os dois Controladores e cortando um Iniciador. Isso quebra a distribuição escrita.

**Recomendação (não aprovada):** (a), usando o Controlador 1 (fumaça) como Controlador do protótipo, e deixar o Controlador 2 para uma segunda onda. O motivo é a seção 3, C-05 a C-08: o Controlador 2 concentra a maior parte das regras abertas.

### C-02 — Seleção de personagens × tamanho do elenco × pilar "nenhuma função obrigatória" (B)
- Regra: personagem **não repete na mesma equipe**; os dois times podem repetir entre si.
- Com 6 personagens, cada time usa 5 de 6. Na prática a "escolha" é *qual 1 personagem deixar de fora*. Com 7, são 5 de 7.
- Só há **1 Sentinela** no elenco, então ele é quase obrigatório, o que contradiz o pilar 4 (doc 00) e "composição não obrigatória" (doc 01).
- Falta definir o desempate quando dois aliados escolhem o mesmo personagem simultaneamente, o timer de seleção, e o que fazer com quem não escolhe.

### C-03 — Aquisição do E do Controlador 1 (A)
- Doc 02: E = "duas cargas **gratuitas** por rodada".
- Doc 07: "em outra etapa apareceu **custo alto** para E". Já registrado como contradição; permanece **PENDENTE**.
- Nota adicional: Q e C do mesmo personagem já são "custo alto". Se E também for pago, quase tudo do kit é caro e a economia do personagem fica comprimida.

### C-04 — "Aquisição mista" × kit do Duelista 1 (M)
- Doc 02 (estrutura): aquisição **mista** (algumas compradas, outras com carga própria).
- Duelista 1: "Habilidades normais são compradas com créditos", o que torna as 3 compradas. E (Dash) é descrito como "uma carga por rodada", sem indicar se é gratuito.
- Dash e Slide "podem ser combinados". Falta custo, cooldown de combinação e limite de velocidade resultante.

### C-05 — Zona de Supressão: "região circular" × "paredes bloqueiam propagação" (A)
- A zona é descrita como "região circular grande", com "limites fixos" e "imóvel". Também "Paredes/estruturas sólidas bloqueiam propagação".
- Uma região circular que o muro bloqueia deixa de ser um círculo. É um volume recortado por oclusão, e isso muda custo de servidor, UI (limite visual) e regra de "dentro/fora" para dispositivos grandes.
- Faltam: a zona é um volume 3D (altura) ou cilindro/área 2D? Um jogador no 2º andar está dentro? Como "dentro" é calculado em dispositivos com várias partes ("qualquer parte")?
- A exigência "região precisa **caber integralmente em área válida**" (círculo grande) pode ser quase impossível em mapas apertados. Isso restringe o design do mapa e pode reduzir os pontos de instalação ao ponto de a Ultimate ser previsível.

### C-06 — Zona de Supressão: duração total e relógio da rodada (A)
- Instalação "média" + preparação "longa" + duração (não definida; só se diz que o cronômetro da Ultimate pausa na interferência) dentro de uma rodada de **100 s**.
- Sem números não dá para saber se a Ultimate cabe na rodada, se pode cruzar a rodada, nem se o que sobra é jogável. Falta a regra: **o que acontece com a zona/núcleo/fumaças no fim da rodada** (limpeza de estado).

### C-07 — "Carga consumida no início da ativação" × "cancelar devolve a carga" (A)
- Regra (doc 02 + 06): carga consumida no início da ativação, **após confirmação do servidor**. Se a ativação já começou, interrupção por supressão **não devolve** a carga.
- Mas, para a própria Zona de Supressão: "Cancelamento antes da confirmação devolve a carga" e "Cancelar **durante a instalação** devolve a carga **integralmente**".
- Parecem conflitar: o que é "início da ativação" para a Zona: abrir o mapa, confirmar posição, ou começar a instalar física? Já está listado em doc 07 ("tentativa bloqueada antes do consumo × ativação confirmada e depois interrompida"), mas **falta definir o marco exato por Ultimate**.

### C-08 — Taxonomia ausente afeta todo o conteúdo (B)
O doc 07 já pede a taxonomia. Impacto concreto, sem a qual a Zona e o servidor não podem ser implementados:
- A Zona fala de "dispositivo", "projétil", "canalização", "passiva tecnológica", "efeito persistente", "controle contínuo". **Não existe nenhuma passiva** em nenhum dos 4 kits documentados, então "passiva tecnológica" é um termo sem referente.
- Fumaça é **dispositivo** (suprimível) ou **efeito persistente** (continua)? Barreira e Sensor são dispositivos; a fumaça remota já ativada? Foco óptico/Drone/Marcador? Dash/Slide são "habilidades normais" bloqueáveis?
- Sob a regra "habilidades normais novas são bloqueadas", **o Duelista 1 perde toda a mobilidade** dentro da zona (Dash/Slide são suas habilidades). É um contrajogo muito forte, e a Zona tem alcance global e dura bastante. Precisa decisão de design explícita.
- Múltiplas Zonas de jogadores diferentes e dispositivos anexados a jogador/objeto móvel: ambos pendentes.

### C-09 — Fumaças "esféricas" × Cortina retangular × Zona de Neblina (M)
- Regras gerais do Controlador 1: "Fumaças esféricas, opacas e estáticas". Cortina é **retangular**; a Zona de Neblina é "região grande" com núcleo.
- Falta definir como uma esfera interage com a geometria (atravessa parede? Preenche só o volume aberto?). Isso é o ponto técnico mais caro (seção 4, T-05).
- A tabela de cronômetros durante interferência já está listada como pendente (doc 07).

### C-10 — "Alerta sem posição exata" redundante entre kits (M)
- Duelista 2 **Marcador de ameaça** e Controlador 2 **Sensor Territorial** são funcionalmente quase iguais (alerta de presença, sem posição, compartilhado, destruível, afetado por interferência). Mais as categorias de utilitário "reconhecimento" e "defesa/contenção". Risco de sobreposição de identidade (pilar 2 e 4).

### C-11 — Utilitários compartilhados × habilidades de kit (A)
- Seis categorias universais incluem **fumaça** e **interferência tecnológica**, que são justamente a identidade do Controlador 1 e o contrajogo central do Controlador 2. Relação "utilitários genéricos × habilidades" já é pendência crítica (doc 04), mas é anterior ao fechamento de qualquer kit.

### C-12 — "Aim assist/visão através de paredes" e Visão de Precisão (M)
- A Visão de precisão do Duelista 2 mostra contorno compartilhado de inimigos "diretamente visíveis" e persiste brevemente. Requer que o **servidor** decida o que é "visível", por causa de anti-wallhack (T-04). Não é contradição de texto, mas o texto não diz quem calcula visibilidade.

### C-13 — Economia: "solicitar arma ao aliado" sem mecânica (M)
- "Aliado aceita e compra a arma" + "sem transferência de créditos". Não está dito se a arma é entregue por drop, se o doador mantém uma cópia, se o pedido consome crédito do doador antes da entrega, e quanto de abuso por conluio é aceitável (boosting). Descarte/coleta pendentes (doc 04).

### C-14 — Auditoria × privacidade/legal (M)
- Doc 03: "nenhum administrador pode apagar registros de auditoria". Conflita com retenção limitada e direito de eliminação (LGPD/GDPR). É preciso política de retenção, base legal e tratamento de pedidos de eliminação. Já listado como "validar conformidade legal", mas o princípio absoluto "nunca apagar" precisa de reescrita (proposta, não alteração).

### C-15 — Escala do sistema de auditoria × estágio do projeto (M)
- O doc 03 descreve instância de recurso independente, revisão externa, dupla autorização, lista de reserva de avaliadores, fiscalização independente. É um desenho de **organização madura**, não de protótipo. Não é contradição, mas é **desalinhamento de escopo**: a parte técnica (log autoritativo, cadeia de custódia, IDs) é necessária desde o início; o processo humano não bloqueia o vertical slice.

---

## 4. Lacunas técnicas

| ID | Lacuna | Por que importa |
|---|---|---|
| T-01 | Engine/versão, linguagem, framework | Determina tudo que vem depois. Unreal e Unity foram citadas apenas como "a avaliar". |
| T-02 | Tick rate, taxa de snapshot, orçamento de latência, política de jitter | Define a sensação de tiro e o custo de servidor. |
| T-03 | Modelo de movimento (física própria vs física da engine) e determinismo | A previsão/reconciliação exige movimento determinístico entre cliente e servidor; Dash, Slide e movimento reduzido na Zona precisam entrar no mesmo modelo. |
| T-04 | Relevância/visibilidade no servidor (anti-wallhack) | Alertas "sem posição exata", Visão de precisão, fumaça opaca e núcleo oculto por fumaça exigem que o servidor **não envie** dados que o cliente não deveria ter. |
| T-05 | Representação de fumaça no servidor (esfera × geometria × voxels) | É a base de linha de visão, de tiros que atravessam fumaça e da validação de "enxergar". |
| T-06 | Lag compensation com **estado dinâmico** | Barreira que bloqueia disparos, dispositivos destrutíveis e núcleo com HP exigem rebobinar não só jogadores, mas estado de objetos. Regra de rebobinamento máximo pendente. |
| T-07 | Penetração/materiais | Pendente no doc 04; afeta a malha de colisão, os materiais da arte e o custo de hit-scan. |
| T-08 | Pipeline de metadados de mapa (volumes de posicionamento válido, locais de instalação, áreas de Zona) | A Zona de Supressão e as posições válidas dependem disso; sem ferramenta, é inviável validar mapas. |
| T-09 | Anticheat: fornecedor/abordagem, requisitos de SO, custo | Pendente. Afeta compatibilidade (ex.: Linux/Proton), privacidade e orçamento. |
| T-10 | Backend: contas, matchmaking, ranking, parties, persistência, economia | Todo pendente. A economia in-match é do servidor de partida; economia persistente (cosméticos) é outra coisa. |
| T-11 | Hospedagem e regiões de servidor dedicado, escalabilidade, custo | Pendente. Principal custo recorrente do projeto. |
| T-12 | Reconexão, abandono, pausa, remake | Pendente; a política de "servidor mantém processo" na perda de conexão (doc 06) precisa de regras de jogo correspondentes. |
| T-13 | Observabilidade: crash reporting, telemetria, privacidade | A telemetria é requisito (regra 9), mas sem esquema de eventos e política de minimização. |
| T-14 | Build, patcher, launcher, CI, testes automatizados de rede | Pendente. |
| T-15 | Ordenação de eventos simultâneos | "Supressão prevalece em empate": precisa de definição de empate (mesmo tick? mesma ordem de chegada?). Só faz sentido com tick rate definido. |

## 5. Lacunas de design

| ID | Lacuna |
|---|---|
| D-01 | Elenco: 3 dos 7 personagens (2 Iniciadores, 1 Sentinela) sem nenhuma habilidade. Nomes, lore e identidade visual também inexistentes. |
| D-02 | Economia completa: valores de recompensa, custos, bônus de vitória/derrota, reset, limite de créditos, fases de compra. |
| D-03 | Arsenal nominal: 12–15 armas sem lista, classes, dano, cadência, alcance, recuo, precisão, mobilidade, munição, recarga. |
| D-04 | Utilitários: catálogo nominal, custos, contrajogo. |
| D-05 | Regras do objetivo: tempo de instalar/desativar, timer pós-instalação, quem pode desativar, se o tempo de instalação conta nos 100 s, vitória por tempo/defesa. |
| D-06 | Prorrogação, desempate, desconexão, pausa, remake, condições excepcionais de vitória. |
| D-07 | Mapas: quantidade, temas, layouts, tempos de rotação, spawns e proteção de spawn. Nenhum mapa existe. |
| D-08 | Modos adicionais, treinamento (explicitamente não inventar). |
| D-09 | Ultimate: valores de carga, pesos e limites; regras de carga entre rodadas e prorrogação; o que significa "participação efetiva" e "colaboração artificial" (precisa de heurística anti-abuso). |
| D-10 | Valores numéricos de todas as habilidades (durações, HP, raios, alcances, tempos). O doc só usa "curta/média/longa", e o Controlador 2 já foi indicado como sem números. |
| D-11 | Matriz de interações entre habilidades e prioridade de estados ("duas habilidades disputam o mesmo estado"). |
| D-12 | Matchmaking, ranque, torneios, modo espectador/observador, replays. |
| D-13 | UI/HUD, acessibilidade (daltonismo, legendas visuais de som, redução de efeitos), onboarding, comunicação (voz/chat/pings). |
| D-14 | Progressão, cosméticos, monetização (F2P "considerado", sem decisão). Não presumir pay-to-win. |
| D-15 | Direção artística é só PROPOSTA de tom; sem conceitos, sem guia de legibilidade (cores de time, silhuetas). A Zona usa ciano; falta paleta que não colida com outros efeitos. |
| D-16 | Segurança do jogador: denúncias, moderação de chat/voz, proteção de menores. |

## 6. Lacunas de produção

Equipe e papéis, orçamento, cronograma, escopo do protótipo (agora só há fases em `CLAUDE_INSTRUCTIONS.md`), critérios de aceite, plano de playtest, licenciamento de ferramentas/engine, plataforma de distribuição (Steam etc.), classificação etária, estratégia de marca e verificação de nomes (ICARUS é nome comum; requer busca de marca antes de investir).

## 7. Decisões que dependem do responsável (ordem sugerida)

1. **Aprovar/ajustar o elenco** (C-01, C-02): escolher 6 ou 7 e a composição.
2. **Resolver C-03** (E do Controlador 1 gratuito ou pago).
3. **Aprovar a taxonomia universal** (C-08) antes de fechar qualquer interação com a Zona.
4. **Decidir se a Zona de Supressão entra no protótipo** ou fica para depois (C-05 a C-08).
5. **Decidir a matriz de contrajogo mobilidade × Zona** (C-08).
6. **Aprovar o escopo do vertical slice** (ver `PROTOTYPE_PLAN.md`).
7. Autorizar o **comparativo técnico de engines** (ver `TECHNICAL_PROPOSAL.md`).
8. Definir equipe, orçamento e plataforma-alvo de lançamento.

Itens da auditoria (doc 03) podem esperar, exceto a parte técnica de logs (ver `TECHNICAL_PROPOSAL.md`, seção 6).

## 8. Itens que não devo (e não vou) fazer

- Escolher engine, tick rate ou anticheat como se fossem aprovados.
- Inventar habilidades dos 2 Iniciadores e do Sentinela, nomes, armas, mapas ou números de balanceamento.
- Corrigir o "oito" do doc 02 diretamente: a correção é uma proposta (C-01).
- Declarar qualquer regra "testada" ou "balanceada".
