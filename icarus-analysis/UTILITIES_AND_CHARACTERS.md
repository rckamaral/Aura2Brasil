# ICARUS — Utilitários e personagens que faltam (rascunho)

**Estado:** PROPOSTA. Todos os números são **EXEMPLO** até playtest; nomes são funcionais e provisórios. Nada foi testado em jogo nem balanceado.
**Base aprovada:** 6 utilitários compartilhados por categoria, máximo de 2 por jogador por rodada; elenco de 6 com 2 Duelistas, 1 Controlador (fumaça), 2 Iniciadores e 1 Sentinela (D-001/D-002); preparação universal de Ultimate (D-006); hitscan (D-005); economia e armas em `WEAPONS_AND_ECONOMY.md`; regras de rodada em `ROUND_RULES.md`.
**Dados e verificador:** `icarus-tools/data/utilities.json`, `characters.json`, `content_check.py` (todas as verificações passaram; resultado em `results/content_check.md`).
**Fora de escopo (D-002):** Controlador 2 e Zona de Supressão. Interações com eles ficam para a fase posterior.

## 1. Regras comuns
- **Limite:** até 2 utilitários por jogador por rodada (aprovado). Limite por equipe é proposta por item.
- **Dano a aliados por utilitários:** desativado (PROPOSTA; a documentação não define fogo amigo para armas, ver pergunta 1).
- **Efeitos de velocidade:** o menor multiplicador prevalece, sem acumular (coerente com a regra do Controlador 2).
- **Interferência:** uma por implantação; o dispositivo avisa 1 s antes de reativar (regras do V2).
- **Eventos simultâneos:** a ordem do servidor decide; supressão prevalece em empate (aprovado).
- **Desconexão:** dispositivos já instalados continuam; canalizações do jogador desconectado são canceladas; a carga segue o marco de consumo (Ultimate: na confirmação do servidor).
- **Telemetria por habilidade:** `AbilityRequested`, `AbilityValidated`, `AbilityStarted`, `AbilityCompleted`, `AbilityInterrupted`, `DeviceDestroyed`, `DeviceInterfered`, todos com ID global e sequência.
- **Preparação universal:** toda Ultimate tem preparação de até 5 s (D-006). Valores EXEMPLO: Neblina 3 s, Mapa de Ecos 3 s, Onda de Ruptura 3 s, Bastião 4 s e, por mudança proposta (seção 4), Sequência de impulsos 2 s e Visão de precisão 3 s.

## 2. Catálogo de utilitários (1 por categoria, mínimo para o protótipo)

| Nome | Categoria | Preço | Limite equipe | Uso | Ativação / duração (s) | Forma | Efeito | Contrajogo |
|---|---|---|---|---|---|---|---|---|
| Névoa Curta | fumaça | 200 | 2 | Lançamento manual; ativa ao impacto; pode ser destruída em voo (1 acerto). | 0.0 / 5 | Esfera opaca estática, raio 2,5 m (EXEMPLO), alcance de arremesso ~25 m | Bloqueia visão de todos. Sem dano. | Aguardar o fim; Pulso Interferente; Rompedor; destruir em voo. |
| Pulso Cegante | desorientação | 250 | 4 | Lançamento manual; detona 0,9 s após o primeiro impacto; pode ser destruído em voo. | 0.9 / 1.4 | Esfera de 12 m com linha de visão; efeito depende do ângulo de visão e da distância | Ofusca a visão por até 1,4 s (1,4 s de pico e 0,5 s de retorno). Sem dano. Afeta qualquer jogador olhando (inclusive aliados e o proprietário). | Desviar o olhar; quebrar a linha de visão; destruí-lo em voo. |
| Granada Fragmentadora | explosivos | 300 | 4 | Lançamento manual; detona 1,6 s após ser lançada. | 1.6 / 0 | Esfera de 5 m com linha de visão do centro ao jogador | Dano de 70 no centro, caindo linearmente a 20 na borda. Passa pela armadura como dano normal. Proprietário sofre 50%. Dano a aliados: desativado (PROPOSTA). | Sair do raio, quebrar a linha de visão, sinal sonoro. |
| Sonda Pulsante | reconhecimento | 250 | 2 | Lançamento manual; fixa-se em superfície; pulsa uma vez 1,2 s depois. | 1.2 / 1.2 | Raio de 18 m, só com linha de visão da sonda | Revela contornos dos inimigos visíveis à sonda por 1,2 s, compartilhado com a equipe proprietária. Não vê através de paredes. | Destruir a sonda (HP 20); estalo audível 0,6 s antes do pulso; sair da linha de visão. |
| Cobertura Portátil | defesa/contenção | 300 | 3 | Instalação manual na mira, apenas no chão; implantação 0,8 s. | 0.8 / 15 | Painel 2,4 m de largura × 1,1 m de altura | Bloqueia passagem e disparos para ambas as equipes. Um por jogador. | Destruir (HP 300), flanquear, explosivos. |
| Pulso Interferente | interferência tecnológica | 300 | 2 | Lançamento manual; detona no impacto. | 0.0 / 6 | Esfera de 7 m | Aplica Interferência por 6 s a cada dispositivo ou fumaça inimiga dentro do raio, uma única vez por implantação. Não afeta jogadores. | Reposicionar dispositivos; usar outra categoria; destruí-lo em voo. |

