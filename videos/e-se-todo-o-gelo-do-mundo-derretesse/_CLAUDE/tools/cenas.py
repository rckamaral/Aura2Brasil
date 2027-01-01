carrega(AQUI/'kit.py')
SAIDA = 'e-se-todo-o-gelo-do-mundo-derretesse_v01.mp4'

GELO, MAR = 0xe8f8ff, 0x1d8fd6

def ondas(c, t, y, cor=MAR, a=1.0, amp=16):
    p = skia.Path(); p.moveTo(-60, y)
    for i in range(10): p.quadTo(-20+i*90+(t*40) % 90-45, y-amp+math.sin(t*3+i)*8, 30+i*90, y)
    p.lineTo(W+60, H+60); p.lineTo(-60, H+60); p.close()
    c.drawPath(p, P(cor, a)); c.drawPath(p, P(0xffffff, a*.9, stroke=7))

def praia(c, t, sobe=0.0):
    ceu_dia(c, t)
    ondas(c, t, 860)
    p = skia.Path(); p.moveTo(-60, 980); p.quadTo(360, 920, 800, 1000); p.lineTo(800, H+60); p.lineTo(-60, H+60); p.close()
    c.drawPath(p, P(0xf2cf8b)); c.drawPath(p, P(INK, stroke=7))

