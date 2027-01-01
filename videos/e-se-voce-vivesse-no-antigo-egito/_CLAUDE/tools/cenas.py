carrega(AQUI/'kit.py')
SAIDA = 'e-se-voce-vivesse-no-antigo-egito_v01.mp4'

AREIA = 0xf2cf8b

def deserto(c, t, sol_=True):
    vgrad(c, -60, H+60, [0x3fa9ff, 0x9fdcff, 0xffe2a8], -60, W+120)
    if sol_: glow(c, 600, 480, 200, 0xfff3a0, .8); c.drawCircle(600, 480, 56, P(0xffe14d)); c.drawCircle(600, 480, 56, P(INK, stroke=5))
    p = skia.Path(); p.moveTo(-60, 900); p.quadTo(180, 800, 420, 900); p.quadTo(600, 970, 800, 860); p.lineTo(800, H+60); p.lineTo(-60, H+60); p.close()
    c.drawPath(p, P(0xe8b86a)); c.drawPath(p, P(INK, stroke=7))
    chao(c, 960, AREIA)

def piramide(c, cx, base, larg, alt, k=1.0):
    k = clamp(k)
    topo = base-alt
    if k < 1:
        y = base-alt*k; meia = larg/2*(1-k)
        forma(c, [(cx-larg/2, base), (cx-meia, y), (cx+meia, y), (cx+larg/2, base)], 0xe8b45a, 9)
    else:
        forma(c, [(cx-larg/2, base), (cx, topo), (cx+larg/2, base)], 0xe8b45a, 9)
        forma(c, [(cx, topo), (cx+larg/2, base), (cx+larg*.14, base)], 0xc9903f, 6)
    n = 9
    for i in range(1, int(n*k)+1):
        y = base-alt*i/n; meia = larg/2*(1-i/n)
        c.drawLine(cx-meia, y, cx+meia, y, P(0x8a5a2c, stroke=4))

def egipcio(c, x, y, s, t, **kw):
    """o Zé com lenço de faixas no lugar do chapéu"""
    face = dict(kw); face['hat'] = False
    guy(c, x, y, s, t, **face)
    hx, hy = x, y-s*(318-face.get('crouch', 0))
    c.save(); c.translate(hx+s*face.get('lean', 0)*1.1, hy); c.scale(s, s)
    for lado in (-1, 1):
        forma(c, [(lado*40, -50), (lado*86, -10), (lado*92, 92), (lado*54, 86), (lado*56, 0)], 0x3d8bff, 6)
        for i in range(3): c.drawLine(lado*58, 12+i*26, lado*88, 14+i*26, P(0xffd83d, stroke=9))
    p = skia.Path(); p.moveTo(-66, -26); p.cubicTo(-64, -108, 64, -108, 66, -26); p.close(); blob(c, p, 0x3d8bff)
    for dx in (-30, 0, 30): c.drawLine(dx*.7, -88, dx*1.3, -30, P(0xffd83d, stroke=10))
    rect(c, -62, -38, 124, 14, P(0xffd83d), 5); c.drawCircle(0, -32, 10, P(0xe2493f))
    c.restore()

def carregador(c, i, *a, **kw):
    """o Zé e dois colegas, cada um com roupa de uma cor"""
    global SHIRT, SCARF
    antes = SHIRT, SCARF
    SHIRT, SCARF = (antes, (0x3d8bff, 0x35b56a), (0xe06a4a, 0x7a4fd0))[i]
    try: egipcio(c, *a, **kw)
    finally: SHIRT, SCARF = antes