### Interações, cancelamento, feedback e eventos

| Nome | Paredes | Fumaças | Barreiras | Dispositivos | Cancelamento | Feedback | Eventos de servidor |
|---|---|---|---|---|---|---|---|
| Névoa Curta | Segue a regra única de fumaça × geometria (C-09, pendente). | Distância mínima entre centros; não conta no limite de 3 fumaças do Controlador 1. | Não afeta. | Pode ser desativada por Pulso Interferente (transparente por 6 s; o cronômetro segue). | Posição inválida devolve a utilidade. | Projétil com rastro; nuvem de cor neutra; som de ativação audível a 20 m. | UtilityThrown, UtilityActivated, UtilityExpired, UtilityInterfered |
| Pulso Cegante | Bloqueadas; precisa de linha de visão. | Bloqueada por fumaça. | Bloqueada por barreira sólida. | Sem efeito em dispositivos. | Não aplicável. | Brilho pulsante e bipe acelerado no último 0,9 s. | UtilityThrown, UtilityDetonated, PlayerBlinded |
| Granada Fragmentadora | Bloqueada; precisa de linha de visão. | Não bloqueia. | Bloqueada por barreira sólida; danifica a barreira (150). | Danifica dispositivos destrutíveis. | Não aplicável. | Pino audível ao ser lançada; ícone de perigo na HUD a menos de 6 m. | UtilityThrown, UtilityDetonated, DamageApplied |
| Sonda Pulsante (HP 20) | Bloqueada. | Bloqueada. | Bloqueada por barreira sólida. | Não detecta dispositivos. | Posição inválida devolve a utilidade. | Luz âmbar; estalo de aviso; contorno com cor da equipe. | UtilityThrown, ProbePulse, PlayerRevealed, DeviceDestroyed |
| Cobertura Portátil (HP 300) | Só instala em chão válido. | Sem efeito. | Distância mínima entre coberturas. | Não sofre interferência (objeto passivo). | Posição inválida devolve a utilidade. | Painel translúcido azul; som de implantação; estilhaços ao destruir. | UtilityDeployed, DeviceDamaged, DeviceDestroyed, UtilityExpired |
| Pulso Interferente | Atravessa paredes finas; bloqueada por paredes espessas (EXEMPLO). | Fumaça interferida fica transparente por 6 s; o cronômetro continua. | Não afeta barreiras físicas. | Dispositivo interferido deixa de operar e avisa antes de reativar (1 s). | Não aplicável. | Anel elétrico azul; ruído de estática. | UtilityThrown, UtilityDetonated, DeviceInterfered, DeviceReactivationWarning, DeviceReactivated |

O catálogo tem só um item por categoria, o mínimo para o protótipo. Itens adicionais não foram inventados.

## 3. Personagens

### Iniciador 1 — Informação (rastro e eco) (Iniciador)
**Identidade:** Informação aproximada por som e rastro, sem revelar posição exata, com contrajogo de furtividade.

