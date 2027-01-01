carrega(AQUI/'kit.py')
SAIDA = 'quanto-o-seu-coracao-trabalha-em-um-dia_v01.mp4'

def operario(c, x, y, s, t, **kw):
    """coração com capacete, braços e pernas"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for lado in (-1, 1):
        for p_ in (P(INK, stroke=30), P(0xc0392f, stroke=16)):
            c.drawLine(lado*40, 60, lado*60, 160, p_); c.drawLine(lado*90, -20, lado*180, 10+lado*math.sin(t*8)*50, p_)
        oval(c, lado*72, 166, 34, 16, P(0x4a2f1c)); c.drawCircle(lado*184, 10+lado*math.sin(t*8)*50, 22, P(SKIN)); c.drawCircle(lado*184, 10+lado*math.sin(t*8)*50, 22, P(INK, stroke=5))
    c.restore()
    coracao(c, x, y, s*1.1, t)
    c.save(); c.translate(x, y-s*108); c.scale(s, s)
    p = skia.Path(); p.moveTo(-90, 10); p.cubicTo(-80, -90, 80, -90, 90, 10); p.close()
    c.drawPath(p, P(0xffd83d)); c.drawPath(p, P(INK, stroke=8)); caixa(c, -110, 4, 220, 22, 0xffd83d, 10, 6)
    c.restore()

def punho(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    caixa(c, -60, 90, 120, 260, SKIN, 40, 9)
    caixa(c, -110, -90, 220, 200, SKIN, 70, 10)
    for i in range(4): caixa(c, -104+i*52, -100, 52, 96, SKIN, 26, 8)
    caixa(c, -120, 20, 150, 56, SKIN, 28, 8)
    c.restore()

def bebe(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, 0, 0, 230, 260, P(0xffb8a0)); oval(c, 0, 0, 230, 260, P(INK, stroke=10))
    oval(c, 10, 40, 100, 120, P(SKIN)); oval(c, 10, 40, 100, 120, P(INK, stroke=8))
    c.drawCircle(-20, -90, 92, P(SKIN)); c.drawCircle(-20, -90, 92, P(INK, stroke=8))
    for dx in (-54, -4): quad(c, (dx-16, -96), (dx, -82), (dx+16, -96), P(INK, stroke=7))
    quad(c, (-48, -52), (-30, -40), (-12, -52), P(INK, stroke=6))
    coracao(c, 14, 30, .28, t, True, False)
    c.restore()

def caixa_dagua(c, x, y, s, nivel):
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -96, -150*nivel, 192, 150*nivel, P(0xe2493f))
    p = skia.Path(); p.moveTo(-90, -160); p.lineTo(-108, 0); p.lineTo(108, 0); p.lineTo(90, -160)
    c.drawPath(p, P(0xffffff, .12)); c.drawPath(p, P(INK, stroke=10))
    caixa(c, -104, -190, 208, 34, 0x3d8bff, 12, 8)
    c.restore()

def corpo(c, x, y, s, t):
    """silhueta com veias por onde o sangue anda"""
    c.save(); c.translate(x, y); c.scale(s, s)
    pele = 0xffd9c0
    for p_ in (P(INK, stroke=90), P(pele, stroke=74)):
        c.drawLine(-60, -160, -190, 90, p_); c.drawLine(60, -160, 190, 90, p_); c.drawLine(-46, 60, -70, 380, p_); c.drawLine(46, 60, 70, 380, p_)
    caixa(c, -96, -220, 192, 310, pele, 70, 9)
    c.drawCircle(0, -310, 90, P(pele)); c.drawCircle(0, -310, 90, P(INK, stroke=9))
    for dx in (-30, 30): c.drawCircle(dx, -320, 9, P(INK))
    quad(c, (-28, -282), (0, -262), (28, -282), P(INK, stroke=7))
    caminhos = [[(0, -110), (0, -310)], [(0, -110), (-60, -160), (-190, 90)], [(0, -110), (60, -160), (190, 90)], [(0, -110), (-46, 60), (-70, 380)], [(0, -110), (46, 60), (70, 380)]]
    for cam_ in caminhos:
        for a, b in zip(cam_, cam_[1:]): c.drawLine(*a, *b, P(0xe2493f, stroke=12))
        for j in range(3):
            k = (t*.8+j/3) % 1; n = len(cam_)-1; i = min(n-1, int(k*n)); f = k*n-i
            c.drawCircle(mix(cam_[i][0], cam_[i+1][0], f), mix(cam_[i][1], cam_[i+1][1], f), 14, P(AMARELO))
    coracao(c, 0, -110, .4, t, True, False)
    c.restore()

def raio(c, x, y, s, a=1.0):
    pts = [(x+dx*s, y+dy*s) for dx, dy in ((10, -100), (-50, 10), (-6, 10), (-28, 100), (56, -20), (10, -20), (44, -100))]
    forma(c, pts, 0xffd83d, 7)

def pulso(c, t, y, vel=1.0, cor=0x52e07a):
    for x in range(-20, 740, 12):
        def h(px):
            f = ((px/260)-t*vel) % 1
            return -130 if .42 < f < .47 else 70 if .47 <= f < .52 else -30 if .6 < f < .68 else 0
        c.drawLine(x, y+h(x), x+12, y+h(x+12), P(cor, stroke=10))

# ---------------------------------------------------------------- planos
def p_mao(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        raios(c, t, 0x8a1f5a, 0xff6fb5, 360, 800)
        chao(c, 1085, 0x6a4fd0)
        leva = ease((u-.3)/.5)
        guy(c, 360, 1085, 1.45, t, mouth='happy', hr=(mix(75, -5, leva), mix(-170, -235, leva)))
        k = pop((u-Q(1, 'coração')+.3)/.3)
        if k > 0: coracao(c, 560, 640, .7*k, t)
    letreiro(c, 'MÃO NO PEITO', 360, 190, u+.15, 100, BRANCO)
    selo(c, 'O FUNCIONÁRIO DO ANO', 360, 310, u-Q(1, 'funcionário')+.2, tam=46)

def p_operario(c, t, u, d):
    with cam(c, 1.25-.25*ease(u/.8), 360, 750):
        raios(c, t, 0x1d6f55, 0x52c98a, 360, 750)
        chao(c, 1010, 0xf2cf8b)
        operario(c, 360, 800+abs(math.sin(t*4))*-20, 1.4, t)
    letreiro(c, 'SEU CORAÇÃO', 360, 220, u-.1, 110)

def p_punho(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        raios(c, t, 0x2b4ab0, 0x7fd0ff, 360, 750)
        punho(c, 210, 780, 1.1)
        k = pop((u-Q(2, 'punho')+.3)/.35)
        if k > 0: coracao(c, 530, 760, 1.05*k, t)
        text(c, '=', 370, 800, 150, AMARELO, INK, 16, clamp(k))
    letreiro(c, 'DO TAMANHO', 360, 210, u-.1, 100, BRANCO)
    letreiro(c, 'DO SEU PUNHO', 360, 330, u-Q(2, 'punho')+.3, 92)

def p_bebe(c, t, u, d):
    with cam(c, 1.0+.18*ease(u/d), 360, 750):
        raios(c, t, 0x3a2a7a, 0xc08bff, 360, 750)
        bebe(c, 360, 760, 1.35, t)
    letreiro(c, 'COMEÇA CEDO', 360, 210, u-.1, 104, BRANCO)
    selo(c, 'AINDA NA BARRIGA', 360, 330, u-Q(2, 'barriga')+.3, tam=50)

def p_contador(c, t, u, d):
    n = int(100000*ease((u-.3)/max(1, Q(3, 'mil')-.1)))
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        raios(c, t*2, 0x101a4f, 0x3a4ab0, 360, 800)
        coracao(c, 360, 800, 1.35, t*1.6)
        pulso(c, t, 1040, 1.6)
    text(c, f'{n:,}'.replace(',', '.'), 360, 440, 150, AMARELO, INK, 18)
    letreiro(c, 'BATIDAS', 360, 200, u-.1, 110, BRANCO)
    selo(c, 'EM UM ÚNICO DIA', 360, 530, u-Q(3, 'dia')+.2, tam=46)

def p_semlembrar(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        sala(c, t, True, sofa=False, deco=False)
        caixa(c, 90, 960, 540, 120, 0x9c5f34, 16, 8); caixa(c, 140, 930, 460, 90, 0x3d8bff, 26, 8)
        c.save(); c.translate(200, 930); head(c, 0, 0, t, mouth='happy'); c.restore()
        zz(c, t, 250, 850)
        operario(c, 520, 780, .6, t)
    letreiro(c, 'SEM VOCÊ LEMBRAR', 360, 210, u-Q(3, 'sem')+.3, 80, BRANCO)

def p_litros(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        ceu_dia(c, t)
        chao(c, 1080, 0x8ed16a)
        operario(c, 110, 930, .55, t)
        for i in range(7):
            x, y = 290+(i % 3)*160, 1070-(i//3)*220
            k = clamp((u-.4-i*.33)/.4)
            if i < 6 or k > 0: caixa_dagua(c, x if i < 6 else 450, y, .72, k)
    letreiro(c, 'MILHARES DE LITROS', 360, 200, u-Q(4, 'milhares')+.3, 74, BRANCO)
    selo(c, 'VÁRIAS CAIXAS D\'ÁGUA', 360, 320, u-Q(4, 'caixas')+.2, tam=46)

def p_corpo(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        raios(c, t, 0x1b2a6b, 0x3d8bff, 360, 750)
        corpo(c, 360, 780, .92, t)
    letreiro(c, 'CORPO INTEIRO', 360, 200, u-Q(5, 'corpo')+.3, 92, BRANCO)
    selo(c, 'OXIGÊNIO E NUTRIENTES', 360, 300, u-Q(5, 'oxigênio')+.2, tam=42)

def p_eletrico(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 780, math.sin(t*44)*4):
        raios(c, t, 0x14102f, 0x3a2a7a, 360, 780)
        coracao(c, 360, 780, 1.7, t)
        for i, (x, y, s) in enumerate(((120, 600, .9), (610, 650, .8), (140, 990, .7), (590, 980, 1.0))):
            if int(t*7+i) % 3: raio(c, x, y, s)
        pulso(c, t, 1085, .9, AMARELO)
    letreiro(c, 'ENERGIA PRÓPRIA', 360, 200, u-Q(6, 'produz')+.3, 84, BRANCO)
    selo(c, 'SINAL ELÉTRICO', 360, 320, u-Q(6, 'elétrico')+.2, tam=52)

def p_acelera(c, t, u, d):
    susto = Q(7, 'susto')-.15; gosta = Q(7, 'vê')-.1
    with cam(c, 1.0+.08*ease(u/d), 360, 850, math.sin(t*30)*5):
        if u < susto:
            ceu_dia(c, t); chao(c, 1010, 0x6b6f82)
            for i in range(8): c.drawLine((i*120-t*900) % 900-90, 700+i*40, (i*120-t*900) % 900, 700+i*40, P(0xffffff, .8, stroke=8))
            a, b = passo(u*13, 66, 46), passo(u*13+math.pi, 66, 46)
            guy(c, 300, 1085, 1.0, t, mouth='happy', walk=True, lean=18, fl=(-36+a[0], a[1]), fr=(36+b[0], b[1]), hl=(-95+b[0]*.8, -200), hr=(95+a[0]*.8, -200))
        elif u < gosta:
            sala(c, t, True, sofa=False, deco=False)
            guy(c, 300, 1085-math.sin(clamp((u-susto)/.4)*math.pi)*110, 1.0, t, mouth='o', eye=1.55, brow=1.0, hl=(-130, -330), hr=(130, -330))
            text(c, 'BU!', 140, 640, 130, BRANCO, INK, 15)
        else:
            raios(c, t, 0xff6fb5, 0xffc2d4, 360, 800); chao(c, 1085, 0xc08bff)
            guy(c, 290, 1085, 1.05, t, mouth='happy', hr=(90, -240))
            for i in range(6):
                k = (t*.7+i/6) % 1; coracao(c, 120+i*100+math.sin(k*9)*20, 1000-k*500, .25, t, False, False)
        coracao(c, 560, 660, .8, t*(1.8+u*.2))
    letreiro(c, 'ELE ACELERA!', 360, 210, u-Q(7, 'acelera')+.6 if u > Q(7, 'acelera')-.6 else u-.1, 104, VERMELHO)
    selo(c, 'CORRIDA' if u < susto else 'SUSTO' if u < gosta else 'CRUSH', 360, 330, u-.2, tam=56)

def p_descanso(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        raios(c, t*.4, 0x0f3a5f, 0x2fd0c8, 360, 800)
        operario(c, 360, 720, 1.1, t)
        pulso(c, t, 1020, .7)
        k = .5+.5*math.sin(t*6)
        for x in (180, 440): c.drawCircle(x, 1020, 40+10*k, P(AMARELO, .6*k, stroke=9))
    letreiro(c, 'E O DESCANSO?', 360, 200, u-.1, 92, BRANCO)
    selo(c, 'SÓ ENTRE DUAS BATIDAS', 360, 320, u-Q(8, 'entre')+.2, tam=44)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        raios(c, t, 0x2b2460, 0x6a4fd0, 360, 800)
        chao(c, 1060, 0x8a5a3c)
        caixa(c, 120, 900, 480, 40, 0x9c5f34, 10, 8)
        operario(c, 360, 760, 1.0, t)
        c.drawCircle(600, 640, 74, P(0xffffff)); c.drawCircle(600, 640, 74, P(INK, stroke=9))
        for vel, comp in ((5, 56), (.6, 36)): c.drawLine(600, 640, 600+math.cos(t*vel)*comp, 640+math.sin(t*vel)*comp, P(INK, stroke=9))
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
    selo(c, 'NENHUM DIA DE FOLGA', 360, 330, u-Q(9, 'folga')+.3, 0xe2493f, BRANCO, 46)

def p_conta(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        sala(c, t)
        operario(c, 540, 930, .5, t)
        guy(c, 260, 1085, 1.05, t, mouth='happy', hr=(-5, -235))
    fim_perguntas(c, t, u, 'COMO O SEU', 'ESTÁ BATENDO?', 9)

PLANOS = [(0.0, p_mao), (A(1, 'funcionário'), p_operario),
          (A(2), p_punho), (A(2, 'e'), p_bebe),
          (A(3), p_contador), (A(3, 'sem'), p_semlembrar),
          (A(4), p_litros),
          (A(5), p_corpo),
          (A(6), p_eletrico),
          (A(7), p_acelera),
          (A(8), p_descanso),
          (A(9), p_japensou), (A(9, 'Me'), p_conta)]
SCENES = montar(PLANOS)

def CAPA(c):
    raios(c, .5, 0x8a1f5a, 0xff6fb5, 360, 820)
    operario(c, 360, 800, 1.7, .4)
    letreiro(c, 'SEU CORAÇÃO', 360, 180, 1.0, 110, BRANCO)
    letreiro(c, 'NÃO PARA!', 360, 320, 1.0, 130)

def SONS():
    return [('baque', .1), ('pop', W_(1, 'coração')), ('pop', W_(2, 'punho')), (440, W_(2, 'barriga')), ('baque', W_(3, 'mil')), ('pop', W_(3, 'sem')),
            (660, W_(4, 'milhares')), ('pop', W_(4, 'caixas')), (523, W_(5, 'corpo')), (784, W_(6, 'produz')), ('pop', W_(6, 'elétrico')),
            ('baque', W_(7, 'susto')), (880, W_(7, 'vê')), (330, W_(8, 'descanso')), ('pop', W_(9, 'folga')), (660, W_(9, 'conta'))] + final()
