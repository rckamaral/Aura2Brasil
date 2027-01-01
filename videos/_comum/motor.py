#!/usr/bin/env python3
"""Motor comum dos vídeos "E se...". Uso: python motor.py <pasta do vídeo> [quadros t1 t2 ...]
Cada vídeo tem _CLAUDE/tools/cenas.py com as cenas, SCENES, SONS() e SAIDA."""
import json, math, random, subprocess, sys
from pathlib import Path
import numpy as np, skia

AQUI = Path(__file__).resolve().parent
VID = Path(sys.argv[1]).resolve(); REPO = AQUI.parents[1]
W, H, FPS = 720, 1280, 30
TAU = math.tau
TF = skia.Typeface.MakeFromFile(str(REPO/'.claude/skills/directing-stickman-videos/examples/b10-window/Poppins-Bold.ttf'))
def carrega(p): exec(compile(p.read_text(encoding='utf-8'), str(p), 'exec'), globals())
carrega(AQUI/'base.py')
T = json.load(open(VID/'_CLAUDE/audio/timings.json', encoding='utf-8'))
CAPS = json.load(open(VID/'_CLAUDE/audio/captions.json', encoding='utf-8'))
FIM = T['duration']
carrega(AQUI/'desenhos.py')

def botao_segue(c, x, y, v):
    if v <= 0: return
    z = pop(v/.3)*(1+.05*math.sin(v*9))
    c.save(); c.translate(x, y); c.scale(z, z)
    caixa(c, -250, -62, 500, 124, 0xe2493f, 62, 9)
    text(c, '+ ME SEGUE', 0, 24, 66, 0xffffff, INK, 10); c.restore()

def voa(c, cx, cy, s, t, ang=0.0, **kw):
    """boneco no ar, girado em torno do próprio centro"""
    c.save(); c.translate(cx, cy); c.rotate(ang)
    kw.setdefault('hl', (-150, -300+math.sin(t*7)*14)); kw.setdefault('hr', (150, -300-math.sin(t*7)*14))
    kw.setdefault('fl', (-85, -35+math.sin(t*5)*12)); kw.setdefault('fr', (85, -35-math.sin(t*5)*12))
    guy(c, 0, 200*s, s, t, sombra=False, **kw); c.restore()

def selo(c, s, x, y, k, fundo=0x171e4a, cor=AMARELO, tam=66):
    z = pop(k/.3)
    if z <= 0: return
    w = skia.Font(TF, tam).measureText(s); w, f = min(w, 580), min(1, 580/w)
    c.save(); c.translate(x, y); c.scale(z, z)
    caixa(c, -w/2-36, -tam*.85, w+72, tam*1.7, fundo, 32, 8)
    text(c, s, 0, tam*f*.36, tam*f, cor, INK, 8); c.restore()

def pergunta(c, t, u, linhas, k_segue, by=500):
    for i, s in enumerate(linhas): letreiro(c, s, 360, 170+i*105, u-.25*i, 82, 0xffffff if i == 0 else AMARELO)
    letreiro(c, 'COMENTA AÍ', 360, 190+len(linhas)*105, u-1.0, 62, 0x52e07a)
    botao_segue(c, 360, by, u-k_segue+.15)

carrega(VID/'_CLAUDE/tools/cenas.py')

def caption(c, t):
    for cp in CAPS:
        if cp['start'] <= t < cp['end']+.05:
            k = clamp((t-cp['start'])/.12); sc = .85+.15*(1-(1-k)**3)
            s = cp['text'].upper(); size = 56
            w = skia.Font(TF, size).measureText(s)
            if w > 640: size *= 640/w
            c.save(); c.translate(W/2, .87*H); c.scale(sc, sc); text(c, s, 0, size*.36, size, a=k); c.restore()
            return

