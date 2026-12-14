# ICARUS — RISK_REGISTER

**Probabilidade (P) e Impacto (I):** B baixa, M média, A alta. São **estimativas de análise documental**, não medições. Todas devem ser revisadas após o spike.
Cada item referencia lacunas de `GAP_ANALYSIS.md` quando aplicável.

## Escopo e produção

| ID | Risco | P | I | Mitigação proposta | Gatilho de revisão |
|---|---|---|---|---|---|
| R-01 | Escopo de jogo comercial completo (armas, mapas, ranqueadas, anticheat, backend, auditoria) sem equipe ou orçamento definidos | A | A | Congelar o escopo do vertical slice; adiar auditoria humana, ranque e monetização. | Definição de equipe/orçamento |
| R-02 | Elenco indefinido (C-01, C-02) bloqueia escopo | A | A | Decisão do responsável antes de P2. | Aprovação |
| R-03 | Nenhum item aprovado; mudanças tardias invalidam trabalho | A | M | Registro de decisões com estado; mudança só por proposta formal. | Cada fase |
| R-04 | Complexidade de Ultimate/Zona consome o protótipo | A | A | Fora do vertical slice inicial; só depois de movimento/tiro validados. | Fim de P2 |
| R-05 | Nome "ICARUS" com conflito de marca | M | M | Busca de anterioridade antes de investir em identidade. | Antes de divulgação |

## Design e balanceamento

| ID | Risco | P | I | Mitigação | Gatilho |
|---|---|---|---|---|---|
| R-06 | Zona de Supressão dominante: alcance global, sem exigir visão, desliga habilidades; mobilidade do Duelista 1 totalmente anulada (C-08) | A | A | Playtest isolado; matriz de contrajogo; parâmetros (duração, resistência do núcleo) por telemetria. | Primeiro playtest |
| R-07 | Região da Zona "caber integralmente" limita posições; Ultimate previsível ou inviável em mapas apertados (C-05) | M | M | Definir tamanho relativo ao mapa; ferramenta de validação. | Primeiro mapa |
| R-08 | Duração da Zona/fumaças vs 100 s de rodada (C-06) | M | A | Definir tempos em relação ao relógio da rodada; simulações. | Ao fixar números |
| R-09 | Pouca escolha na seleção + Sentinela único = função obrigatória (C-02), contrário ao pilar 4 | A | M | Ampliar elenco ou ajustar regra de seleção por proposta. | Antes de lançar seleção |
| R-10 | Sobreposição Marcador/Sensor e utilitários genéricos × habilidades de kit (C-10, C-11) | M | M | Matriz de função/identidade. | Ao fechar kits |
| R-11 | Economia desbalanceada; "pedir arma" abre conluio/boosting (C-13) | M | M | Detecção de padrões por telemetria; regras de drop. | Ao fechar economia |
| R-12 | Legibilidade: fumaças, zonas, contornos, efeitos ciano, avisos para ambas as equipes competem visualmente com tiros e inimigos | A | A | Guia de legibilidade; teste com daltônicos e configurações de efeitos. | Primeiros assets |
| R-13 | Acessibilidade tratada tarde (muito avisos só visuais/sonoros) | M | M | Requisitos desde o HUD inicial. | Início de UI |
| R-14 | Números "médio/longo/alto" interpretados de forma diferente por pessoas diferentes | A | M | Tabela única de valores nomeados, aprovada. | Antes de implementar habilidades |

## Técnicos / rede

| ID | Risco | P | I | Mitigação | Gatilho |
|---|---|---|---|---|---|
| R-15 | Engine escolhida por preferência, sem medição; retrabalho caro | M | A | Spike comparativo com critérios fixos; regras de jogo independentes da engine. | Fim de P1 |
| R-16 | Netcode competitivo subestimado: previsão/reconciliação e lag comp são difíceis | A | A | Começar por movimento+tiro; simulador de rede; testes automatizados de regressão. | Durante P2 |
| R-17 | Lag comp com estado dinâmico (barreiras, dispositivos, núcleo) cria discrepâncias de "tiro que acertou no cliente" (T-06) | A | A | Histórico por objeto; limite de rebobinamento; testes dedicados. | P2/P3 |
| R-18 | Fumaça esférica × geometria sem regra definida causa divergência de visão e disputas competitivas (T-05) | A | A | Decisão de design + protótipo de visibilidade no servidor. | Antes da 1ª fumaça |
| R-19 | Vazamento de informação ao cliente (wallhack) via relevância ou alertas (T-04) | A | A | Filtragem no servidor, testes de segurança. | P2 |
| R-20 | Empates e ordenação de eventos simultâneos (T-15) geram frustração se parecerem injustos | M | M | Regra determinística + replay para disputas. | Ao implementar habilidades |
| R-21 | Anticheat de terceiros incompatível com plataforma/privacidade ou caro (T-09) | M | A | Avaliar cedo; servidor como defesa primária. | P1 |
| R-22 | Custos de servidores dedicados e regiões inviáveis (T-11) | M | A | Modelo de custo após spike de CPU por partida. | Após P2 |
| R-23 | Telemetria coleta dados em excesso; problema de privacidade | M | A | Minimização; esquema aprovado; consulta jurídica. | Antes de coletar |
| R-24 | Metadados de mapa mal validados (posições inválidas, exploits de dispositivos) | M | M | Validação automática; playtests. | Primeiro mapa |
| R-25 | Falta de ferramentas internas (replay, simulador, validador) torna depuração inviável | M | A | Priorizar ferramentas no plano. | Início de P2 |

## Segurança, jurídico e governança

| ID | Risco | P | I | Mitigação | Gatilho |
|---|---|---|---|---|---|
| R-26 | Princípio "ninguém apaga registros" conflita com LGPD/GDPR (C-14) | M | A | Política de retenção, base legal, consulta jurídica; revisar o texto por proposta. | Antes de persistir dados |
| R-27 | Processo de recurso independente sem estrutura real (C-15) | A | M | Adiar para pós-protótipo; manter apenas a base técnica. | Pré-lançamento |
| R-28 | Penalidades e denúncias sem catálogo: arbitrariedade e risco reputacional | M | A | Catálogo e critérios objetivos antes de qualquer sanção real. | Beta |
| R-29 | Proteção de menores, moderação de voz/chat e denúncias falsas | M | A | Política e ferramentas antes de abrir chat/voz. | Beta |
| R-30 | Alegação de cópia de conteúdo protegido (regra 5) | B | A | Revisão de originalidade em nomes, mapas, armas, UI e habilidades. | Cada conteúdo novo |

## Principais três

Com maior exposição agora: **R-02** (elenco), **R-16/R-17** (netcode e lag comp com estado dinâmico) e **R-06** (Zona de Supressão).