| Item | Q — Eco Gravado | E — Lanterna de Rastro | C — Sonar Direcional | X — Mapa de Ecos |
|---|---|---|---|---|
| Aquisição | compra | gratuita | compra | carga |
| Carga/preço | 1 carga(s); compra medio (300) | 1 carga(s); gratuita | 2 carga(s); compra medio (300) | 1 carga(s); carga de Ultimate; preparação 3 s |
| Entrada | Instalação manual no chão ou parede; ativação instantânea | Lançamento manual; marca o chão ao impacto | Segurar 0,8 s apontando (canalização, arma abaixada) | Ultimate: preparação universal de 3 s (EXEMPLO) |
| Estados | instalado → gravando (8 s) → reprodução (4 s) → fim | em voo → marca ativa (10 s) → fim | canalização → pulso → fim | preparação → pulso global → desvanecimento |
| Forma e alcance | Esfera de captação com raio de 10 m; ignora paredes finas e é limitada por paredes espessas (EXEMPLO) | Disco de 5 m no chão | Cone de 40°, alcance de 25 m | Mapa inteiro, alertas por setor (células de 12 m) |
| Duração | 12 s no total | 10 s | Pulso instantâneo | Pulso de 2 s; alertas por 4 s com desvanecimento |
| Aliados | Veem marcadores aproximados (células de 3 m) dos passos gravados na reprodução. | Veem as pegadas luminosas (vida de 4 s) de inimigos que andam ou correm sobre a marca, só com linha de visão para a superfície. | Recebem, por inimigo no cone, apenas uma faixa de distância (perto <8 m, médio 8–18 m, longe 18–25 m) e a direção aproximada. | Veem no mapa tático um alerta de setor para cada inimigo vivo. |
| Inimigos | Ouvem um clique no início e no fim da gravação. | Veem a marca no chão. | Ouvem um estalo a 15 m do usuário. | Recebem aviso sonoro e visual global no início do pulso; quem está parado e agachado há 1,5 s ou mais não é marcado. |
| Proprietário | Igual aos aliados. | Igual aos aliados. | Igual aos aliados. | Igual aos aliados. |
| Interações | Grava só passos de quem anda ou corre; agachado e parado não geram ruído. Fumaça não afeta. Paredes espessas limitam. | Fumaça oculta as pegadas; paredes bloqueiam a visão; agachado ou andando devagar não deixa pegadas. | Paredes sólidas bloqueiam; fumaça não bloqueia; detecta qualquer postura; não detecta dispositivos. | Fumaça não bloqueia; paredes não bloqueiam; não detecta dispositivos. |
| Destruição/interferência | HP 40; sofre Interferência (pausa a gravação). | Sem HP; a Interferência encerra a marca (uma vez). | Não é dispositivo; sem HP. | Não aplicável; a preparação pode ser interrompida (doc 05 do V2). |
| Cancelamento e carga | Posição inválida devolve a carga. | Posição inválida devolve a carga. | Cancelar antes do pulso devolve a carga; após o pulso, consumida. | Carga consumida na confirmação do servidor; interrupção depois não devolve. |
| Feedback | Luz verde pulsante; marcadores em contorno tracejado na reprodução. | Brilho âmbar no chão; pegadas com contorno suave. | Anel direcional na HUD; estalo curto. | Anel branco/ciano no pulso e ondas no mapa. |
| Servidor | Servidor registra passos e só envia as células aproximadas durante a reprodução. | Servidor decide quem pisa e envia pegadas só a quem tem linha de visão para a superfície. | Servidor envia só a faixa e a direção por alvo, nunca a posição. | Servidor envia só setores, nunca posições exatas. |
| Contrajogo | Andar agachado; destruir; sair do raio; Pulso Interferente. | Andar devagar; fumaça; Pulso Interferente; evitar a área. | Ouvir o estalo; ficar fora do cone; quebrar a linha de visão. | Ficar parado e agachado; ouvir o aviso; matar o usuário durante a preparação. |

### Iniciador 2 — Abertura (choque e avanço) (Iniciador)
**Identidade:** Facilita a entrada abalando defensores e acelerando a equipe; contra dispositivos adversários.

