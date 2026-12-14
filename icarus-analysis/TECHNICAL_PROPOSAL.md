# ICARUS — TECHNICAL_PROPOSAL

**Status:** PROPOSTA de análise. Nenhuma tecnologia foi escolhida ou aprovada. Nada aqui foi prototipado ou medido. Afirmações sobre engines e bibliotecas vêm de conhecimento geral e **precisam de verificação** (versões, licenças e preços mudam) antes de qualquer decisão.

## 1. Requisitos derivados da documentação

| Requisito | Fonte | Implicação técnica |
|---|---|---|
| 5v5, FPS 1ª pessoa, PC | 00 | Poucos jogadores por partida; o custo está em precisão de tiro e latência, não em volume de entidades. |
| Servidor dedicado autoritativo | 06 | Servidor headless por partida; toda decisão de dano, cooldown, compra, objetivo. |
| Cliente envia intenções | 06 | Protocolo de comandos com IDs de sequência. |
| Previsão limitada + reconciliação | 06 | Movimento determinístico e compartilhado; rollback visual. |
| Dano por região, recuo por arma, tiro em movimento penalizado | 01, 04 | Hitboxes por região no servidor; recuo determinístico/replicável (seed). |
| Fumaça opaca para todos, barreira que bloqueia disparos, dispositivos destrutíveis | 02 | Estado de mundo dinâmico entra em linha de visão, balística e lag compensation. |
| Zonas globais por mapa tático | 02 | Metadados de mapa de posicionamento válido, consultados pelo servidor. |
| Ordem de eventos do servidor; supressão vence empate | 06 | Eventos ordenados por tick; regra de empate definida no tick. |
| Auditoria com cadeia de custódia, IDs global+sequência | 03, 06 | Log de eventos assinado/encadeado, separado do processo de jogo. |
| Anticheat em camadas, privacidade | 06 | Servidor como primeira linha; cliente em segundo plano. |

## 2. Modelo de autoridade (proposta)

- **Servidor decide:** movimento final, disparos/acertos, dano, estado de habilidades (cargas, cooldowns, posição de dispositivos), economia, objetivo, resultado da rodada.
- **Cliente decide apenas:** entrada, apresentação, predição visual.
- **Cliente nunca recebe** informação que não deveria usar (ver 4.2).
- **Previsão no cliente:** movimento do jogador local; disparo/recuo/animação; uso de habilidades com feedback imediato mas **estado provisório** (ex.: início de Ultimate exibido, confirmação só depois do servidor, conforme doc 06).
- **Reconciliação:** reexecutar comandos não confirmados sobre o estado do servidor. As animações válidas são preservadas (doc 06).
- **Comandos críticos** (compra, Ultimate, instalação): ID único; duplicata é descartada.

## 3. Engine: comparação (sem escolha)

O doc cita apenas Unreal Engine 5 e Unity. Incluo uma terceira via como contexto, **não presente na documentação**, só para ser avaliada ou descartada pelo responsável.

| Critério | Unreal Engine 5 | Unity | Stack própria / engine mínima |
|---|---|---|---|
| Netcode de FPS pronto | Replicação, predição de movimento do personagem e servidor dedicado embutidos; modelos mais novos (Iris, Network Prediction) variam em maturidade, verificar. | Várias opções: Netcode for Entities (DOTS, com previsão), bibliotecas de terceiros (ex.: Fish-Net, Photon). Qualidade varia muito; verificar adequação a tiro competitivo. | Nada pronto; controle total, custo enorme. |
| Servidor dedicado headless | Suportado | Suportado | Total |
| Rebobinamento (lag comp) | Precisa implementar sobre o framework | Precisa implementar | Implementar |
| Fidelidade visual/legibilidade | Alta, com custo de otimização | Média-alta | Baixa por padrão |
| Linguagem | C++ (+ Blueprint) | C# | Qualquer |
| Curva de aprendizado e tamanho de build | Pesada | Moderada | Alta, por tudo precisar ser construído |
| Ferramentas de mapa (blockout, volumes) | Fortes | Fortes | Quase nada |
| Custo/licença | Verificar termos vigentes | Verificar termos vigentes | Tempo de equipe |
| Determinismo de movimento | Parcial (depende do uso do componente padrão) | Parcial | Total, se desenhado assim |
| Risco principal | Complexidade e tempo de iteração | Netcode competitivo exige escolher e validar a camada | Escopo e prazo |