def guarda_sol(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawLine(0, 0, 0, -250, P(INK, stroke=18)); c.drawLine(0, 0, 0, -250, P(0x9c5f34, stroke=9))
    p = skia.Path(); p.moveTo(-160, -230); p.cubicTo(-140, -360, 140, -360, 160, -230); p.close(); c.drawPath(p, P(0xe2493f)); c.drawPath(p, P(INK, stroke=8))
    for dx in (-60, 60): c.drawLine(0, -325, dx, -232, P(0xffffff, stroke=14))
    c.restore()

def iceberg(c, x, y, s, k=1.0):
    c.save(); c.translate(x, y); c.scale(s, s*k)
    forma(c, [(-170, 0), (-120, -130), (-60, -90), (0, -210), (70, -100), (120, -150), (180, 0)], GELO, 9)
    forma(c, [(0, -210), (70, -100), (20, -60)], 0xbfe6f7, 5)
    c.restore()

def pinguim(c, x, y, s, t, triste=False):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(math.sin(t*5+x)*5)
    oval(c, 0, -80, 52, 82, P(0x2a2a38)); oval(c, 0, -80, 52, 82, P(INK, stroke=7)); oval(c, 0, -66, 34, 58, P(0xffffff))
    for lado in (-1, 1):
        oval(c, lado*56, -84, 14, 40, P(0x2a2a38)); oval(c, lado*20, 2, 24, 11, P(0xffa52e)); oval(c, lado*20, 2, 24, 11, P(INK, stroke=4))
        c.drawCircle(lado*17, -122, 10, P(0xffffff)); c.drawCircle(lado*17, -120, 5, P(INK))
    forma(c, [(-13, -106), (13, -106), (0, -86 if not triste else -92)], 0xffa52e, 4)
    c.restore()

def urso(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-90, -30, 40, 100): caixa(c, dx-22, -80, 44, 84, 0xf4f7ff, 18, 7)
    oval(c, 0, -130, 140, 80, P(0xffffff)); oval(c, 0, -130, 140, 80, P(INK, stroke=8))
    for dx in (100, 180): c.drawCircle(dx, -222, 22, P(0xffffff)); c.drawCircle(dx, -222, 22, P(INK, stroke=7))
    c.drawCircle(140, -175, 62, P(0xffffff)); c.drawCircle(140, -175, 62, P(INK, stroke=8))
    for dx in (122, 162): c.drawCircle(dx, -186, 7, P(INK))
    oval(c, 150, -150, 26, 18, P(0xe8eef8)); c.drawCircle(152, -158, 9, P(INK)); quad(c, (132, -132), (150, -142), (170, -132), P(INK, stroke=5))
    c.restore()

def continente(c, t, y=900):
    """Antártida em corte: camada de gelo sobre a rocha"""
    forma(c, [(40, 1100), (90, 960), (650, 960), (700, 1100)], 0x8a6a4a, 9)
    p = skia.Path(); p.moveTo(90, 960); p.cubicTo(120, 600, 600, 560, 650, 960); p.close(); c.drawPath(p, P(GELO)); c.drawPath(p, P(INK, stroke=9))
    quad(c, (170, 800), (340, 640), (520, 700), P(0xbfe6f7, stroke=16))

def planeta_simples(c, x, y, R, t):
    planeta(c, x, y, R, .2+t*.05, t)
    for dy, a in ((-R*.86, 1), (R*.86, 1)): oval(c, x, y+dy, R*.45, R*.13, P(0xffffff, a))

def agua_na_cidade(c, t, nivel):
    ceu_dia(c, t)
    for i, (x, w, h, cor) in enumerate(((-20, 170, 380, 0xffb8a0), (170, 150, 280, 0xb8d8ff), (340, 180, 430, 0xfff0a8), (540, 200, 320, 0xc8f0c0))):
        predio(c, x, 1100, w, h, cor, i+3)
    ondas(c, t, nivel, MAR, .86)

def copo(c, x, y, s, derrete, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    nivel = -190
    rect(c, -118, nivel, 236, 188, P(0x52c4ff, .75))
    k = 1-derrete*.92
    c.save(); c.translate(0, nivel+10+math.sin(t*3)*5); c.scale(k, k)
    caixa(c, -66, -50, 132, 110, 0xd8f4ff, 20, 7); c.drawLine(-44, -26, -14, -30, P(0xffffff, stroke=10))
    c.restore()
    p = skia.Path(); p.moveTo(-140, -300); p.lineTo(-118, 0); p.lineTo(118, 0); p.lineTo(140, -300)
    c.drawPath(p, P(INK, stroke=12)); c.drawPath(p, P(0xffffff, .5, stroke=4))
    for i in range(4): c.drawLine(128, nivel-4, 160, nivel-4, P(AMARELO, stroke=9))
    c.restore()

# ---------------------------------------------------------------- planos
def p_praia(c, t, u, d):
    sobe = ease((u-Q(1, 'onde')+.6)/1.4)
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        praia(c, t)
        guarda_sol(c, 590, 1100, 1.0)
        guy(c, 300, 1100-sobe*30, 1.0, t, mouth='happy' if sobe < .2 else 'o', eye=1.4, brow=sobe, hr=(130, -300))
        if sobe > 0: ondas(c, t, mix(1300, 900, sobe), MAR, .85)
    letreiro(c, 'E SE O GELO', 360, 190, u+.15, 100, BRANCO)
    letreiro(c, 'DERRETESSE?', 360, 310, u-.35, 108)

def p_antartida(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        raios(c, t, 0x101a4f, 0x2b4ab0, 360, 800)
        planeta_simples(c, 360, 760, 250, t)
        k = pop((u-Q(2, 'antártida')+.3)/.4)
        if k > 0:
            c.drawCircle(360, 975, 80*k, P(AMARELO, stroke=14))
    letreiro(c, 'ANTÁRTIDA', 360, 210, u-Q(2, 'antártida')+.3, 120, BRANCO)
    selo(c, 'A MAIOR PARTE DO GELO', 360, 330, u-.3, tam=46)

def p_espessura(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        raios(c, t, 0x2f6fd0, 0x9fdcff, 360, 850)
        chao(c, 1100, MAR)
        continente(c, t)
        guy(c, 660, 960, .28, t, mouth='o', sombra=False)
        regua_v(c, 370, 660, 955, (u-Q(2, 'camada')+.3)/.7, '', 370)
    letreiro(c, 'QUILÔMETROS', 360, 220, u-Q(2, 'quilômetros')+.3, 108)
    selo(c, 'DE ESPESSURA', 360, 340, u-Q(2, 'espessura')+.3, tam=54)

def p_setenta(c, t, u, d):
    sobe = ease((u-.4)/max(.8, Q(3, 'setenta')))
    with cam(c, 1.0+.04*ease(u/d), 360, 750):
        ceu_dia(c, t)
        caixa(c, 420, 440, 210, 660, 0xfff0a8, 8, 9)
        for j in range(11):
            for i in range(3): caixa(c, 446+i*60, 466+j*56, 40, 34, 0x7cc8ee, 4, 4)
        nivel = mix(1100, 600, sobe)
        ondas(c, t, nivel, MAR, .82, 12)
        regua_v(c, 180, 1100, 600, sobe, '', 180)
        boia = nivel+math.sin(t*3)*5
        guy(c, 340, boia-8, .5, t, mouth='o', eye=1.4, sombra=False, hl=(-140, -330+math.sin(t*12)*30), hr=(140, -330-math.sin(t*12)*30))
        forma(c, [(262, boia-14), (418, boia-14), (394, boia+22), (286, boia+22)], 0x9c5f34, 8)
    text(c, f'{int(70*sobe)} m', 140, 500, 110, AMARELO, INK, 14)
    letreiro(c, 'O MAR SOBE', 360, 190, u-.1, 104, BRANCO)
    selo(c, 'MAIS DE 20 ANDARES', 360, 300, u-Q(3, 'vinte')+.3, tam=46)

def p_cidades(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        agua_na_cidade(c, t, mix(1100, 760, ease(u/(d*.7))))
        peixe(c, (t*130) % 900-90, 960, 1.1, 0xff9d3d, 1, t); peixe(c, 800-(t*90) % 900, 1060, .9, 0xffd83d, -1, t)
    letreiro(c, 'CIDADES SUBMERSAS', 360, 190, u-Q(4, 'litoral')+.6, 72, BRANCO)
    for i, (nome, chave) in enumerate((('RIO DE JANEIRO', 'rio'), ('SANTOS', 'santos'), ('RECIFE', 'recife'))):
        selo(c, nome, 360, 310+i*105, u-Q(4, chave)+.2, tam=50)

def p_copo(c, t, u, d):
    derrete = ease((u-.6)/(d-1.0))
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        cozinha(c, t)
        caixa(c, 100, 1020, 520, 50, 0x8a5a3c, 10, 8)
        copo(c, 360, 1020, 1.4, derrete, t)
        guy(c, 110, 1150, .6, t, mouth='o', eye=1.3, look=(1, -1), sombra=False)
    letreiro(c, 'GELO BOIANDO', 360, 200, u-Q(5, 'boiando')+.3, 96, BRANCO)
    selo(c, 'QUASE NÃO MUDA O NÍVEL', 360, 320, u-Q(5, 'mudaria')+.2, tam=44)

def p_terra(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        raios(c, t, 0x2f6fd0, 0x9fdcff, 360, 850)
        ondas(c, t, mix(1090, 960, ease(u/d)), MAR)
        continente(c, t)
        ondas(c, t, mix(1090, 960, ease(u/d)), MAR, .7)
        for i in range(7):
            k = (u*.8+i/7) % 1
            x = 560+k*130+i*4; y = 760+k*k*240
            oval(c, x, y, 11, 18, P(0x52c4ff)); oval(c, x, y, 11, 18, P(INK, stroke=4))
    letreiro(c, 'O PROBLEMA É', 360, 200, u-.1, 96, BRANCO)
    letreiro(c, 'O GELO EM TERRA', 360, 320, u-Q(6, 'terra')+.4, 84)

def p_urso(c, t, u, d):
    k = 1-.55*ease(u/d)
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        ceu_dia(c, t)
        ondas(c, t, 950)
        forma(c, [(360-250*k, 960), (360-200*k, 915), (360+220*k, 915), (360+270*k, 960), (360+180*k, 1010), (360-190*k, 1010)], GELO, 9)
        urso(c, 340, 925, .8, t)
        pinguim(c, 590, 1090, .8, t, True); pinguim(c, 120, 1110, .65, t, True)
    letreiro(c, 'E OS BICHOS?', 360, 210, u-.1, 112, BRANCO)
    selo(c, 'SEM GELO PRA CAÇAR', 360, 330, u-Q(7, 'caçam')+.2, tam=46)

def p_milhares(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        raios(c, t, 0x1d6f55, 0x52c98a, 360, 750)
        cx, cy = 360, 760
        forma(c, [(230, 530), (490, 530), (390, cy), (490, 990), (230, 990), (330, cy)], 0xbfefff, 12)
        k = (u/(d+.5))
        forma(c, [(260+k*70, 560+k*180), (460-k*70, 560+k*180), (360, cy-10)], 0xffd83d, 0)
        forma(c, [(360-30-k*70, 970), (360, 970-30-k*150), (390+k*70, 970)], 0xffd83d, 0)
        c.drawLine(360, cy, 360, 950, P(0xffd83d, stroke=8))
        for y in (510, 990): caixa(c, 200, y, 320, 40, 0x9c5f34, 12, 8)
    letreiro(c, 'CALMA!', 360, 200, u, 130, VERDE_T)
    selo(c, 'MILHARES DE ANOS', 360, 320, u-Q(8, 'milhares')+.2, tam=56)

def p_subindo(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        praia(c, t)
        ondas(c, t, mix(1180, 1010, ease(u/d)), MAR, .8)
        caixa(c, 560, 760, 46, 340, 0xfff6d0, 8, 8)
        for i in range(9): c.drawLine(560, 790+i*34, 588, 790+i*34, P(INK, stroke=7))
        for i in range(3):
            k = (t*.8+i/3) % 1; y = 940-k*170
            forma(c, [(480, y), (510, y-36), (540, y), (522, y), (522, y+30), (498, y+30), (498, y)], 0xe2493f, 5)
        guy(c, 200, 1090, .8, t, mouth='flat', eye=1.1, brow=.7, look=(1, 0))
    letreiro(c, 'MAS JÁ SOBE', 360, 220, u-.1, 110, VERMELHO)
    selo(c, 'UM POUCO A CADA ANO', 360, 340, u-Q(8, 'pouco')+.3, tam=48)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 750):
        rect(c, -60, -60, W+120, H+120, P(0x0f5f9f))
        for i, (x, w, h) in enumerate(((-10, 180, 420), (200, 160, 300), (400, 190, 500), (610, 180, 340))): predio(c, x, 1150, w, h, 0x3d8bb0, i+3)
        for i in range(5):
            x = 60+i*160+math.sin(t*.7+i)*40; poly(c, [(x, -60), (x+70, -60), (x+210, 900), (x+40, 900)], P(0xffffff, .12, add=True))
        peixe(c, (t*140) % 900-90, 560, 1.2, 0xff9d3d, 1, t); peixe(c, 800-(t*100) % 900, 720, .9, 0xc08bff, -1, t)
        x, y = 360+math.sin(t*1.2)*50, 880+math.sin(t*2)*26
        voa(c, x, y, .85, t, 14*math.sin(t*1.5), mouth='o', eye=1.4)
        oval(c, x+math.sin(t*1.5)*20, y-100, 96, 82, P(0xbfefff, .28)); oval(c, x+math.sin(t*1.5)*20, y-100, 96, 82, P(INK, stroke=9))
        for i in range(8):
            k = (t*.8+i/8) % 1; c.drawCircle(x+90+math.sin(t*5+i)*16, y-140-k*400, 8+k*14, P(0xffffff, 1-k, stroke=5))
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
    selo(c, 'SUA CIDADE, UM MERGULHO', 360, 330, u-Q(9, 'mergulho')+.2, tam=42)

def p_conta(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        praia(c, t)
        iceberg(c, 560, 920, .55, 1); pinguim(c, 590, 1100, .75, t)
        guy(c, 290, 1090-abs(math.sin(u*5))*30, 1.05, t, mouth='happy', hr=(120, -320+math.sin(t*9)*22), hl=(-130, -190))
    fim_perguntas(c, t, u, 'SUA CASA', 'ESCAPAVA?', 9)

PLANOS = [(0.0, p_praia),
          (A(2), p_antartida), (A(2, 'em'), p_espessura),
          (A(3), p_setenta),
          (A(4), p_cidades),
          (A(5), p_copo),
          (A(6), p_terra),
          (A(7), p_urso),
          (A(8), p_milhares), (A(8, 'mas'), p_subindo),
          (A(9), p_japensou), (A(9, 'E'), p_conta)]
SCENES = montar(PLANOS)

def CAPA(c):
    agua_na_cidade(c, .5, 800)
    guy(c, 360, 830, 1.0, .4, mouth='o', eye=1.5, brow=1.0, sombra=False, hl=(-150, -320), hr=(150, -320))
    ondas(c, .5, 790, MAR, .9)
    letreiro(c, 'TODO O GELO', 360, 180, 1.0, 110, BRANCO)
    letreiro(c, 'DERRETEU!', 360, 320, 1.0, 126)

def SONS():
    return [('pop', W_(1, 'onde')), ('baque', W_(2, 'antártida')), (440, W_(2, 'quilômetros')), ('baque', W_(3, 'setenta')), ('pop', W_(3, 'vinte')),
            (330, W_(4, 'rio')), (392, W_(4, 'santos')), (440, W_(4, 'recife')), ('pop', W_(5, 'boiando')), (660, W_(6, 'terra')),
            ('pop', W_(7, 'caçam')), (784, W_(8, 'milhares')), ('baque', W_(8, 'mas')), ('pop', W_(9, 'mergulho')), (660, W_(9, 'comenta'))] + final()