def gato_egito(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    cor = 0x2a2230
    for p_ in (P(INK, stroke=40), P(cor, stroke=28)): quad(c, (70, -30), (170, -40+math.sin(t*3)*20), (130, -150), p_)
    forma(c, [(-90, 0), (-60, -190), (0, -230), (60, -190), (90, 0)], cor, 9)
    c.drawCircle(0, -270, 76, P(cor)); c.drawCircle(0, -270, 76, P(INK, stroke=8))
    for lado in (-1, 1): forma(c, [(lado*70, -300), (lado*76, -400), (lado*20, -340)], cor, 8); c.drawCircle(lado*88, -250, 16, P(0, 0)); c.drawCircle(lado*30, -280, 18, P(0xd8ff5a)); oval(c, lado*30, -280, 6, 15, P(INK))
    forma(c, [(-12, -250), (12, -250), (0, -236)], 0xff7a9a, 4)
    rect(c, -62, -205, 124, 30, P(0xffd83d), 8); rect(c, -62, -205, 124, 30, P(INK, stroke=6), 8); c.drawCircle(0, -172, 20, P(0x3d8bff)); c.drawCircle(0, -172, 20, P(INK, stroke=5))
    c.restore()

def maquina(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(3): oval(c, 0, -200, 190+i*30+math.sin(t*14+i)*10, 230+i*30, P(0x8affd0, .6-i*.16, stroke=12))
    caixa(c, -130, -360, 260, 360, 0x8a93b8, 60, 10); caixa(c, -90, -320, 180, 220, 0xbfefff, 40, 8)
    c.drawLine(0, -360, 0, -420, P(INK, stroke=14)); c.drawCircle(0, -430, 24, P(0xe2493f if int(t*6) % 2 else 0xffd83d))
    for dx in (-60, 0, 60): c.drawCircle(dx, -50, 18, P((0xe2493f, 0x52e07a, 0xffd83d)[(dx//60)+1]))
    c.restore()

def pao(c, x, y, s):
    oval(c, x, y, 90*s, 52*s, P(0xc9813f)); oval(c, x, y, 90*s, 52*s, P(INK, stroke=8))
    for dx in (-36, 0, 36): c.drawLine(x+(dx-10)*s, y-20*s, x+(dx+10)*s, y-4*s, P(0xffd27a, stroke=10*s))

def jarro(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-40, -190); p.lineTo(40, -190); p.quadTo(30, -150, 80, -110); p.quadTo(100, -20, 40, 0); p.lineTo(-40, 0); p.quadTo(-100, -20, -80, -110); p.quadTo(-30, -150, -40, -190)
    c.drawPath(p, P(0xb8622f)); c.drawPath(p, P(INK, stroke=9))
    oval(c, 0, -190, 48, 18, P(0xfff0c8)); oval(c, 0, -190, 48, 18, P(INK, stroke=7))
    for dx in (-24, 8, 30): c.drawCircle(dx, -204, 16, P(0xfff6d0))
    c.restore()

def pedra(c, x, y, w, h):
    caixa(c, x-w/2, y-h, w, h, 0xd9ad6a, 16, 10)
    for dx, dy in ((-.3, .3), (.2, .6), (.35, .25)): oval(c, x+dx*w, y-h*dy, 16, 9, P(0xc08a4a))

def andar(u, v=11):
    a, b = passo(u*v), passo(u*v+math.pi)
    return dict(walk=True, fl=(-36+a[0], a[1]), fr=(36+b[0], b[1]))

# ---------------------------------------------------------------- planos
def p_maquina(c, t, u, d):
    chega = ease((u-1.0)/.4)
    with cam(c, 1.2-.2*ease(u/1.0), 360, 750, math.sin(u*55)*14*math.exp(-max(0, u-1.3)*5)*(u > 1.3)):
        if u < 1.3:
            raios(c, t*8, 0x2b1060, 0x6a4fd0, 360, 800)
            c.save(); c.translate(360, 900); c.rotate(math.sin(t*9)*8); maquina(c, 0, 0, 1.0, t); c.restore()
            guy(c, 360, 840, .5, t, mouth='o', eye=1.4, legs=False, sombra=False)
        else:
            deserto(c, t)
            piramide(c, 520, 940, 420, 380, .6)
            maquina(c, 120, 1090, .75, t)
            guy(c, mix(150, 400, ease((u-1.3)/1.6)), 1085, .85, t, mouth='o', eye=1.4, look=(1, -1))
    letreiro(c, 'VOLTA NO TEMPO', 360, 190, u+.15, 92, BRANCO)
    selo(c, 'EGITO ANTIGO', 360, 310, u-Q(1, 'egito')+.2, tam=60)

def p_piramides(c, t, u, d):
    with cam(c, 1.2-.2*ease(u/d), 360, 800):
        deserto(c, t)
        piramide(c, 250, 960, 500, 440, .35+.45*ease(u/d))
        piramide(c, 610, 940, 260, 230)
        for i in range(3):
            x = (u*50+i*130) % 390
            carregador(c, i, x+210, 1050, .58, t+i, mouth='grit', lean=26, **andar(u+i))
        pedra(c, 120+u*50, 1050, 140, 105)
    letreiro(c, 'AS PIRÂMIDES', 360, 210, u-Q(1, 'pirâmides')+.5, 96)
    selo(c, 'AINDA EM OBRA', 360, 330, u-.3, tam=50)

def predio_regua(c, x, base, alt):
    caixa(c, x-60, base-alt, 120, alt, 0x8d7be0, 8, 9)
    for j in range(int(alt/40)):
        for i in range(3): caixa(c, x-46+i*34, base-alt+14+j*40, 22, 24, 0xfff6d0, 4, 3)

def p_altura(c, t, u, d):
    with cam(c, 1.0+.04*ease(u/d), 360, 750):
        deserto(c, t, False)
        piramide(c, 250, 1060, 460, 620)
        k = ease((u-Q(2, 'altura')+.4)/.8)
        if k > 0: predio_regua(c, 590, 1060, 620*k)
        regua_v(c, 46, 1060, 440, (u-Q(2, 'cento')+.3)/.7, '', 46)
    letreiro(c, '146 METROS', 360, 200, u-Q(2, 'cento')+.2, 112, BRANCO)
    selo(c, 'QUASE 50 ANDARES', 360, 320, u-Q(2, 'cinquenta')+.3, tam=50)

def p_recorde(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        raios(c, t, 0xd9952a, 0xffd27a, 360, 800)
        chao(c, 1060, AREIA)
        piramide(c, 360, 1060, 520, 470)
        k = pop((u-.4)/.4)
        if k > 0:
            c.save(); c.translate(360, 560); c.scale(k, k)
            forma(c, [(-90, 20), (-100, -100), (-44, -44), (0, -130), (44, -44), (100, -100), (90, 20)], 0xffd83d, 9)
            c.restore()
    letreiro(c, 'A MAIS ALTA', 360, 200, u-.1, 112, BRANCO)
    selo(c, 'POR QUASE 4 MIL ANOS', 360, 320, u-Q(3, 'quatro')+.3, tam=48)

def p_paga(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        deserto(c, t)
        piramide(c, 560, 940, 300, 270, .8)
        egipcio(c, 360, 1085, 1.1, t, mouth='happy', hl=(-130, -280), hr=(130, -280))
        caixa(c, 60, 940, 600, 40, 0x8a5a3c, 8, 8); caixa(c, 90, 980, 30, 110, 0x8a5a3c, 6, 7); caixa(c, 600, 980, 30, 110, 0x8a5a3c, 6, 7)
        for i, x in enumerate((130, 230)):
            k = pop((u-Q(4, 'pão')+.3-i*.15)/.3)
            if k > 0: pao(c, x, 910, k)
        for i, x in enumerate((500, 600)):
            k = pop((u-Q(4, 'cerveja')+.3-i*.15)/.3)
            if k > 0: jarro(c, x, 940, .8*k)
    letreiro(c, 'SALÁRIO:', 360, 200, u-.1, 112, BRANCO)
    selo(c, 'PÃO E CERVEJA', 360, 320, u-Q(4, 'comida')+.2, tam=60)

def p_olhos(c, t, u, d):
    k = ease((u-Q(5, 'pintavam')+.2)/.5)
    with cam(c, 1.0+.1*ease(u/d), 360, 700):
        raios(c, t, 0x2b4ab0, 0x7fd0ff, 360, 700)
        c.save(); c.translate(360, 760); c.scale(3.1, 3.1); head(c, 0, 0, t, mouth='smile', hat=False)
        if k > 0:
            for lado in (-1, 1):
                p = skia.Path(); p.moveTo(lado*8, -4); p.quadTo(lado*24, -22, lado*38, -8); p.lineTo(lado*(38+22*k), -14)
                c.drawPath(p, P(INK, stroke=6))
                quad(c, (lado*10, 8), (lado*24, 14), (lado*40, 0), P(INK, stroke=4))
        c.restore()
    letreiro(c, 'OLHOS PINTADOS', 360, 210, u-Q(5, 'olhos')+.4, 92, BRANCO)
    selo(c, 'HOMENS E MULHERES', 360, 330, u-Q(5, 'homens')+.2, tam=48)

def p_gatos(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        deserto(c, t)
        for x in (60, 660): caixa(c, x-34, 520, 68, 450, 0xd9ad6a, 12, 9); caixa(c, x-52, 490, 104, 50, 0xe8c07a, 14, 8)
        caixa(c, 210, 920, 300, 130, 0xe2493f, 30, 9)
        gato_egito(c, 360, 930, 1.1, t)
        for i in range(2):
            k = (t*.35+i*.5) % 1
            x = mix(400, 800, k) if i else mix(320, -80, k)
            oval(c, x, 1100, 30, 18, P(0x8a93b8)); oval(c, x, 1100, 30, 18, P(INK, stroke=5))
        egipcio(c, 110, 1150, .55, t, mouth='happy', hr=(140, -300+math.sin(t*5)*16))
    letreiro(c, 'GATOS: AMADOS', 360, 200, u-Q(6, 'queridos')+.4, 92, BRANCO)
    selo(c, 'MATAR UM GATO ERA CRIME', 360, 320, u-Q(6, 'crime')+.4, 0xe2493f, BRANCO, 42)

def hiero(c, i, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    k = P(INK, stroke=9)
    if i == 0: oval(c, 0, 0, 34, 18, P(0xffffff)); oval(c, 0, 0, 34, 18, k); c.drawCircle(0, 0, 9, P(INK))
    elif i == 1: forma(c, [(-30, 20), (-10, -20), (6, -30), (14, -16), (34, 4), (8, 6), (14, 26)], 0x3d8bff, 6)
    elif i == 2:
        p = skia.Path(); p.moveTo(-36, 0)
        for j in range(6): p.lineTo(-36+j*14+7, -12 if j % 2 else 12)
        c.drawPath(p, k)
    elif i == 3: c.drawCircle(0, -18, 14, k); c.drawLine(0, -4, 0, 34, k); c.drawLine(-20, 8, 20, 8, k)
    elif i == 4: c.drawCircle(0, 0, 22, P(0xffd83d)); c.drawCircle(0, 0, 22, k)
    else: forma(c, [(-26, 30), (0, -32), (26, 30)], 0xe2493f, 6)
    c.restore()

def p_hiero(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        raios(c, t, 0x8a5a2c, 0xd9ad6a, 360, 750)
        caixa(c, 60, 430, 600, 560, 0xf2e2b0, 30, 12)
        for j in range(4):
            for i in range(5):
                n = i+j*5
                k = pop((u-.2-n*.09)/.25)
                if k > 0: hiero(c, (i+j*2) % 6, 140+i*110, 520+j*125, k*1.1)
        egipcio(c, 110, 1140, .6, t, mouth='flat', eye=1.2, look=(1, -1), hr=(100, -300))
    letreiro(c, 'HIERÓGLIFOS', 360, 210, u-Q(7, 'hieróglifos')+.5, 108, BRANCO)
    selo(c, 'ANOS PRA APRENDER', 360, 320, u-Q(7, 'anos')+.3, tam=50)

def p_estranha(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 750):
        raios(c, t, 0x2b1060, 0x6a4fd0, 360, 750)
        chao(c, 1060, AREIA)
        egipcio(c, 360, 1060, 1.25, t, mouth='o', eye=1.5, brow=.9, hr=(70, -290))
        for i in range(3): text(c, '?', 150+i*210, 560+math.sin(t*4+i*2)*24, 130, AMARELO, INK, 14)
    letreiro(c, 'A PARTE MAIS', 360, 210, u-.1, 100, BRANCO)
    letreiro(c, 'ESTRANHA', 360, 330, u-.4, 120)

def p_tempo(c, t, u, d):
    k = ease((u-Q(8, 'perto')+.3)/1.0)
    with cam(c, 1.0+.04*ease(u/d), 360, 750):
        vgrad(c, -60, H+60, [0x101a4f, 0x3a2a7a], -60, W+120)
        for x, y, r, f in ESTRELAS[:80]: c.drawCircle(x, y, r, P(0xffffff, .3+.5*abs(math.sin(t*2+f))))
        xs = (90, 390, 640)
        c.drawLine(xs[0], 780, xs[2], 780, P(INK, stroke=30)); c.drawLine(xs[0], 780, xs[2], 780, P(0xffffff, stroke=16))
        for x, cor in zip(xs, (0xe8b45a, 0xff6fb5, 0x8affd0)): c.drawCircle(x, 780, 28, P(cor)); c.drawCircle(x, 780, 28, P(INK, stroke=8))
        piramide(c, 100, 720, 170, 150)
        kc = pop((u-Q(8, 'cleópatra')+.3)/.35)
        if kc > 0:
            c.save(); c.translate(390, 660); c.scale(kc, kc); head(c, 0, 0, t, mouth='smile', hat=False)
            forma(c, [(-70, 40), (-64, -50), (0, -80), (64, -50), (70, 40), (48, 44), (44, -36), (-44, -36), (-48, 44)], 0x1a1420, 5); rect(c, -56, -52, 112, 14, P(0xffd83d), 5)
            c.restore()
        kl = pop((u-Q(8, 'lua')+.3)/.35)
        if kl > 0:
            c.save(); c.translate(630, 660); c.scale(kl, kl)
            c.drawCircle(0, 0, 66, P(0xd9dcec)); c.drawCircle(0, 0, 66, P(INK, stroke=8)); c.drawCircle(-20, -14, 14, P(0xb4b8cf)); c.drawCircle(22, 20, 18, P(0xb4b8cf))
            c.drawLine(10, -60, 10, -130, P(INK, stroke=8)); forma(c, [(10, -130), (60, -114), (10, -98)], 0xe2493f, 5)
            c.restore()
        if k > 0:
            for a, b, y, txt, cor in ((xs[0], xs[1], 880, '2.500 anos', 0xff6fb5), (xs[1], xs[2], 880, '2.000', 0x8affd0)):
                for p_ in (P(INK, stroke=20), P(cor, stroke=10)):
                    c.drawLine(a+8, y, mix(a, b, k)-8, y, p_); c.drawLine(a+8, y-20, a+8, y+20, p_)
                text(c, txt, (a+b)/2, 950, 46, cor, INK, 9, k)
    letreiro(c, 'CLEÓPATRA', 360, 200, u-Q(8, 'cleópatra')+.3, 112, BRANCO)
    selo(c, 'MAIS PERTO DA LUA', 360, 320, u-Q(8, 'lua')+.2, tam=52)

def p_japensou(c, t, u, d):
    puxa = math.sin(t*3)*18
    with cam(c, 1.0+.12*ease(u/d), 360, 850, math.sin(t*30)*4):
        deserto(c, t)
        glow(c, 600, 480, 420, 0xff9d3d, .5)
        pedra(c, 150+puxa, 1090, 260, 220)
        egipcio(c, 500+puxa, 1090, .95, t, mouth='grit', eye=.6, brow=.9, lean=60, crouch=20, sweat=True, hl=(-110, -200), hr=(-60, -190))
        quad(c, (270+puxa, 990), (360+puxa, 1010), (452+puxa, 910), P(0x8a5a2c, stroke=14))
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
    selo(c, 'MAIS PESADO QUE UM CARRO', 360, 330, u-Q(9, 'pesado')+.2, tam=42)

def p_conta(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        deserto(c, t)
        piramide(c, 560, 950, 320, 300)
        gato_egito(c, 590, 1100, .55, t)
        egipcio(c, 280, 1085-abs(math.sin(u*5))*30, 1.0, t, mouth='happy', hr=(120, -320+math.sin(t*9)*22), hl=(-130, -190))
    fim_perguntas(c, t, u, 'VOCÊ', 'TOPARIA?', 9)

PLANOS = [(0.0, p_maquina), (A(1, 'bem'), p_piramides),
          (A(2), p_altura),
          (A(3), p_recorde),
          (A(4), p_paga),
          (A(5), p_olhos),
          (A(6), p_gatos),
          (A(7), p_hiero),
          (A(8), p_estranha), (A(8, 'a', 1), p_tempo),
          (A(9), p_japensou), (A(9, 'Me'), p_conta)]
SCENES = montar(PLANOS)

def CAPA(c):
    deserto(c, .5)
    piramide(c, 480, 960, 560, 520)
    gato_egito(c, 590, 1180, .75, .4)
    egipcio(c, 230, 1180, 1.05, .4, mouth='o', eye=1.5, brow=.9, hl=(-130, -300), hr=(130, -300))
    letreiro(c, 'VIVER NO', 360, 180, 1.0, 130, BRANCO)
    letreiro(c, 'EGITO ANTIGO', 360, 320, 1.0, 110)

def SONS():
    return [('baque', 1.3), ('pop', W_(1, 'egito')), (330, W_(1, 'pirâmides')), (660, W_(2, 'cento')), ('pop', W_(2, 'cinquenta')), (880, W_(3, 'quatro')),
            ('pop', W_(4, 'pão')), ('pop', W_(4, 'cerveja')), (523, W_(5, 'pintavam')), (392, W_(6, 'queridos')), ('baque', W_(6, 'crime')),
            (784, W_(7, 'hieróglifos')), ('baque', W_(8, 'estranha')), ('pop', W_(8, 'cleópatra')), ('pop', W_(8, 'lua')), ('baque', W_(9, 'pesado')), (660, W_(9, 'conta'))] + final()
