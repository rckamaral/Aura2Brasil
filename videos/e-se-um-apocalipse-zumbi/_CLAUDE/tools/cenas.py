SAIDA = 'e-se-um-apocalipse-zumbi_v01.mp4'

def pessoa(c, x, y, s, i, t, celular=False):
    cor = (0xe2493f, 0x3d8bff, 0xffd83d, 0xc08bff, 0x2fd0c8, 0xff9d3d)[i % 6]
    c.save(); c.translate(x, y); c.scale(s, s)
    for d in (-18, 18): c.drawLine(d*.7, -70, d, 0, P(INK, stroke=22)); c.drawLine(d*.7, -70, d, 0, P(0x3a3f5c, stroke=13))
    caixa(c, -34, -156, 68, 94, cor, 24, 6)
    c.drawCircle(0, -192, 40, P((0xf6e7cf, 0xc98a5a, 0x8a5a3c)[i % 3])); c.drawCircle(0, -192, 40, P(INK, stroke=6))
    for d in (-13, 13): c.drawCircle(d, -196, 6, P(INK))
    oval(c, 0, -172, 9, 6 if not celular else 9, P(INK))
    if celular:
        for d in (-1, 1): c.drawLine(d*30, -140, d*16, -176+math.sin(t*3+i)*3, P(INK, stroke=14))
        caixa(c, -22, -205, 44, 64, 0x222638, 8, 5); c.drawCircle(12, -194, 6, P(0xff5a3d))
    else:
        for d in (-1, 1): c.drawLine(d*30, -140, d*52, -86, P(INK, stroke=14))
    c.restore()

def zumbi(c, x, y, s, t, i=0, lado=1):
    cor = (0x6d6f8f, 0x8a6a55, 0x4f7a80, 0x7a5a86)[i % 4]
    c.save(); c.translate(x, y); c.scale(s*lado, s); c.rotate(math.sin(t*2.4+i*1.7)*5)
    anda = math.sin(t*4+i)*10
    for d, a in ((-18, anda), (18, -anda)): c.drawLine(d*.7, -70, d+a, 0, P(INK, stroke=22)); c.drawLine(d*.7, -70, d+a, 0, P(0x4a4658, stroke=13))
    forma(c, [(-34, -154), (34, -154), (38, -62), (20, -76), (6, -58), (-12, -74), (-38, -60)], cor, 6)
    c.drawCircle(6, -194, 42, P(0x9ccf7a)); c.drawCircle(6, -194, 42, P(INK, stroke=6))
    for d in (-12, 0, 16): c.drawLine(d, -232, d+6, -250, P(INK, stroke=6))
    c.drawCircle(-6, -200, 12, P(0xfff6c8)); c.drawCircle(-6, -200, 12, P(INK, stroke=4)); c.drawCircle(-4, -199, 4, P(INK))
    c.drawCircle(24, -202, 8, P(0xfff6c8)); c.drawCircle(24, -202, 8, P(INK, stroke=4)); c.drawCircle(24, -202, 3, P(INK))
    quad(c, (-8, -172), (10, -184), (28, -170), P(INK, stroke=6))
    for k, dy in enumerate((-136, -118)):
        y2 = dy+math.sin(t*5+i+k*2)*8
        c.drawLine(12, dy, 78, y2, P(INK, stroke=20)); c.drawLine(12, dy, 78, y2, P(0x9ccf7a, stroke=11)); c.drawCircle(80, y2, 11, P(0x9ccf7a)); c.drawCircle(80, y2, 11, P(INK, stroke=4))
    c.restore()

def rua(c, t, apagada=0.0, predios=True):
    noite(c, t); lua(c, 590, 330, 50)
    if predios:
        for x, w, h, cor, seed in ((-20, 170, 340, 0x39406e, 1), (165, 140, 440, 0x46407a, 2), (320, 180, 300, 0x35507a, 3), (515, 210, 390, 0x403a70, 4)):
            predio(c, x, 930, w, h, cor, seed)
    rect(c, -60, 925, W+120, H, P(0x353a52)); c.drawLine(-60, 925, W+60, 925, P(INK, stroke=7))
    for k in range(-1, 6): caixa(c, k*165+30, 1085, 84, 18, 0xd9d3a8, 6, 0)
    if apagada > 0: c.drawRect(skia.Rect.MakeWH(W, H), P(0x02040f, .62*apagada))

