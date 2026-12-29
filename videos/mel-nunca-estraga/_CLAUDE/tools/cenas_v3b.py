# Cenas 9 em diante (15 s -> fim). Carregado por render_v3.py, no mesmo espaço de nomes.
def germ(c, x, y, s, t, col=0x8bc34a, mood='ok', sq=1.0, ph=0.0, rot=0.0):
    """micróbio em peças: corpo que pulsa, cílios, olhos, boca, pezinhos."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s*(2-sq), s*sq)
    for i in range(12):
        a = i*TAU/12; w = math.sin(t*9+i*1.7+ph)*10
        quad(c, (math.cos(a)*55, math.sin(a)*55), (math.cos(a)*82-math.sin(a)*w, math.sin(a)*82+math.cos(a)*w), (math.cos(a+.1)*96, math.sin(a+.1)*96), P(INK, stroke=13))
        quad(c, (math.cos(a)*55, math.sin(a)*55), (math.cos(a)*82-math.sin(a)*w, math.sin(a)*82+math.cos(a)*w), (math.cos(a+.1)*96, math.sin(a+.1)*96), P(col, stroke=6))
    p = skia.Path()
    for i in range(37):
        a = i*TAU/36; r = 64+4*math.sin(a*5+t*5+ph)
        (p.moveTo if i == 0 else p.lineTo)(math.cos(a)*r, math.sin(a)*r)
    p.close(); c.drawPath(p, P(col)); c.drawPath(p, P(INK, stroke=6))
    for dx, dy, r in ((-34, -30, 9), (36, 22, 7), (-24, 36, 5)): c.drawCircle(dx, dy, r, P(0x000000, .16))
    for k in (-23, 23):
        if mood == 'dead':
            c.drawLine(k-11, -19, k+11, 1, P(INK, stroke=7)); c.drawLine(k-11, 1, k+11, -19, P(INK, stroke=7))
        else:
            c.drawCircle(k, -9, 17, P(0xffffff)); c.drawCircle(k, -9, 17, P(INK, stroke=4)); c.drawCircle(k+math.sin(t*3+ph)*5, -6, 7, P(INK))
            if mood == 'bad': c.drawLine(k-17, -34+(9 if k > 0 else -5), k+17, -34+(-5 if k > 0 else 9), P(INK, stroke=6))
            if mood == 'sad': c.drawLine(k-15, -33+(-6 if k > 0 else 6), k+15, -33+(6 if k > 0 else -6), P(INK, stroke=6))
    if mood == 'bad':
        rect(c, -24, 17, 48, 18, P(0xffffff), 7); rect(c, -24, 17, 48, 18, P(INK, stroke=4), 7)
        for i in range(-2, 3): c.drawLine(i*9, 18, i*9, 34, P(INK, stroke=2.5))
    elif mood == 'sad': quad(c, (-19, 34), (0, 14), (19, 34), P(INK, stroke=6))
    elif mood == 'thirst':
        c.drawOval(skia.Rect.MakeXYWH(-15, 17, 30, 24), P(0x5a1d18)); rect(c, -8, 30+math.sin(t*12)*3, 17, 24, P(0xf0807a), 8); rect(c, -8, 30+math.sin(t*12)*3, 17, 24, P(INK, stroke=3), 8)
    elif mood == 'dead': quad(c, (-17, 28), (0, 20), (17, 28), P(INK, stroke=6))
    else: quad(c, (-19, 20), (0, 40), (19, 20), P(INK, stroke=6))
    c.restore()

def vidro(c, x, y, s, t, crist=0.0, label='MEL', lid=True):
    """pote de vidro; x,y = base. crist = 1 cristalizado, 0 líquido."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-175, -16, 350, 36), P(0x000000, .35, blur=9))
    body = skia.Rect.MakeXYWH(-155, -425, 310, 425)
    c.drawRoundRect(body, 74, 74, P(0xbfe8ff, .16))
    c.save(); cl = skia.Path(); cl.addRRect(skia.RRect.MakeRectXY(body.makeInset(14, 14), 62, 62)); c.clipPath(cl, True)
    w = skia.Path(); w.moveTo(-180, -350)
    for i in range(19): w.lineTo(-180+i*20, -350+math.sin(t*3+i*.55)*7*(1-crist))
    w.lineTo(180, 20); w.lineTo(-180, 20); w.close()
    sh = skia.GradientShader.MakeLinear([(0, -355), (0, 0)], [C(0xffcf3d), C(0xd9730a)])
    c.drawPath(w, skia.Paint(AntiAlias=True, Shader=sh))
    r = random.Random(7)
    for i in range(12):
        yy = -15-((t*r.uniform(14, 34)*(1-crist)+r.uniform(0, 320)) % 320)
        c.drawCircle(r.uniform(-132, 132), yy, r.uniform(4, 10), P(0xfff0b0, .55*(1-crist), stroke=3))
    for i in range(130):   # cristais somem de cima para baixo conforme derrete
        qx, qy, qs, qa = r.uniform(-140, 140), r.uniform(-335, -10), r.uniform(10, 25), r.uniform(0, 90)
        if (qy+335)/325 > 1-crist*1.05:
            c.save(); c.translate(qx, qy); c.rotate(qa); rect(c, -qs/2, -qs/2, qs, qs, P(0xffe9a8, .92), 3); rect(c, -qs/2, -qs/2, qs, qs, P(0xb9791c, .9, stroke=2.5), 3); c.restore()
    c.restore()
    c.drawRoundRect(body, 74, 74, P(INK, stroke=8)); c.drawLine(-125, -335, -125, -95, P(0xffffff, .55, stroke=16))
    if lid:
        rect(c, -133, -471, 266, 56, P(0xd8452e), 16); rect(c, -133, -471, 266, 56, P(INK, stroke=7), 16)
        for i in range(9): c.drawLine(-109+i*28, -459, -109+i*28, -427, P(0x8f2414, stroke=6))
    if label:
        rect(c, -86, -255, 172, 100, P(0xfff3d6), 16); rect(c, -86, -255, 172, 100, P(INK, stroke=5), 16); text(c, label, 0, -183, 60, 0x7a3f00, 0, 0)
    c.restore()