| Item | Q — Detonador Magnético | E — Marcha Sincronizada | C — Rompedor | X — Onda de Ruptura |
|---|---|---|---|---|
| Aquisição | compra | gratuita | compra | carga |
| Carga/preço | 2 carga(s); compra medio (300) | 1 carga(s); gratuita | 1 carga(s); compra alto (500) | 1 carga(s); carga de Ultimate; preparação 3 s |
| Entrada | Lançamento manual; fixa-se em superfície | Ativação instantânea | Ativação manual direcional (animação de 0,5 s) | Ultimate: preparação universal de 3 s (EXEMPLO) |
| Estados | em voo → fixa → fusível 1,0 s → pulso | ativo (4 s) → fim | animação → pulso → fim | preparação → três pulsos a cada 1,2 s → fim |
| Forma e alcance | Esfera de 6 m com linha de visão | Aliados vivos num raio de 8 m | Cone de 60°, alcance de 9 m | Cone de 70°, alcance de 18 m, a partir do proprietário |
| Duração | Abalo de 2 s | 4 s | Instantâneo | 3,6 s (movimento do proprietário −50%) |
| Aliados | Não são afetados. | Velocidade +12%. | Sem efeito. | Sem efeito. |
| Inimigos | Abalo: velocidade −35% e desvio ×1,5 por 2 s. Sem dano. | Sem efeito direto. | Sem efeito em jogadores. | Abalo forte: velocidade −50% e desvio ×1,8 enquanto no cone e por 0,8 s depois. Sem dano. |
| Proprietário | Não afetado. | Igual aos aliados. | Som alto audível a 20 m. | Movimento reduzido. |
| Interações | Paredes e fumaça bloqueiam a linha de visão; barreiras sólidas bloqueiam. | Não altera mira, dano nem desvio; o menor multiplicador de velocidade prevalece (PROPOSTA). | Dá 150 de dano a barreiras e dispositivos; aplica Interferência de 5 s a cada dispositivo inimigo (uma vez por implantação); ignora fumaça; paredes sólidas bloqueiam. | Paredes e fumaça bloqueiam; coberturas baixas não bloqueiam. Morte do proprietário encerra os pulsos restantes. |
| Destruição/interferência | HP 20; Interferência desativa. | Não aplicável. | Não aplicável. | Não aplicável. |
| Cancelamento e carga | Posição inválida devolve a carga. | Carga consumida no uso. | Cancelar durante a animação devolve a carga. | Carga consumida na confirmação do servidor; interrupção depois não devolve. |
| Feedback | Luz vermelha pulsante e bipe acelerado no fusível. | Rastro de energia visível aos inimigos e som de ativação. | Onda de choque curta com estilhaços. | Anéis de energia vermelhos com aviso sonoro claro. |
| Servidor | Servidor valida a linha de visão no momento do pulso. | Servidor aplica o multiplicador; cliente prevê só visualmente. | Servidor lista os objetos atingidos e emite o evento por objeto. | Servidor aplica o efeito por pulso, com linha de visão. |
| Contrajogo | Quebrar a linha de visão; destruir; sair do raio. | Sinal visível e sonoro; efeito curto. | Ficar fora do alcance; ouvir o som; posicionar dispositivos longe de passagens. | Sair do cone; quebrar a linha de visão; eliminar o proprietário. |

### Sentinela — Guardião (flanco e reparo) (Sentinela)
**Identidade:** Controle de flancos por alerta e engano, com apoio limitado de colete (sem recuperar vida).

