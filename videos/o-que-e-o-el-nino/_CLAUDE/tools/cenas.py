carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'o-que-e-o-el-nino_v01.mp4'

MAR, FUNDO, QUENTE, TERRA = 0x1d8fd6, 0x0d4f8f, 0xff7a3d, 0x52c95a
BRASIL = [(200,0),(250,32),(300,20),(330,70),(420,88),(505,140),(478,232),(442,258),(425,362),(352,405),(332,455),(285,502),(250,568),(196,525),(232,470),(196,430),(190,362),(128,342),(118,272),(30,242),(0,170),(58,132),(68,60),(140,72),(150,18)]

def nuvem(c, x, y, s, cor=0xffffff, chuva=False, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if chuva:
        for i in range(9):
            k = (t*1.6+i*.37) % 1
            linha(c, (-90+i*23, 30+k*150), (-102+i*23, 62+k*150), 0x52c4ff, 8)
    for dx, dy, r in ((-70, 10, 48), (0, -18, 68), (72, 8, 52), (10, 24, 56)): bola(c, dx, dy, r, cor, 8)
    for dx, dy, r in ((-70, 10, 42), (0, -18, 62), (72, 8, 46), (10, 24, 50)): bola(c, dx, dy, r, cor, 0)
    c.restore()

def solzao(c, x, y, r, t):
    for i in range(12):
        a = i*TAU/12+t*.6
        linha(c, (x+math.cos(a)*r*1.3, y+math.sin(a)*r*1.3), (x+math.cos(a)*r*1.7, y+math.sin(a)*r*1.7), 0xffd83d, 14)
    bola(c, x, y, r, 0xffd83d)

def termometro(c, x, y, k, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    caixa(c, -28, -260, 56, 260, 0xffffff, 28, 9); bola(c, 0, 18, 52, 0xe2493f, 9)
    rect(c, -13, -20-210*k, 26, 40+210*k, P(0xe2493f))
    for i in range(5): linha(c, (30, -220+i*42), (52, -220+i*42), INK, 7)
    c.restore()

def agua(c, t, y, cor=MAR, amp=14, a=1.0):
    p = skia.Path(); p.moveTo(-60, y)
    for i in range(10): p.quadTo(-20+i*90+(t*40) % 90-45, y-amp+math.sin(t*3+i)*8, 30+i*90, y)
    p.lineTo(W+60, H+60); p.lineTo(-60, H+60); p.close()
    c.drawPath(p, P(cor, a)); c.drawPath(p, P(0xffffff, a*.8, stroke=7))

def barco(c, t, x, y, quem=guy, s=.62):
    yy = y+math.sin(t*2.4)*10
    quem(c, x, yy+10, s, t, mouth='happy', sombra=False, hl=(-130, -200), hr=(130, -320+math.sin(t*5)*18))
    forma(c, [(x-150, yy-40), (x+150, yy-40), (x+100, yy+50), (x-100, yy+50)], 0x9c5f34, 9)
    linha(c, (x-118, yy), (x+118, yy), 0x6b3f2c, 7)

def seta(c, x, y, comp, cor=0xffffff, esp=18, a=1.0):
    """seta apontando para a esquerda (oeste)"""
    for p_ in (P(INK, a, stroke=esp+12), P(cor, a, stroke=esp)):
        c.drawLine(x, y, x-comp, y, p_); c.drawLine(x-comp, y, x-comp+38, y-30, p_); c.drawLine(x-comp, y, x-comp+38, y+30, p_)

def pacifico(c, t, k, vento, nuvens=True):
    """corte do Pacífico visto do sul: Ásia à esquerda, América do Sul à direita. k=0 normal, 1 El Niño"""
    vgrad(c, -60, H+60, [0x7cc8ee, 0xd8f4ff], -60, W+120)
    agua(c, t, 720, MAR)
    rect(c, -60, 900, W+120, H, P(FUNDO))
    cx = mix(265, 450, k)
    oval(c, cx, 790, 215, 72, P(QUENTE)); oval(c, cx, 790, 215, 72, P(INK, stroke=7))
    text(c, 'ÁGUA QUENTE', cx, 806, 40, BRANCO, INK, 9)
    forma(c, [(-60, 560), (60, 640), (110, 720), (80, 1300), (-60, 1300)], TERRA, 9)
    forma(c, [(780, 500), (640, 600), (610, 720), (660, 1300), (780, 1300)], 0xc8a15a, 9)
    text(c, 'ÁSIA', 80, 540, 46, BRANCO, INK, 10)
    text(c, 'AMÉRICA', 596, 535, 36, BRANCO, INK, 9); text(c, 'DO SUL', 608, 580, 36, BRANCO, INK, 9)
    for i in range(3):
        x = 640-((t*150*max(.25, vento)+i*190) % 420)
        seta(c, x-40, 590+i % 2*50, 40+90*vento, a=.35+.65*vento)
    if k < .5:
        for i in range(3):
            y = 1100-((t*.5+i/3) % 1)*250
            forma(c, [(560, y), (590, y-36), (620, y), (603, y), (603, y+36), (577, y+36), (577, y)], 0x52c4ff, 6)
        text(c, 'ÁGUA FRIA', 440, 1050, 40, AZUL_C, INK, 9, 1-k*2)
    if nuvens: nuvem(c, mix(170, 500, k), 400, .8, chuva=True, t=t)

def mapa(c, x, y, s, cor_sul=None, cor_norte=None, pulso=0):
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(-250, -285)
    p = skia.Path(); p.moveTo(*BRASIL[0])
    for q in BRASIL[1:]: p.lineTo(*q)
    p.close()
    c.drawPath(p, P(TERRA))
    c.save(); c.clipPath(p, True)
    if cor_sul is not None: rect(c, -20, 405, 560, 220, P(cor_sul, .75+.25*pulso))
    if cor_norte is not None: rect(c, -20, -20, 560, 190, P(cor_norte, .75+.25*pulso))
    c.restore()
    c.drawPath(p, P(INK, stroke=10))
    c.restore()

def fogo(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s*(1+.08*math.sin(t*11+x)), s*(1+.14*math.sin(t*9+x)))
    forma(c, [(-70, 0), (-82, -70), (-42, -52), (-18, -160), (16, -74), (52, -124), (80, -54), (66, 0)], 0xff6a2a, 8)
    forma(c, [(-34, 0), (-28, -50), (0, -96), (30, -42), (32, 0)], 0xffd83d, 0)
    c.restore()

def cidade(c, t, chao_cor=0x6b6f82):
    for i, (x, w, h, cor) in enumerate(((-20, 170, 380, 0xffb8a0), (170, 150, 280, 0xb8d8ff), (340, 180, 430, 0xfff0a8), (540, 200, 320, 0xc8f0c0))):
        predio(c, x, 960, w, h, cor, i+3)
    chao(c, 960, chao_cor)

# ---------------------------------------------------------------- planos
def p_abre(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        vgrad(c, -60, H+60, [0x7cc8ee, 0xd8f4ff], -60, W+120)
        solzao(c, 590, 500, 70, t)
        agua(c, t, 820)
        oval(c, 360, 900, 300, 64, P(QUENTE, .85))
        termometro(c, 110, 800, ease(u/2.2))
        barco(c, t, 380, 930, s=.75)
    letreiro(c, 'O MAR ESTÁ', 360, 190, u+.15, 100, BRANCO)
    letreiro(c, 'ESQUENTANDO', 360, 310, u-.3, 100, VERMELHO)

def p_cidade(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        vgrad(c, -60, H+60, [0x8a9ccf, 0xffd08a], -60, W+120)
        solzao(c, 570, 520, 74, t)
        cidade(c, t)
        nuvem(c, 160, 500, 1.0, 0xb8c4d8, True, t)
        guy(c, 360, 1100, .95, t, mouth='o', eye=1.4, brow=1.0, look=(math.sin(u*3), -1), hl=(-140, -260), hr=(140, -260))
    letreiro(c, 'CHUVA', 210, 200, u-Q(1, 'chuva')+.2, 100, AZUL_C)
    letreiro(c, 'E CALOR', 500, 320, u-Q(1, 'calor')+.2, 92, AMARELO)

def p_elnino(c, t, u, d):
    with cam(c, 1.0+.04*ease(u/d), 360, 800):
        pacifico(c, t, ease(u/1.0), .15, nuvens=False)
    letreiro(c, 'EL NIÑO', 360, 240, u, 150, BRANCO)

def p_viagem(c, t, u, d):
    with cam(c, 1.0+.06*ease(u/d), 360, 850):
        ceu_dia(c, t)
        agua(c, t, 860)
        x = mix(-60, 430, ease(u/d))
        barco(c, t, x, 930, s=.75)
        agua(c, t, 990, MAR, a=.9)
        peixe(c, 800-(t*110) % 900, 1090, 1.0, 0xff9d3d, -1, t)
    letreiro(c, 'OCEANO', 360, 200, u-Q(2, 'Oceano')+.3, 108, BRANCO)
    letreiro(c, 'PACÍFICO', 360, 320, u-Q(2, 'Pacífico')+.3, 120)

def p_equador(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        raios(c, t, 0x101a4f, 0x2b4ab0, 360, 780)
        planeta(c, 360, 780, 270, .2+u*.12, t)
        k = ease((u-.1)/1.0)
        for i in range(int(18*k)):
            x = 90+i*31; linha(c, (x, 780), (x+18, 780), AMARELO, 14)
    letreiro(c, 'LINHA DO', 360, 200, u, 96, BRANCO)
    letreiro(c, 'EQUADOR', 360, 320, u-Q(2, 'divide')+.3, 120)

def p_normal(c, t, u, d):
    with cam(c, 1.0+.05*ease(u/d), 360, 800):
        pacifico(c, t, mix(.45, 0, ease(u/(d*.75))), 1.0)
    tit(c, u, 'NORMALMENTE', 'O VENTO EMPURRA', y=190)

def p_fraco(c, t, u, d):
    with cam(c, 1.0+.05*ease(u/d), 360, 800):
        pacifico(c, t, ease((u-Q(4, 'água')+.4)/2.2), mix(1.0, .12, ease((u-.3)/1.4)))
    letreiro(c, 'VENTO FRACO', 360, 190, u-Q(4, 'enfraquecem')+.3, 108, BRANCO)
    letreiro(c, 'A ÁGUA VOLTA', 360, 310, u-Q(4, 'volta')+.3, 92, 0xff9d3d)

def p_nuvens(c, t, u, d):
    with cam(c, 1.0+.04*ease(u/d), 360, 800):
        pacifico(c, t, 1.0, .12, nuvens=False)
        nuvem(c, mix(150, 500, ease(u/1.6)), 405, .85, 0xd9e4f5, True, t)
    tit(c, u, 'A CHUVA', 'MUDA DE LUGAR', y=190)

def p_nome(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        raios(c, t, 0x2f6fd0, 0x9fdcff, 360, 850)
        chao(c, 1100, TERRA)
        maria(c, 500, 1100, .78, t, mouth='happy', hl=(-140, -300), hr=(110, -190))
        guy(c, 210, 1100, .9, t, mouth='happy', hr=(150, -300+math.sin(t*6)*16))
    letreiro(c, 'EL NIÑO', 360, 210, u, 130, BRANCO)
    selo(c, '= O MENINO', 360, 350, u-Q(5, 'Menino')+.3, tam=68)

def p_pescadores(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0xffb07a, 0xffe6b8], -60, W+120)
        solzao(c, 560, 540, 66, t)
        agua(c, t, 860)
        barco(c, t, 300, 930, quem=amigo, s=.75)
        linha(c, (400, 720), (600, 640), 0x6b3f2c, 12); linha(c, (600, 640), (610, 980), INK, 4)
        termometro(c, 100, 800, .3+.6*ease((u-Q(5, 'esquentar')+.4)/1.0), .9)
    tit(c, u, 'PESCADORES', 'SENTIRAM A ÁGUA QUENTE', y=200)

def p_natal(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        campo(c, t, True)
        for i, (w, y) in enumerate(((300, 1030), (240, 900), (170, 780))):
            forma(c, [(360-w/2-20, y), (360, y-200), (360+w/2+20, y)], 0x2f9d52, 9)
        caixa(c, 330, 1030, 60, 80, 0x8a5a3c, 8, 8)
        for i, (x, y) in enumerate(((300, 990), (420, 980), (340, 860), (400, 830), (360, 720))):
            bola(c, x, y, 17, (0xff5a3d, 0xffd83d, 0x52c4ff, 0xffd83d, 0xff5a3d)[i], 5)
        r = 46+math.sin(t*6)*7
        forma(c, [(360, 580-r), (374, 566), (360+r, 580), (374, 594), (360, 580+r), (346, 594), (360-r, 580), (346, 566)], 0xffd83d, 6)
    tit(c, u, 'PERTO DO', 'NATAL', y=190)

def p_sul(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        raios(c, t, 0x24346f, 0x4a6ab8, 360, 800)
        mapa(c, 360, 780, 1.05, cor_sul=0x2f7de0, pulso=abs(math.sin(u*4)))
        nuvem(c, 590, 960, .62, 0xd9e4f5, True, t)
        text(c, 'SUL', 370, 975, 66, BRANCO, INK, 12)
    letreiro(c, 'NO SUL', 360, 200, u, 130, AZUL_C)
    selo(c, 'MAIS CHANCE DE CHUVA', 360, 330, u-Q(6, 'chance')+.3, tam=46)

def p_enchente(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0x56658f, 0xaab8d8], -60, W+120)
        cidade(c, t)
        for x, s in ((120, 1.0), (380, 1.2), (620, .9)): nuvem(c, x, 470, s, 0x9aa6c0, True, t+x)
        agua(c, t, mix(1090, 900, ease(u/d)), MAR, a=.9)
    letreiro(c, 'ENCHENTES', 360, 200, u-.1, 124, BRANCO)

def p_norte(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        raios(c, t, 0xc8641d, 0xffc94a, 360, 800)
        mapa(c, 360, 790, 1.05, cor_norte=0xffa52e, pulso=abs(math.sin(u*4)))
        solzao(c, 600, 500, 56, t)
    tit(c, u, 'NORTE E', 'PARTE DO NORDESTE', y=200)

def p_seca(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0xffa45c, 0xffe0a0], -60, W+120)
        solzao(c, 560, 500, 90, t)
        chao(c, 950, 0xd9995a)
        for x in range(-20, 760, 110):
            linha(c, (x, 990), (x+40, 1060), 0x8a5a3c, 7); linha(c, (x+40, 1060), (x+10, 1140), 0x8a5a3c, 7); linha(c, (x+40, 1060), (x+100, 1080), 0x8a5a3c, 7)
        for x, s in ((90, 1.0), (640, .8)):
            linha(c, (x, 960), (x, 960-230*s), 0x6b3f2c, 30*s); linha(c, (x, 870), (x-60*s, 960-200*s), 0x6b3f2c, 16*s); linha(c, (x, 840), (x+60*s, 960-260*s), 0x6b3f2c, 16*s)
        k = ease((u-Q(7, 'queimadas')+.3)/.5)
        if k > 0:
            for x, s in ((90, 1.0), (640, .9), (520, .6)): fogo(c, x, 965, s*k*1.3, t)
        guy(c, 340, 1110, .9, t, mouth='o', eye=1.2, brow=.8, hr=(70, -330), hl=(-130, -190))
    letreiro(c, 'SECA', 360, 210, u-Q(7, 'seca')+.3, 140, BRANCO)
    letreiro(c, 'E QUEIMADAS', 360, 340, u-Q(7, 'queimadas')+.3, 92, VERMELHO)

def p_calor(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        sala(c, t, parede=[0xff9d5c, 0xffd08a], deco=True)
        caixa(c, 520, 1040, 90, 36, 0x8a93b8, 12, 8); linha(c, (565, 1040), (565, 900), INK, 14)
        bola(c, 565, 850, 80, 0xd9e4f5)
        for i in range(3):
            a = t*16+i*TAU/3; linha(c, (565, 850), (565+math.cos(a)*62, 850+math.sin(a)*62), 0x3d8bff, 26)
        guy(c, 300, 1100, 1.0, t, mouth='o', eye=.8, brow=.6, lean=8, hr=(60, -320+math.sin(t*9)*14), hl=(-130, -180))
        for i in range(3):
            k = (t*.9+i/3) % 1; bola(c, 210+i*90, 690+k*120, 13, 0x52c4ff, 5)
    letreiro(c, 'E O CALOR?', 360, 210, u-.1, 124, BRANCO)

def p_ondas(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        raios(c, t, 0xb8341d, 0xff8a3d, 360, 800)
        for i in range(3):
            k = pop((u-.3-i*.6)/.4)
            if k > 0: termometro(c, 240+i*175, 960, (.55+i*.18)*min(1, k), 1.0+.15*i)
        guy(c, 90, 1110, .6, t, mouth='o', eye=1.3, hr=(120, -300))
    tit(c, u, 'ONDAS DE CALOR', 'MAIS LONGAS', y=200)
    selo(c, 'EM ANOS DE EL NIÑO', 360, 430, u-.8, tam=44)

def p_certeza(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        raios(c, t, 0x4a2b8a, 0x8a5ad0, 360, 850)
        chao(c, 1100, 0x2fd0c8)
        guy(c, 360, 1100, 1.05, t, mouth='flat', brow=1.0, look=(math.sin(u*2), 0), hl=(-190, -270), hr=(190, -270))
        for x, s in ((130, 1), (590, -1)):
            text(c, '?', x, 640+math.sin(t*3+x)*14, 190, AMARELO, INK, 14)
    tit(c, u, 'NÃO É CERTEZA', 'CADA UM É DIFERENTE', y=200)

def p_forte(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        raios(c, t, 0xc8431d, 0xffb52e, 360, 800)
        for i, cor in enumerate((0x52c95a, 0xffd83d, 0xff9d3d, 0xe2493f)):
            caixa(c, 90+i*140, 960-i*90, 120, 140+i*90, cor, 14, 9)
        k = ease(u/1.2)
        y = mix(940, 650, k)+math.sin(t*5)*8
        forma(c, [(540, y-10), (500, y-80), (525, y-80), (525, y-140), (555, y-140), (555, y-80), (580, y-80)], 0xffffff, 8)
    letreiro(c, 'O DE AGORA', 360, 200, u-.1, 100, BRANCO)
    letreiro(c, 'É FORTE', 360, 320, u-Q(9, 'forte')+.3, 130)

def p_outono(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        campo(c, t)
        caixa(c, 200, 620, 320, 300, 0xfff6d0, 24, 10); caixa(c, 200, 620, 320, 80, 0xe2493f, 24, 9)
        text(c, 'OUTONO', 360, 790, 68, INK, 0xffffff, 4); text(c, '2027', 360, 880, 84, 0xc8641d, INK, 8)
        for i in range(12):
            k = (t*.25+i/12) % 1; x = 40+i*60+math.sin(t*2+i)*30
            oval(c, x, 450+k*640, 17, 9, P((0xff9d3d, 0xe2493f, 0xffd83d)[i % 3])); oval(c, x, 450+k*640, 17, 9, P(INK, stroke=4))
        guy(c, 110, 1120, .65, t, mouth='happy', hr=(140, -300))
    tit(c, u, 'PREVISÃO:', 'ENFRAQUECE', y=200)
    selo(c, 'FEITA EM DEZEMBRO DE 2026', 360, 430, u-.5, tam=38)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        vgrad(c, -60, H+60, [0x6a7ab8, 0xffd08a], -60, W+120)
        cidade(c, t)
        for i in range(5):
            x = 800-((t*260+i*230) % 1000); seta(c, x, 560+i*74, 90, esp=10, a=.8)
        x = 360+math.sin(t*2)*16
        guy(c, x, 1100, 1.0, t, mouth='o', eye=1.4, lean=-12, hr=(90, -330), hl=(-150, -230))
        linha(c, (x+86, 780), (x+40, 560), INK, 14)
        p = skia.Path(); p.moveTo(x-150, 600); p.cubicTo(x-130, 430, x+190, 420, x+220, 570); p.close()
        c.drawPath(p, P(0xe2493f)); c.drawPath(p, P(INK, stroke=9))
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)

def p_conta(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        campo(c, t)
        solzao(c, 600, 640, 50, t); nuvem(c, 130, 660, .7, chuva=True, t=t)
        guy(c, 290, 1090-abs(math.sin(u*5))*30, 1.05, t, mouth='happy', hr=(120, -320+math.sin(t*9)*22), hl=(-130, -190))
    fim_perguntas(c, t, u, 'COMO ESTÁ', 'O TEMPO AÍ?', 10)

PLANOS = [(0.0, p_abre), (A(1, 'isso'), p_cidade), (A(1, 'É'), p_elnino),
          (A(2), p_viagem), (A(2, 'perto'), p_equador),
          (A(3), p_normal),
          (A(4), p_fraco), (A(4, 'as'), p_nuvens),
          (A(5), p_nome), (A(5, 'porque'), p_pescadores), (A(5, 'perto'), p_natal),
          (A(6), p_sul), (A(6, 'pode'), p_enchente),
          (A(7), p_norte), (A(7, 'aumenta'), p_seca),
          (A(8), p_calor), (A(8, 'as'), p_ondas),
          (A(9), p_certeza), (A(9, 'O'), p_forte), (A(9, 'previsão'), p_outono),
          (A(10), p_japensou), (A(10, 'Me'), p_conta)]
SCENES = montar(PLANOS)

def CAPA(c):
    vgrad(c, -60, H+60, [0x7cc8ee, 0xd8f4ff], -60, W+120)
    solzao(c, 570, 500, 76, .4)
    nuvem(c, 150, 500, .9, 0xb8c4d8, True, .3)
    agua(c, .5, 850)
    oval(c, 360, 960, 310, 70, P(QUENTE, .85))
    barco(c, .4, 360, 930, s=1.0)
    letreiro(c, 'EL NIÑO', 360, 180, 1.0, 140, BRANCO)
    letreiro(c, 'O QUE MUDA AQUI?', 360, 320, 1.0, 100)

def SONS():
    return sons(PLANOS)