def abelha(c, x, y, s, t, ph=0.0, flip=False, carga=False):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); c.rotate(math.sin(t*3+ph)*7)
    f = abs(math.sin(t*34+ph))
    for dx, a in ((-14, -34), (16, -8)):
        c.save(); c.translate(dx, -30); c.rotate(a); c.scale(1, .35+.65*f)
        c.drawOval(skia.Rect.MakeXYWH(-22, -74, 44, 78), P(0xe6f6ff, .85)); c.drawOval(skia.Rect.MakeXYWH(-22, -74, 44, 78), P(INK, stroke=4.5)); c.restore()
    body = skia.Rect.MakeXYWH(-62, -40, 108, 82)
    poly(c, [(-60, -10), (-84, 2), (-60, 14)], P(INK))
    c.drawOval(body, P(0xffc72e)); c.save(); cl = skia.Path(); cl.addOval(body); c.clipPath(cl, True)
    for px in (-42, -10): rect(c, px, -50, 17, 110, P(INK))
    c.restore(); c.drawOval(body, P(INK, stroke=6))
    c.drawCircle(46, -6, 33, P(0xffd95a)); c.drawCircle(46, -6, 33, P(INK, stroke=6))
    for k in (38, 62):
        c.drawCircle(k, -12, 9, P(0xffffff)); c.drawCircle(k, -12, 9, P(INK, stroke=3)); c.drawCircle(k+3, -11, 4.5, P(INK))
    quad(c, (40, 9), (51, 19), (62, 8), P(INK, stroke=4))
    for k in (36, 60):
        quad(c, (k, -36), (k-2, -62), (k+14, -68+math.sin(t*8+k)*4), P(INK, stroke=4.5)); c.drawCircle(k+14, -68+math.sin(t*8+k)*4, 6, P(INK))
    for k in (-30, -4, 22): c.drawLine(k, 40, k+math.sin(t*7+k)*7, 60, P(INK, stroke=5))
    if carga: glow(c, 0, 74, 40, 0x7dffd0, .8); c.drawCircle(0, 74, 13, P(0xbafff0)); c.drawCircle(0, 74, 13, P(INK, stroke=3.5))
    c.restore()

def fundo(c, top, bot, chao=None, raios=None, t=0.0, cx=360, cy=620):
    vgrad(c, -80, H+80, [top, bot], -80, W+160)
    if raios is not None:
        for i in range(18):
            a = i*TAU/18+t*.22
            poly(c, [(cx, cy), (cx+math.cos(a)*1100, cy+math.sin(a)*1100), (cx+math.cos(a+.17)*1100, cy+math.sin(a+.17)*1100)], P(raios, .05))
    if chao:
        vgrad(c, 930, H+80, [chao, 0x1d120c], -80, W+160); c.drawLine(-80, 932, W+80, 932, P(INK, stroke=8))

def favos(c, t, a=.09, col=0xffc94a):
    for i in range(-2, 11):
        for j in range(0, 18):
            x = i*84+(j % 2)*42+math.sin(t)*6; y = j*72
            poly(c, [(x+math.cos(q*TAU/6)*40, y+math.sin(q*TAU/6)*40) for q in range(6)], P(col, a, stroke=3))

def s9(c, t, u, d):   # bactéria com sede
    with cam(c, 1.0+.1*ease(u/d), 360, 700):
        fundo(c, 0xf29a4a, 0xf7d58a, 0xd9a15a)
        glow(c, 560, 260, 230, 0xfff0b0, .8); c.drawCircle(560, 260, 78+math.sin(t*5)*4, P(0xfff3c0))
        for x, h in ((90, 210), (640, 150)):
            c.drawLine(x, 930, x, 930-h, P(INK, stroke=46)); c.drawLine(x, 930, x, 930-h, P(0x4f8f4a, stroke=34))
            poly(c, [(x, 930-h*.45), (x+46, 930-h*.45), (x+46, 930-h*.8)], P(0x4f8f4a, stroke=22), False)
        k = ease(u/.8); x = mix(-90, 300, k); hop = -abs(math.sin(u*7))*34*(1-ease((u-1.3)/.4))
        germ(c, x, 830+hop, 1.55, t, mood='thirst', sq=1-.06*abs(math.sin(u*7)))
        for i in range(3):
            q = (u*1.4+i*.33) % 1
            c.drawCircle(x+110+q*26, 750+q*110, 9*(1-q)+3, P(0x9fdcff, 1-q))
        if u > 1.0:   # balão de pensamento com a água
            z = back((u-1.0)/.35)
            for bx, by, br in ((415, 660, 14), (445, 615, 22)): c.drawCircle(bx, by, br*z, P(0xffffff)); c.drawCircle(bx, by, br*z, P(INK, stroke=5))
            c.save(); c.translate(500, 480); c.scale(z, z)
            c.drawOval(skia.Rect.MakeXYWH(-140, -120, 280, 230), P(0xffffff)); c.drawOval(skia.Rect.MakeXYWH(-140, -120, 280, 230), P(INK, stroke=7))
            drop(c, 0, 14+math.sin(t*4)*7, .85, t, False); c.restore()
    stamp(c, 'PRECISA DE ÁGUA', 360, 190, clamp((u-1.6)/.3), 0x1f6f9c, 50, -4)

