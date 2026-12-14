# ICARUS — Análise do pacote V2 (diferenças em relação ao V1)

**Base:** `ICARUS_PACOTE_COMPLETO_V2.zip` (18 arquivos; o `MANIFEST.json` confere com os arquivos). Nenhum item deste documento altera decisões já registradas em `DECISION_LOG.md`.

## 1. Natureza do V2
É uma reorganização e condensação do V1, com 16 docs em vez de 8, que acrescenta contratos de sistema (doc 15), um plano de marcos M0–M7 (doc 13), uma matriz de bloqueadores (doc 14) e algumas regras novas de Ultimate (doc 05). Não traz conteúdo novo para as áreas que você listou como faltantes (ver `CONTENT_ROADMAP.md`).

## 2. Conflito de estado com o `DECISION_LOG.md` (precisa da sua confirmação)
- O V2 diz que "todo o conteúdo é PROPOSTA ou PENDENTE" e que "nenhuma decisão é aprovada automaticamente". O doc 14 lista como "devem permanecer propostas": 13 rodadas, troca após 12, 100 s, dois locais, 100 HP, arsenal 12–15, limite de 2 utilitários e **elenco de seis**.
- Isso colide com D-001 a D-004, em que você aprovou o elenco de 6 com o Controlador 1 e, em bloco, as propostas.
- **Tratamento adotado:** as aprovações do log continuam valendo, porque foram explícitas e o V2 é um texto genérico para qualquer leitor. Se você quer que o V2 as reponha como propostas, diga e eu reverto o log.

## 3. Alterações de conteúdo verificadas
| # | Mudança | Efeito |
|---|---|---|
| V2-01 | O doc 03 não repete mais o erro "soma oito". Descreve seis vs distribuição 2/1/2/1 vs dois Controladores. | Resolvido por D-001/D-002. |
| V2-02 | O README manda usar `docs/12_MATRIZ_DE_DECISOES_E_PENDENCIAS.md`, mas esse arquivo não existe. A matriz é o `14_...`; o doc 12 é a auditoria. | Referência quebrada; corrigir no V3. |
| V2-03 | Novo conceito geral de **preparação de Ultimate** com holograma no pulso (doc 05): qualquer Ultimate parece ter uma fase de preparação interrompível por movimento, postura, troca de arma, recarga, habilidade, objetivo ou deslocamento forçado; receber dano e girar câmera não interrompem. | Regra universal nova. Conflita com o Controlador 1: a Zona de Neblina é descrita com "ativação imediata". Precisa decidir se a preparação é universal. |
| V2-04 | Os campos de instalação da Zona de Supressão perderam detalhes do V1: movimentação reduzida e disparo bloqueado durante o posicionamento, troca de arma cancelando, altura fixa. A troca de arma só aparece agora como interruptor da preparação de Ultimate. | Possível perda silenciosa de regra. Fora do escopo do protótipo (D-002); registrar para a fase do Controlador 2. |
| V2-05 | O V2 troca "dispositivos aliados do Controlador não são afetados" por "proprietário e dispositivos próprios são imunes". | Ambíguo: dispositivos de aliados do proprietário? |
| V2-06 | Doc 01: "tempo esgotado deve favorecer a defesa" (nova condição de vitória, PROPOSTA). | Interage com o relógio de 100 s; falta definir se a instalação conta nele. |
| V2-07 | Doc 06: "velocidade de projétil ou hitscan, conforme arquitetura". | Hitscan vs projétil é decisão de design com impacto grande em lag comp e legibilidade; não pode ficar "conforme arquitetura". |
| V2-08 | Doc 12 (auditoria) ficou mais curto. Sumiram "nenhum administrador pode apagar registros" e "nenhuma pessoa controla sozinha investigação, decisão e recurso" como regras explícitas; permanece a separação de responsabilidades e dupla autorização. | Alivia o conflito com LGPD/GDPR (C-14), mas o princípio de proteção contra abuso ficou implícito. |
| V2-09 | Doc 09 amplia as telas (voz/texto, espectador/replay, perfil, histórico) e doc 13 cria M0–M7. | O M0–M7 equivale ao P0–P5 do meu plano (tabela abaixo). |

## 4. Mapa de marcos (V2 vs. meu plano)
| V2 | Meu plano | Observação |
|---|---|---|
| M0 pré-produção, escolher engine com prova técnica | P0 + P1 | P1 parcial (ver `icarus-spike/README.md`). |
| M1 combate, M2 multiplayer | P2 | Mesmo escopo. |
| M3 loop de rodada, M4 mapa cinza | P4 | Só depois de regras de rodada, economia e armas definidas. |
| M5 primeiro kit, M6 vertical slice | P3 | Kit do Controlador 1 (D-002). |
| M7 expansão | P5 | |

## 5. Contradições que continuam abertas
C-05 (Zona circular vs paredes), C-06 (duração vs 100 s), C-07 (marco de consumo da carga), C-08 (taxonomia), C-09 (fumaça esférica vs geometria), C-10, C-11, C-13, mais V2-03, V2-05 e V2-07. As de C-05 a C-08 pertencem ao Controlador 2 e estão adiadas.

## 6. Instruções do V2 sobre o formato de resposta (A–H)
As seções A–H pedidas já estão cobertas por: `GAP_ANALYSIS.md` (A–D), `TECHNICAL_PROPOSAL.md` (E), `PROTOTYPE_PLAN.md` (F–G) e `CONTENT_ROADMAP.md` (H). Posso consolidar tudo num único arquivo no formato A–H se você quiser.
