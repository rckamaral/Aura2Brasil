SAIDA = 'e-se-os-dinossauros-voltassem_v01.mp4'

VERDE, BARRIGA, ESCURO = 0x67a84c, 0xeadf98, 0x42743a

def forma_curva(c, path, cor, borda=9):
    c.drawPath(path, P(cor)); c.drawPath(path, P(INK, stroke=borda))

def liso(pts):
    """contorno fechado e suave passando pelos pontos; (x, y, 1) = canto vivo"""
    n = len(pts)
    def tang(i):
        if len(pts[i]) > 2: return 0.0, 0.0
        a, b = pts[(i-1) % n], pts[(i+1) % n]
        return (b[0]-a[0])/6, (b[1]-a[1])/6
    p = skia.Path(); p.moveTo(pts[0][0], pts[0][1])
    for i in range(n):
        a, b = pts[i], pts[(i+1) % n]; ta, tb = tang(i), tang((i+1) % n)
        p.cubicTo(a[0]+ta[0], a[1]+ta[1], b[0]-tb[0], b[1]-tb[1], b[0], b[1])
    p.close()
    return p

def pintar(c, path, cor, borda=10, dentro=None):
    c.drawPath(path, P(cor))
    if dentro:
        c.save(); c.clipPath(path, True); dentro(); c.restore()
    c.drawPath(path, P(INK, stroke=borda))

def garra(c, x, y, d=1, k=1.0):
    pintar(c, liso([(x, y-16*k, 1), (x+24*d*k, y-8*k), (x+34*d*k, y+8*k, 1), (x+8*d*k, y+2*k)]), 0xfff1cf, 5)

def perna_rex(c, ox, px, py, cor, sombra):
    base = [(-92, -268), (-30, -318), (48, -292), (74, -222), (30, -158), (2, -104), (18, -52), (78, -36), (104, -12), (86, 4, 1),
            (-26, 4, 1), (-44, -36), (-54, -104), (-24, -148), (-82, -188)]
    pts = []
    for q in base:
        w = clamp((q[1]+280)/250)
        pts.append((q[0]+ox+px*w, q[1]+py*w*w*w)+tuple(q[2:]))
    def det():
        oval(c, ox-30, -250, 44, 62, P(sombra, .55))
    pintar(c, liso(pts), cor, 10, det)
    for dx in (42, 70, 98): garra(c, ox+px+dx, -8+py, 1, .9)

def rex(c, x, y, s, t, d=1, boca=0.0, anda=False, olhar=0):
    """x,y = chão entre os pés; d=1 olha para a direita."""
    c.save(); c.translate(x, y); c.scale(s*d, s)
    bal = math.sin(t*2.2)*10
    oval(c, -10, 2, 250, 30, P(INK, .25))
    def passo_de(f):
        return (math.sin(t*7+f)*56, -max(0, math.cos(t*7+f))*42) if anda else (0, 0)
    px, py = passo_de(math.pi); perna_rex(c, -92, px, py, ESCURO, 0x2c5a2c)
    base = [(-455, -318), (-340, -296), (-222, -330), (-116, -385), (-6, -398), (52, -438), (92, -505), (160, -522), (208, -462),
            (176, -390), (168, -318), (138, -240), (60, -184), (-40, -170), (-132, -206), (-236, -252), (-350, -282)]
    corpo = liso([(q[0], q[1]+bal*clamp((-q[0]-180)/270)) for q in base])
    def pele():
        oval(c, 110, -270, 92, 150, P(BARRIGA)); oval(c, 0, -170, 150, 62, P(BARRIGA))
        for i in range(5): quad(c, (90-i*34, -232+i*14), (128-i*30, -205+i*12), (168-i*34, -236+i*13), P(0xc4b060, stroke=6))
        for i, (rx, ry) in enumerate(((-320, -300), (-250, -325), (-180, -360), (-105, -392), (-30, -402), (40, -445))):
            poly(c, [(rx-20, ry-26), (rx+24, ry-30), (rx+2+i, ry+44+i*7)], P(ESCURO))
        for i in range(14):
            r = random.Random(i+3); c.drawCircle(r.uniform(-200, 30), r.uniform(-330, -230), r.uniform(5, 10), P(ESCURO, .5))
    pintar(c, corpo, VERDE, 10, pele)
    br = math.sin(t*5)*8                                               # bracinho
    pintar(c, liso([(90, -322), (140, -312), (166, -262+br*.4), (216, -268+br), (226, -238+br), (160, -222+br*.5), (118, -256), (84, -284)]), VERDE, 9)
    garra(c, 214, -266+br, 1, .7); garra(c, 220, -244+br, 1, .7)
    px, py = passo_de(0); perna_rex(c, 8, px, py, VERDE, ESCURO)
    # cabeça
    ang = 3+boca*30
    if boca > .08:
        forma(c, [(128, -440), (362, -448), (330, -420+ang*4.4), (140, -396)], 0x6b1620, 0)
        oval(c, 248, -408+ang*2.4, 72, 16, P(0xe2607a))
    c.save(); c.translate(130, -438); c.rotate(ang); c.translate(-130, 438)
    for i in range(6):
        tx = 196+i*27; pintar(c, liso([(tx, -416, 1), (tx+9, -446, 1), (tx+19, -416, 1)]), 0xfff8e0, 4)
    pintar(c, liso([(112, -438), (190, -424), (300, -422), (356, -434), (362, -408), (318, -378), (226, -364), (138, -382)]), ESCURO, 10)
    c.restore()
    cab = liso([(78, -470), (94, -548), (152, -592), (220, -572), (268, -540), (338, -534), (386, -504), (392, -458), (366, -434, 1),
                (268, -430), (188, -426), (128, -418), (92, -430)])
    for i in range(7):
        tx = 188+i*26
        pintar(c, liso([(tx, -436, 1), (tx+10, -404-(i % 2)*6, 1), (tx+21, -436, 1)]), 0xfff8e0, 4)
    def cara():
        oval(c, 260, -420, 150, 26, P(0x86c060))
        for i in range(8):
            r = random.Random(i+40); c.drawCircle(r.uniform(230, 350), r.uniform(-505, -465), r.uniform(4, 8), P(ESCURO, .55))
        oval(c, 122, -468, 30, 44, P(ESCURO, .45))
    pintar(c, cab, VERDE, 10, cara)
    oval(c, 190, -516, 30, 26, P(0xffd83d)); oval(c, 190, -516, 30, 26, P(INK, stroke=6))
    oval(c, 198+olhar*8, -514, 8, 20, P(INK)); c.drawCircle(184, -525, 7, P(0xffffff))
    pintar(c, liso([(144, -532), (168, -570), (216, -562), (246, -520, 1), (200, -538)]), ESCURO, 7)
    oval(c, 352, -498, 9, 7, P(INK)); quad(c, (326, -520), (350, -530), (372, -508), P(ESCURO, stroke=7))
    quad(c, (124, -434), (114, -458), (132, -478), P(INK, stroke=7))
    c.restore()