def s10(c, t, u, d):   # dentro do mel: a água sai da bactéria
    with cam(c, 1.05+.12*ease(u/d), 360, 620):
        fundo(c, 0xffc83a, 0xb95f06); favos(c, t, .12, 0xffefb0)
        r = random.Random(11)
        for i in range(26):
            y = (r.uniform(0, 1300)-t*r.uniform(15, 45)) % 1300
            c.drawCircle(r.uniform(0, W), y, r.uniform(7, 30), P(0xfff2bd, .5, stroke=4))
        dry = ease(u/d)
        germ(c, 360+math.sin(t*14)*9*(1-dry), 650, 2.5-.9*dry, t, col=0x8bc34a if dry < .6 else 0xa9a45c, mood='sad', sq=1-.12*dry)
        for i in range(10):
            a = i*TAU/10+.3; q = (u*1.3+i*.17) % 1; rr = 170+q*230
            c.save(); c.translate(360+math.cos(a)*rr, 650+math.sin(a)*rr); c.rotate(math.degrees(a)-90); c.scale(.3*(1-q*.5), .3*(1-q*.5))
            p = skia.Path(); p.moveTo(0, -100); p.cubicTo(80, 0, 60, 66, 0, 66); p.cubicTo(-60, 66, -80, 0, 0, -100); blob(c, p, 0x56b8f2); c.restore()
    stamp(c, 'ÁGUA SAINDO', 360, 190, clamp((u-.35)/.3), 0x1f6f9c, 54, 4)

def s11(c, t, u, d):   # não sobrevive
    with cam(c, 1.0+.06*ease(u/d), 360, 700, 0, 14*math.sin(u*55)*math.exp(-abs(u-.45)*12)):
        fundo(c, 0x2b2340, 0x54406a, 0x5a4634, 0xffffff, t)
        fall = clamp(u/.45); y = mix(540, 822, fall*fall)
        germ(c, 360, y, 1.7, t*(1-fall), col=0x9a976a, mood='dead', sq=1-.3*math.sin(clamp((u-.45)/.25)*math.pi), rot=fall*180*0+fall*12)
        if u > .5:
            q = ease((u-.5)/.9)
            c.save(); c.translate(360+math.sin(u*5)*26, 760-q*330); c.scale(.9, .9)
            p = skia.Path(); p.moveTo(-60, 40); p.cubicTo(-70, -90, 70, -90, 60, 40)
            for i in range(3): p.quadTo(40-i*40, 70+math.sin(t*9+i)*10, 20-i*40, 40)
            c.drawPath(p, P(0xffffff, .75*(1-q*.4))); c.drawPath(p, P(INK, .7, stroke=4))
            for k in (-20, 20): c.drawCircle(k, -18, 9, P(INK))
            c.drawOval(skia.Rect.MakeXYWH(-42, -92, 84, 20), P(0xffd45a, stroke=8)); c.restore()
    stamp(c, 'SEM CHANCE!', 360, 210, clamp((u-.55)/.3), 0x9b2b2b, 68, -6)

def oculos(c, x, y, s):
    for k in (-22, 22):
        c.drawCircle(x+k*s, y, 25*s, P(0x9fe6ff, .35)); c.drawCircle(x+k*s, y, 25*s, P(0x2c3e50, stroke=8*s))
    c.drawLine(x-4*s, y, x+4*s, y, P(0x2c3e50, stroke=8*s))

def s12(c, t, u, d):   # teste de acidez
    k = ease((u-.7)/.5); vermelho = ease((u-1.45)/.45)
    with cam(c, 1.0+.09*ease(u/d), 360, 700):
        fundo(c, 0x14524a, 0x2a8070, 0x6b4a33)
        for i in range(3):
            rect(c, 40, 500+i*120, 180, 16, P(0x0d3a34)); 
            for j in range(3):
                x = 65+j*55; col = (0xff7a5a, 0xa8f08a, 0xffd45a)[(i+j) % 3]
                rect(c, x, 440+i*120, 34, 60, P(col, .8), 8); rect(c, x, 440+i*120, 34, 60, P(INK, stroke=4), 8)
        vidro(c, 520, 930, .72, t)
        hr = (mix(75, 190, k), mix(-240, -292, k)) if u < 1.45 else (mix(190, 105, vermelho), mix(-292, -320, vermelho))
        def fita(cc, er, el):
            cc.drawLine(er[0], er[1], er[0]+38, er[1]+92, P(INK, stroke=30))
            cc.drawLine(er[0], er[1], er[0]+38, er[1]+92, P(0xfff3d6, stroke=20))
            if vermelho > 0: cc.drawLine(er[0]+19, er[1]+46, er[0]+38, er[1]+92, P(0xe0362c, vermelho, stroke=20))
        guy(c, 250, 955, 1.08, t, hr=hr, hl=(-100, -160), mouth='o' if vermelho > .5 else 'flat', eye=1+.25*vermelho, look=(1, 0), brow=.5*(1-vermelho), hold=fita)
        oculos(c, 252, 955-1.08*325, 1.08)
    stamp(c, '2º MOTIVO', 360, 140, clamp((u-.1)/.3), 0x8a3b22, 58, 4)
    if u > 1.2:   # escala de acidez
        for i, col in enumerate((0xe0362c, 0xf4772e, 0xfbc02d, 0x8bc34a, 0x2e9e8f, 0x2d79c7, 0x6a4fb3)):
            rect(c, 105+i*73, 232, 73, 44, P(col))
        rect(c, 105, 232, 511, 44, P(INK, stroke=7), 8)
        x = mix(360, 185, ease((u-1.45)/.5))
        poly(c, [(x-22, 204), (x+22, 204), (x, 234)], P(0xffffff)); poly(c, [(x-22, 204), (x+22, 204), (x, 234)], P(INK, stroke=5))
        text(c, 'ÁCIDO', 190, 332, 46, 0xff8a70, a=clamp((u-1.8)/.2))