def s1(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 900):
        rua(c, t)
        zumbi(c, -40+u*34, 1040, 1.0, t, 0); zumbi(c, 760-u*30, 1025, .95, t, 1, -1); zumbi(c, -150+u*30, 975, .75, t, 2); zumbi(c, 850-u*28, 970, .75, t, 3, -1)
        guy(c, 360, 1080, .72, t, mouth='o', eye=1.45, brow=1.0, sweat=True, hl=(-120, -270), hr=(120, -270))
    letreiro(c, 'APOCALIPSE', 360, 150, u+.2, 110, 0xffffff)
    letreiro(c, 'ZUMBI HOJE?', 360, 280, u-Q(1, 'zumbi')+.3, 110, 0x9ce85a)
    selo(c, 'VOCÊ SOBREVIVE?', 360, 420, u-Q(1, 'sobreviver')+.2, 0xe2493f, 0xffffff, 54)

def s2(c, t, u, d):
    fil = Q(2, 'filmar')
    with cam(c, 1.0+.07*ease(u/d), 360, 900):
        rua(c, t)
        zumbi(c, 640-u*14, 990, .9, t, 1, -1)
        for i, x in enumerate((90, 230, 370)): pessoa(c, x, 1050+(i % 2)*40, 1.0, i, t, u > fil-1.0)
        if u > fil-.4:
            for i, x in enumerate((90, 230, 370)):
                if int(u*3+i) % 3 == 0: glow(c, x, 860+(i % 2)*40, 70, 0xffffff, .7)
    letreiro(c, 'NINGUÉM', 360, 150, u-.1, 110, 0xffffff)
    letreiro(c, 'ACREDITA', 360, 270, u-Q(2, 'acreditar')+.3, 110)
    selo(c, 'E SAI PRA FILMAR', 360, 400, u-fil+.4, tam=54)

def s3(c, t, u, d):
    trav = Q(3, 'travar')
    anda = 1-math.exp(-min(u, trav)*.9)
    with cam(c, 1.0+.08*ease(u/d), 360, 950):
        rua(c, t)
        for j, (y, s) in enumerate(((965, .62), (1040, .82), (1140, 1.0))):
            for k in range(4):
                x = -120+k*250*(.6+.4*s)+anda*90-j*40
                carro(c, x, y, s, (0x3d8bff, 0xe2493f, 0x52c95a, 0xffd83d, 0xc08bff)[(j*3+k) % 5])
                if u > trav and (k+j+int(u*4)) % 3 == 0: glow(c, x+85*s, y-44*s, 30, 0xffe14d, .9)
        if u > trav:
            for x, y in ((180, 830), (470, 790), (600, 900)):
                text(c, 'BIII!', x, y+math.sin(t*14+x)*6, 44, AMARELO, INK, 9)
    letreiro(c, 'TODOS FOGEM', 360, 150, u-.2, 92, 0xffffff)
    letreiro(c, 'RUAS TRAVADAS', 360, 270, u-trav+.3, 90, 0xff5a3d)

def sala(c, t):
    vgrad(c, -60, H+60, [0x6a5578, 0x8a6a80], -60, W+120)
    for x in range(-40, W+40, 90): c.drawLine(x, -60, x, 940, P(0x7a5f7a, stroke=8))
    rect(c, -60, 940, W+120, H, P(0x7a4a30)); c.drawLine(-60, 940, W+60, 940, P(INK, stroke=7))

def balde(c, x, y, k):
    forma(c, [(x-55, y-100), (x+55, y-100), (x+42, y), (x-42, y)], 0xaeb9d6, 7)
    if k > 0:
        h = 82*k
        forma(c, [(x-43-9*k, y-8-h), (x+43+9*k, y-8-h), (x+38, y-8), (x-38, y-8)], 0x35b6ff, 0)
    quad(c, (x-55, y-100), (x, y-150), (x+55, y-100), P(INK, stroke=7))