def braquio(c, x, y, s, t, come=0.0):
    AZ, AZ2, CLARO = 0x72a8d6, 0x4f7ea8, 0xd6ecf2
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, 0, 4, 250, 30, P(INK, .2))
    def pata(dx, cor, larg):
        pintar(c, liso([(dx-larg*.7, -250), (dx+larg*.7, -250), (dx+larg*.42, -110), (dx+larg*.56, -14), (dx+larg*.56, 4, 1),
                        (dx-larg*.56, 4, 1), (dx-larg*.5, -20), (dx-larg*.42, -110)]), cor, 9)
        for k in (-1, 0, 1): oval(c, dx+k*larg*.34, -8, larg*.13, 11, P(0xfff1cf)); oval(c, dx+k*larg*.34, -8, larg*.13, 11, P(INK, stroke=4))
    pata(-70, AZ2, 74); pata(150, AZ2, 74)
    vai = math.sin(t*1.6)*16; desce = come*20; rabo = math.sin(t*2)*18
    def m(px_, py_, *k):
        w = clamp((-py_-360)/340)
        ry = rabo*clamp((-px_-200)/220)
        return (px_+vai*w, py_+desce*w+ry)+k
    corpo = liso([m(-440, -150), m(-320, -205), m(-200, -300), m(-60, -362), m(80, -358), m(160, -404), m(212, -520), m(240, -640),
                  m(268, -722), m(322, -756), m(380, -736), m(414, -700), m(404, -664), m(350, -652), m(316, -650), m(304, -600),
                  m(284, -480), m(252, -330), m(214, -212), m(110, -152), m(-50, -140), m(-170, -186), m(-290, -168)])
    def pele():
        oval(c, 40, -150, 250, 74, P(CLARO))
        for p_ in (P(CLARO, stroke=34),): quad(c, (200, -200), (300, -430), (350+vai, -640+desce), p_)
        for i in range(16):
            r = random.Random(i+11); c.drawCircle(r.uniform(-190, 130), r.uniform(-340, -245), r.uniform(8, 17), P(AZ2, .55))
        for i in range(5): c.drawCircle(195+i*17+vai*i/5, -430-i*52, 13-i, P(AZ2, .55))
    pintar(c, corpo, AZ, 10, pele)
    pata(-126, AZ, 88); pata(96, AZ, 88)
    hx, hy = 344+vai, -704+desce
    oval(c, hx-6, hy-16, 17, 19, P(0xffffff)); oval(c, hx-6, hy-16, 17, 19, P(INK, stroke=5))
    c.drawCircle(hx-1, hy-13, 10, P(INK)); c.drawCircle(hx-5, hy-18, 4, P(0xffffff))
    quad(c, (hx-24, hy-42), (hx-6, hy-52), (hx+14, hy-40), P(INK, stroke=6))
    c.drawCircle(hx+48, hy-14, 5, P(INK))
    quad(c, (hx-2, hy+20), (hx+34, hy+34+math.sin(t*9)*7*come), (hx+66, hy+12), P(INK, stroke=7))
    oval(c, hx-30, hy+12, 17, 11, P(0xff9aa8, .6))
    if come > 0:
        for dx, dy, a in ((66, 18, 20), (92, 30, -25), (58, 40, 70)):
            c.save(); c.translate(hx+dx, hy+dy); c.rotate(a)
            pintar(c, liso([(-24, 0, 1), (0, -14), (26, 0, 1), (0, 14)]), 0x52c95a, 5); c.restore()
    c.restore()