def s13(c, t, u, d):   # micróbios atacam o pote e levam choque de acidez
    with cam(c, 1.0+.08*ease(u/d), 420, 700):
        fundo(c, 0x3b1f4f, 0x8a3b58, 0x6b4a33)
        glow(c, 540, 700, 360, 0xff7a3a, .4)
        vidro(c, 545, 930, .9, t)
        bate = .95
        for i, (col, dly, yy, s) in enumerate(((0x8bc34a, 0, 850, .85), (0xb87ad8, .28, 720, .68), (0x4fc3c3, .5, 872, .62))):
            q = u-dly
            if q < bate:
                x = mix(-110, 330-i*20, clamp(q/bate)); germ(c, x, yy-abs(math.sin(q*9+i))*40, s, t, col, 'bad', ph=i)
            else:
                r = clamp((q-bate)/.7); x = mix(330-i*20, 90+i*40, ease(r))
                germ(c, x, yy-math.sin(r*math.pi)*190, s, t, col, 'sad', ph=i, rot=-r*360)
                if q-bate < .28:
                    z = (q-bate)/.28
                    for j in range(9):
                        a = j*TAU/9
                        c.drawLine(385+math.cos(a)*(20+z*60), yy+math.sin(a)*(20+z*60), 385+math.cos(a)*(52+z*80), yy+math.sin(a)*(52+z*80), P(0xfff0a0, 1-z, stroke=10))
        for i in range(12):
            r = random.Random(i+40); q = (t*.6+r.random()) % 1
            c.drawCircle(r.uniform(420, 670), 500-q*230, r.uniform(8, 18), P(0xffd45a, 1-q, stroke=5))
    stamp(c, 'AQUI NÃO!', 360, 200, clamp((u-1.15)/.3), 0x9b2b2b, 70, -5)

def s14(c, t, u, d):   # tentar crescer não dá
    with cam(c, 1.06+.08*ease(u/d), 360, 650):
        fundo(c, 0xffb21e, 0x9c4a04); favos(c, t, .14, 0xfff0b0)
        sobe = ease(u/.8); murcha = ease((u-.95)/.35)
        s = 1.2+1.1*sobe-1.6*murcha
        germ(c, 360+math.sin(t*30)*8*sobe*(1-murcha), 690+murcha*110, s, t, 0x8bc34a, 'bad' if murcha < .3 else 'sad', sq=1-.25*math.sin(murcha*math.pi))
        if 0 < murcha < 1:
            for i in range(8):
                a = i*TAU/8
                c.drawCircle(360+math.cos(a)*(90+murcha*230), 690+math.sin(a)*(90+murcha*230), 26*(1-murcha)+5, P(0xffffff, 1-murcha))
    if u > 1.25:
        z = back((u-1.25)/.3); c.save(); c.translate(360, 360); c.scale(z, z)
        c.drawCircle(0, 0, 112, P(0xffffff)); c.drawCircle(0, 0, 100, P(0xd8352a, stroke=30)); germ(c, 0, 0, .62, t, 0x9a976a, 'sad')
        c.drawLine(-72, -72, 72, 72, P(0xd8352a, stroke=28)); c.restore()

def s15(c, t, u, d):   # e tem mais
    with cam(c, 1.0+.14*back(u/.5), 360, 700):
        fundo(c, 0x0f6a70, 0x0b2f45, raios=0xbdfcff, t=t)
        k = back(u/.4)
        guy(c, 340, 1350, 2.2, t, legs=False, hr=(mix(70, 118, k), mix(-150, -392, k)), hl=(-105, -150),
            mouth='happy', eye=1.2, brow=-.3, tilt=-7)
        x, y = 340+2.2*118, 1350-2.2*392
        c.drawLine(x, y-20, x+4, y-92, P(INK, stroke=36)); c.drawLine(x, y-20, x+4, y-92, P(SKIN, stroke=23))
        for i in range(7):
            a = -math.pi+i*math.pi/6
            c.drawLine(x+math.cos(a)*56, y-92+math.sin(a)*56, x+math.cos(a)*(92+12*math.sin(t*9+i)), y-92+math.sin(a)*(92+12*math.sin(t*9+i)), P(0xffd45a, stroke=9))
    stamp(c, 'E TEM MAIS!', 360, 190, clamp((u-.3)/.3), 0x8a3b22, 70, -5)

def flor(c, x, y, s, t, col):
    c.drawLine(x, y, x+math.sin(t*2+x)*8, y-90*s, P(0x2f7a3a, stroke=10*s))
    cx, cy = x+math.sin(t*2+x)*8, y-96*s
    for i in range(7):
        a = i*TAU/7+math.sin(t+x)*.2
        c.drawCircle(cx+math.cos(a)*27*s, cy+math.sin(a)*27*s, 19*s, P(col)); c.drawCircle(cx+math.cos(a)*27*s, cy+math.sin(a)*27*s, 19*s, P(INK, stroke=3))
    c.drawCircle(cx, cy, 20*s, P(0xffd23a)); c.drawCircle(cx, cy, 20*s, P(INK, stroke=4))

