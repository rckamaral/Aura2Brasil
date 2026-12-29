#!/usr/bin/env python3
"""v03: vídeo completo com personagem em peças, desenhado por código (skia).
Uso: python render_v3.py            -> vídeo
     python render_v3.py quadros 1.0 5.5 ...  -> PNGs para conferir
Áudio: reaproveita a mixagem aprovada do v02 (voz + música + efeitos)."""
import json, math, random, subprocess, sys
from pathlib import Path
import numpy as np, skia

VID = Path(__file__).resolve().parents[2]
REPO = VID.parents[1]
W, H, FPS = 720, 1280, 30
DUR = json.load(open(VID/'_CLAUDE/audio/timings.json', encoding='utf-8'))['duration']
TF = skia.Typeface.MakeFromFile(str(REPO/'.claude/skills/directing-stickman-videos/examples/b10-window/Poppins-Bold.ttf'))
CAPS = json.load(open(VID/'_CLAUDE/proj/project.json', encoding='utf-8'))['captions']
TAU = math.tau

# ---------------------------------------------------------------- utilidades
def C(h, a=1.0):
    return skia.ColorSetARGB(int(255*max(0, min(1, a))), (h >> 16) & 255, (h >> 8) & 255, h & 255)
def P(color, a=1.0, stroke=None, blur=None, add=False):
    p = skia.Paint(AntiAlias=True, Color=C(color, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if add: p.setBlendMode(skia.BlendMode.kPlus)
    return p
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x*x*(3-2*x)
def back(x):
    x = clamp(x); s = 1.9; x -= 1
    return x*x*((s+1)*x+s)+1
def mix(a, b, k): return a+(b-a)*k
def rect(c, x, y, w, h, p, r=0):
    R = skia.Rect.MakeXYWH(x, y, w, h)
    c.drawRoundRect(R, r, r, p) if r else c.drawRect(R, p)
def poly(c, pts, p, close=True):
    path = skia.Path(); path.moveTo(*pts[0])
    for q in pts[1:]: path.lineTo(*q)
    if close: path.close()
    c.drawPath(path, p)
def quad(c, a, b, d, p):
    path = skia.Path(); path.moveTo(*a); path.quadTo(*b, *d); c.drawPath(path, p)
def vgrad(c, y0, y1, cols, x=0, w=W):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [C(v) for v in cols]))
    c.drawRect(skia.Rect.MakeLTRB(x, y0, x+w, y1), p)
def glow(c, x, y, r, color, a):
    sh = skia.GradientShader.MakeRadial((x, y), r, [C(color, a), C(color, a*0.35), C(color, 0)], [0, 0.45, 1])
    c.drawCircle(x, y, r, skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kPlus))
def text(c, s, x, y, size, color=0xffffff, outline=0x141018, ow=10, a=1.0, bold=1.6):
    f = skia.Font(TF, size); f.setSubpixel(True)
    w = f.measureText(s); x0 = x-w/2
    if ow: c.drawString(s, x0, y, f, P(outline, a, stroke=ow+bold))
    c.drawString(s, x0, y, f, P(color, a, stroke=bold)); c.drawString(s, x0, y, f, P(color, a))
    return w
class cam:
    """zoom em torno de (fx,fy), com tremor"""
    def __init__(s, c, z, fx=W/2, fy=H/2, dx=0, dy=0): s.c, s.a = c, (z, fx, fy, dx, dy)
    def __enter__(s):
        z, fx, fy, dx, dy = s.a
        s.c.save(); s.c.translate(fx+dx, fy+dy); s.c.scale(z, z); s.c.translate(-fx, -fy)
    def __exit__(s, *e): s.c.restore()
