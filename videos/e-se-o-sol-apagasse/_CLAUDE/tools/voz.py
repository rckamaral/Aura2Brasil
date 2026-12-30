#!/usr/bin/env python3
"""Voz (Edge TTS), tempos e legendas curtas a partir de roteiro.md."""
import asyncio, json, subprocess, re
from pathlib import Path
import numpy as np, edge_tts

VID = Path(__file__).resolve().parents[2]
OUT = VID/'_CLAUDE/audio'
VOZ, RITMO, SR = 'pt-BR-AntonioNeural', '+4%', 48000
linhas = [(int(m[1]), m[2].strip()) for m in (re.match(r'\|\s*(\d+)\s*\|([^|]+)\|', r) for r in (VID/'roteiro.md').read_text(encoding='utf-8').splitlines()) if m]

async def fala(texto, mp3):
    ws = []
    c = edge_tts.Communicate(texto, VOZ, rate=RITMO, boundary='WordBoundary')
    with open(mp3, 'wb') as f:
        async for ch in c.stream():
            if ch['type'] == 'audio': f.write(ch['data'])
            elif ch['type'] == 'WordBoundary': ws.append((ch['offset']/1e7, (ch['offset']+ch['duration'])/1e7, ch['text']))
    return ws

async def main():
    audio = [np.zeros(int(.25*SR), np.float32)]; t = .25; words, shots = [], []
    for n, texto in linhas:
        mp3 = OUT/f'l{n}.mp3'
        for tentativa in range(12):
            try:
                ws = await fala(texto, mp3); break
            except edge_tts.exceptions.EdgeTTSException:
                if tentativa == 11: raise
                await asyncio.sleep(min(20, 3*(tentativa+1)))
        pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(mp3), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                                           capture_output=True, check=True).stdout, np.float32)
        mp3.unlink()
        alto = np.flatnonzero(np.abs(pcm) > .004)
        a, b = max(0, alto[0]-int(.04*SR)), min(len(pcm), alto[-1]+int(.1*SR))
        pcm = pcm[a:b]
        # pausas de verdade: silêncio extra depois de cada vírgula e ponto, sem quebrar a entonação da frase
        extra = {',': .20, ':': .30, ';': .30, '.': .34, '!': .36, '?': .46, '…': .42, '...': .42}
        cursor, cortes, somado, ajustadas = 0, [], 0.0, []
        for k, (s, e, w) in enumerate(ws):
            ajustadas.append((s+somado, e+somado, w))
            i = texto.lower().find(w.lower(), cursor)
            if i < 0: continue
            m = re.match(r'["”]*(\.\.\.|[,:;.!?…])', texto[i+len(w):]); cursor = i+len(w)
            if m and k+1 < len(ws):
                meio = (e+ws[k+1][0])/2-a/SR
                cortes.append((int(max(0, meio)*SR), extra[m[1]])); somado += extra[m[1]]
        pedacos, ant = [], 0
        for pos, seg in cortes:
            pedacos += [pcm[ant:pos], np.zeros(int(seg*SR), np.float32)]; ant = pos
        pcm = np.concatenate(pedacos+[pcm[ant:]]); ws = ajustadas; cursor = 0
        for s, e, w in ws:
            i = texto.lower().find(w.lower(), cursor); fim = False
            if i >= 0:
                cursor = i+len(w); fim = bool(re.match(r'["”]*[.?!:,…]', texto[cursor:]))
            words.append(dict(word=w, start=round(t+s-a/SR, 3), end=round(t+e-a/SR, 3), line=n, punct=fim))
        dur = len(pcm)/SR+.45
        shots.append(dict(line=n, start=round(t, 3), end=round(t+dur, 3), text=texto))
        audio += [pcm, np.zeros(int(.45*SR), np.float32)]; t += dur
    wav = np.concatenate(audio)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', str(OUT/'narration.wav')], input=wav.tobytes(), check=True)
    caps, cur = [], []
    def fecha():
        if cur:
            caps.append(dict(start=cur[0]['start'], end=cur[-1]['end'], text=' '.join(w['word'] for w in cur))); cur.clear()
    for w in words:
        if cur and (w['line'] != cur[0]['line'] or len(' '.join(x['word'] for x in cur+[w])) > 18): fecha()
        cur.append(w)
        if len(cur) >= 3 or w['punct']: fecha()
    fecha()
    for i in range(len(caps)-1): caps[i]['end'] = round(min(caps[i+1]['start']-.02, caps[i]['end']+.35), 3)
    for nome, dado in (('timings.json', dict(duration=round(len(wav)/SR, 3), shots=shots, words=words)), ('captions.json', caps)):
        (OUT/nome).write_text(json.dumps(dado, ensure_ascii=False, indent=1), encoding='utf-8')
    print('duração', round(len(wav)/SR, 1), '| palavras', len(words))
    for s in shots[:5]: print(s['line'], s['start'], s['end'])
    print(' '.join(f"{w['word']}@{w['start']}" for w in words if w['line'] <= 4))

asyncio.run(main())