def s16(c, t, u, d):   # abelhas levam a enzima
    with cam(c, 1.0+.08*ease(u/d), 360, 600):
        fundo(c, 0x5fc2ee, 0xd8f4ff)
        for i in range(3):
            x = (i*300+t*22) % 900-90; y = 130+i*95
            for dx, r in ((0, 40), (44, 54), (94, 36)): c.drawCircle(x+dx, y, r, P(0xffffff, .9))
        c.drawCircle(120, 1120, 330, P(0x72b84a)); c.drawCircle(620, 1160, 340, P(0x5aa23e))
        for i in range(8): flor(c, 40+i*94, 990+(i % 3)*26, .9, t, (0xff7a9a, 0xffffff, 0xc58cff)[i % 3])
        vidro(c, 480, 940, .72, t, lid=False, label=None)
        for i in range(3):
            q = clamp((u-i*.35)/1.5); x = mix(-80, 420+i*55, ease(q)); y = mix(300+i*120, 500-i*55, ease(q))+math.sin(t*6+i*2)*22
            abelha(c, x, y, .95, t, i*2.1, carga=q < .93)
            if q >= .93:
                z = clamp((u-i*.35-1.4)/.45); px, py = x, y+74+z*(680-y-74)
                glow(c, px, py, 52, 0x7dffd0, .9*(1-z*.3)); c.drawCircle(px, py, 13, P(0xbafff0)); c.drawCircle(px, py, 13, P(INK, stroke=3.5))
    stamp(c, '3º MOTIVO', 360, 140, clamp((u-.1)/.3), 0x8a3b22, 58, -4)

def bolha(c, x, y, r, t, a=1.0):
    glow(c, x, y, r*1.9, 0x7dffe8, .3*a)
    c.drawCircle(x, y, r, P(0xc8fff5, .55*a)); c.drawCircle(x, y, r, P(0x0e5a66, a, stroke=4)); c.drawCircle(x-r*.35, y-r*.35, r*.2, P(0xffffff, a))
def formula(c, x, y, s):
    for ch, dx, dy, size in (('H', -78, 0, 88), ('2', -25, 17, 52), ('O', 33, 0, 88), ('2', 91, 17, 52)):
        text(c, ch, x+dx*s, y+dy*s, size*s, 0xffffff, INK, 12*s)