| Item | Q — Isca Holográfica | E — Fio de Alarme | C — Estação de Reparo | X — Bastião |
|---|---|---|---|---|
| Aquisição | compra | gratuita | compra | carga |
| Carga/preço | 1 carga(s); compra baixo (150) | 2 carga(s); gratuita | 1 carga(s); compra alto (500) | 1 carga(s); carga de Ultimate; preparação 4 s |
| Entrada | Instalação manual no chão | Instalação manual em duas superfícies (distância máx. 8 m) | Instalação manual no chão; ativação instantânea | Ultimate: preparação universal de 4 s (EXEMPLO) |
| Estados | ativa (6 s) → dissipada | instalado → armado (45 s) → disparado/expirado | ativa (20 s) → esgotada/expirada | preparação → núcleo instalado → domo ativo (12 s) → fim |
| Forma e alcance | Silhueta do personagem que anda em linha reta na direção apontada, 5 s | Feixe linear entre dois pontos | Estação com raio de uso de 3 m | Domo de 8 m ao redor de um núcleo no chão |
| Duração | 6 s | 45 s | 20 s | 12 s |
| Aliados | Veem ícone azul sobre a isca. | Recebem alerta direcional por setor quando um inimigo cruza o fio; ouvem os passos dele por 4 s num raio de 20 m. | Recuperam 8 pontos de durabilidade de colete por segundo enquanto estão parados e dentro do raio; reserva total de 40. | Recebem −20% de dano (aplicado antes do colete) e recuperam 3 pontos de colete por segundo. |
| Inimigos | Veem uma silhueta e ouvem passos; um tiro a dissipa. | Veem uma leve distorção no feixe a menos de 6 m. | Veem a estação; não a usam. | Veem o domo e o núcleo. |
| Proprietário | Avisado quando dissipada. | Igual aos aliados. | Igual aos aliados. | Igual aos aliados. |
| Interações | Sem colisão com jogadores nem dano; a isca não gera abates nem pontuação de Ultimate. | Detecta jogadores em qualquer postura; paredes bloqueiam o feixe; fumaça não bloqueia. | Só recupera durabilidade de colete; não cura vida; fumaça não afeta. | Não bloqueia disparos nem movimento; fumaça não afeta. Morte do proprietário não encerra (PROPOSTA). |
| Destruição/interferência | 1 HP. | HP 30; Interferência desativa por 6 s. | HP 150; Interferência pausa a recuperação. | Núcleo com HP 600; Interferência pausa o efeito por 6 s (uma vez). |
| Cancelamento e carga | Posição inválida devolve a carga. | Posição inválida devolve a carga; até 2 fios ativos por jogador. | Posição inválida devolve a carga. | Carga consumida na confirmação do servidor; interrupção depois não devolve. |
| Feedback | Leve cintilação holográfica e trajetória retilínea. | Pulso curto na HUD, som de alarme. | Luz verde e som contínuo suave. | Domo cian-esbranquiçado translúcido; núcleo visível. |
| Servidor | Servidor simula a isca; nunca dá resultado de dano. | Servidor detecta o cruzamento e envia setor e áudio. | Servidor controla a reserva e a recuperação. | Servidor define quem está dentro e aplica a redução. |
| Contrajogo | Cintilação; um tiro a dissipa; trajetória retilínea. | Ver a distorção; destruir; Pulso Interferente; passar por cima de forma segura (se houver pulo suficiente, EXEMPLO). | Destruir; pressionar quem usa; Pulso Interferente. | Destruir o núcleo (cerca de 19 tiros de torso do Falcão); evitar a área; Pulso Interferente. |

## 4. Propostas de mudança a regras existentes (não aplicadas)
| Regra atual | Problema | Alteração sugerida | Impactos | Riscos/testes |
|---|---|---|---|---|
| Sequência de impulsos (D1 X) sem preparação | Contraria a preparação universal (D-006) | Preparação de 2 s (EXEMPLO) | Ritmo da Ultimate do D1; HUD | Playtest de tempo; teste de interrupção |
| Visão de precisão (D2 X) sem preparação | Idem | Preparação de 3 s (EXEMPLO) | HUD, ritmo | Idem |
| Zona de Neblina "ativação imediata" (C1 X) | Idem (já em `ROUND_RULES.md`) | Preparação de 3 s | Kit do C1 | Idem |
| Utilitário de fumaça compartilhado × identidade do C1 | A categoria aprovada invade o Controlador | Névoa Curta pequena (2,5 m, 5 s), limite 2 por equipe, fora do limite de 3 do C1 | C1, economia | Playtest: quanto o C1 perde de valor |

## 5. Achados da verificação

## Matriz de sobreposição por família