def raptor(c, x, y, s, t, penas=True, d=1):
    c.save(); c.translate(x, y); c.scale(s*d, s)
    cor, escuro, claro = (0xc9712f, 0x7a3a1c, 0xf6dfb0) if penas else (0x8b9a5e, 0x55663a, 0xd8d6a0)
    oval(c, -10, 2, 120, 16, P(INK, .22))
    def pena(px_, py_, ang, comp, cor_):
        c.save(); c.translate(px_, py_); c.rotate(ang)
        pintar(c, liso([(0, -9), (comp*.6, -14), (comp, 0, 1), (comp*.6, 12), (0, 9)]), cor_, 4)
        c.drawLine(4, 0, comp*.75, 0, P(INK, .5, stroke=3)); c.restore()
    def perna(ox, f, cc):
        k = math.sin(t*6+f)*8
        joelho, tornozelo, pe = (ox+34+k*.4, -66), (ox-4+k, -34), (ox+14+k, -6)
        pintar(c, liso([(ox-26, -122), (ox+22, -128), (joelho[0]+12, joelho[1]), (joelho[0]-12, joelho[1]+14), (ox-22, -82)]), cc, 7)
        for p_ in (P(INK, stroke=22), P(0xe0a030, stroke=11)):
            for a, b in ((joelho, tornozelo), (tornozelo, pe), (pe, (pe[0]+30, -3))): c.drawLine(*a, *b, p_)
        garra(c, pe[0]+28, -8, 1, .6)
        pintar(c, liso([(pe[0], -10, 1), (pe[0]+14, -34), (pe[0]+30, -40, 1), (pe[0]+16, -20)]), 0xfff1cf, 4)
    perna(-26, math.pi, escuro)
    abana = math.sin(t*3)*12
    if penas:
        for i, a in enumerate((150, 168, 186, 204, 222)): pena(-214, -172+abana, a-abana*.6, 82-abs(i-2)*9, escuro if i % 2 else cor)
    corpo = liso([(-262, -180+abana, 1), (-170, -168+abana*.5), (-70, -176), (6, -170), (52, -196), (70, -246), (100, -276), (150, -274),
                  (208, -240), (206, -222, 1), (156, -218), (122, -210), (104, -166), (80, -108), (22, -76), (-40, -86), (-92, -128), (-168, -146+abana*.5)])
    def pele():
        oval(c, 66, -106, 58, 80, P(claro)); oval(c, 150, -206, 66, 16, P(claro))
        for i in range(6): poly(c, [(-190+i*42, -205), (-166+i*42, -205), (-176+i*42, -132+(i % 2)*10)], P(escuro, .8))
    pintar(c, corpo, cor, 9, pele)
    perna(8, 0, cor)
    bate = math.sin(t*7)*9
    if penas:
        for i, a in enumerate((158, 140, 122, 104)): pena(46-i*9, -142+i*3, a+bate, 92-i*9, escuro if i % 2 else claro)
        pintar(c, liso([(62, -168), (30, -126), (-20, -118), (6, -154)]), cor, 7)
        for i, a in enumerate((208, 232, 256)): pena(108+i*10, -266, a+bate*.5, 52-i*6, escuro)
    else:
        for p_ in (P(INK, stroke=24), P(cor, stroke=12)):
            c.drawLine(48, -146, 82, -112+bate, p_); c.drawLine(82, -112+bate, 122, -124+bate, p_)
        for dy in (-12, 4): garra(c, 118, -124+bate+dy, 1, .65)
        for i in range(6): pintar(c, liso([(150+i*9, -221, 1), (154+i*9, -207, 1), (159+i*9, -222, 1)]), 0xfff8e0, 3)
    oval(c, 128, -250, 17, 15, P(0xffd83d)); oval(c, 128, -250, 17, 15, P(INK, stroke=5))
    oval(c, 132, -250, 5, 12, P(INK)); c.drawCircle(124, -256, 4, P(0xffffff))
    pintar(c, liso([(104, -262), (128, -278), (160, -256, 1), (132, -266)]), escuro, 4)
    c.drawCircle(190, -240, 4, P(INK))
    quad(c, (116, -222), (156, -214), (200, -228), P(INK, stroke=6))
    c.restore()

def galinha(c, x, y, s, t, peru=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-16, 18):
        c.drawLine(dx, -40, dx, -4, P(INK, stroke=16)); c.drawLine(dx, -40, dx, -4, P(0xffa52e, stroke=8)); c.drawLine(dx, -4, dx+22, -2, P(INK, stroke=10))
    if peru:
        for i, cor in enumerate((0x8a4a30, 0xb8622f, 0xd9824a, 0xb8622f, 0x8a4a30)):
            c.save(); c.translate(-20, -90); c.rotate(-70+i*30); oval(c, 0, -80, 26, 60, P(cor)); oval(c, 0, -80, 26, 60, P(INK, stroke=6)); c.restore()
    else:
        forma(c, [(-60, -90), (-118, -150), (-48, -130)], 0xffffff, 6)
    cor = 0x7a4a30 if peru else 0xffffff
    oval(c, 0, -88, 74, 56, P(cor)); oval(c, 0, -88, 74, 56, P(INK, stroke=7))
    bica = max(0, math.sin(t*4))*26
    hx, hy = 62, -160+bica
    c.drawCircle(hx, hy, 36, P(0xe8b8a0 if peru else cor)); c.drawCircle(hx, hy, 36, P(INK, stroke=7))
    if not peru:
        for dx in (-14, 4, 20): c.drawCircle(hx+dx, hy-38, 12, P(0xe2493f))
    forma(c, [(hx+30, hy-6), (hx+66, hy+6), (hx+30, hy+16)], 0xffa52e, 6); oval(c, hx+32, hy+28, 9, 16, P(0xe2493f))
    c.drawCircle(hx+12, hy-8, 7, P(INK))
    quad(c, (-30, -90), (0, -60), (36, -90), P(INK, stroke=6))
    c.restore()

def rua(c, t, tremor=0.0):
    ceu_dia(c, t)
    for i, (x, w, h, cor) in enumerate(((-20, 170, 380, 0xffb8a0), (170, 150, 280, 0xb8d8ff), (340, 180, 430, 0xfff0a8), (540, 200, 320, 0xc8f0c0))):
        predio(c, x, 960+math.sin(t*40+i)*tremor, w, h, cor, i+3)
    rect(c, -60, 960, W+120, H, P(0x6b6f82)); c.drawLine(-60, 960, W+60, 960, P(INK, stroke=9))
    for i in range(6): rect(c, i*150-((t*0) % 150), 1085, 80, 14, P(0xffd83d), 6)