def enzima(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.rotate(t*55)
    for i in range(9):
        c.save(); c.rotate(i*40); rect(c, -20, -128, 40, 46, P(0x34c9a0), 12); rect(c, -20, -128, 40, 46, P(INK, stroke=6), 12); c.restore()
    c.restore()
    c.drawCircle(0, 0, 95, P(0x34c9a0)); c.drawCircle(0, 0, 95, P(INK, stroke=6))
    for k in (-30, 30):
        c.drawCircle(k, -16, 19, P(0xffffff)); c.drawCircle(k, -16, 19, P(INK, stroke=4)); c.drawCircle(k+4, -12, 8, P(INK))
    p = skia.Path(); p.moveTo(-34, 22); p.quadTo(0, 66+math.sin(t*9)*6, 34, 22); p.close(); blob(c, p, 0x6e201a)
    c.restore()

def s17(c, t, u, d):   # a enzima fabrica peróxido
    with cam(c, 1.0+.1*ease(u/d), 360, 700):
        fundo(c, 0xc97a12, 0x5a2a06); favos(c, t, .14)
        for i in range(16):
            q = (u*.62+i/16) % 1
            if u*.62 >= i/16:
                bolha(c, 360+math.sin(i*2.4+q*4)*(60+q*230), 690-q*480, 14+q*22+(i % 3)*4, t, min(1, (1-q)*4))
        enzima(c, 360, 800+math.sin(t*8)*9, 1.25*back(u/.4), t)
    z = clamp((u-.9)/.35)
    if z > 0:
        c.save(); c.translate(360, 250); c.scale(back(z), back(z)); formula(c, 0, 20, 1.25); text(c, 'peróxido de hidrogênio', 0, 105, 38, 0xbafff0); c.restore()

def s18(c, t, u, d):   # peróxido combate germes
    with cam(c, 1.0+.07*ease(u/d), 360, 700):
        fundo(c, 0x102a4a, 0x1d5b6e, 0x4a3626, 0x9ff4ff, t)
        k = back(u/.4); hx = 190+ease((u-.5)/1.4)*70
        def heroi(x, y, s):
            bolha(c, x, y, 112*s, t)
            for dx in (-34, 34):
                c.drawCircle(x+dx*s, y-14*s, 18*s, P(0xffffff)); c.drawCircle(x+dx*s, y-14*s, 18*s, P(INK, stroke=4)); c.drawCircle(x+dx*s+6, y-12*s, 8*s, P(INK))
                c.drawLine(x+(dx-20)*s, y+(-52 if dx < 0 else -34)*s, x+(dx+20)*s, y+(-34 if dx < 0 else -52)*s, P(INK, stroke=7))
            quad(c, (x-28*s, y+30*s), (x, y+52*s), (x+28*s, y+30*s), P(INK, stroke=7))
            sx, sy = x+100*s, y+44*s
            poly(c, [(sx-48, sy-58), (sx+48, sy-58), (sx+40, sy+20), (sx, sy+62), (sx-40, sy+20)], P(0x3d8bfd))
            poly(c, [(sx-48, sy-58), (sx+48, sy-58), (sx+40, sy+20), (sx, sy+62), (sx-40, sy+20)], P(INK, stroke=7))
            text(c, '+', sx, sy+22, 70, 0xffffff, 0, 0)
        heroi(hx, 800+math.sin(t*5)*12, k)
        for i, (col, x0, yy, s) in enumerate(((0x8bc34a, 500, 850, .9), (0xb87ad8, 600, 660, .66), (0x9a976a, 450, 560, .5))):
            r = ease((u-.95-i*.18)/1.2)
            germ(c, x0+r*520+math.sin(t*20+i)*5, yy-abs(math.sin(u*11+i))*30*(r > 0), s, t, col, 'sad' if u > .9 else 'bad', ph=i, rot=r*300)
    stamp(c, 'DEFESA NATURAL', 360, 210, clamp((u-1.3)/.3), 0x1f6f9c, 54, -4)

def s19(c, t, u, d):   # o tempo passa e o mel continua
    with cam(c, 1.0+.08*ease(u/d), 360, 700):
        fundo(c, 0x3a2b6b, 0x8c5a9c, 0x6b4a33, 0xffffff, t)
        vidro(c, 360, 930, .86, t)
        for i in range(12):
            q = u*1.25-i*.16
            if 0 < q < 1:
                c.save(); c.translate(360+(1 if i % 2 else -1)*q*470, 420-math.sin(q*math.pi)*200+q*260); c.rotate((1 if i % 2 else -1)*q*140)
                rect(c, -60, -70, 120, 140, P(0xfff8e8), 12); rect(c, -60, -70, 120, 36, P(0xd8452e), 10); rect(c, -60, -70, 120, 140, P(INK, stroke=6), 12)
                for j in range(12): rect(c, -44+(j % 4)*25, -18+(j//4)*25, 14, 13, P(0x5d4a44, .7), 3)
                c.restore()
    n = int(10**(3.5*ease(u/1.5)))
    stamp(c, f'{n:,}'.replace(',', '.')+' ANOS', 360, 250, clamp(u/.3), 0x8a3b22, 64, -3)

def s20(c, t, u, d):   # o alimento que quase não estraga
    with cam(c, 1.04+.1*ease(u/d), 360, 650):
        fundo(c, 0xffc531, 0xc76a0a, 0x7a5030, 0xffffff, t*2)
        vidro(c, 360, 940+0*u, 1.05, t)
        k = back(u/.4)
        c.save(); c.translate(360, 400); c.scale(k, k); c.rotate(math.sin(t*4)*4)
        poly(c, [(-112, 30), (-128, -86), (-58, -36), (0, -112), (58, -36), (128, -86), (112, 30)], P(0xffe066))
        poly(c, [(-112, 30), (-128, -86), (-58, -36), (0, -112), (58, -36), (128, -86), (112, 30)], P(INK, stroke=8))
        for x, col in ((-60, 0xe0362c), (0, 0x3d8bfd), (60, 0x2e9e6f)): c.drawCircle(x, -2, 15, P(col)); c.drawCircle(x, -2, 15, P(INK, stroke=4))
        c.restore()
        abelha(c, 105+math.sin(t*3)*20, 570, .8, t, 1.0); abelha(c, 625+math.cos(t*3)*20, 650, .8, t, 2.0, flip=True)
    motes(c, t, 34, (60, 150, 660, 900), a=.8)
    stamp(c, 'QUASE NÃO ESTRAGA', 360, 190, clamp((u-.25)/.3), 0x2e7d4f, 46, -4)

def cozinha(c, top=0x8fd0c6, bot=0x5fa59c):
    fundo(c, top, bot)
    for i in range(-1, 9):
        for j in range(3, 12): rect(c, i*90+3, j*80+3, 84, 74, P(0xffffff, .13), 8)
    vgrad(c, 930, H+80, [0xb07a48, 0x3a2417], -80, W+160); rect(c, -80, 918, W+160, 30, P(0xd9b27c)); rect(c, -80, 918, W+160, 30, P(INK, stroke=6))

def s21(c, t, u, d):   # endureceu
    toc = max(math.exp(-abs(u-.45)*18), math.exp(-abs(u-.95)*18))
    with cam(c, 1.0+.1*ease(u/d), 450, 700, 16*toc*math.sin(u*90)):
        cozinha(c, 0x9fb6d9, 0x6a80a8)
        vidro(c, 500, 918, .92, t, crist=1.0)
        bate = math.exp(-((u-.45)*8)**2)+math.exp(-((u-.95)*8)**2)
        def colher(cc, er, el):
            a = (er[0]+52+bate*16, er[1]-40+bate*30); cc.drawLine(er[0], er[1], *a, P(INK, stroke=18)); cc.drawLine(er[0], er[1], *a, P(0xdfe6ee, stroke=10))
            cc.drawOval(skia.Rect.MakeXYWH(a[0]-8, a[1]-20, 34, 26), P(0xdfe6ee)); cc.drawOval(skia.Rect.MakeXYWH(a[0]-8, a[1]-20, 34, 26), P(INK, stroke=4))
        guy(c, 170, 1000, 1.08, t, hr=(150+bate*28, -270+bate*20), mouth='flat', brow=.9, look=(1, .2), sweat=True, hold=colher)
    for i, t0 in enumerate((.45, .95)):
        if u > t0: stamp(c, 'TOC!', 250+i*230, 300-i*70, clamp((u-t0)/.2), 0x55607a, 66, -10+i*18)

def s22(c, t, u, d):   # aquece de leve, em banho-maria
    q = ease((u-.5)/1.9)
    with cam(c, 1.0+.1*ease(u/d), 360, 700):
        cozinha(c, 0xf2b27a, 0xc9704a)
        rect(c, 140, 900, 440, 36, P(0x3d3d46), 10); rect(c, 140, 900, 440, 36, P(INK, stroke=6), 10)
        for i in range(9):   # chama baixa
            x = 195+i*41; h = 24+8*math.sin(t*15+i*2)
            p = skia.Path(); p.moveTo(x-13, 900); p.quadTo(x-12, 900-h*.6, x, 900-h); p.quadTo(x+14, 900-h*.5, x+13, 900); p.close(); c.drawPath(p, P(0x4fb7ff))
        vidro(c, 360, 850, .78, t, crist=1-q)
        rect(c, 165, 690, 390, 180, P(0xbfe8ff, .34), 24)
        for i in range(14):
            r = random.Random(i+9); z = (t*r.uniform(.3, .7)+r.random()) % 1
            c.drawCircle(r.uniform(185, 535), 855-z*150, r.uniform(4, 9), P(0xffffff, .7, stroke=3))
        rect(c, 165, 690, 390, 180, P(INK, stroke=9), 24); rect(c, 145, 674, 430, 26, P(0xaab4c0), 12); rect(c, 145, 674, 430, 26, P(INK, stroke=6), 12)
        for i in range(3):
            x = 215+i*145; z = (t*.55+i*.33) % 1
            p = skia.Path(); p.moveTo(x, 655-z*90); p.cubicTo(x+35, 620-z*90, x-35, 590-z*90, x, 555-z*90); c.drawPath(p, P(0xffffff, (1-z)*.7, stroke=12))
        # termômetro morno
        rect(c, 615, 500, 42, 300, P(0xffffff), 21); lvl = mix(40, 120, ease(u/1.2))
        rect(c, 626, 790-lvl, 20, lvl, P(0xf4772e), 10); c.drawCircle(636, 810, 38, P(0xf4772e)); rect(c, 615, 500, 42, 300, P(INK, stroke=6), 21); c.drawCircle(636, 810, 38, P(INK, stroke=6))
    stamp(c, 'SÓ DE LEVE', 360, 190, clamp((u-.15)/.3), 0xb8561c, 62, -4)
    stamp(c, 'VOLTOU!', 360, 330, clamp((u-2.25)/.25), 0x2e7d4f, 58, 5)

def armario(c, t, abre, dentro=1.0):
    rect(c, 110, 330, 500, 490, P(0x2a1a12), 14)
    for y in (560, 780): rect(c, 125, y, 470, 20, P(0x7a5030)); rect(c, 125, y, 470, 20, P(INK, stroke=4))
    if dentro:
        for x, col in ((190, 0xd8452e), (285, 0x3d8bfd), (520, 0x2e9e6f)):
            rect(c, x-34, 470, 68, 90, P(col, .75), 10); rect(c, x-34, 470, 68, 90, P(INK, stroke=4), 10)
        vidro(c, 420, 780, .42, t)
        for k in range(1, 5): quad(c, (125, 345), (125+k*14, 345+k*24), (125+k*44, 345), P(0xdfe6ee, .45, stroke=2))
        for ex, ey in ((170, 0), (135, 70), (90, 140)): c.drawLine(125, 345, 125+ex, 345+ey, P(0xdfe6ee, .45, stroke=2))
    for side in (0, 1):
        w = 250*(1-.82*abre)
        x = 110 if side == 0 else 610-w
        rect(c, x, 330, w, 490, P(0xc58a50), 10); rect(c, x, 330, w, 490, P(INK, stroke=7), 10)
        rect(c, x+w*.12, 362, w*.76, 426, P(0x8f5c30, stroke=6), 8)
        c.drawCircle(x+w-20 if side == 0 else x+20, 580, 13, P(0xf2c14e)); c.drawCircle(x+w-20 if side == 0 else x+20, 580, 13, P(INK, stroke=4))
    rect(c, 110, 330, 500, 490, P(INK, stroke=10), 14)

def s23(c, t, u, d):   # vai até o armário
    with cam(c, 1.0+.08*ease(u/d), 360, 650):
        cozinha(c); armario(c, t, 0)
        andando = 1-ease((u-1.3)/.25); ph = min(u, 1.45)*5.2
        pl, pr = passo(ph), passo(ph+math.pi)
        pe = lambda p, o: (mix(o*30, p[0]+o*8, andando), p[1]*andando)
        hl, hr = balanco(-1, pl[0]*andando), balanco(1, pr[0]*andando)
        if u > 1.5: k = ease((u-1.5)/.2); hr = (mix(hr[0], 130, k), mix(hr[1], -250, k))
        guy(c, 20+140*min(u, 1.37), 1005, 1.05, t, fl=pe(pl, -1), fr=pe(pr, 1), look=(1, -.4), mouth='smile',
            walk=andando > .5, crouch=(-6-abs(math.sin(ph))*8)*andando, hl=hl, hr=hr)

def s24(c, t, u, d):   # abre: o pote esquecido
    abre = back(u/.55)
    with cam(c, 1.0+.3*ease((u-.5)/1.4), 420, 690):
        cozinha(c); armario(c, t, clamp(abre))
        if .15 < u:
            r = random.Random(5)
            for i in range(30):
                q = clamp((u-.15-r.random()*.3)/.9)
                if 0 < q < 1: c.drawCircle(360+(r.random()-.5)*(140+q*500), 500+r.random()*200+q*120, 4+r.random()*14, P(0xd9cbb8, .7*(1-q)))
        if u > 1.0: glow(c, 420, 690, 210, 0xffc23a, .5*ease((u-1.0)/.4))
        guy(c, 190, 1005, .9, t, hr=(150, -262), hl=(-90, -140), mouth='o', eye=1.25, look=(1, -.5))
    motes(c, t, 24, (130, 340, 600, 780), 0xd9cbb8, .4)

def s25(c, t, u, d):   # calma, está ótimo
    k = ease((u-.75)/.3)
    with cam(c, 1.0+.09*ease(u/d), 360, 700):
        fundo(c, 0x1f8a6e, 0x0d3f46, 0x6b4a33, 0xd8ffee, t)
        vidro(c, 540, 930, .7, t)
        p = math.sin(u*10)*16*(1-k)
        guy(c, 250, 960, 1.3, t, hl=(mix(-112, -100, k), mix(-215+p, -155, k)), hr=(mix(112, 125, k), mix(-215+p, -285, k)),
            mouth='happy' if k > .5 else 'o', eye=1.15, look=(.2, 0), brow=-.2)
        if k > .5:   # joinha
            x, y = 250+1.3*125, 960-1.3*285
            c.drawLine(x-4, y-14, x-6, y-58, P(INK, stroke=30)); c.drawLine(x-4, y-14, x-6, y-58, P(SKIN, stroke=19))
        r = random.Random(8)
        for i in range(10):
            x, y = r.uniform(400, 680), r.uniform(520, 900); q = clamp((u-1.2-r.random()*.6)/.2)
            if q > 0:
                s = 17*back(q)*(.7+.3*math.sin(t*9+i))
                poly(c, [(x, y-s), (x+s*.25, y-s*.25), (x+s, y), (x+s*.25, y+s*.25), (x, y+s), (x-s*.25, y+s*.25), (x-s, y), (x-s*.25, y-s*.25)], P(0xfff0a8))
    stamp(c, 'CALMA!', 360, 200, clamp((u-.1)/.25), 0xb8561c, 76, -6) if u < 1.5 else stamp(c, 'TÁ ÓTIMO!', 360, 200, clamp((u-1.5)/.25), 0x2e7d4f, 76, 5)

def s26(c, t, u, d):   # segue o perfil
    toque = 1.45
    with cam(c, 1.0+.07*ease(u/d), 360, 640):
        fundo(c, 0x6a2c91, 0x2a1442, raios=0xffd45a, t=t)
        vgrad(c, 960, H+80, [0x4a2a62, 0x160a24], -80, W+160); c.drawLine(-80, 962, W+80, 962, P(INK, stroke=8))
        aceno = math.sin(u*9)*42
        aponta = ease((u-.95)/.35)
        guy(c, 245, 985, 1.22, t, hr=(mix(122+aceno*.4, 118, aponta), mix(-385, -330, aponta)), hl=(mix(-92, -132, ease((u-2.2)/.3)), mix(-150, -380+aceno*.5, ease((u-2.2)/.3))),
            mouth='happy', look=(.6*aponta, -.4*aponta), tilt=math.sin(u*4)*5)
        abelha(c, 600+math.sin(t*2)*40, 800+math.cos(t*3)*30, .9, t, 0, flip=True)
        abelha(c, 95+math.cos(t*2.4)*30, 330+math.sin(t*3)*30, .7, t, 2)
        clicado = u > toque
        z = back((u-.45)/.4) if u < toque else 1-.14*math.sin(clamp((u-toque)/.25)*math.pi)
        if u > .45:
            c.save(); c.translate(492, 480); c.scale(z, z)
            rect(c, -168, -60, 336, 136, P(0x000000, .35), 38)
            rect(c, -168, -68, 336, 136, P(0x2e9e6f if clicado else 0x1877f2), 38); rect(c, -168, -68, 336, 136, P(INK, stroke=8), 38)
            text(c, 'SEGUINDO' if clicado else 'SEGUIR', 0, 21, 54 if clicado else 64, 0xffffff, INK, 8); c.restore()
        if u > .9:   # dedo que toca o botão
            q = ease((u-.9)/.5); v = ease((u-toque-.1)/.4)
            hx, hy = mix(720, 560, q)+v*220, mix(820, 525, q)+v*260
            c.drawLine(hx+4, hy-2, hx-30, hy-52, P(INK, stroke=34)); c.drawLine(hx+4, hy-2, hx-30, hy-52, P(SKIN, stroke=21))
            c.drawCircle(hx+10, hy+14, 38, P(SKIN)); c.drawCircle(hx+10, hy+14, 38, P(INK, stroke=7))
        if clicado:
            r = random.Random(3)
            for i in range(26):
                q = clamp((u-toque)/1.3); a = r.uniform(0, TAU); v = r.uniform(150, 430)
                x, y = 492+math.cos(a)*v*ease(q), 480+math.sin(a)*v*ease(q)+q*q*260
                c.save(); c.translate(x, y); c.rotate(q*500+i*30); rect(c, -9, -15, 18, 30, P((0xffd45a, 0xff7a9a, 0x7fd8ff, 0xa8f08a)[i % 4], 1-q*q), 4); c.restore()
    text(c, 'MAIS CURIOSIDADES', 360, 200, 52, 0xffd45a, a=clamp((u-1.0)/.3))

MAIS = [(15.60, s9), (18.55, s10), (20.30, s11), (21.90, s12), (24.80, s13), (27.05, s14), (29.20, s15), (30.85, s16),
        (33.20, s17), (35.40, s18), (38.10, s19), (39.75, s20), (41.65, s21), (43.05, s22), (45.80, s23), (47.55, s24),
        (49.70, s25), (52.55, s26)]