def motes(c, t, n, box, color=0xffd98a, a=0.55, seed=3, vy=-14):
    r = random.Random(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x = r.uniform(x0, x1) + 18*math.sin(t*r.uniform(.4, 1.3)+r.random()*6)
        y = y0 + (r.uniform(0, y1-y0) + vy*t*r.uniform(.5, 1.8)) % (y1-y0)
        s = r.uniform(1.3, 3.6); tw = .6+.4*math.sin(t*r.uniform(2, 5)+r.random()*6)
        glow(c, x, y, s*4, color, a*tw*.6); c.drawCircle(x, y, s*.7, P(0xfff1c8, a*tw))

# ---------------------------------------------------------------- personagem em peças
INK, SKIN, SHIRT, PANTS, BOOT, HAT, SCARF = 0x1b1412, 0xf6e7cf, 0xc99a52, 0x6b4a33, 0x3a281f, 0xe2c389, 0xd8452e
def ik(a, b, l1, l2, bend):
    dx, dy = b[0]-a[0], b[1]-a[1]; d = clamp(math.hypot(dx, dy), abs(l1-l2)+.1, l1+l2-.1)
    ang = math.atan2(dy, dx); k = math.acos(clamp((l1*l1+d*d-l2*l2)/(2*l1*d), -1, 1))
    j = (a[0]+l1*math.cos(ang+bend*k), a[1]+l1*math.sin(ang+bend*k))
    return j, (a[0]+d*math.cos(ang), a[1]+d*math.sin(ang))
def limb(c, a, j, b, w, color):
    path = skia.Path(); path.moveTo(*a); path.lineTo(*j); path.lineTo(*b)
    c.drawPath(path, P(INK, stroke=w+8)); c.drawPath(path, P(color, stroke=w))
def passo(ph, A=40, lift=26):
    """um pé na caminhada: metade do ciclo apoiado indo para trás, metade no ar voltando."""
    p = (ph/TAU) % 1
    if p < .5: return (A-4*A*p, 0)
    q = (p-.5)*2
    return (-A+2*A*ease(q), -math.sin(math.pi*q)*lift)
def balanco(lado, pe_x, A=40):
    """mão solta balançando ao contrário do pé do mesmo lado."""
    a = -.42*pe_x/A
    return (lado*38+126*math.sin(a), -262+126*math.cos(a))
def blob(c, path, color):
    c.drawPath(path, P(color)); c.drawPath(path, P(INK, stroke=5))
def head(c, x, y, t, look=(0, 0), eye=1.0, brow=0.0, mouth='smile', tilt=0.0, hat=True, sweat=False):
    c.save(); c.translate(x, y); c.rotate(tilt)
    c.drawCircle(0, 0, 62, P(SKIN)); c.drawCircle(0, 0, 62, P(INK, stroke=6))
    # sombra e bochechas
    path = skia.Path(); path.addArc(skia.Rect.MakeLTRB(-52, -52, 52, 52), 20, 120); c.drawPath(path, P(0xd9bb94, .7, stroke=10))
    for s in (-1, 1): c.drawOval(skia.Rect.MakeXYWH(s*38-12, 14, 24, 13), P(0xef8f7a, .55))
    blink = 0.08 if (t % 2.7) > 2.58 else 1.0
    lx, ly = look
    for s in (-1, 1):
        ex, ey = s*22+lx*6, -6+ly*4
        if mouth == 'happy':
            quad(c, (ex-12, ey+3), (ex, ey-13), (ex+12, ey+3), P(INK, stroke=6))
        else:
            rx, ry = 13*min(eye, 1.3), 16*eye*blink
            c.drawOval(skia.Rect.MakeXYWH(ex-rx, ey-ry, 2*rx, 2*ry), P(0xffffff))
            c.drawOval(skia.Rect.MakeXYWH(ex-rx, ey-ry, 2*rx, 2*ry), P(INK, stroke=4))
            if blink > .5:
                c.drawCircle(ex+lx*4, ey+ly*5, 7, P(INK)); c.drawCircle(ex+lx*4+2.5, ey+ly*5-3, 2.6, P(0xffffff))
        by = ey-25-max(0, eye-1)*14
        c.drawLine(ex-13, by+brow*7*s, ex+13, by-brow*7*s, P(INK, stroke=6))
    mx, my = lx*4, 30
    if mouth == 'smile': quad(c, (mx-17, my-3), (mx, my+13), (mx+17, my-3), P(INK, stroke=5.5))
    elif mouth == 'o':
        c.drawOval(skia.Rect.MakeXYWH(mx-11, my-9, 22, 27), P(0x5a1d18)); c.drawOval(skia.Rect.MakeXYWH(mx-11, my-9, 22, 27), P(INK, stroke=4))
    elif mouth == 'happy':
        path = skia.Path(); path.moveTo(mx-24, my-6); path.quadTo(mx, my+38, mx+24, my-6); path.close()
        blob(c, path, 0x6e201a); c.drawOval(skia.Rect.MakeXYWH(mx-10, my+7, 20, 9), P(0xf0807a))
    elif mouth == 'flat': quad(c, (mx-15, my+4), (mx, my-2), (mx+15, my+4), P(INK, stroke=5.5))
    elif mouth == 'grit':
        rect(c, mx-20, my-7, 40, 17, P(0xffffff), 7); rect(c, mx-20, my-7, 40, 17, P(INK, stroke=4), 7)
        c.drawLine(mx-18, my+1, mx+18, my+1, P(INK, stroke=3))
    if hat:
        path = skia.Path(); path.moveTo(-56, -38); path.cubicTo(-54, -112, 54, -112, 56, -38); path.close()
        blob(c, path, HAT); rect(c, -54, -56, 108, 15, P(0x7a4a2a))
        brim = skia.Path(); brim.addOval(skia.Rect.MakeXYWH(-84, -48, 168, 22)); blob(c, brim, HAT)
        c.drawLine(-30, -86, -6, -95, P(0xfff0cc, .8, stroke=6))
    if sweat:
        k = (t*1.6) % 1
        path = skia.Path(); dx, dy = 66, -30+k*46
        path.moveTo(dx, dy-16); path.quadTo(dx+13, dy+6, dx, dy+9); path.quadTo(dx-13, dy+6, dx, dy-16)
        c.drawPath(path, P(0x9fdcff, 1-k*.6))
    c.restore()
def guy(c, x, y, s, t, hl=None, hr=None, fl=None, fr=None, lean=0.0, crouch=0.0, flip=False, hold=None, legs=True, walk=False, **face):
    """x,y = chão entre os pés. hl/hr/fl/fr = alvos das mãos/pés, relativos a (x,y) sem escala."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    breath = math.sin(t*3.1)*3
    hip = (lean*.35, -150+crouch+breath*.3)
    neck = (hip[0]+lean, hip[1]-118+abs(lean)*.12-breath*.5)
    shl, shr = (neck[0]-38, neck[1]+18), (neck[0]+38, neck[1]+18)
    fl = fl or (-36, 0); fr = fr or (36, 0)
    hl = hl or (shl[0]-28, shl[1]+126+breath); hr = hr or (shr[0]+28, shr[1]+126+breath)
    c.drawOval(skia.Rect.MakeXYWH(-105, -12, 210, 28), P(0x000000, .42, blur=9))
    # mochila
    rect(c, neck[0]-72, neck[1]+14, 52, 92, P(0x4d5b3a), 18); rect(c, neck[0]-72, neck[1]+14, 52, 92, P(INK, stroke=5), 18)
    if legs:
        # andando de lado, os dois joelhos dobram para a frente; parado, um para cada lado
        for h0, f, bend in (((hip[0]-(11 if walk else 22), hip[1]), fl, -1 if walk else 1), ((hip[0]+(11 if walk else 22), hip[1]), fr, -1)):
            # parado em pé a perna fica quase reta (sem arco); só dobra ao agachar ou andar
            seg = 76 if crouch > 8 or (walk and f[1] < -2) else min(76, math.dist(h0, (f[0], f[1]-16))*.505)
            k, e = ik(h0, (f[0], f[1]-16), seg, seg, bend)
            limb(c, h0, k, e, 25, 0x4f3525 if walk and h0[0] < hip[0] else PANTS)
            rect(c, e[0]-22, e[1]-6, 52, 27, P(BOOT), 12); rect(c, e[0]-22, e[1]-6, 52, 27, P(INK, stroke=5), 12)
    def arm(sh, h, side):
        # cotovelo sempre para baixo/para fora; andando, o braço solto dobra para trás
        if walk and h[1] > sh[1]+60: side = -1
        seg = clamp(math.dist(sh, h)*.51, 58, 70)   # braço pouco curvado
        j, e = max((ik(sh, h, seg, seg, b) for b in (1, -1)), key=lambda r: r[0][1]+side*r[0][0]*.6)
        limb(c, sh, j, e, 21, SHIRT)
        c.drawCircle(*e, 17, P(SKIN)); c.drawCircle(*e, 17, P(INK, stroke=4.5))
        return e
    el = arm(shl, hl, -1)
    body = skia.Path(); body.moveTo(shl[0]-6, shl[1]-8); body.quadTo(neck[0], neck[1]-16, shr[0]+6, shr[1]-8)
    body.quadTo(hip[0]+52, hip[1]-40, hip[0]+40, hip[1]+10); body.quadTo(hip[0], hip[1]+28, hip[0]-40, hip[1]+10)
    body.quadTo(hip[0]-52, hip[1]-40, shl[0]-6, shl[1]-8); body.close()
    blob(c, body, SHIRT)
    c.drawLine(neck[0], neck[1]+28, hip[0], hip[1]-14, P(0x9c7236, stroke=4))
    for i in range(3): c.drawCircle(mix(neck[0], hip[0], .3+i*.2)+9, mix(neck[1], hip[1], .3+i*.2), 4.5, P(0x5d3f1f))
    for px in (-30, 14): rect(c, neck[0]+px, neck[1]+40, 24, 24, P(0x9c7236, stroke=3.5), 4)
    rect(c, hip[0]-41, hip[1]-8, 82, 17, P(0x4a2f1c), 5); rect(c, hip[0]-10, hip[1]-10, 20, 21, P(0xf2c14e), 4)
    head(c, neck[0]+lean*.12, neck[1]-50-breath*.4, t, **face)
    # cachecol balançando
    wv = math.sin(t*6)*9
    path = skia.Path(); path.moveTo(neck[0]-30, neck[1]+8); path.quadTo(neck[0]-80, neck[1]+26+wv, neck[0]-106, neck[1]+10-wv)
    path.quadTo(neck[0]-84, neck[1]+48+wv, neck[0]-24, neck[1]+28); path.close(); blob(c, path, SCARF)
    rect(c, neck[0]-38, neck[1]-2, 76, 27, P(SCARF), 12); rect(c, neck[0]-38, neck[1]-2, 76, 27, P(INK, stroke=4.5), 12)
    er = arm(shr, hr, 1)
    if hold: hold(c, er, el)
    c.restore()

# ---------------------------------------------------------------- objetos e cenários
def torch(c, x, y, t, s=1.0):
    c.drawLine(x, y+8, x-6*s, y+78*s, P(INK, stroke=20*s)); c.drawLine(x, y+8, x-6*s, y+78*s, P(0x8a5a32, stroke=12*s))
    glow(c, x, y-24*s, 230*s*(1+.07*math.sin(t*17)+.05*math.sin(t*29)), 0xff8a2a, .42)
    for col, k in ((0xff6a1f, 1.0), (0xffb02e, .68), (0xfff0a0, .36)):
        f = skia.Path(); sw = math.sin(t*13+k*4)*10*s; hh = (68+math.sin(t*19+k*7)*9)*s*k
        f.moveTo(x-22*s*k, y); f.quadTo(x-26*s*k, y-hh*.5, x+sw, y-hh); f.quadTo(x+28*s*k, y-hh*.45, x+22*s*k, y); f.quadTo(x, y+18*s*k, x-22*s*k, y)
        c.drawPath(f, P(col))
def glyph(c, x, y, s, kind, col, a=1.0):
    p = P(col, a, stroke=4*s)
    if kind == 0: quad(c, (x-20*s, y), (x, y-18*s), (x+20*s, y), p); quad(c, (x-20*s, y), (x, y+16*s), (x+20*s, y), p); c.drawCircle(x, y, 5*s, p)
    elif kind == 1:
        for k in (-10, 8): poly(c, [(x-20*s, y+k*s), (x-10*s, y+(k-7)*s), (x, y+k*s), (x+10*s, y+(k-7)*s), (x+20*s, y+k*s)], p, False)
    elif kind == 2: c.drawCircle(x, y-9*s, 9*s, p); c.drawLine(x, y, x, y+22*s, p); c.drawLine(x-13*s, y+6*s, x+13*s, y+6*s, p)
    elif kind == 3: poly(c, [(x-16*s, y+18*s), (x-4*s, y-6*s), (x+8*s, y-16*s), (x+20*s, y-10*s), (x+6*s, y-4*s), (x+10*s, y+10*s)], p)
    else: c.drawCircle(x, y, 16*s, p); c.drawCircle(x, y, 4*s, p)
def bricks(c, x0, y0, x1, y1, bw, bh, base, seed=5):
    r = random.Random(seed); rect(c, x0, y0, x1-x0, y1-y0, P(0x140e0c))
    y, row = y0, 0
    while y < y1:
        x = x0-(bw/2 if row % 2 else 0)
        while x < x1:
            k = r.uniform(.82, 1.12)
            col = (min(255, int(((base >> 16) & 255)*k)) << 16) | (min(255, int(((base >> 8) & 255)*k)) << 8) | min(255, int((base & 255)*k))
            rect(c, x+3, y+3, bw-6, bh-6, P(col), 9)
            c.drawLine(x+12, y+8, x+bw-14, y+8, P(0xffffff, .07, stroke=3))
            if r.random() < .3: c.drawLine(x+r.uniform(10, bw-20), y+12, x+r.uniform(10, bw-20), y+bh-14, P(0x000000, .25, stroke=2.5))
            x += bw
        y += bh; row += 1
def jar(c, x, y, s, t, lit=1.0, lid=0.0, dripping=True, own_lid=True):
    """x,y = base do jarro. lid = quanto a tampa voou (0..1)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-95, -14, 190, 32), P(0x000000, .45, blur=8))
    if lit > 0: glow(c, 0, -130, 230, 0xffa21e, .28*lit*(1+.1*math.sin(t*4+x)))
    b = skia.Path(); b.moveTo(-48, -218); b.cubicTo(-58, -186, -112, -170, -110, -110); b.cubicTo(-108, -46, -74, -6, -56, 0)
    b.lineTo(56, 0); b.cubicTo(74, -6, 108, -46, 110, -110); b.cubicTo(112, -170, 58, -186, 48, -218); b.close()
    sh = skia.GradientShader.MakeLinear([(-110, 0), (110, 0)], [C(0x6e371d), C(0xd0833f), C(0x8c4a25)], [0, .38, 1])
    c.drawPath(b, skia.Paint(AntiAlias=True, Shader=sh)); c.drawPath(b, P(INK, stroke=6))
    for yy in (-168, -58): c.drawLine(-92 if yy < -100 else -88, yy, 92 if yy < -100 else 88, yy, P(0x3d1f12, stroke=8))
    for i in range(5): glyph(c, -64+i*32, -112, .62, (i*2) % 5, 0x3d1f12)
    quad(c, (-84, -144), (-98, -104), (-78, -66), P(0xffd6a0, .55, stroke=9))
    rect(c, -60, -240, 120, 28, P(0xb06a33), 11); rect(c, -60, -240, 120, 28, P(INK, stroke=5), 11)
    if lid > 0:
        c.drawOval(skia.Rect.MakeXYWH(-48, -248, 96, 22), P(0xffb81f))
        glow(c, 0, -250, 130, 0xffc23a, .55*lid)
        if dripping:
            d = skia.Path(); ln = 40+14*math.sin(t*2)
            d.moveTo(22, -238); d.cubicTo(52, -236, 62, -214, 58, -212+ln); d.cubicTo(56, -196+ln, 40, -196+ln, 42, -212+ln); d.cubicTo(44, -220, 38, -228, 22, -230); d.close()
            c.drawPath(d, P(0xffb41a)); c.drawPath(d, P(0x8a4a00, stroke=3))
    if not own_lid: c.restore(); return
    c.save(); c.translate(lid*128, -250-math.sin(lid*math.pi)*120+lid*232); c.rotate(lid*205)
    rect(c, -66, -16, 132, 26, P(0x9a5a2c), 12); rect(c, -66, -16, 132, 26, P(INK, stroke=5), 12)
    c.drawCircle(0, -22, 13, P(0xc98445)); c.drawCircle(0, -22, 13, P(INK, stroke=4)); c.restore()
    c.restore()
