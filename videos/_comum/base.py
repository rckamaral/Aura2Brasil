# Utilidades e boneco (cópia do render do vídeo do mel).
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
def guy(c, x, y, s, t, hl=None, hr=None, fl=None, fr=None, lean=0.0, crouch=0.0, flip=False, hold=None, legs=True, walk=False, sombra=True, maos=True, **face):
    """x,y = chão entre os pés. hl/hr/fl/fr = alvos das mãos/pés, relativos a (x,y) sem escala."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    breath = math.sin(t*3.1)*3
    hip = (lean*.35, -150+crouch+breath*.3)
    neck = (hip[0]+lean, hip[1]-118+abs(lean)*.12-breath*.5)
    shl, shr = (neck[0]-38, neck[1]+18), (neck[0]+38, neck[1]+18)
    fl = fl or (-36, 0); fr = fr or (36, 0)
    hl = hl or (shl[0]-28, shl[1]+126+breath); hr = hr or (shr[0]+28, shr[1]+126+breath)
    if sombra: c.drawOval(skia.Rect.MakeXYWH(-105, -12, 210, 28), P(0x000000, .42, blur=9))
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
        if maos: c.drawCircle(*e, 17, P(SKIN)); c.drawCircle(*e, 17, P(INK, stroke=4.5))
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