def s4(c, t, u, d):
    tranca = Q(4, 'portas'); agua = Q(4, 'água')
    with cam(c, 1.0+.06*ease(u/d), 360, 850):
        sala(c, t)
        caixa(c, 60, 560, 230, 380, 0x9c5f34, 12, 9); c.drawCircle(260, 760, 13, P(AMARELO))
        for i, y in enumerate((640, 760, 870)):
            z = pop((u-tranca+.4-i*.22)/.25)
            if z > 0: c.save(); c.translate(175, y); c.rotate((-8, 6, -5)[i]); c.scale(z, z); caixa(c, -145, -22, 290, 44, 0xc98a52, 6, 6); c.drawCircle(-120, 0, 6, P(INK)); c.drawCircle(120, 0, 6, P(INK)); c.restore()
        caixa(c, 420, 560, 220, 200, 0x171e4a, 14, 9)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(424, 564, 212, 192)); zumbi(c, 450+math.sin(u*.8)*50, 850, .8, t, 0); c.restore()
        c.drawLine(530, 560, 530, 760, P(INK, stroke=8))
        k = clamp((u-agua)/1.8)
        balde(c, 440, 1060, k); balde(c, 570, 1080, clamp(k*1.3-.3))
        guy(c, 270, 1090, .66, t, mouth='grit' if u < agua else 'smile', brow=.6, hr=(130, -200))
    letreiro(c, 'FIQUE EM CASA', 360, 150, u-.3, 88, 0xffffff)
    letreiro(c, 'PORTA TRANCADA', 360, 270, u-tranca+.3, 80)
    selo(c, 'GUARDE ÁGUA', 360, 400, u-agua+.2, 0x1d7fc4, 0xffffff, 60)

def s5(c, t, u, d):
    com = Q(5, 'comer'); beb = Q(5, 'beber')
    with cam(c, 1.0+.07*ease(u/d), 360, 800):
        sala(c, t)
        caixa(c, 60, 500, 280, 420, 0x26306a, 30, 9); caixa(c, 380, 500, 280, 420, 0x26306a, 30, 9)
        oval(c, 200, 640, 90, 38, P(0xd9995a)); oval(c, 200, 640, 90, 38, P(INK, stroke=7))
        for x in (165, 200, 235): c.drawLine(x-8, 622, x+10, 658, P(0xb9773f, stroke=9))
        forma(c, [(520, 545), (568, 640), (550, 685), (520, 700), (490, 685), (472, 640)], 0x35b6ff, 8)
        oval(c, 502, 648, 10, 18, P(0xffffff, .8))
        if u > com-.6: text(c, 'SEMANAS', 200, 800, 52, 0x9ce85a, INK, 8); text(c, 'sem comer', 200, 862, 36, 0xffffff, INK, 7)
        if u > beb-1.0: text(c, '3 DIAS', 520, 800, 66, 0xff5a3d, INK, 9); text(c, 'sem beber', 520, 862, 36, 0xffffff, INK, 7)
        guy(c, 360, 1085, .5, t, mouth='o' if u > beb-1.0 else 'smile', hl=(-150, -300), hr=(150, -300))
    letreiro(c, 'ÁGUA PRIMEIRO', 360, 200, u-.1, 90, 0xffffff)
    letreiro(c, 'DEPOIS COMIDA', 360, 320, u-com+.4, 74)

def s6(c, t, u, d):
    luz = Q(6, 'acabar'); cel = Q(6, 'celular')
    k = clamp((u-luz)/.3)
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        rua(c, t, k)
        if k < 1:
            for x in (90, 250, 420, 600): glow(c, x, 760, 130, 0xffe9a0, .5*(1-k)*(1 if int(u*9) % 4 or u < luz-.6 else .2))
        guy(c, 360, 1085, .75, t, mouth='flat' if u > cel else 'o', brow=.5, look=(.3, .6), hr=(70, -215))
        caixa(c, 392, 880, 44, 74, 0x222638 if u > cel else 0xbfefff, 9, 5)
        if u <= cel: glow(c, 414, 917, 80, 0xbfefff, .7)
    letreiro(c, 'ACABA A LUZ', 360, 150, u-luz+.4, 100, 0xffffff)
    letreiro(c, 'CELULAR INÚTIL', 360, 270, u-cel+.1, 82, 0xff5a3d)
    selo(c, '0% DE BATERIA', 360, 400, u-cel-.8, tam=50)