def stamp(c, s, x, y, k, color, size=70, rot=-7):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); z = back(k*1.0); c.scale(z, z)
    f = skia.Font(TF, size); w = f.measureText(s)+54
    rect(c, -w/2+7, -size*.72+9, w, size*1.32, P(0x000000, .4), 20)
    rect(c, -w/2, -size*.72, w, size*1.32, P(color), 20); rect(c, -w/2, -size*.72, w, size*1.32, P(INK, stroke=7), 20)
    text(c, s, 0, size*.3, size, 0xfff8e8, INK, 8)
    c.restore()
def chamber(c, t, seed=5):
    bricks(c, -40, -40, W+40, 900, 132, 78, 0x6a4a34, seed)
    rect(c, -40, 300, W+80, 74, P(0x3d2a1f)); rect(c, -40, 300, W+80, 74, P(INK, stroke=5))
    for i in range(10): glyph(c, 36+i*74, 337, .85, (i*3) % 5, 0xc9944f)
    vgrad(c, 880, H, [0x4a3224, 0x140d0a])
    for i in range(-4, 9): c.drawLine(360+(i*110-220)*.55, 882, 360+(i*110-220)*1.9, H, P(0x000000, .3, stroke=4))
    for y in (930, 1010, 1120): c.drawLine(0, y, W, y, P(0x000000, .28, stroke=4))
    c.drawLine(0, 882, W, 882, P(INK, stroke=7))