def parque(c, t):
    ceu_dia(c, t)
    nuvem(c, 140+(t*14) % 500, 260, 1.0)
    rect(c, -60, 940, W+120, H, P(0x7fce5a)); c.drawLine(-60, 940, W+60, 940, P(INK, stroke=8))
    for x, s in ((60, 1.5), (650, 1.7), (540, 1.0)): arvore(c, x, 990, s)

def quarto_dia(c, t, olho=0.0, noite=False):
    vgrad(c, -60, H+60, [0x2b2460, 0x3d3478] if noite else [0xffd08a, 0xffe6b8], -60, W+120)
    for x in range(0, 720, 90): rect(c, x, -60, 40, 1000, P(0xffffff, .06 if noite else .18))
    caixa(c, 150, 420, 420, 400, 0x0c1238 if noite else 0x9fdcff, 14, 12)
    if olho > 0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(150, 420, 420, 400))
        rect(c, 150, 420, 420, 400, P(VERDE, olho))
        for x, y in ((190, 470), (520, 500), (470, 780), (210, 750)): oval(c, x, y, 26, 18, P(ESCURO, olho))
        pisca = 1 if (t % 2.6) > .18 else .12
        oval(c, 360, 620, 140*olho, 112*olho*pisca, P(0xffd83d)); oval(c, 360, 620, 140*olho, 112*olho*pisca, P(INK, stroke=10))
        oval(c, 360+math.sin(t*1.7)*26, 620, 30*olho, 92*olho*pisca, P(INK)); c.drawCircle(384, 585, 14*olho*pisca, P(0xffffff))
        quad(c, (210, 500), (360, 440), (520, 520), P(INK, stroke=26))
        c.restore()
    c.drawLine(360, 420, 360, 820, P(INK, stroke=10 if olho < .5 else 4))
    for x, lado in ((142, -1), (578, 1)):
        forma(c, [(x-30, 405), (x+30, 405), (x+30+lado*10*math.sin(t*1.5), 850), (x-30, 850)], 0xe2493f, 7)
    c.drawLine(100, 405, 620, 405, P(INK, stroke=16))
    rect(c, -60, 940, W+120, H, P(0x8a5a3c)); c.drawLine(-60, 940, W+60, 940, P(INK, stroke=8))
    for y in (1030, 1140): c.drawLine(-60, y, W+60, y, P(0x6b3f2c, stroke=5))
    oval(c, 360, 1085, 290, 56, P(0x2fd0c8)); oval(c, 360, 1085, 290, 56, P(INK, stroke=7))

def correndo(t, k=1.0):
    a, b = passo(t*13, 66, 46), passo(t*13+math.pi, 66, 46)
    return dict(fl=(-36+a[0]*k, a[1]), fr=(36+b[0]*k, b[1]), hl=(-95+b[0]*.8, -200), hr=(95+a[0]*.8, -200), walk=True, lean=18)

# ---------------------------------------------------------------- planos
def p_janela(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 700):
        quarto_dia(c, t, ease((u-d+.9)/.8)*.4)
        x = mix(120, 250, ease(u/1.0))
        guy(c, x, 1085, 1.15, t, mouth=bocejo(u) if u < 2 else 'smile', hl=(-90, -420) if u < 1.6 else None, hr=(90, -420) if u < 1.6 else (150, -260))
    letreiro(c, 'ELES VOLTARAM?', 360, 170, u+.2, 88)
    letreiro(c, 'O QUE É AQUILO?', 360, 300, u-Q(1, 'janela')+.1, 78, 0xffffff)

def bocejo(u): return 'o' if .2 < u < 1.4 else 'smile'

def p_olho(c, t, u, d):
    k = back(clamp(u/.25))
    with cam(c, 1.25+.3*ease(u/d), 360, 640, math.sin(u*40)*14*math.exp(-u*3)):
        quarto_dia(c, t, k)
        guy(c, 180, 1085, .95, t, mouth='o', eye=1.55, brow=1.0, look=(1, -1), hl=(-100, -260), hr=(80, -330), sweat=True)
    letreiro(c, 'UM OLHO?!', 360, 230, u, 120, 0xff5a3d)

def p_voltaram(c, t, u, d):
    with cam(c, 1.3-.3*ease(u/(d*.8)), 360, 700, math.sin(t*26)*5):
        rua(c, t, 6)
        braquio(c, 190, 1000, .72, t)
        rex(c, 500, 1130, .78, t, -1, .5+.5*math.sin(t*6))
    letreiro(c, 'OS DINOSSAUROS', 360, 190, u, 82, 0xffffff)
    letreiro(c, 'VOLTARAM!', 360, 310, u-.3, 120, 0x52e07a)