def frame(surface, t):
    c = surface.getCanvas()
    i = max(i for i, (a, _) in enumerate(SCENES) if a <= t+1e-6)
    a, fn = SCENES[i]; b = SCENES[i+1][0] if i+1 < len(SCENES) else FIM
    u = t-a
    with cam(c, 1+(.07*(1-ease(u/.2)) if i else 0), 360, 640): fn(c, t, u, b-a)
    caption(c, t)
    return surface.toarray(colorType=skia.kRGBA_8888_ColorType)

def efeitos(dur, path):
    sr = 48000; mix_ = np.zeros(int(dur*sr), np.float32)
    def tt(d): return np.arange(int(d*sr))/sr
    def poe(ini, sinal, g):
        i = max(0, int(ini*sr)); j = min(len(mix_), i+len(sinal))
        if j > i: mix_[i:j] += (g*sinal[:j-i]).astype(np.float32)
    for tipo, ini in SONS():
        if tipo == 'pop':
            x = tt(.11); poe(ini, np.sin(TAU*(420*x+2600*x*x))*np.sin(np.pi*x/.11)**2, .15)
        elif tipo == 'baque':
            x = tt(.6); poe(ini, np.sin(TAU*(80-40*x)*x)*np.exp(-x*9), .42)
        elif tipo == 'tique':
            x = tt(.22); poe(ini, np.sin(TAU*140*x)*np.exp(-x*18)+.4*np.sin(TAU*1100*x)*np.exp(-x*60), .24)
        else:                                   # nota: número = frequência
            x = tt(.6); poe(ini, np.sin(TAU*tipo*x)*np.exp(-x*6), .1)
    mix_.tofile(path)

def final():
    """sons padrão da última fala (pergunta e me segue)"""
    n = len(T['shots']); s = W_(n, 'segue')
    return [(660, T['shots'][n-1]['start']), (988, s), (1319, s+.1)]

def main():
    surface = skia.Surface(W, H)
    check = VID/'_CLAUDE/check'; check.mkdir(exist_ok=True)
    if sys.argv[2:3] == ['capa']:
        grande = skia.Surface(1080, 1920); c = grande.getCanvas(); c.scale(1.5, 1.5); CAPA(c)
        grande.makeImageSnapshot().save(sys.argv[3], skia.kPNG); return
    if sys.argv[2:3] == ['quadros']:
        if sys.argv[3:4] == ['planos']: sys.argv[3:] = [str(a+((SCENES[i+1][0] if i+1 < len(SCENES) else FIM)-a)*.75) for i, (a, _) in enumerate(SCENES)]
        tempos = [float(a) for a in sys.argv[3:]]
        if not tempos:                         # dois quadros por cena
            for s in T['shots']: tempos += [s['start']+(s['end']-s['start'])*k for k in (.4, .88)]
        imgs = [frame(surface, a)[::2, ::2].copy() for a in tempos]
        while len(imgs) % 6: imgs.append(np.zeros_like(imgs[0]))
        sheet = np.concatenate([np.concatenate(imgs[i:i+6], 1) for i in range(0, len(imgs), 6)], 0)
        skia.Image.fromarray(np.ascontiguousarray(sheet), colorType=skia.kRGBA_8888_ColorType).save(str(check/'quadros.png'), skia.kPNG)
        return
    som = VID/'_CLAUDE/audio/sfx.f32'; efeitos(FIM, som)
    out = VID/SAIDA
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-i', str(VID/'_CLAUDE/audio/narration.wav'), '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', str(som),
        '-filter_complex', '[1:a][2:a]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.95[a]',
        '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-maxrate', '6M', '-bufsize', '12M', '-pix_fmt', 'yuv420p',
        '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-t', str(FIM), '-movflags', '+faststart', str(out)], stdin=subprocess.PIPE)
    for i in range(round(FIM*FPS)):
        ff.stdin.write(frame(surface, i/FPS).tobytes())
    ff.stdin.close()
    if ff.wait(): sys.exit('ffmpeg falhou')
    som.unlink()
    print('ok', out, FIM)

main()