# ---------------------------------------------------------------- cenas
def s1(c, t, u, d):   # abre a tumba
    op = ease((u-.55)/1.35)
    sh = 7*math.sin(u*55)*(1 if .55 < u < 1.9 else 0)
    with cam(c, 1.0+.16*ease(u/d), 420, 940, sh*.5, sh*.25):
        vgrad(c, -60, 900, [0x171a3a, 0x58305a, 0xd9683f], -60, W+120)
        r = random.Random(2)
        for i in range(55):
            c.drawCircle(r.uniform(0, W), r.uniform(0, 340), r.uniform(1, 2.6), P(0xfff2d0, .35+.5*abs(math.sin(t*2+i))))
        glow(c, 130, 330, 190, 0xffd9a0, .5); c.drawCircle(130, 330, 52, P(0xffe9c0))
        poly(c, [(-80, 900), (150, 470), (390, 900)], P(0x8a4a3a)); poly(c, [(150, 470), (390, 900), (225, 900)], P(0x6a3430))
        poly(c, [(420, 900), (640, 420), (880, 900)], P(0x7a3f38))
        # fachada
        poly(c, [(214, 910), (252, 368), (678, 368), (716, 910)], P(0xb9854e)); poly(c, [(214, 910), (252, 368), (678, 368), (716, 910)], P(INK, stroke=7))
        rect(c, 232, 334, 466, 46, P(0xd0a064), 8); rect(c, 232, 334, 466, 46, P(INK, stroke=6), 8)
        for i in range(8): glyph(c, 265+i*58, 357, .75, i % 5, 0x6a4326)
        for i in range(6):
            glyph(c, 270, 450+i*72, .9, (i*2) % 5, 0x7a5130); glyph(c, 660, 450+i*72, .9, (i*3+1) % 5, 0x7a5130)
        # vão iluminado e porta de pedra
        rect(c, 330, 500, 270, 408, P(0x1a0f0a))
        if op > 0:
            c.save(); c.clipRect(skia.Rect.MakeXYWH(330, 500, 270*op, 408))
            vgrad(c, 500, 908, [0xfff0b0, 0xffab2e], 330, 270); c.restore()
        c.save(); c.clipRect(skia.Rect.MakeXYWH(330, 500, 270, 408)); c.translate(270*op*.86, 0)
        bricks(c, 330, 500, 600, 908, 135, 68, 0x9a6d44, 9)
        c.drawCircle(465, 660, 58, P(0x5d3c24, stroke=10)); glyph(c, 465, 660, 1.9, 0, 0x5d3c24)
        rect(c, 330, 500, 270, 408, P(INK, stroke=9)); c.restore()
        rect(c, 330, 500, 270, 408, P(INK, stroke=9))
        vgrad(c, 905, H+60, [0xc98a4c, 0x4a2b1e], -60, W+120)
        if op > 0:
            poly(c, [(330, 908), (330+270*op, 908), (640*op+200, 1280), (60, 1280)], P(0xffb03a, .30*op, add=True, blur=12))
            glow(c, 330+135*op, 700, 420*op+10, 0xffa126, .42)
        for i in range(30):   # poeira caindo
            q = r.random(); ph = (u*1.5+q) % 1
            if .55 < u < 2.2: c.drawCircle(335+r.random()*260, 500+ph*380, 2+3*r.random(), P(0xe8c79a, (1-ph)*.9))
        # empurrando
        push = math.sin(u*9)*7 if u < 1.85 else 0
        if u < 1.85:
            gx = 232+270*op*.55+push
            guy(c, gx, 948, .86, t, hl=(122, -232), hr=(150, -200), fl=(-92+push*2, 0), fr=(16, 0), lean=46, crouch=22,
                mouth='grit', brow=-1, look=(1, 0), sweat=True)
        else:
            k = ease((u-1.85)/.3)
            guy(c, 381, 948, .86, t, hl=(-112, mix(-200, -150, k)), hr=(112, mix(-200, -318, k)), mouth='o', eye=1.3, look=(1, -.3))
    motes(c, t, 26, (100, 420, 660, 1000), a=.5*op)