def p_rex(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        rua(c, t)
        rex(c, mix(-100, 350, ease(u/1.0)), 1100, 1.05, t, 1, .2+.8*ease((u-1.6)/.2)*abs(math.sin(t*4)), u < 1.0)
    letreiro(c, 'TIRANOSSAURO', 360, 190, u-.2, 92, 0xffffff)
    letreiro(c, 'REX', 360, 320, u-Q(2, 'rex')+.2, 150, 0xff5a3d)

def onibus(c, x, y, w):
    caixa(c, x, y-200, w, 170, 0xffb52e, 34, 9)
    for i in range(6): caixa(c, x+22+i*(w-44)/6, y-176, (w-44)/6-14, 70, 0xbfefff, 10, 6)
    rect(c, x+8, y-86, w-16, 16, P(0xe2493f))
    for dx in (w*.2, w*.8): c.drawCircle(x+dx, y-30, 44, P(INK)); c.drawCircle(x+dx, y-30, 18, P(0xaeb6c8))

def regua(c, x0, x1, y, k, txt):
    if k <= 0: return
    x = mix(x0, x1, ease(k))
    for p_ in (P(INK, stroke=22), P(AMARELO, stroke=11)):
        c.drawLine(x0, y, x, y, p_); c.drawLine(x0, y-30, x0, y+30, p_); c.drawLine(x, y-30, x, y+30, p_)
    text(c, txt, 360, y-30, 72, AMARELO, INK, 11, ease(k))

def p_onibus(c, t, u, d):
    with cam(c, 1.0+.06*ease(u/d), 360, 750):
        ceu_dia(c, t)
        rect(c, -60, 862, W+120, H, P(0x6b6f82)); c.drawLine(-60, 862, W+60, 862, P(INK, stroke=9))
        rex(c, 388, 862, .82, t, 1, .3)
        onibus(c, 60+(1-ease((u-Q(2, 'ônibus')+.5)/.5))*900, 1085, 600)
        regua(c, 55, 660, 365, (u-Q(2, 'doze')+.3)/.6, '12 METROS')
    letreiro(c, 'IGUAL A UM ÔNIBUS', 360, 160, u-Q(2, 'ônibus')+.2, 68, 0xffffff)

def p_peso(c, t, u, d):
    desce = ease((u-Q(3, 'empilhados')+.2)/.6)
    ang = 14*(1-desce)
    with cam(c, 1.0+.08*ease(u/d), 360, 750):
        vgrad(c, -60, H+60, [0x6a4fd0, 0xc08bff], -60, W+120)
        for i in range(12):
            a = i*TAU/12+t*.3; c.drawLine(360+math.cos(a)*200, 720+math.sin(a)*200, 360+math.cos(a)*700, 720+math.sin(a)*700, P(0xffffff, .14, stroke=40))
        forma(c, [(360, 800), (270, 1060), (450, 1060)], 0x8a93b8, 9)
        c.save(); c.translate(360, 800); c.rotate(-ang)
        caixa(c, -340, -14, 680, 28, 0xffd83d, 12, 8)
        rex(c, -190, -14, .5, t, 1, .3)
        for i in range(4):
            k = ease((u-Q(3, 'vários')+.4-i*.22)/.25)
            if k > 0: carro(c, 200+(i % 2)*14, -14-i*78-(1-k)*500, .9, (0x3d8bff, 0xe2493f, 0x52c95a, 0xffd83d)[i])
        c.restore()
    letreiro(c, 'VÁRIAS TONELADAS', 360, 200, u-Q(3, 'várias')+.2, 72, 0xffffff)

def p_passo(c, t, u, d):
    ciclo = (u % .85)/.85
    desce = ease(ciclo/.4)
    bate = max(0, ciclo-.4)
    treme = math.sin(u*70)*22*math.exp(-bate*9) if ciclo > .4 else 0
    with cam(c, 1.15, 360, 850, treme*.6, treme):
        rua(c, t, abs(treme)*.6)
        y = mix(560, 1010, desce)
        def pele():
            oval(c, 470, y-330, 90, 260, P(ESCURO, .55))
            for k_ in range(18):
                r = random.Random(k_); c.drawCircle(r.uniform(260, 470), y-r.uniform(150, 560), r.uniform(8, 18), P(ESCURO, .6))
        pintar(c, liso([(120, -140), (600, -140), (566, y-330), (452, y-190), (470, y-96), (556, y-66), (580, y-8, 1), (520, y+6), (248, y+6, 1),
                        (236, y-60), (300, y-110), (290, y-200), (170, y-370)]), VERDE, 11, pele)
        for tx in (470, 520, 570): garra(c, tx, y-12, 1, 1.7)
        garra(c, 250, y-22, -1, 1.5)
        if ciclo > .4:
            for dx, dy in ((-190, 30), (-90, 90), (90, 90), (200, 30), (0, 120)):
                c.drawLine(400, 1012, 400+dx, 1012+dy, P(INK, stroke=9))
            for i in range(10):
                a = math.pi+i*math.pi/9; q = bate*520
                c.drawCircle(400+math.cos(a)*(120+q), 1000+math.sin(a)*q*.4, 30*(1-bate/.6), P(0xd9dcec, .8))
        guy(c, 140, 1085-(60*math.exp(-bate*7) if ciclo > .4 else 0), .85, t, mouth='o', eye=1.4, brow=.8, hl=(-100, -300), hr=(100, -300), sombra=False)
    letreiro(c, 'O CHÃO TREME!', 360, 220, u-Q(3, 'cada')+.3, 96, 0xffffff)

def p_corre(c, t, u, d):
    with cam(c, 1.05, 360, 800, math.sin(t*24)*7):
        rua(c, t, 7)
        rex(c, mix(-260, 190, ease(u/d*1.1)), 1100, .82, t*1.2, 1, .6+.4*math.sin(t*7), True)
        guy(c, mix(420, 580, ease(u/d)), 1085, .85, t, mouth='o', eye=1.45, brow=1.0, sweat=True, **correndo(t))
    letreiro(c, 'CORRE, ZÉ!', 360, 220, u-.1, 130, 0xff5a3d)

def p_velocidade(c, t, u, d):
    v = 40*ease((u-.2)/max(.6, Q(4, 'quarenta')-.2))
    with cam(c, 1.0+.08*ease(u/d), 360, 700):
        vgrad(c, -60, H+60, [0x101a4f, 0x2b4ab0], -60, W+120)
        cx, cy = 360, 720
        c.drawCircle(cx, cy, 270, P(0xf4fbff)); c.drawCircle(cx, cy, 270, P(INK, stroke=16))
        for i in range(11):
            a = math.pi*.8+i*math.pi*1.4/10
            c.drawLine(cx+math.cos(a)*220, cy+math.sin(a)*220, cx+math.cos(a)*252, cy+math.sin(a)*252, P(0xe2493f if i >= 8 else INK, stroke=10))
            text(c, str(i*5), cx+math.cos(a)*178, cy+math.sin(a)*178+14, 40, INK, 0xffffff, 3)
        a = math.pi*.8+v/50*math.pi*1.4+math.sin(t*30)*.02
        c.drawLine(cx, cy, cx+math.cos(a)*200, cy+math.sin(a)*200, P(INK, stroke=26)); c.drawLine(cx, cy, cx+math.cos(a)*200, cy+math.sin(a)*200, P(0xe2493f, stroke=14))
        c.drawCircle(cx, cy, 34, P(INK))
        text(c, f'{int(v)} km/h', cx, cy+228, 60, INK, 0xffffff, 6)
        rex(c, 130, 1185, .32, t, 1, .5, True)
    letreiro(c, 'QUÃO RÁPIDO?', 360, 200, u-.1, 96, 0xffffff)
    selo(c, 'OS CIENTISTAS AINDA DISCUTEM', 360, 350, u-.5, tam=36)

def p_rapido(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850, math.sin(t*22)*5):
        rua(c, t, 5)
        rex(c, mix(20, 250, ease(u/d)), 1100, .85, t, 1, .5+.5*math.sin(t*6), True)
        guy(c, 590, 1085, .85, t, mouth='o', eye=.7, brow=-.6, sweat=True, **correndo(t*.6, .6))
    letreiro(c, 'MAIS RÁPIDO', 360, 210, u-.1, 104, 0xffffff)
    letreiro(c, 'QUE VOCÊ', 360, 330, u-.5, 104)

def p_esconde(c, t, u, d):
    k = ease(u/.8)
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        rua(c, t)
        caixa(c, 330, 560, 390, 400, 0xd9995a, 10, 10)
        caixa(c, 330, 560, 390, 80, 0xe2493f, 10, 8); text(c, 'PADARIA', 525, 618, 52, 0xffffff, INK, 8)
        caixa(c, 390, 720, 130, 240, 0x2a1a20, 10, 9)
        caixa(c, 550, 720, 130, 120, 0xbfefff, 10, 8)
        x = mix(120, 455, k)
        if k < 1: guy(c, x, 1000, .62, t, mouth='o', eye=1.3, sweat=True, **correndo(t))
        else: guy(c, 455, 958, .55, t, mouth='smile', eye=1.1, hr=(110, -320+math.sin(t*12)*20))
        chega = ease((u-.9)/.7)
        bate = max(0, u-1.6)
        rex(c, mix(-420, 40, chega)-math.sin(min(1, bate*4)*math.pi)*30, 1120, .82, t, 1, .7+.3*math.sin(t*6), chega < 1)
        if bate > 0 and bate < .5: text(c, 'TOC!', 330, 600, 80, AMARELO, INK, 11)
    letreiro(c, 'ENTRA LOGO!', 360, 210, u-.2, 100, 0xffffff)
    selo(c, 'ONDE ELE NÃO PASSA', 360, 340, u-Q(5, 'onde')+.2, tam=46)

def p_braquio(c, t, u, d):
    with cam(c, 1.3-.3*ease(u/d), 420, 600):
        parque(c, t)
        braquio(c, 270, 1050, .95, t, ease((u-Q(6, 'comendo')+.2)/.3))
        guy(c, 640, 1085, .55, t, mouth='o', eye=1.3, look=(-1, -1))
    letreiro(c, 'PESCOÇÃO', 360, 190, u-Q(6, 'pescoço')+.3, 112, 0xffffff)
    selo(c, 'COMENDO O TOPO DAS ÁRVORES', 360, 320, u-Q(6, 'folhas')+.2, tam=36)

def p_pisa(c, t, u, d):
    pode = Q(6, 'pisar')-.1
    desce = ease((u-pode)/.35)
    pulo = ease((u-pode)/.3)
    bate = max(0, u-pode-.35)
    treme = math.sin(u*60)*18*math.exp(-bate*8) if u > pode+.35 else 0
    with cam(c, 1.2, 360, 880, 0, treme):
        parque(c, t)
        y = mix(560+math.sin(t*3)*20, 1070, desce)
        oval(c, 300, 1085, 90+desce*70, 26, P(INK, .3))
        def pele():
            oval(c, 420, y-330, 70, 420, P(0x4f7ea8, .5))
            for k_ in range(26):
                r = random.Random(k_+9); c.drawCircle(r.uniform(160, 440), y-r.uniform(130, 640), r.uniform(9, 24), P(0x4f7ea8, .55))
            for k_ in range(3): quad(c, (190, y-250+k_*40), (300, y-212+k_*40), (410, y-252+k_*40), P(0x4f7ea8, stroke=10))
        pintar(c, liso([(20, y-920, 1), (560, y-920, 1), (488, y-640), (420, y-440), (452, y-330), (412, y-200), (418, y-90), (462, y-26),
                        (452, y+8, 1), (148, y+8, 1), (138, y-26), (182, y-90), (188, y-200), (146, y-340), (178, y-460), (100, y-650)]), 0x72a8d6, 11, pele)
        for i in range(3):
            pintar(c, liso([(170+i*98, y+8, 1), (178+i*98, y-48), (210+i*98, y-68), (244+i*98, y-48), (250+i*98, y+8, 1)]), 0xfff1cf, 7)
        guy(c, mix(300, 560, pulo), 1085-math.sin(pulo*math.pi)*200, .8, t, mouth='happy' if u < pode else 'o', eye=1.3, hl=(-110, -330) if pulo > 0 else None, hr=(110, -330) if pulo > 0 else (90, -180))
    if u < pode: letreiro(c, 'SÓ COME PLANTAS', 360, 210, u-Q(6, 'plantas')+.4, 80, 0x52e07a)
    else: letreiro(c, 'OLHA O PÉ!', 360, 210, u-pode, 124, 0xff5a3d)

def p_filme(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 750):
        rect(c, -60, -60, W+120, H+120, P(0x140c14))
        caixa(c, 60, 420, 600, 560, 0x2a2440, 20, 12)
        for i in range(9):
            for y in (388, 1000): caixa(c, 68+i*66, y, 36, 22, 0xfff6d0, 4, 0)
        glow(c, 360, 640, 420, 0x9fb8ff, .25)
        raptor(c, 330, 960, 2.0, t, False)
    letreiro(c, 'NO FILME', 360, 200, u-.2, 110, 0xffffff)
    selo(c, 'ENORME E SEM PENAS', 360, 320, u-Q(7, 'bem')+.3, tam=44)

def p_peru(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        vgrad(c, -60, H+60, [0x9fdcff, 0xfff0c8], -60, W+120)
        rect(c, -60, 940, W+120, H, P(0xf2cf8b)); c.drawLine(-60, 940, W+60, 940, P(INK, stroke=8))
        raptor(c, mix(-200, 230, ease(u/.6)), 1010, 1.15, t, True)
        k = pop((u-Q(7, 'peru')+.3)/.35)
        if k > 0: galinha(c, 560, 1010, 1.15*k, t, True)
    letreiro(c, 'NA VIDA REAL', 360, 200, u, 100, 0xffffff)
    letreiro(c, 'TAMANHO DE PERU', 360, 320, u-Q(7, 'peru')+.3, 74)
    selo(c, 'E CHEIO DE PENAS', 360, 450, u-Q(7, 'penas')+.3, 0x1d9e5a, 0xffffff, 50)

def passaro(c, x, y, s, t, cor):
    c.save(); c.translate(x, y); c.scale(s, s)
    a = math.sin(t*11+x*.05)*46
    forma(c, [(-10, 0), (-76, -a), (-30, 18)], cor, 6); forma(c, [(10, 0), (76, -a), (30, 18)], cor, 6)
    oval(c, 0, 8, 34, 24, P(cor)); oval(c, 0, 8, 34, 24, P(INK, stroke=6))
    forma(c, [(28, 0), (52, 6), (28, 14)], 0xffa52e, 5); c.drawCircle(14, 0, 5, P(INK))
    c.restore()

def p_aves(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 700):
        parque(c, t)
        for i, (x, y, s, cor) in enumerate(((150, 520, 1.3, 0x3d8bff), (460, 620, 1.0, 0xe2493f), (300, 760, .8, 0xffd83d), (600, 450, .7, 0x52c95a), (90, 700, .6, 0xc08bff))):
            passaro(c, (x+t*70*(1+i*.2)) % 900-90, y+math.sin(t*2+i)*24, s, t, cor)
        guy(c, 360, 1085, .9, t, mouth='happy', look=(math.sin(t*1.5), -1), hr=(130, -330))
    letreiro(c, 'ALGUNS NUNCA', 360, 190, u-Q(8, 'alguns')+.3, 90, 0xffffff)
    letreiro(c, 'FORAM EMBORA', 360, 310, u-Q(8, 'nunca')+.2, 90)

def p_galinha(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 750):
        vgrad(c, -60, H+60, [0x1d6f55, 0x52c98a], -60, W+120)
        rex(c, 200+(1-ease(u/.6))*-500, 820, .55, t, 1, .3)
        k = pop((u-.3)/.4)
        if k > 0: galinha(c, 450, 1060, 1.5*k, t)
        z = ease((u-.7)/.5)
        if z > 0:
            for p_ in (P(INK, stroke=30), P(AMARELO, stroke=16)):
                quad(c, (420, 560), (640, 640), (560, mix(640, 800, z)), p_)
            if z >= 1: forma(c, [(530, 790), (556, 850), (596, 796)], AMARELO, 6)
    letreiro(c, 'ATÉ A GALINHA!', 360, 190, u, 94, 0xffffff)
    selo(c, 'PARENTE DOS DINOSSAUROS', 360, 320, u-Q(8, 'descendentes')+.3, tam=42)

def p_sumiram(c, t, u, d):
    n = int(66*ease((u-.2)/max(.8, Q(9, 'milhões')-.2)))
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        vgrad(c, -60, H+60, [0x2a1040, 0xa04a3a, 0xffa552], -60, W+120)
        rect(c, -60, 960, W+120, H, P(0x3a2030))
        rex(c, 400-u*14, 1040, .85, t, -1, .2)
        for i in range(40):
            r = random.Random(i); x, y = r.uniform(0, W), (r.uniform(0, H)+t*r.uniform(30, 90)) % H
            c.drawCircle(x, y, r.uniform(2, 6), P(0xffd9a0, .6))
    text(c, f'{n}', 360, 330, 220, AMARELO, INK, 18)
    letreiro(c, 'MILHÕES DE ANOS', 360, 440, u-Q(9, 'milhões')+.3, 74, 0xffffff)

def p_linha(c, t, u, d):
    k = ease((u-.2)/1.4)
    with cam(c, 1.0+.06*ease(u/d), 360, 750):
        vgrad(c, -60, H+60, [0x101a4f, 0x3a2a7a], -60, W+120)
        for x, y, r, f in ESTRELAS[:80]: c.drawCircle(x, y, r, P(0xffffff, .3+.5*abs(math.sin(t*2+f))))
        for p_ in (P(INK, stroke=30), P(0xffffff, stroke=16)): c.drawLine(70, 760, mix(70, 650, k), 760, p_)
        c.drawCircle(110, 760, 30, P(0x52e07a)); c.drawCircle(110, 760, 30, P(INK, stroke=8))
        rex(c, 190, 700, .36, t, 1, .3)
        text(c, 'DINOSSAUROS', 180, 850, 40, 0x52e07a, INK, 8)
        if k > .95:
            c.drawCircle(630, 760, 30, P(AMARELO)); c.drawCircle(630, 760, 30, P(INK, stroke=8))
            guy(c, 600, 710, .55, t, mouth='happy', hr=(120, -330+math.sin(t*10)*20), sombra=False)
            text(c, 'VOCÊ', 610, 850, 46, AMARELO, INK, 8)
    letreiro(c, 'NUNCA SE VIRAM', 360, 220, u-Q(9, 'ninguém')+.3, 82, 0xffffff)

def p_japensou(c, t, u, d):
    abre = ease((u-Q(10, 'tiranossauro')+.4)/.4)
    with cam(c, 1.0+.3*ease(u/d), 360, 640, math.sin(u*40)*12*math.exp(-max(0, u-Q(10, 'janela'))*4)*(u > Q(10, 'janela'))):
        quarto_dia(c, t, abre, True)
        guy(c, 190, 1085, .95, t, mouth='o' if abre > .5 else 'smile', eye=1.0+.5*abre, brow=abre*.9, look=(1, -1) if abre > .5 else (0, 0), sweat=abre > .8)
    letreiro(c, 'JÁ PENSOU?', 360, 230, u+.1, 124)

def p_conta(c, t, u, d):
    segue = Q(10, 'segue')
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        parque(c, t)
        braquio(c, 170, 1010, .55, t, 1)
        raptor(c, 590, 1090, .8, t, True, -1)
        guy(c, 370, 1085-abs(math.sin(u*5))*30, 1.05, t, mouth='happy', hr=(110, -320+math.sin(t*9)*22), hl=(-130, -190))
    letreiro(c, 'ONDE VOCÊ', 360, 170, u, 96, 0xffffff)
    letreiro(c, 'SE ESCONDERIA?', 360, 285, u-.3, 84)
    selo(c, 'COMENTA AÍ', 360, 410, u-.7, 0x1d9e5a, 0xffffff, 56)
    botao_segue(c, 360, 520, u-segue+.2)

def A(n, p=None, k=0): return (W_(n, p, k) if p else L(n))-.12
PLANOS = [(0.0, p_janela), (A(1, 'deu'), p_olho), (A(1, 'Os'), p_voltaram),
          (A(2), p_rex), (A(2, 'que'), p_onibus),
          (A(3), p_peso), (A(3, 'então'), p_passo),
          (A(4), p_corre), (A(4, 'mas'), p_velocidade),
          (A(5), p_rapido), (A(5, 'então'), p_esconde),
          (A(6), p_braquio), (A(6, 'Esse'), p_pisa),
          (A(7), p_filme), (A(7, 'tinha'), p_peru),
          (A(8), p_aves), (A(8, 'até'), p_galinha),
          (A(9), p_sumiram), (A(9, 'muito'), p_linha),
          (A(10), p_japensou), (A(10, 'Me'), p_conta)]

# os tempos das falas passam a contar a partir do início de cada plano
INICIO = 0.0
def Q(n, p, k=0): return W_(n, p, k)-INICIO
def _plano(a, fn):
    def f(c, t, u, d):
        global INICIO
        INICIO = a; fn(c, t, u, d)
    return f
SCENES = [(a, _plano(a, fn)) for a, fn in PLANOS]

def CAPA(c):
    rua(c, .5)
    rex(c, 330, 1090, 1.15, .4, 1, .9)
    guy(c, 610, 1180, .75, .4, mouth='o', eye=1.5, brow=1.0, hl=(-100, -300), hr=(100, -300))
    letreiro(c, 'DINOSSAUROS', 360, 200, 1.0, 104, 0xffffff)
    letreiro(c, 'VOLTARAM!', 360, 350, 1.0, 120, 0xff5a3d)

def SONS():
    return [('baque', W_(1, 'deu')), ('baque', W_(1, 'Os')), ('pop', W_(2, 'rex')), (660, W_(2, 'doze')), ('pop', W_(2, 'ônibus')),
            (330, W_(3, 'várias')), ('baque', W_(3, 'então')), ('baque', W_(3, 'chão')), ('pop', W_(4, 'correndo')), (784, W_(4, 'quarenta')),
            (523, W_(5, 'mais')), ('pop', W_(5, 'entrar')), ('baque', W_(5, 'passe')), (440, W_(6, 'pescoço')), ('baque', W_(6, 'pisar')),
            (660, W_(7, 'velocirraptor')), ('pop', W_(7, 'peru')), (880, W_(7, 'penas')), (784, W_(8, 'aves')), ('pop', W_(8, 'galinha')),
            (330, W_(9, 'milhões')), ('pop', W_(9, 'humano')), ('baque', W_(10, 'janela')), (660, W_(10, 'conta'))] + final()
