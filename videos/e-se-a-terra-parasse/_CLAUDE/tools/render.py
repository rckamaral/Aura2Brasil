#!/usr/bin/env python3
"""E se a Terra parasse de girar? Desenhos aqui, cenas em cenas.py.
Uso: python render.py               -> vídeo
     python render.py quadros t...  -> folha de quadros em _CLAUDE/check"""
import json, math, random, subprocess, sys
from pathlib import Path
import numpy as np, skia

VID = Path(__file__).resolve().parents[2]
REPO = VID.parents[1]
W, H, FPS = 720, 1280, 30
TAU = math.tau
TF = skia.Typeface.MakeFromFile(str(REPO/'.claude/skills/directing-stickman-videos/examples/b10-window/Poppins-Bold.ttf'))
exec(compile((Path(__file__).parent/'base.py').read_text(encoding='utf-8'), 'base.py', 'exec'))
T = json.load(open(VID/'_CLAUDE/audio/timings.json', encoding='utf-8'))
CAPS = json.load(open(VID/'_CLAUDE/audio/captions.json', encoding='utf-8'))
FIM = T['duration']
AMARELO = 0xffd83d

def W_(n, palavra, k=0):
    return [w['start'] for w in T['words'] if w['line'] == n and w['word'].lower().strip('.,:!?') == palavra.lower()][k]

def oval(c, x, y, rx, ry, p): c.drawOval(skia.Rect.MakeXYWH(x-rx, y-ry, 2*rx, 2*ry), p)
def forma(c, pts, cor, borda=6):
    path = skia.Path(); path.moveTo(*pts[0])
    for q in pts[1:]: path.lineTo(*q)
    path.close(); c.drawPath(path, P(cor))
    if borda: c.drawPath(path, P(INK, stroke=borda))
def caixa(c, x, y, w, h, cor, r=10, borda=6):
    rect(c, x, y, w, h, P(cor), r)
    if borda: rect(c, x, y, w, h, P(INK, stroke=borda), r)
def pop(k): return back(clamp(k))

def letreiro(c, s, x, y, k, tam=88, cor=AMARELO, rot=-3):
    if k <= 0: return
    z = pop(k/.25)
    w = skia.Font(TF, tam).measureText(s)
    if w > 660: tam *= 660/w
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z)
    text(c, s, 4, tam*.36+8, tam, INK, INK, 18); text(c, s, 0, tam*.36, tam, cor, INK, 16)
    c.restore()

# ---------------------------------------------------------------- espaço e planeta
_r = random.Random(4)
ESTRELAS = [(_r.uniform(0, W), _r.uniform(0, H), _r.uniform(1, 3.6), _r.uniform(0, TAU)) for _ in range(190)]

def espaco(c, t):
    vgrad(c, -60, H+60, [0x0c1650, 0x24308a, 0x5a3f9e], -60, W+120)
    for x, y, r, col in ((120, 230, 260, 0x4fd0ff), (640, 760, 300, 0xff6fb5), (200, 1150, 280, 0x7d5cff)):
        glow(c, x, y, r, col, .22)
    for x, y, r, f in ESTRELAS:
        c.drawCircle(x, y, r, P(0xffffff, .45+.5*abs(math.sin(t*2+f))))
    oval(c, 615, 200, 46, 46, P(0xd9dcec)); oval(c, 600, 188, 10, 10, P(0xb4b8cf)); oval(c, 628, 214, 14, 14, P(0xb4b8cf)); oval(c, 615, 200, 46, 46, P(INK, stroke=5))

# continentes estilizados em coordenadas do planeta (x: longitude, repete a cada 4.0; y: -1..1)
AMERICA_SUL = [(-.30, -.16), (-.12, -.30), (.10, -.24), (.30, -.10), (.46, .02), (.40, .20), (.26, .34), (.14, .52), (.02, .70), (-.06, .84), (-.12, .66), (-.14, .40), (-.24, .22), (-.38, .06)]
BRASIL = [(-.14, -.14), (.08, -.18), (.28, -.07), (.43, .03), (.37, .19), (.23, .31), (.10, .46), (.01, .40), (.02, .24), (-.14, .16), (-.28, .03)]
TERRAS = [AMERICA_SUL,
          [(-.45, -.74), (-.1, -.82), (.12, -.62), (-.02, -.45), (-.22, -.36), (-.3, -.5), (-.5, -.56)],
          [(1.15, -.45), (1.45, -.55), (1.70, -.30), (1.62, .05), (1.45, .45), (1.32, .30), (1.28, .02), (1.08, -.18)],
          [(1.25, -.82), (1.9, -.86), (2.55, -.66), (2.45, -.36), (2.05, -.30), (1.75, -.46), (1.35, -.62)],
          [(2.55, .25), (2.95, .18), (3.08, .40), (2.80, .52), (2.55, .44)]]