def s2(c, t, u, d):   # corredor, 3.000 anos
    scroll = u*150
    with cam(c, 1.04, 360, 700):
        c.save(); c.translate(-(scroll*.55 % 264), 0); bricks(c, -40, -40, W+340, 900, 132, 78, 0x5b4031, 4); c.restore()
        for i in range(-1, 5):
            x = i*360-(scroll % 360)
            rect(c, x+40, 170, 92, 730, P(0x3a2a20)); rect(c, x+40, 170, 92, 730, P(INK, stroke=6))
            rect(c, x+24, 150, 124, 40, P(0x6a4a30), 8); rect(c, x+24, 150, 124, 40, P(INK, stroke=5), 8)
            for j in range(7): glyph(c, x+86, 250+j*88, 1.0, (i*2+j) % 5, 0xb98a4c, .8)
            for k in range(1, 5):
                quad(c, (x+132, 190), (x+132+k*14, 190+k*20), (x+132+k*38, 190), P(0xcfd6dd, .28, stroke=1.6))
            for ex, ey in ((150, 0), (122, 60), (80, 122)):
                c.drawLine(x+132, 190, x+132+ex, 190+ey, P(0xcfd6dd, .28, stroke=1.6))
        vgrad(c, 890, H+20, [0x3c2a1f, 0x0f0a08], -20, W+40); c.drawLine(0, 892, W, 892, P(INK, stroke=7))
        for i in range(8):
            x = (i*137-scroll) % 900-80
            c.drawOval(skia.Rect.MakeXYWH(x, 940+(i*53) % 150, 46, 18), P(0x6a4a34))
        ph = u*5.1   # casado com o deslocamento do cenário, para o pé não escorregar
        pl, pr = passo(ph), passo(ph+math.pi)
        guy(c, 315, 950, 1.12, t, fl=(pl[0]-8, pl[1]), fr=(pr[0]+8, pr[1]), walk=True, crouch=-6-abs(math.sin(ph))*8,
            hr=(128, -232+abs(math.sin(ph))*-6), hl=balanco(-1, pl[0]), look=(math.sin(u*3.4), -.2), eye=1.08, mouth='flat', brow=.6,
            hold=lambda cc, er, el: torch(cc, er[0]+4, er[1]-48, t, .95))
        # aranha descendo
        sy = mix(120, 470, back((u-.75)/.45)) + math.sin(t*5)*8
        c.drawLine(590, -20, 590, sy, P(0xdfe6ee, .7, stroke=2))
        for k in (-1, 1):
            for j in range(4):
                poly(c, [(590, sy+8), (590+k*(26+j*4), sy-12+j*11), (590+k*(40+j*3), sy+4+j*13+math.sin(t*14+j)*4)], P(INK, stroke=4), False)
        c.drawCircle(590, sy+10, 19, P(INK))
        for k in (-7, 7): c.drawCircle(590+k, sy+8, 5, P(0xffffff)); c.drawCircle(590+k, sy+9, 2.4, P(INK))
    motes(c, t, 30, (0, 100, W, 960), a=.45)
    n = int(100+2900*ease((u-.25)/.8))
    stamp(c, f'{n:,}'.replace(',', '.')+' ANOS', 360, 205, clamp((u-.15)/.35), 0x8a3b22, 68, -4)