**Como decidir (proposta):** não pela comparação teórica, mas por **spike comparativo com critérios fixos** (seção 7 e `PROTOTYPE_PLAN.md`, fase P1). A decisão depende de equipe, orçamento e experiência prévia, que a documentação não informa.

## 4. Pontos técnicos que a documentação cria

### 4.1 Tick rate e orçamento de latência (PENDENTE)
Valores típicos de FPS competitivo variam muito. **Não proponho número**; o spike mede custo de CPU do servidor por partida, largura de banda por cliente e atraso percebido com perfis de rede simulados (perda, jitter, latência). O tick rate e a taxa de snapshot saem desses resultados.

### 4.2 Visibilidade e anti-wallhack (T-04)
Vários recursos dependem de o servidor **não revelar** informação:
- Alertas de presença "sem posição exata" (Marcador, Sensor): enviar só o aviso/setor, não a posição.
- Visão de precisão: o servidor calcula "diretamente visível" e envia o contorno só desses alvos.
- Núcleo oculto por fumaça, dispositivos "fisicamente visíveis" mas sem marcador no mapa.
Isso pede filtragem de relevância **no servidor** (envio condicionado à visibilidade, com margem para latência), com custo e complexidade que precisam entrar no spike.

### 4.3 Fumaça, barreira e linha de visão (T-05, T-06)
- Representação da esfera de fumaça vs geometria: **decisão de design pendente** (atravessa parede? Preenche só o espaço aberto?). Opções técnicas: esfera simples com clipping por oclusão; volume voxelizado do espaço aberto; aproximação por poucos volumes convexos. A escolha afeta custo do servidor, equidade (cliente vê o mesmo que o servidor) e arte.
- Tiros que atravessam fumaça, barreiras que bloqueiam projéteis para ambos os times e dispositivos destrutíveis exigem **rebobinar estado de objetos**, não só jogadores. Proposta de investigação: guardar histórico curto por objeto dinâmico; limitar rebobinamento máximo (valor pendente).

### 4.4 Movimento (T-03)
Dash, Slide, Sequência de impulsos e redução de movimento durante a posição da Zona exigem um modelo de movimento no qual habilidades alteram o estado de movimento de forma determinística e predizível. Alternativas: usar o componente padrão de movimento da engine e estendê-lo, ou escrever movimento próprio. Critério: reproduzir exatamente o resultado cliente/servidor sob latência.

### 4.5 Metadados de mapa (T-08)
Para Zona, Sensor, Barreira ("somente no chão"), "posição inválida devolve a carga":
- Volumes/malhas de **área válida para posicionamento**, locais de instalação, áreas proibidas.
- Teste de "cabe integralmente" para uma região circular grande (custo + latência na UI do mapa tático). A UI usa os mesmos dados que o servidor, validando de novo no servidor.
- Ferramenta de validação automática por mapa (ver doc 05).

### 4.6 Habilidades e ordenação (T-15)
- Modelar habilidades como **máquina de estados de servidor** com fases (validação → início → canalização/preparação → ativa → fim) e pontos explícitos de consumo de carga. A matriz do doc 02 (supressão × cada fase) vira tabela de testes.
- Eventos do mesmo tick são ordenados por regra única (a definir); "supressão vence empate" vira regra determinística.
- Esta modelagem só faz sentido depois que a taxonomia (C-08) for aprovada.

