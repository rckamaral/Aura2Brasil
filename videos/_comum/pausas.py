#!/usr/bin/env python3
"""Limita o silêncio entre palavras na narração já gravada e reajusta tempos e legendas. Rodar depois de voz.py."""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np

OUT = Path(sys.argv[1]).resolve()/'_CLAUDE/audio'; SR = 48000
T = json.load(open(OUT/'timings.json', encoding='utf-8'))
CAPS = json.load(open(OUT/'captions.json', encoding='utf-8'))
pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(OUT/'narration.wav'), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                                   capture_output=True, check=True).stdout, np.float32)
cortes = []                                   # (início, fim) do silêncio retirado, em segundos
for a, b in zip(T['words'], T['words'][1:]):
    teto = .48 if a['line'] != b['line'] else (.34 if a['punct'] else None)
    g = b['start']-a['end']
    if teto and g > teto:
        meio = (a['end']+b['start'])/2; fora = g-teto
        cortes.append((meio-fora/2, meio+fora/2))

def novo(t): return round(t-sum(max(0, min(t, b)-a) for a, b in cortes), 3)

partes, ant = [], 0
for a, b in cortes:
    partes.append(pcm[ant:int(a*SR)]); ant = int(b*SR)
wav = np.concatenate(partes+[pcm[ant:]])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', str(OUT/'narration.wav')], input=wav.tobytes(), check=True)
for lista in (T['words'], T['shots'], CAPS):
    for item in lista:
        item['start'], item['end'] = novo(item['start']), novo(item['end'])
T['duration'] = round(len(wav)/SR, 3)
(OUT/'timings.json').write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding='utf-8')
(OUT/'captions.json').write_text(json.dumps(CAPS, ensure_ascii=False, indent=1), encoding='utf-8')
print('duração', T['duration'], '| cortes', len(cortes), '| teste', T['shots'][3]['end'])