def s3(c, t, u, d):   # câmara: jarros acendendo
    with cam(c, 1.0+.1*ease(u/d), 360, 640):
        chamber(c, t)
        rect(c, 236, 735, 470, 40, P(0x80603f), 8); rect(c, 236, 735, 470, 40, P(INK, stroke=6), 8)
        rect(c, 260, 775, 422, 112, P(0x553c29)); rect(c, 260, 775, 422, 112, P(INK, stroke=5))
        for i, (x, s) in enumerate(((330, .82), (478, 1.0), (625, .82))):
            k = clamp((u-.12-i*.2)/.25)
            jar(c, x, 736, s*(0.94+.06*back(k)), t, lit=k)
        hop = -math.sin(clamp((u-.6)/.35)*math.pi)*46
        k = ease((u-.55)/.2)
        guy(c, 130, 952+hop, 1.0, t, hl=(mix(-70, -125, k), mix(-135, -295, k)), hr=(mix(120, 122, k), mix(-262, -300, k)),
            mouth='o' if u > .55 else 'flat', eye=1+.35*k, look=(1, -.1),
            hold=lambda cc, er, el: torch(cc, er[0]+4, er[1]-46, t, .72))
    motes(c, t, 36, (200, 200, 700, 800), a=.6)

def s4(c, t, u, d):   # close: tampa voa
    lid = ease((u-.18)/.45)
    with cam(c, 1.02+.12*ease(u/d), 360, 560, 0, 6*math.sin(u*60)*math.exp(-abs(u-.2)*14)):
        chamber(c, t, 8)
        rect(c, -40, 900, W+80, 60, P(0x80603f)); rect(c, -40, 900, W+80, 60, P(INK, stroke=6))
        if lid > .3:
            for i in range(11):
                a = -math.pi/2+(i-5)*.22
                c.drawLine(360+math.cos(a)*120, 355+math.sin(a)*90, 360+math.cos(a)*(330+30*math.sin(t*6+i)), 355+math.sin(a)*(310), P(0xffd45a, .16*lid, stroke=16, add=True, blur=6))
        jar(c, 360, 905, 2.25, t, lit=.5+.5*lid, lid=lid, own_lid=False)
        # mão entrando para erguer a tampa
        k = ease(u/.2); r = ease((u-.2)/.5)
        hx, hy = mix(800, 470, k)+r*190, mix(120, 330, k)-r*180
        # a tampa fica no jarro até a mão chegar; depois sai junto com ela
        c.save(); c.translate(360+(hx-470) if u >= .2 else 360, 342+(hy-330) if u >= .2 else 342); c.rotate(16*r); c.scale(2.25, 2.25)
        rect(c, -66, -16, 132, 26, P(0x9a5a2c), 12); rect(c, -66, -16, 132, 26, P(INK, stroke=5), 12)
        c.drawCircle(0, -22, 13, P(0xc98445)); c.drawCircle(0, -22, 13, P(INK, stroke=4)); c.restore()
        c.drawLine(hx+330, hy-130, hx, hy, P(INK, stroke=78)); c.drawLine(hx+330, hy-130, hx, hy, P(SHIRT, stroke=64))
        c.drawCircle(hx, hy, 52, P(SKIN)); c.drawCircle(hx, hy, 52, P(INK, stroke=8))
        for j in range(3): c.drawLine(hx-26+j*4, hy+8+j*18, hx-64+j*8, hy+22+j*20, P(INK, stroke=24)); c.drawLine(hx-26+j*4, hy+8+j*18, hx-64+j*8, hy+22+j*20, P(SKIN, stroke=15))
    motes(c, t, 40, (130, 150, 590, 700), a=.7*lid, vy=-60)

def dipper(c, x, y, t, drip=True, ang=-28):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.drawLine(0, 0, 0, -108, P(INK, stroke=18)); c.drawLine(0, 0, 0, -108, P(0xc98a4c, stroke=10))
    for i in range(4):
        rect(c, -30+abs(i-1.5)*5, -166+i*17, 60-abs(i-1.5)*10, 15, P(0xffb41a), 7); rect(c, -30+abs(i-1.5)*5, -166+i*17, 60-abs(i-1.5)*10, 15, P(0x7a3f00, stroke=4), 7)
    glow(c, 0, -135, 76, 0xffb41a, .5)
    c.restore()
    if drip:
        a = math.radians(ang); tx, ty = x+135*math.sin(a), y-135*math.cos(a)
        k = (t*1.1) % 1
        c.drawLine(tx, ty, tx, ty+30+k*85, P(0xffb41a, stroke=9*(1-k)+2)); c.drawCircle(tx, ty+32+k*100, 8+4*math.sin(k*math.pi), P(0xffb41a))

def s5(c, t, u, d):   # rosto de perto: o mel
    with cam(c, 1.0+.14*ease(u/d), 360, 560):
        chamber(c, t, 12); rect(c, -40, -40, W+80, H+80, P(0x120a08, .35))
        glow(c, 360, 760, 520, 0xffa21e, .35)
        jar(c, 590, 1010, 1.05, t, lit=1, lid=1)
        up = back(u/.55)
        guy(c, 285, 1360, 2.25, t, legs=False, hr=(mix(130, 112, up), mix(-90, -205, up)), hl=(-120, -150),
            eye=1+.3*ease((u-.35)/.2), mouth='o', look=(.9, .15), brow=.4,
            hold=lambda cc, er, el: dipper(cc, er[0], er[1], t, True, 18))
    motes(c, t, 30, (80, 150, 660, 900), a=.55)