### 4.7 Reconexão e desconexão (T-12)
O servidor continua simulando e o jogador reconecta ao estado oficial (doc 06). O jogo precisa de regras: tempo máximo, o jogador desconectado fica vulnerável/afk, bots? Pendente de design.

### 4.8 Anticheat (T-09)
Camadas sugeridas para **avaliar** (não escolher): (1) validação servidor (principal); (2) detecção estatística de comportamento a partir de telemetria; (3) integridade de cliente/driver de terceiros ou próprio. Decisões: fornecedor, compatibilidade com Linux/Steam Deck, custo, privacidade. Dependem de região de lançamento e orçamento.

## 5. Arquitetura modular proposta (esboço lógico)

Sem tecnologia atribuída.

```
Cliente
  Input -> Predição de movimento/tiro -> Renderização/HUD/áudio
  Camada de rede (comandos com seq., snapshots, reconciliação)

Servidor de partida (headless, uma partida por processo ou por thread)
  Simulação (tick): movimento, armas/hitboxes, habilidades (máquinas de estado),
                    economia in-match, objetivo, regras da rodada
  Visibilidade/relevância
  Lag compensation (histórico de jogadores e objetos dinâmicos)
  Emissor de eventos de auditoria (append-only, encadeado)

Serviços de backend (PENDENTE)
  Identidade/sessão, matchmaking, parties, ranque, persistência,
  telemetria, auditoria/casos, moderação

Ferramentas
  Validador de mapa, replay de partida a partir do log, simulador de rede,
  painel de telemetria
```

Princípio: **o código de regras do jogo é independente de engine** sempre que possível (simulação de habilidades, economia, regras de rodada), o que permite testes automatizados sem renderização e reduz o risco da escolha de engine. É uma recomendação de projeto, não requisito aprovado.

## 6. Segurança, privacidade e auditoria técnica

Podem ser desenhadas desde cedo, independentemente da parte humana do doc 03:
- Todo evento relevante (comando recebido, validação, resultado, rejeição) recebe **ID global + sequência por jogador**, e entra em log **append-only** com encadeamento (hash) para integridade.
- Armazenamento em memória durante a partida e persistência por política (retenção pendente; relação com LGPD/GDPR pendente, C-14).
- Replays/demos reproduzíveis a partir de eventos: viabilizam investigação e testes de regressão.
- Acesso restrito, trilha de acesso, exportação registrada.
- **Minimização:** definir esquema de telemetria e retenção antes de coletar.
- Não definir ainda: prazos, catálogo de penalidades, estrutura institucional de recursos (doc 03 pendências).

## 7. Critérios para o comparativo de engines (PROPOSTA)

Mesmo cenário de teste nas candidatas, com a mesma equipe-alvo:
1. Servidor dedicado headless rodando 10 clientes simulados.
2. Movimento FPS com previsão/reconciliação sob perfis de rede (latência, jitter, perda).
3. Tiro hit-scan com rebobinamento de jogadores **e** um objeto dinâmico destrutível.
4. Uma fumaça opaca com linha de visão validada no servidor.
5. Métricas: CPU/memória do servidor, banda por cliente, divergência de posição, tempo de iteração do desenvolvedor, tamanho de build, esforço estimado para evoluir.
6. Registro dos resultados reais antes de qualquer recomendação (regra 7).

## 8. Dependências

- Aprovação do escopo do vertical slice.
- Decisão do elenco (para saber quais habilidades influenciam a arquitetura).
- Definição de equipe/experiência (influencia peso da curva de aprendizado).
- Orçamento (servidores, licenças, anticheat).

## 9. Custos operacionais

Não é possível estimar sem tick rate, regiões e escala-alvo. Itens a modelar depois: servidores dedicados (núcleos × partidas simultâneas × regiões), banda, backend, armazenamento de replays/logs, anticheat, moderação humana.
