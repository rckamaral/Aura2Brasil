carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-todos-os-insetos-sumissem_v01.mp4'

def abelha(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    a = abs(math.sin(t*30))
    for dx in (-14, 16): elipse(c, dx, -38, 20, 30*(.5+a*.5), 0xe8faff, 5)
    elipse(c, 0, 0, 52, 36, 0xffd83d, 7)
    for dx in (-18, 8): linha(c, (dx, -32), (dx, 32), INK, 11)
    bola(c, 36, -6, 9, 0xffffff, 4); c.drawCircle(38, -6, 4, P(INK)); linha(c, (-52, 0), (-68, 0), INK, 8)
    c.restore()

def mosca(c, x, y, s, t, cor=0x6b6f82):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-18, 18): elipse(c, dx, -26, 14, 24, 0xe8faff, 4)
    elipse(c, 0, 0, 30, 24, cor, 6)
    for dx in (-10, 10): bola(c, dx, -6, 8, 0xe2493f, 3)
    for dx in (-18, 0, 18): linha(c, (dx, 20), (dx+4, 40+math.sin(t*20+dx)*3), INK, 5)
    c.restore()

def barata(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(3):
        for l in (-1, 1): linha(c, (-24+i*24, 0), (-34+i*30+math.sin(t*18+i)*8, l*44), INK, 7)
    elipse(c, 0, 0, 56, 30, 0x8a4a2a, 7); linha(c, (-30, 0), (40, 0), INK, 4)
    for l in (-1, 1): quad(c, (52, l*10), (100, l*30), (110+math.sin(t*6)*8, l*56), P(INK, stroke=5))
    c.restore()

def flor(c, x, y, s, cor=0xff6fb5, murcha=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    quad(c, (0, 0), (10, -60), (murcha*60, -130+murcha*60), P(0x3f9e4a, stroke=14))
    c.translate(murcha*60, -130+murcha*60)
    for i in range(6): bola(c, math.cos(i*TAU/6)*32, math.sin(i*TAU/6)*32, 24, cor if murcha < .5 else 0xb8a07a, 5)
    bola(c, 0, 0, 20, 0xffd83d, 5)
    c.restore()

def passaro(c, x, y, s, t, triste=False, cor=0x3d8bff):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-12, 14): linha(c, (dx, 30), (dx, 62), 0xffa52e, 9)
    forma(c, [(-40, 0), (-96, -24), (-92, 20)], cor, 6)
    elipse(c, 0, 0, 50, 40, cor, 7); bola(c, 36, -34, 30, cor, 7)
    forma(c, [(62, -38), (92, -30 if not triste else -16), (62, -22)], 0xffa52e, 5)
    bola(c, 44, -40, 9, 0xffffff, 3); c.drawCircle(46, -38 if triste else -40, 4, P(INK))
    quad(c, (-24, -4), (-4, 24+math.sin(t*8)*6), (20, -2), P(INK, stroke=6))
    c.restore()

def p_alegria(c, t, u, d):
    some = ease((u-Q(1, 'tinha'))/.6)
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        sala(c, t, False, sofa=False)
        cama(c, t)
        guy(c, 360, 960, 1.0, t, mouth='happy' if u > Q(1, 'tinha') else 'flat', sombra=False, hl=(-150, -330), hr=(150, -330))
        for i, f in enumerate((mosca, barata, mosca)):
            if some < 1:
                x, y = (130, 620, 560)[i]+math.sin(t*5+i)*40+some*(-500 if i == 0 else 500), (600, 1100, 520)[i]+math.cos(t*6+i)*30
                f(c, x, y, 1.1, t)
    tit(c, u+.15, 'ADEUS,', 'PERNILONGO!', y=180)

def p_sumiu(c, t, u, d):
    with cam(c, 1.0+.18*ease(u/d), 360, 800):
        raios(c, t, 0x2b2460, 0x6a4fd0, 360, 780)
        abelha(c, 180, 620, 1.3, t); mosca(c, 540, 660, 1.4, t); barata(c, 500, 960, 1.3, t); abelha(c, 220, 940, 1.0, t)
        x = ease((u-.6)/.5)
        if x > 0:
            for p_ in (P(INK, stroke=60), P(0xe2493f, stroke=38)):
                c.drawLine(120, 560, mix(120, 600, x), mix(560, 1040, x), p_); c.drawLine(600, 560, mix(600, 120, x), mix(560, 1040, x), p_)
    tit(c, u-.1, 'TODOS SUMIRAM!', ca=VERMELHO)
    selo(c, 'A ALEGRIA DURA POUCO', 360, 320, u-Q(2, 'alegria')+.2, tam=44)

def p_polen(c, t, u, d):
    k = ease((u-.6)/max(1, d-1.5))
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        campo(c, t)
        flor(c, 180, 1080, 1.7); flor(c, 540, 1080, 1.7, 0xc08bff)
        x, y = mix(180, 540, k), 790-math.sin(k*math.pi)*220
        abelha(c, x, y, 1.4, t)
        for i in range(8): c.drawCircle(x-i*22*clamp(k*3), y+40+math.sin(t*9+i)*10, 7, P(0xffd83d, 1-i/9))
    tit(c, u-.1, 'QUEM LEVA', 'O PÓLEN?')

def p_feira(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        rua(c, t)
        caixa(c, 80, 880, 420, 200, 0x9c5f34, 16, 9)
        forma(c, [(60, 700), (120, 620), (460, 620), (520, 700)], 0xe2493f, 9)
        for x in (90, 490): linha(c, (x, 700), (x, 880), INK, 12)
        n = max(1, 7-int(u*1.5))
        for i in range(n): bola(c, 130+i*55, 860, 28, (0xe2493f, 0xffd83d, 0x52c95a)[i % 3], 6)
        caixa(c, 190, 930, 200, 80, 0xfff6d0, 10, 7); text(c, 'R$ 99', 290, 990, 56, VERMELHO, INK, 6)
        guy(c, 610, 1085, .85, t, mouth='o', eye=1.4, brow=.8, hl=(-140, -200))
    tit(c, u-.1, 'FRUTA CARA', ca=VERMELHO)
    selo(c, 'CHOCOLATE QUASE SUMIRIA', 360, 320, u-Q(4, 'chocolate')+.2, tam=40)

def p_fome(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        campo(c, t)
        elipse(c, 330, 1080, 260, 60, 0x2fb4ff)
        passaro(c, 200, 860, 1.6, t, True)
        elipse(c, 450, 1030, 80, 55, 0x52c95a)
        for dx in (-34, 34): bola(c, 450+dx, 975, 26, 0x52c95a, 6); c.drawCircle(450+dx, 975, 9, P(INK))
        quad(c, (420, 1050), (450, 1032), (480, 1050), P(INK, stroke=7))
        peixe(c, 250+math.sin(t)*60, 1100, 1.2, 0xff9d3d, 1 if math.cos(t) > 0 else -1, t)
    tit(c, u-.1, 'CADÊ A COMIDA?')

def p_folhas(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        campo(c, t)
        topo = ease(u/d*1.3)
        for i in range(70):
            r = random.Random(i); x = r.uniform(40, 680); y = 1100-r.uniform(0, 80+topo*300)*(1-abs(x-360)/460)
            elipse(c, x, y, 30, 15, r.choice((0xc9812f, 0x9c6a2a, 0xd9a441)), 4)
        guy(c, 360, 1085, .9, t, mouth='flat', eye=1.0, brow=.8, hl=(-90, -230), hr=(90, -230))
    tit(c, u-.1, 'SUJEIRA', 'ACUMULADA')

def p_rios(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        vgrad(c, -60, H+60, [0x2fb4a0, 0x0f5a6a], -60, W+120)
        forma(c, [(-60, 1040), (300, 990), (780, 1050), (780, 1340), (-60, 1340)], 0x8a6a4a, 9)
        for i in range(3): peixe(c, 120+i*230+math.sin(t+i)*30, 640+i*130, 1.7, (0xff9d3d, 0xffd83d, 0xc08bff)[i], 1, t)
        for i in range(4):
            x = 130+i*150
            for j in range(4): bola(c, x+j*22, 1000+math.sin(t*4+i+j)*10, 15-j*2, 0x9fd04a, 4)
    tit(c, u-.1, 'ATÉ OS RIOS')
    selo(c, 'LARVAS SÃO COMIDA DE PEIXE', 360, 320, u-Q(6, 'comida')+.3, tam=40)

def p_sistema(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        raios(c, t, 0x1d6f55, 0x52c98a, 360, 780)
        pontos = [(360, 540), (580, 760), (480, 1010), (240, 1010), (140, 760)]
        for i in range(5): linha(c, pontos[i], pontos[(i+1) % 5], AMARELO, 18); linha(c, pontos[i], pontos[(i+2) % 5], 0xffffff, 7)
        for p_ in pontos: bola(c, p_[0], p_[1], 82, 0xffffff, 10)
        flor(c, 360, 610, .8); passaro(c, 580, 765, .8, t); peixe(c, 480, 1010, 1.2, 0xff9d3d, 1, t)
        head(c, 240, 1010, t, mouth='happy'); abelha(c, 140, 760, 1.1, t)
    tit(c, u-.1, 'TUDO LIGADO')

def p_menos(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        campo(c, t)
        m = ease((u-.8)/max(1, d-1.5))
        for i, x in enumerate((130, 270, 450, 590)): flor(c, x, 1090, 1.2, (0xff6fb5, 0xc08bff, 0xe2493f, 0x3d8bff)[i], m)
        for i in range(max(1, 9-int(u*1.6))): abelha(c, 100+(i*83) % 540+math.sin(t*3+i)*24, 500+(i*97) % 280, .7, t+i)
    tit(c, u-.1, 'JÁ ESTÁ', 'ACONTECENDO', ca=VERMELHO)
    selo(c, 'VENENO E PERDA DAS MATAS', 360, 440, u-Q(8, 'veneno')+.3, tam=40)

def p_japensou(c, t, u, d):
    k = ease((u-Q(9, 'plantando')+.3)/.8)
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        sala(c, t, False, sofa=False)
        caixa(c, 380, 700, 270, 60, 0xd9642f, 12, 8)
        for i in range(3): flor(c, 420+i*92, 710, .9*k+.01, (0xff6fb5, 0xffffff, 0xc08bff)[i])
        abelha(c, 500+math.sin(t*2)*120, 500+math.cos(t*3)*40, 1.0*k+.01, t)
        guy(c, 220, 1085, 1.1, t, mouth='happy', hr=(150, -300))
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)

def ex(c, t, u): flor(c, 560, 1100, 1.6); abelha(c, 560+math.sin(t*2)*60, 780, 1.1, t)

PLANOS = [(0.0, p_alegria), (A(2), p_sumiu), (A(3), p_polen), (A(4), p_feira), (A(5), p_fome), (A(6), p_folhas), (A(6, 'rios'), p_rios),
          (A(7), p_sistema), (A(8), p_menos), (A(9), p_japensou), (A(9, 'Me'), fim(campo, 'QUAL INSETO', 'VOCÊ ODEIA?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    campo(c, .5)
    abelha(c, 170, 620, 2.0, .4); mosca(c, 570, 600, 2.0, .4); barata(c, 560, 1040, 1.4, .4)
    guy(c, 300, 1150, 1.15, .4, mouth='o', eye=1.5, brow=1.0, hl=(-140, -300), hr=(140, -300))
    tit(c, 1.0, 'SEM NENHUM', 'INSETO', y=190)

def SONS(): return sons(PLANOS)