| Família | Habilidades e utilitários |
|---|---|
| abalo | I2.Q, I2.X |
| alerta_presenca | D2.C, S1.E |
| bloqueio_visao | C1.Q, C1.E, C1.C, C1.X, UTIL.nevoa_curta |
| buff_defesa | S1.X |
| buff_velocidade | I2.E |
| buff_visual | D2.E |
| cobertura | UTIL.cobertura_portatil |
| dano_area | UTIL.fragmentadora |
| dano_estrutura | I2.C |
| desorientacao | D1.Q, UTIL.pulso_cegante |
| engano | S1.Q |
| info_recon | D2.Q, D2.X, I1.Q, I1.E, I1.C, I1.X, UTIL.sonda_pulsante |
| interferencia | I2.C, UTIL.pulso_interferente |
| mobilidade | D1.E, D1.C, D1.X |
| reparo | S1.C, S1.X |

Habilidades gratuitas: [('C1', 'E'), ('I1', 'E'), ('I2', 'E'), ('S1', 'E')]

Leitura:
- **Informação concentrada:** `info_recon` tem 7 itens (4 no Iniciador 1, 2 no Duelista 2, 1 utilitário). É esperado no Iniciador 1, mas há risco de dominância de informação; revisar a Sonda Pulsante e o Mapa de Ecos primeiro.
- **Mapa de Ecos ignora fumaça e paredes** (alertas aproximados por setor). Isso reduz o valor do Controlador 1 contra essa Ultimate. Contrajogo atual: ficar parado e agachado e o aviso global. Revisar em playtest.
- **Alerta de presença** repete-se entre Marcador de ameaça (D2) e Fio de Alarme (S1) com diferenças (o Fio inclui áudio dos passos por 4 s). A redundância permanece, e pode ser aceita ou o Marcador ser diferenciado.
- **Interferência** repete-se entre Rompedor (I2) e Pulso Interferente (utilitário); o Rompedor também causa dano a estruturas. Aceitar a sobreposição ou tirar a interferência do Rompedor.
- **Economia:** gasto por rodada se todas as habilidades pagas forem compradas: Controlador 1 = 1.000 (Q alto + C alto), Iniciador 2 = 800, Sentinela = 650, Iniciador 1 = 600. O simulador de economia assumiu 500 de habilidades na compra completa (3.800). Proposta: manter 500 como referência e deixar quem quer o kit inteiro juntar mais, ou rebaixar a faixa do C1.
- **Bastião e colete:** depende da conclusão do ajuste do colete pesado (achado em `WEAPONS_AND_ECONOMY.md`).

## 6. Testes propostos (por habilidade)
1. Posição inválida devolve a carga, sem duplicar.
2. Comando duplicado descartado por ID.
3. Interrupção da preparação por cada gatilho do doc 05 do V2 e não interrupção por dano e rotação de câmera.
4. Destruição e Interferência dos dispositivos (HP, uma interferência por implantação, aviso de 1 s).
5. Eco Gravado, Lanterna, Sonar, Fio e Mapa de Ecos: **o cliente nunca recebe posição exata** (teste de vazamento no servidor).
6. Linha de visão e fumaça para Pulso Cegante, Sonda, Detonador e Onda de Ruptura.
7. Abalo e Marcha: o multiplicador de menor velocidade prevalece.
8. Limite de 2 utilitários por rodada e limite por equipe.
9. Limpeza de fim de rodada remove todos os dispositivos e efeitos.
10. Reconexão durante Bastião, Mapa de Ecos e Fio ativos.

## 7. O que ainda não está definido (e eu não inventei)
Nomes finais, lore e visual dos personagens; valores validados; aquisição de Ultimate (valores de carga); utilitários adicionais; fogo amigo; regras de recuperação de colete fora das fontes propostas; cura de vida; áudio e VFX detalhados; interação com a Zona de Supressão; kit completo do Duelista 1 e 2 em formato de contrato (existem só no V2).

## 8. Perguntas (não bloqueiam o próximo bloco)
1. **Fogo amigo:** existe para armas e utilitários? Assumi desativado para utilitários.
2. Aceita a Estação de Reparo (recupera colete, não vida) como a "cura limitada" do Sentinela?
3. Aceita as preparações propostas para as Ultimates do D1 e D2 (2 s e 3 s)?
