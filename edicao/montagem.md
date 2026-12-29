# Montagem do fluxo de edição

Fase atual: 2 (entrevista) · Atualizado em 2026-12-29

## Ambiente
- Sistema: Linux x86_64 (container na nuvem) · Python 3.13 · FFmpeg 6.1 · Node 22 · Git 2.43
- CPU: 4 núcleos · RAM: 15 GB · GPU: nenhuma
- Instalado nesta montagem: nada ainda

## Decisões
- Revisão: só assistindo ao MP4 renderizado (ajustes pelo chat)
- Tipo e formato: vídeo narrado, vertical 9:16, 1080x1920, 30 fps, ~1 min; curiosidades e historinhas curtas para TikTok, Reels, Facebook
- Voz: ElevenLabs · Imagens: Midjourney (sem API oficial; a pessoa gera e sobe os arquivos, salvo outra escolha)
- Pastas: ferramentas em `edicao/`; um vídeo por pasta em `videos/<nome>/`, arquivos soltos na raiz, trabalho do Claude em `_CLAUDE/`
- Transcrição: vira alinhamento do roteiro com o áudio (tempo por palavra); a definir
- Processamento: a definir (sem GPU)
- Notas faladas: não se aplica · Cortes: não se aplica (sem gravação bruta)
- Animação: só movimento nas imagens (zoom lento, deslocamento, troca a cada 3–5 s), sem animações extras
- Câmera / Efeitos / Som / Legendas / Revisões / Nomes: a definir

## Perfil
- Referências: 3 reels do Facebook (1900162247738117 "cidade da Amazônia onde carro é proibido"; 1178093244797891 "milionário me deu um milhão"; 1041267835688863 sem título). Vídeos ainda não recebidos.

## Fluxo aprovado
(ainda não)

## Skills escritas
- [ ] nenhuma

## Próximo passo
Decidir como a voz sai (API do ElevenLabs ou a pessoa sobe o MP3); seguir entrevista (animação, câmera, som, legendas); receber os 3 reels.

## Atualização 2026-12-29 (mudança de rumo)
- Estilo escolhido: stickman, skill `directing-stickman-videos` (em `.claude/skills/`), Code Engine (B), renderizado localmente. Midjourney fica para depois.
- O usuário delegou ao Claude a escolha do estilo B1–B10 mais adequado a cada vídeo (curiosidades e historinhas, 9:16, ~1 min, voz ElevenLabs).
- Guia de escolha usado: curiosidade/fato curioso → B3; explicação/ciência → B1; história estranha/reviravolta cômica → B6; lenda urbana/suspense → B4; mito/lenda → B8; hábito/escolha do dia a dia → B2 ou B10.