def s6(c, t, u, d):   # prova e comemora
    taste = ease(u/.45); joy = ease((u-.6)/.2)
    jump = -abs(math.sin(max(0, u-.65)*7.5))*62*joy
    with cam(c, 1.06, 360, 700):
        chamber(c, t, 15); glow(c, 360, 640, 480, 0xffa21e, .28+.1*joy)
        if joy > 0:
            for i in range(14):
                a = i*TAU/14+t*.5
                poly(c, [(360, 640), (360+math.cos(a-.08)*700, 640+math.sin(a-.08)*700), (360+math.cos(a+.08)*700, 640+math.sin(a+.08)*700)], P(0xffc23a, .14*joy, add=True))
        jar(c, 605, 945, .9, t, lit=1, lid=1)
        hr = (mix(130, 108, taste), mix(-170, -194, taste)) if joy == 0 else (mix(108, 128, joy), mix(-194, -400, joy))
        hl = (-105, -150) if joy == 0 else (mix(-105, -132, joy), mix(-150, -395, joy))
        guy(c, 320, 950+jump, 1.3, t, hl=hl, hr=hr, fl=(-46-24*joy, jump*.22), fr=(46+24*joy, jump*.22),
            mouth='happy' if u > .45 else 'o', eye=1.2, look=(.4, .2),
            hold=lambda cc, er, el: dipper(cc, er[0], er[1], t, u < .4, mix(-10, -46, taste) if joy == 0 else mix(-46, 25, joy)))
        r = random.Random(4)
        for i in range(16):
            x, y = r.uniform(60, 660), r.uniform(240, 800); k = clamp((u-.6-r.random()*.4)/.2)
            if k > 0:
                s = 18*back(k)*(.7+.3*math.sin(t*9+i))
                poly(c, [(x, y-s), (x+s*.25, y-s*.25), (x+s, y), (x+s*.25, y+s*.25), (x, y+s), (x-s*.25, y+s*.25), (x-s, y), (x-s*.25, y-s*.25)], P(0xfff0a8))
    stamp(c, 'INTACTO!', 360, 205, clamp((u-.75)/.3), 0x2e7d4f, 78, -6)

def qmark(c, x, y, s, rot, col):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); text(c, '?', 0, 40, 130, col, INK, 14); c.restore()

def s7(c, t, u, d):   # como isso é possível?
    with cam(c, 1.0+.1*ease(u/d), 360, 620):
        vgrad(c, -60, H+60, [0x251a52, 0x533a86, 0x2a1c48], -60, W+120)
        for i in range(18):
            a = i*TAU/18+t*.25
            poly(c, [(360, 620), (360+math.cos(a)*1000, 620+math.sin(a)*1000), (360+math.cos(a+.17)*1000, 620+math.sin(a+.17)*1000)], P(0xffffff, .045))
        sc = math.sin(u*19)*9
        look = (math.sin(u*3.2), -.7)
        guy(c, 360, 1335, 2.2, t, legs=False, hr=(90+sc*.5, -350+sc), hl=(-42, -238), mouth='flat' if u > 1.0 else 'o', brow=.9,
            look=look, tilt=9*math.sin(u*2.6))
        for i, (x, y, s, col) in enumerate(((140, 400, 1.0, 0xffd45a), (585, 330, 1.3, 0xff7a5a), (610, 640, .8, 0x7fd8ff), (105, 690, .75, 0xa8f08a), (360, 215, .95, 0xffffff))):
            k = clamp((u-.15-i*.22)/.3)
            if k > 0: qmark(c, x, y+math.sin(t*3+i*2)*14, s*back(k), 12*math.sin(t*2.5+i), col)

def drop(c, x, y, s, t, sad, sq=1.0):
    c.save(); c.translate(x, y); c.scale(s*(2-sq), s*sq)
    p = skia.Path(); p.moveTo(0, -112); p.cubicTo(20, -70, 62, -38, 62, 4); p.cubicTo(62, 44, 34, 66, 0, 66); p.cubicTo(-34, 66, -62, 44, -62, 4); p.cubicTo(-62, -38, -20, -70, 0, -112); p.close()
    blob(c, p, 0x56b8f2); c.drawOval(skia.Rect.MakeXYWH(-40, -30, 17, 34), P(0xffffff, .65))
    for k in (-20, 20):
        c.drawCircle(k, 0, 12, P(0xffffff)); c.drawCircle(k, 0, 12, P(INK, stroke=4)); c.drawCircle(k+4, 2, 5.5, P(INK))
        if sad: c.drawLine(k-12, -20+(k > 0)*-8+(k < 0)*0, k+12, -20+(k < 0)*-8, P(INK, stroke=5))
    if sad: quad(c, (-15, 36), (0, 20), (15, 36), P(INK, stroke=5))
    else: quad(c, (-15, 24), (0, 40), (15, 24), P(INK, stroke=5))
    for k in (-1, 1):
        ph = math.sin(t*14+k)*14
        c.drawLine(k*30, 58, k*34+ph, 98, P(INK, stroke=9)); c.drawLine(k*58, 8, k*92, -6+ph*k, P(INK, stroke=9))
    c.restore()