def planeta(c, cx, cy, R, giro, t, brasil=False):
    glow(c, cx, cy, R*1.55, 0x63c8ff, .55)
    clip = skia.Path(); clip.addCircle(cx, cy, R)
    c.drawPath(clip, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((cx-R*.35, cy-R*.4), R*1.7, [C(0x6fe0ff), C(0x2389e0), C(0x14418f)])))
    c.save(); c.clipPath(clip, True)
    base = -(giro % 4.0)
    for volta in (-4.0, 0.0, 4.0):
        for i, poly_ in enumerate(TERRAS):
            pts = [(cx+(x+base+volta)*R, cy+y*R) for x, y in poly_]
            forma(c, pts, 0x52c95a, 5)
            if i == 0 and brasil:
                forma(c, [(cx+(x+base+volta)*R, cy+y*R) for x, y in BRASIL], 0xffd83d, 6)
        for k, (x, y, s) in enumerate(((.55, -.5, 1.0), (1.9, .25, 1.3), (3.3, -.2, .9), (.9, .6, .8))):
            px, py = cx+(x+base*1.15+volta*1.15)*R, cy+y*R
            for dx, dy, rr in ((0, 0, .11), (.13, .02, .09), (-.12, .03, .08), (.02, -.05, .085)):
                oval(c, px+dx*R*s, py+dy*R*s, rr*R*s, rr*.55*R*s, P(0xffffff, .72))
    oval(c, cx, cy-R*.96, R*.55, R*.17, P(0xf4fbff)); oval(c, cx, cy+R*.97, R*.5, R*.16, P(0xf4fbff))
    c.drawCircle(cx+R*.55, cy+R*.35, R*1.05, P(0x071040, .34, blur=R*.22))
    c.restore()
    c.drawCircle(cx, cy, R, P(INK, stroke=8))
    c.drawCircle(cx, cy, R+12, P(0xaee8ff, .55, stroke=8, blur=6))

def seta_giro(c, cx, cy, R, t, k=1.0):
    r = skia.Rect.MakeXYWH(cx-R, cy-R, 2*R, 2*R)
    ini = 200+(t*70) % 40
    path = skia.Path(); path.addArc(r, ini, 110)
    for cor, w in ((INK, 30), (AMARELO, 18)): c.drawPath(path, P(cor, k, stroke=w))
    a = math.radians(ini+110); x, y = cx+math.cos(a)*R, cy+math.sin(a)*R; tx, ty = -math.sin(a), math.cos(a)
    forma(c, [(x+tx*52, y+ty*52), (x-ty*34, y+tx*34), (x+ty*34, y-tx*34)], AMARELO, 7)

# ---------------------------------------------------------------- cidade
def nuvem(c, x, y, s):
    for dx, dy, r in ((0, 0, 46), (52, 8, 36), (-50, 10, 34), (14, -24, 34)):
        oval(c, x+dx*s, y+dy*s, r*s, r*.72*s, P(0xffffff, .95))