def s7(c, t, u, d):
    alto = Q(7, 'alto'); rio = Q(7, 'rio'); terra = Q(7, 'terra')
    with cam(c, 1.0+.09*ease(u/d), 360, 800):
        ceu_dia(c, t)
        forma(c, [(-60, 1000), (90, 800), (380, 620), (600, 760), (780, 700), (780, H+60), (-60, H+60)], 0x63b85a, 7)
        k = pop((u-rio+.4)/.4)
        if k > 0:
            p = skia.Path(); p.moveTo(520, 760); p.cubicTo(470, 860, 640, 920, 540, H+60)
            c.drawPath(p, P(INK, stroke=78*k)); c.drawPath(p, P(0x35b6ff, stroke=64*k))
        casa(c, 340, 660, .6)
        k = pop((u-terra+.3)/.4)
        for i in range(12):
            x, y = 90+(i % 4)*70, 900+(i//4)*62
            oval(c, x, y+8, 30, 9, P(0x7a4a30))
            if k > 0:
                for dd in (-1, 1): quad(c, (x, y+6), (x+dd*4, y-18*k), (x+dd*22*k, y-28*k), P(0x1f7a35, stroke=9))
        guy(c, 420, 1085, .55, t, mouth='happy', hl=(-140, -200), hr=(140, -310))
    letreiro(c, 'VÁ PRO ALTO', 360, 150, u-alto+.6, 100, 0xffffff)
    letreiro(c, 'COM RIO', 360, 270, u-rio+.2, 96, 0x8fe4ff)
    letreiro(c, 'E TERRA', 360, 380, u-terra+.2, 96)

def fogueira(c, x, y, t):
    glow(c, x, y-40, 260, 0xff8a2e, .7)
    for a in (-1, 1): c.drawLine(x-50, y+a*10, x+50, y-a*10, P(INK, stroke=28)); c.drawLine(x-50, y+a*10, x+50, y-a*10, P(0x8a5230, stroke=17))
    for w, h, cor in ((42, 110, 0xff7a1f), (24, 70, 0xffe14d)):
        p = skia.Path(); hh = h*(1+.12*math.sin(t*15+w)); p.moveTo(x, y-hh); p.quadTo(x+w*1.5, y-14, x, y); p.quadTo(x-w*1.5, y-14, x, y-hh); c.drawPath(p, P(cor))

def s8(c, t, u, d):
    so = Q(8, 'sozinho'); dor = Q(8, 'dormem')
    with cam(c, 1.0+.07*ease(u/d), 360, 900):
        rua(c, t, 0, False)
        forma(c, [(-60, 930), (200, 860), (480, 930), (780, 870), (780, H+60), (-60, H+60)], 0x1f3f3a, 7)
        fogueira(c, 360, 1010, t)
        c.save(); c.translate(45, 1050); c.rotate(84); pessoa(c, 0, 0, .8, 1, t); c.restore()
        guy(c, 560, 1060, .62, t, mouth='smile', look=(1 if int(u*.8) % 2 else -1, 0), hr=(120, -240))
        if u > dor-.4:
            for i in range(3):
                k = (u*.5+i/3) % 1
                text(c, 'z', 190+k*70, 940-k*130, 40+k*30, 0xbfefff, INK, 7, 1-k)
    letreiro(c, 'NÃO VÁ', 360, 160, u-so+.6, 110, 0xffffff)
    letreiro(c, 'SOZINHO', 360, 290, u-so+.3, 120, 0xff5a3d)
    selo(c, 'UM DORME, OUTRO VIGIA', 360, 430, u-dor+.2, tam=46)

def formiga(c, x, y, s, ang, t, verde=0.0, anda=True):
    cor = 0x8a3f2a if verde < .5 else 0x6f8a3a
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for i, dx in enumerate((-24, 2, 28)):
        for lado in (-1, 1):
            passo_ = math.sin(t*12+i*2+lado)*8 if anda else 0
            quad(c, (dx*.6, lado*10), (dx, lado*46), (dx+14+passo_, lado*64), P(INK, stroke=8))
    for dx, rx, ry in ((-56, 38, 28), (-4, 24, 18), (40, 28, 25)):
        oval(c, dx, 0, rx, ry, P(cor)); oval(c, dx, 0, rx, ry, P(INK, stroke=6))
    for lado in (-1, 1):
        quad(c, (56, lado*12), (90, lado*26), (100, lado*46), P(INK, stroke=6))
        c.drawCircle(50, lado*10, 8, P(0xffffff)); c.drawCircle(52, lado*10, 4, P(INK))
        quad(c, (64, lado*8), (82, lado*14), (80, lado*2), P(INK, stroke=6))
    c.restore()

def mata(c, t):
    vgrad(c, -60, H+60, [0x0f3b34, 0x1f6a48, 0x3f8a4a], -60, W+120)
    for x, y, r in ((80, 260, 120), (640, 180, 150), (690, 620, 110), (30, 760, 100)):
        c.drawCircle(x, y, r, P(0x2a7a45, .6))
    motes(c, t, 22, (0, 200, W, 1100), 0xd8ff9a, .3)

def folha(c, x, y, s, ang):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    p = skia.Path(); p.moveTo(-170, 0); p.quadTo(0, -110, 170, 0); p.quadTo(0, 110, -170, 0)
    c.drawPath(p, P(0x52c95a)); c.drawPath(p, P(INK, stroke=8)); c.drawLine(-170, 0, 150, 0, P(0x2f8a44, stroke=8))
    c.restore()

def esporos(c, t, x, y, raio, n, seed=2, alvo=1.0):
    r = random.Random(seed)
    for i in range(n):
        a, q, v = r.uniform(0, TAU), r.uniform(.2, 1), r.uniform(.6, 1.6)
        px, py = x+math.cos(a+t*v*.6)*raio*q, y+math.sin(a*2+t*v)*raio*q*.7
        glow(c, px, py, 16, 0xd8ff6a, .7); c.drawCircle(px, py, 6, P(0xeaff8a))

def s9(c, t, u, d):
    fun = Q(9, 'fungo'); form = Q(9, 'formigas')
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        mata(c, t)
        folha(c, 360, 900, 1.9, -6)
        formiga(c, 180+min(u, d)*42, 860, 1.5, 0, t)
        if u > fun-.3: esporos(c, t, 380, 620, 260*ease((u-fun+.3)/1.0), 26)
    letreiro(c, 'O MAIS ASSUSTADOR:', 360, 150, u-.2, 66, 0xffffff)
    letreiro(c, 'FUNGO ZUMBI', 360, 270, u-fun+.2, 104, 0x9ce85a)
    selo(c, 'DE VERDADE', 360, 400, u-Q(9, 'verdade')+.4, 0xe2493f, 0xffffff, 56)

def s10(c, t, u, d):
    cre = Q(10, 'cresce'); ctl = Q(10, 'controlar')
    k = ease((u-cre)/(ctl-cre+.3))
    with cam(c, 1.0+.08*ease(u/d), 360, 750):
        mata(c, t)
        formiga(c, 360, 720, 3.1, -8, t, 1.0 if u > ctl else 0, u < ctl)
        if u < cre:
            esporos(c, t, mix(620, 350, ease(u/max(.3, cre))), mix(450, 700, ease(u/max(.3, cre))), 60, 8)
        else:
            r = random.Random(3)
            for i in range(int(16*k)):
                x, y = 360+r.uniform(-200, 150), 720+r.uniform(-45, 55)
                c.drawCircle(x, y, 11+3*math.sin(t*4+i), P(0xd8ff6a, .9)); c.drawCircle(x, y, 11+3*math.sin(t*4+i), P(INK, stroke=3))
        if u > ctl:
            for i in range(3):
                q = 40+((u*130+i*50) % 150)
                c.drawCircle(485, 700, q, P(0xd8ff6a, max(0, .8-q/200), stroke=8))
    letreiro(c, 'ELE GRUDA', 360, 150, u-.2, 96, 0xffffff)
    letreiro(c, 'CRESCE POR DENTRO', 360, 265, u-cre+.2, 70, 0x9ce85a)
    selo(c, 'E ASSUME O CONTROLE', 360, 1000, u-ctl+.3, 0xe2493f, 0xffffff, 48)

def planta(c, t):
    for cor, w in ((INK, 54), (0x3f8a3a, 38)): quad(c, (250, H+60), (330, 850), (300, 430), P(cor, stroke=w))

def s11(c, t, u, d):
    sobe = Q(11, 'sobe'); mor = Q(11, 'morde')
    k = ease((u-.3)/(mor-.3))
    with cam(c, 1.0+.1*ease(u/d), 360, 700):
        mata(c, t); planta(c, t)
        folha(c, 440, 520, 1.35, -14)
        x = mix(275, 395, ease((u-mor+.8)/.8)); y = mix(1180, 560, k)
        formiga(c, x, y, 1.15, -90 if u < mor-.6 else -35, t, 1.0, u < mor)
        if u > mor:
            for a in (-60, -20, 20, 60):
                g = math.radians(a)
                c.drawLine(470+math.cos(g)*40, 510+math.sin(g)*40, 470+math.cos(g)*78, 510+math.sin(g)*78, P(AMARELO, max(0, 1-(u-mor)*.8), stroke=10))
    letreiro(c, 'SAI DE CASA', 360, 130, u-.2, 88, 0xffffff)
    letreiro(c, 'SOBE NA PLANTA', 360, 245, u-sobe+.2, 80)
    selo(c, 'MORDE E NÃO SOLTA', 360, 1000, u-mor+.1, 0xe2493f, 0xffffff, 52)

def s12(c, t, u, d):
    brota = Q(12, 'brota'); esp = Q(12, 'espalha')
    k = ease((u-brota+.2)/1.4)
    with cam(c, 1.0+.06*ease(u/d), 360, 700):
        mata(c, t); planta(c, t)
        folha(c, 420, 560, 1.35, -14)
        formiga(c, 400, 580, 1.2, -25, t, 1.0, False)
        if k > 0:
            hx, hy = 455+40*k, 540-190*k
            quad(c, (452, 552), (440, 460), (hx, hy), P(INK, stroke=24)); quad(c, (452, 552), (440, 460), (hx, hy), P(0xe8d9a0, stroke=13))
            oval(c, hx, hy, 26*k, 38*k, P(0xff9d3d)); oval(c, hx, hy, 26*k, 38*k, P(INK, stroke=6))
        if u > esp-.2:
            v = u-esp+.2
            r = random.Random(9)
            for i in range(34):
                x, y = 495+r.uniform(-260, 140)*min(1, v*.7), 350+(v*r.uniform(80, 240)) % 660
                glow(c, x, y, 16, 0xd8ff6a, .7); c.drawCircle(x, y, 6, P(0xeaff8a))
        for i in range(3):
            formiga(c, (80+i*230+u*30*(1 if i % 2 else -1)) % 900-90, 1060+(i % 2)*40, .7, 0 if i % 2 else 180, t+i)
    letreiro(c, 'O FUNGO BROTA', 360, 140, u-brota+.3, 84, 0xffffff)
    letreiro(c, 'E SE ESPALHA', 360, 255, u-esp+.2, 92, 0x9ce85a)

def s13(c, t, u, d):
    mas = Q(13, 'Mas'); quem = Q(13, 'quem')
    with cam(c, 1.0+.07*ease(u/d), 360, 850):
        rua(c, t, 0, False)
        forma(c, [(-60, 930), (200, 860), (480, 930), (780, 870), (780, H+60), (-60, H+60)], 0x1f3f3a, 7)
        casa(c, 560, 930, .8); fogueira(c, 150, 1030, t)
        guy(c, 360, 1065, .72, t, mouth='happy', hl=(-135, -190), hr=(95, -285+math.sin(t*7)*14))
    if u < mas:
        letreiro(c, 'CALMA!', 360, 180, u, 130, 0x52e07a)
        letreiro(c, 'NÃO ATACA PESSOAS', 360, 300, u-.6, 66, 0xffffff)
    else:
        pergunta(c, t, u-mas, ['QUEM VOCÊ', 'LEVARIA?'], Q(13, 'segue')-mas, 520)

SCENES = [(0.0, s1)] + [(L(n)-.1, f) for n, f in enumerate((s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13), start=2)]

def titulos(c):
    letreiro(c, 'APOCALIPSE', 360, 240, 1.0, 120, 0xffffff)
    letreiro(c, 'ZUMBI HOJE?', 360, 370, 1.0, 120, 0x9ce85a)
    letreiro(c, 'VOCÊ SOBREVIVE?', 360, 1020, 1.0, 82, 0xff5a3d)

def CAPA(c):
    rua(c, .5)
    zumbi(c, 80, 900, 1.15, .4, 0); zumbi(c, 650, 900, 1.15, 1.1, 1, -1)
    guy(c, 360, 940, .9, .4, mouth='o', eye=1.45, brow=1.0, sweat=True, hl=(-120, -270), hr=(120, -270))
    titulos(c)

def SONS():
    return [('baque', .1), ('baque', W_(1, 'zumbi')), ('pop', W_(1, 'sobreviver')), ('pop', W_(2, 'filmar')), ('pop', W_(3, 'fugir')),
            (392, W_(3, 'travar')), (392, W_(3, 'travar')+.25), ('baque', W_(4, 'portas')), ('pop', W_(4, 'água')),
            (880, W_(5, 'comer')), ('baque', W_(5, 'beber')), ('baque', W_(6, 'acabar')), (330, W_(6, 'celular')),
            (660, W_(7, 'alto')), (784, W_(7, 'rio')), ('pop', W_(7, 'terra')), ('pop', W_(8, 'sozinho')), (587, W_(8, 'dormem')),
            ('baque', W_(9, 'fungo')), ('pop', W_(10, 'cresce')), ('baque', W_(10, 'controlar')), ('pop', W_(11, 'sobe')),
            ('baque', W_(11, 'morde')), (440, W_(12, 'brota')), (523, W_(12, 'espalha')), (660, W_(13, 'Calma'))] + final()