def s8(c, t, u, d):   # primeiro: quase sem água
    with cam(c, 1.0+.07*ease(u/d), 360, 600):
        vgrad(c, -60, 900, [0x0f3350, 0x1b5c74], -60, W+120)
        for i in range(-2, 16):
            for j in range(0, 14):
                x = i*84+(j % 2)*42+math.sin(t)*6; y = j*72
                poly(c, [(x+math.cos(q*TAU/6)*40, y+math.sin(q*TAU/6)*40) for q in range(6)], P(0xffc94a, .07, stroke=3))
        vgrad(c, 890, H+60, [0xc98a4c, 0x3a2417], -60, W+120); c.drawLine(-60, 892, W+60, 892, P(INK, stroke=8))
        # pote de vidro
        glow(c, 470, 640, 390, 0xffa81e, .34)
        body = skia.Rect.MakeXYWH(322, 470, 310, 425)
        c.drawRoundRect(body, 74, 74, P(0xbfe8ff, .16))
        c.save(); clip = skia.Path(); clip.addRRect(skia.RRect.MakeRectXY(body.makeInset(14, 14), 62, 62)); c.clipPath(clip, True)
        top = 545; w = skia.Path(); w.moveTo(300, top)
        for i in range(19): w.lineTo(300+i*20, top+math.sin(t*3+i*.55)*7)
        w.lineTo(660, 920); w.lineTo(300, 920); w.close()
        sh = skia.GradientShader.MakeLinear([(0, 540), (0, 895)], [C(0xffcf3d), C(0xd9730a)])
        c.drawPath(w, skia.Paint(AntiAlias=True, Shader=sh))
        for i in range(12):
            r = random.Random(i); y = 880-((t*r.uniform(14, 34)+r.uniform(0, 320)) % 320)
            c.drawCircle(r.uniform(345, 610), y, r.uniform(4, 10), P(0xfff0b0, .55, stroke=3))
        c.restore()
        c.drawRoundRect(body, 74, 74, P(INK, stroke=8))
        c.drawLine(352, 560, 352, 800, P(0xffffff, .55, stroke=16))
        rect(c, 344, 424, 266, 56, P(0xd8452e), 16); rect(c, 344, 424, 266, 56, P(INK, stroke=7), 16)
        for i in range(9): c.drawLine(368+i*28, 436, 368+i*28, 468, P(0x8f2414, stroke=6))
        rect(c, 392, 640, 172, 100, P(0xfff3d6), 16); rect(c, 392, 640, 172, 100, P(INK, stroke=5), 16)
        text(c, 'MEL', 478, 712, 60, 0x7a3f00, 0, 0)
        # gota tenta entrar, bate e volta
        hit = 1.0
        if u < hit:
            k = u/hit; x = mix(-90, 262, ease(k)); y = 805-abs(math.sin(k*math.pi*3))*95
            drop(c, x, y, .95, t, False)
        else:
            k = clamp((u-hit)/.55); x = mix(262, 140, ease(k)); y = 805-math.sin(k*math.pi)*170+k*20
            drop(c, x, y, .95-.3*ease((u-1.3)/1.0), t, True, 1-.35*math.sin(clamp((u-hit)/.22)*math.pi))
            if u-hit < .3:
                for i in range(9):
                    a = i*TAU/9; q = (u-hit)/.3
                    c.drawLine(318+math.cos(a)*(30+q*60), 790+math.sin(a)*(30+q*60), 318+math.cos(a)*(62+q*80), 790+math.sin(a)*(62+q*80), P(0xffffff, 1-q, stroke=9))
    motes(c, t, 22, (300, 300, 660, 880), a=.4)
    stamp(c, '1º MOTIVO', 360, 150, clamp((u-.1)/.3), 0x8a3b22, 58, -4)
    # medidor de água quase vazio
    k = ease((u-1.35)/.5)
    if u > 1.2:
        text(c, 'ÁGUA', 190, 285, 46, 0xbfe8ff)
        rect(c, 280, 244, 330, 52, P(0x0a1a26), 26); rect(c, 286, 250, max(40, 318*mix(1, .16, k)), 40, P(0x56b8f2), 20)
        rect(c, 280, 244, 330, 52, P(INK, stroke=7), 26)
        text(c, 'quase nada', 445, 355, 40, 0xffd45a, a=clamp((u-1.8)/.2))

SCENES = [(0.0, s1), (2.44, s2), (4.56, s3), (5.84, s4), (7.14, s5), (8.40, s6), (10.30, s7), (12.55, s8)]
exec(compile((Path(__file__).parent/'cenas_v3b.py').read_text(encoding='utf-8'), 'cenas_v3b.py', 'exec'))
SCENES += MAIS

def caption(c, t):
    for cp in CAPS:
        if cp['start'] <= t < cp['end']+.05:
            k = clamp((t-cp['start'])/.12); sc = .85+.15*(1-(1-k)**3)
            s = cp['text'].upper(); size = 54
            w = skia.Font(TF, size).measureText(s)
            if w > 640: size *= 640/w
            c.save(); c.translate(W/2, .80*H); c.scale(sc, sc); text(c, s, 0, size*.36, size, a=k); c.restore()
            return

VIG = skia.Paint(Shader=skia.GradientShader.MakeRadial((W/2, H*.47), H*.68, [C(0, 0), C(0, 0), C(0, .6)], [0, .55, 1]))

def frame(surface, t):
    c = surface.getCanvas(); c.clear(C(0))
    i = max(i for i, (a, _) in enumerate(SCENES) if a <= t+1e-6)
    a, fn = SCENES[i]; b = SCENES[i+1][0] if i+1 < len(SCENES) else DUR
    u = t-a
    punch = 1+.05*(1-ease(u/.18)) if i else 1.0   # "soco" de zoom em cada corte
    with cam(c, punch): fn(c, t, u, b-a)
    c.drawRect(skia.Rect.MakeWH(W, H), VIG)
    caption(c, t)
    return surface.toarray(colorType=skia.kRGBA_8888_ColorType)

def main():
    surface = skia.Surface(W, H)
    check = VID/'_CLAUDE/check'; check.mkdir(exist_ok=True)
    if sys.argv[1:2] == ['quadros']:
        imgs = []
        for t in map(float, sys.argv[2:]):
            imgs.append(frame(surface, t)[::2, ::2].copy())
        cols = 6
        while len(imgs) % cols: imgs.append(np.zeros_like(imgs[0]))
        sheet = np.concatenate([np.concatenate(imgs[i:i+cols], 1) for i in range(0, len(imgs), cols)], 0)
        skia.Image.fromarray(np.ascontiguousarray(sheet), colorType=skia.kRGBA_8888_ColorType).save(str(check/'quadros.png'), skia.kPNG)
        return
    out = VID/'mel-que-nunca-estraga_v03.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-i', str(VID/'mel-que-nunca-estraga_v02.mp4'), '-map', '0:v', '-map', '1:a',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
        '-t', str(DUR), '-movflags', '+faststart', str(out)], stdin=subprocess.PIPE)
    for i in range(round(DUR*FPS)):
        ff.stdin.write(frame(surface, i/FPS).tobytes())
    ff.stdin.close()
    if ff.wait(): sys.exit('ffmpeg falhou')
    print('ok', out)

main()