def predio(c, x, base, w, h, cor, seed):
    r = random.Random(seed)
    caixa(c, x, base-h, w, h, cor, 8)
    rect(c, x+w-18, base-h+6, 12, h-12, P(0x000000, .16))
    for j in range(int((h-30)//46)):
        for i in range(int((w-24)//38)):
            caixa(c, x+16+i*38, base-h+20+j*46, 24, 30, r.choice((0xbfefff, 0xbfefff, 0xfff1a8, 0x7cc8ee)), 4, 3)
    caixa(c, x+w*.3, base-h-18, w*.3, 20, 0x8a8fa8, 4, 4)

def casa(c, x, base, s, t=0, rot=0.0):
    c.save(); c.translate(x, base); c.rotate(rot); c.scale(s, s)
    caixa(c, -90, -130, 180, 130, 0xffd9a0, 8)
    forma(c, [(-112, -126), (0, -216), (112, -126)], 0xe2493f, 7)
    caixa(c, -66, -96, 50, 50, 0xbfefff, 6, 5); c.drawLine(-41, -96, -41, -46, P(INK, stroke=4)); c.drawLine(-66, -71, -16, -71, P(INK, stroke=4))
    caixa(c, 20, -84, 46, 84, 0x9c5f34, 8, 5); c.drawCircle(56, -42, 5, P(AMARELO))
    c.restore()

def arvore(c, x, base, s, vento=0.0, rot=0.0):
    c.save(); c.translate(x, base); c.rotate(rot); c.scale(s, s)
    quad(c, (0, 0), (0, -60), (vento*30, -120), P(INK, stroke=30)); quad(c, (0, 0), (0, -60), (vento*30, -120), P(0x9c5f34, stroke=18))
    for dx, dy, r in ((-38, -136, 44), (40, -140, 46), (0, -176, 52), (0, -130, 46)):
        c.drawCircle(dx+vento*40, dy, r, P(INK))
    for dx, dy, r in ((-38, -136, 38), (40, -140, 40), (0, -176, 46), (0, -130, 40)):
        c.drawCircle(dx+vento*40, dy, r, P(0x3fb65a))
    for dx, dy in ((-20, -160), (28, -150), (-40, -120)): c.drawCircle(dx+vento*40, dy, 9, P(0x8fe08f))
    c.restore()

def carro(c, x, base, s, cor=0x3d8bff, rot=0.0):
    c.save(); c.translate(x, base); c.rotate(rot); c.scale(s, s)
    forma(c, [(-70, -58), (-44, -104), (38, -104), (66, -58)], cor)
    caixa(c, -38, -96, 34, 34, 0xbfefff, 5, 4); caixa(c, 6, -96, 34, 34, 0xbfefff, 5, 4)
    caixa(c, -100, -62, 200, 46, cor, 18)
    for dx in (-60, 60):
        c.drawCircle(dx, -14, 27, P(INK)); c.drawCircle(dx, -14, 11, P(0xaeb6c8))
    c.drawCircle(92, -44, 8, P(AMARELO))
    c.restore()

def cachorro(c, x, y, s, rot, t):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for dx in (-34, -14, 18, 38):
        c.drawLine(dx, 10, dx+math.sin(t*16+dx)*18, 46, P(INK, stroke=18)); c.drawLine(dx, 10, dx+math.sin(t*16+dx)*18, 46, P(0xc98a52, stroke=10))
    oval(c, 0, 0, 56, 30, P(0xc98a52)); oval(c, 0, 0, 56, 30, P(INK, stroke=6))
    c.drawCircle(56, -24, 28, P(0xc98a52)); c.drawCircle(56, -24, 28, P(INK, stroke=6))
    oval(c, 40, -36, 11, 22, P(0x8a5230)); c.drawCircle(64, -30, 7, P(0xffffff)); c.drawCircle(65, -30, 4, P(INK)); c.drawCircle(83, -20, 7, P(INK))
    c.restore()

def ceu_dia(c, t):
    vgrad(c, -60, H+60, [0x3fa9ff, 0x9fdcff, 0xfff0c8], -60, W+120)
    glow(c, 620, 170, 200, 0xfff3a0, .8); c.drawCircle(620, 170, 58, P(0xffe14d)); c.drawCircle(620, 170, 58, P(INK, stroke=5))
    for i, (x, y, s, v) in enumerate(((80, 210, 1.0, 16), (420, 330, .7, 24), (640, 470, .85, 12))):
        nuvem(c, (x+v*t) % (W+220)-110, y, s)

def cidade(c, t, arrasta=0.0, vento=0.0):
    ceu_dia(c, t)
    for x, w, h, cor in ((-20, 140, 330, 0xb7c6ea), (135, 110, 430, 0xc9b7e6), (260, 150, 280, 0xaecbe8), (430, 120, 470, 0xbcb9ec), (565, 170, 320, 0xb7d3e8)):
        caixa(c, x, 930-h, w, h, cor, 8, 4)
    predio(c, 20, 930, 150, 300, 0xff9d6c, 1); predio(c, 545, 930, 160, 370, 0x8d7be0, 2)
    casa(c, 290, 930, 1.05)
    rect(c, -60, 925, W+120, H, P(0x8ed16a)); c.drawLine(-60, 925, W+60, 925, P(INK, stroke=7))
    caixa(c, -60, 958, W+120, 150, 0x5a6080, 0, 6)
    for k in range(-1, 6): caixa(c, k*165+30, 1024, 84, 18, 0xfff6d0, 6, 0)
    for x, y in ((60, 1150), (250, 1200), (480, 1140), (650, 1215), (360, 1150)):
        for dx in (-12, 0, 12): quad(c, (x+dx, y), (x+dx, y-16), (x+dx*1.8, y-28), P(0x4f9c3c, stroke=6))
        c.drawCircle(x+30, y-12, 9, P(0xffffff)); c.drawCircle(x+30, y-12, 4, P(AMARELO))

def rastros(c, t, a=.8, n=16):
    r = random.Random(8)
    for _ in range(n):
        y, comp, v, x0 = r.uniform(120, 920), r.uniform(80, 240), r.uniform(1600, 2800), r.uniform(0, 1400)
        x = (x0+v*t) % 1400-300
        c.drawLine(x, y, x+comp, y, P(0xffffff, a*r.uniform(.4, 1), stroke=r.uniform(4, 9)))

def aviao(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    forma(c, [(-20, 10), (-90, 90), (-40, 92), (60, 14)], 0xc9d3ea)
    forma(c, [(-150, -10), (-178, -92), (-128, -90), (-84, -18)], 0xe2493f)
    caixa(c, -170, -28, 330, 62, 0xf4f7ff, 31)
    for i in range(6): c.drawCircle(-80+i*38, -4, 11, P(0x7cc8ee)); c.drawCircle(-80+i*38, -4, 11, P(INK, stroke=4))
    quad(c, (118, -24), (158, -16), (156, 6), P(INK, stroke=6))
    forma(c, [(-10, 6), (-70, 74), (-26, 76), (64, 10)], 0xaeb9d6)
    c.restore()

exec(compile((Path(__file__).parent/'cenas.py').read_text(encoding='utf-8'), 'cenas.py', 'exec'))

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

# ---------------------------------------------------------------- efeitos curtos
def efeitos(dur, path):
    sr = 48000; mix_ = np.zeros(int(dur*sr), np.float32); 
    def tt(d): return np.arange(int(d*sr))/sr
    def poe(ini, sinal, g):
        i = int(ini*sr); j = min(len(mix_), i+len(sinal))
        if j > i: mix_[i:j] += (g*sinal[:j-i]).astype(np.float32)
    def pop_(ini, g=.14):
        x = tt(.11); poe(ini, np.sin(TAU*(420*x+2600*x*x))*np.sin(np.pi*x/.11)**2, g)
    def baque(ini, g=.4):
        x = tt(.6); poe(ini, np.sin(TAU*(80-40*x)*x)*np.exp(-x*9), g)
    def nota(ini, f, g=.1):
        x = tt(.6); poe(ini, np.sin(TAU*f*x)*np.exp(-x*6), g)
    def tique(ini, g=.3):
        x = tt(.22); poe(ini, np.sin(TAU*140*x)*np.exp(-x*18)+.4*np.sin(TAU*1100*x)*np.exp(-x*60), g)
    pop_(W_(1, 'parasse')-.15); pop_(W_(1, 'cinco')-.15, .2); baque(W_(1, 'Mas'))
    for _, p in NUMEROS: tique(W_(2, p)-.05)
    baque(W_(2, 'a'), .55); pop_(W_(2, 'não'), .2)
    for i in range(12): pop_(W_(3, 'mil')-.2+i*.11, .06)
    for n in range(4, 9): tique(L(n)-.1, .34); nota(L(n)-.08, 520+70*n, .08)
    for p in ('carro', 'cachorro', 'gente', 'cama'): pop_(W_(4, p)-.1, .18)
    baque(W_(5, 'arrancadas'), .45)
    baque(W_(6, 'varrendo'), .5); baque(W_(6, 'varrendo')+.35, .35)
    baque(W_(7, 'ondas'), .55); baque(W_(7, 'litoral'), .45)
    pop_(W_(8, 'quilômetros'), .2); nota(W_(9, 'girar'), 660); baque(W_(9, 'Só'), .45)
    nota(W_(10, 'melhor'), 988); nota(W_(10, 'melhor')+.1, 1319)
    nota(W_(11, 'Calma'), 660); nota(W_(11, 'Calma')+.12, 880)
    for i in range(3): pop_(W_(11, 'Mas')+.3+i*.18)
    nota(W_(11, 'segue'), 988); nota(W_(11, 'segue')+.1, 1319)
    mix_.tofile(path)

def main():
    surface = skia.Surface(W, H)
    check = VID/'_CLAUDE/check'; check.mkdir(exist_ok=True)
    if sys.argv[1:2] == ['quadros']:
        imgs = [frame(surface, float(a))[::2, ::2].copy() for a in sys.argv[2:]]
        while len(imgs) % 6: imgs.append(np.zeros_like(imgs[0]))
        sheet = np.concatenate([np.concatenate(imgs[i:i+6], 1) for i in range(0, len(imgs), 6)], 0)
        skia.Image.fromarray(np.ascontiguousarray(sheet), colorType=skia.kRGBA_8888_ColorType).save(str(check/'quadros.png'), skia.kPNG)
        return
    som = VID/'_CLAUDE/audio/sfx.f32'; efeitos(FIM, som)
    out = VID/'e-se-a-terra-parasse_v03.mp4'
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
