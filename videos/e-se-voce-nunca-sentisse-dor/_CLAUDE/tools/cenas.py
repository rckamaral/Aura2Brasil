carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-voce-nunca-sentisse-dor_v01.mp4'

def pe(c, x, y, s, verm=0.0, bolha=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    caixa(c, -70, -200, 110, 180, SKIN, 40, 9); elipse(c, 20, 0, 150, 76, SKIN, 9)
    for i in range(5): bola(c, 150+(2-abs(i-1))*6, -50+i*27, 27-i*3, SKIN, 7)
    if verm > 0: c.drawCircle(160, 58, 40, P(0xe2493f, .6*verm))
    if bolha: elipse(c, -60, 26, 36, 28, 0xff8a7a, 6); c.drawCircle(-72, 16, 8, P(0xffffff, .8))
    c.restore()

def sirene(c, x, y, t, ligada=True):
    if ligada:
        for i in range(8):
            a = i*TAU/8+t*3; linha(c, (x+math.cos(a)*90, y+math.sin(a)*90), (x+math.cos(a)*150, y+math.sin(a)*150), 0xff5a3d, 16)
    caixa(c, x-86, y+40, 172, 46, 0x8a93b8, 14, 8)
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x-66, y-60, x+66, y+100), 180, 180); p.close()
    c.drawPath(p, P(0xe2493f if ligada else 0x8a93b8)); c.drawPath(p, P(INK, stroke=9))

def p_topada(c, t, u, d):
    bate = Q(1, 'topada')+.15
    k = ease((u-bate+.5)/.5)
    with cam(c, 1.1+.14*ease(u/d), 360, 900, math.sin(u*60)*18*math.exp(-max(0, u-bate)*7)*(u > bate)):
        sala(c, t, False, sofa=False)
        caixa(c, 420, 860, 330, 230, 0x3d8bff, 40, 9); caixa(c, 420, 990, 330, 100, 0x2f6fd0, 20, 8)
        x = mix(170, 340, k)
        guy(c, x, 1085, 1.0, t, mouth='o' if u > bate else 'happy', eye=1.4 if u > bate else 1.0, walk=k < 1, fr=(70, -10) if k > .7 else None)
        if u > bate: text(c, 'TOC!', 500, 600, 110, AMARELO, INK, 12)
        if u > Q(1, 'nada')-.2: text(c, '...?', 250, 640, 110, BRANCO, INK, 12)
    if u < Q(1, 'nada'): tit(c, u+.15, 'O DEDINHO!')
    else: tit(c, u-Q(1, 'nada')+.1, 'NÃO DOEU?!', ca=VERMELHO)

def p_super(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        raios(c, t, 0x2b2460, 0x8a5ad0, 360, 800)
        forma(c, [(280, 760), (130+math.sin(t*5)*20, 1040), (520+math.sin(t*5)*20, 1040), (440, 760)], 0xe2493f, 9)
        guy(c, 360, 1085, 1.15, t, mouth='happy', hl=(-80, -180), hr=(80, -180))
        for i, (w, x, y, txt) in enumerate((('injeção', 140, 600, 'INJEÇÃO'), ('dente', 580, 600, 'DENTE'), ('queimadura', 360, 520, 'QUEIMADURA'))):
            selo(c, txt, x, y, u-Q(2, w)+.15, tam=40)
    tit(c, u-.1, 'SUPERPODER?')

def p_alarme(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 780):
        raios(c, t, 0x4a1a2a, 0x9a3a3a, 360, 750)
        c.save(); c.translate(360, 760); c.scale(1.6, 1.6); sirene(c, 0, 0, t); c.restore()
        guy(c, 360, 1140, .8, t, mouth='o', eye=1.4, look=(0, -1))
    tit(c, u-.1, 'A DOR É UM', 'ALARME')

def p_panela(c, t, u, d):
    cheiro = u > Q(4, 'cheiro')-.3
    with cam(c, 1.0+.16*ease(u/d), 360, 850):
        cozinha(c, t)
        caixa(c, 320, 880, 340, 60, 0x2a2a38, 12, 8)
        for i in range(5): forma(c, [(360+i*60, 882), (380+i*60, 846-math.sin(t*14+i)*14), (400+i*60, 882)], 0xff7a2f, 5)
        caixa(c, 370, 740, 240, 110, 0xaeb6c8, 26, 9); linha(c, (610, 770), (710, 760), INK, 26)
        guy(c, 220, 1085, 1.0, t, mouth='o' if cheiro else 'happy', eye=1.4 if cheiro else 1.0, look=(1, 0) if cheiro else (-1, 0), hr=(200, -300))
        if cheiro:
            for i in range(6):
                k = (t*.7+i/6) % 1; bola(c, 450+math.sin(k*8+i)*40-k*80, 730-k*260, 20+k*26, 0x6a6a72, 0)
    if not cheiro: tit(c, u-.1, 'PANELA', 'PELANDO')
    else: tit(c, u-Q(4, 'cheiro')+.3, 'QUE CHEIRO', 'É ESSE?!', ca=VERMELHO)

def osso(c, x, y, s, quebrado=True):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(8)
    caixa(c, -36, -200, 72, 400, 0xf6f0dc, 34, 9)
    for yy in (-200, 200):
        for dx in (-34, 34): bola(c, dx, yy, 44, 0xf6f0dc, 8)
        c.drawCircle(0, yy, 34, P(0xf6f0dc))
    if quebrado:
        p = skia.Path(); p.moveTo(-40, -10); p.lineTo(-10, 20); p.lineTo(8, -14); p.lineTo(40, 16)
        c.drawPath(p, P(0xe2493f, stroke=18)); c.drawPath(p, P(INK, stroke=6))
    c.restore()

def p_osso(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        campo(c, t)
        guy(c, 230+math.sin(u*1.4)*90, 1085, 1.0, t, mouth='happy', walk=True)
        k = back(clamp((u-.4)/.35))
        if k > 0:
            bola(c, 520, 720, 190*k, 0x1a2440, 10)
            c.save(); c.translate(520, 720); c.scale(k, k); osso(c, 0, 0, .65); c.restore()
    tit(c, u-.1, 'OSSO QUEBRADO', 'E NEM VIU')

def p_barriga(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0xbfe8f8, 0xeaf8fc], -60, W+120); chao(c, 960, 0xaeb6c8)
        caixa(c, 280, 520, 160, 40, 0xe2493f, 10, 7); caixa(c, 340, 460, 40, 160, 0xe2493f, 10, 7)
        amigo(c, 540, 1085, 1.0, t, mouth='flat', look=(-1, 0), hl=(-160, -240))
        guy(c, 210, 1085, 1.0, t, mouth='happy', hl=(-60, -180), hr=(30, -180))
        if u > Q(6, 'barriga'): c.drawCircle(210, 900, 40+8*math.sin(t*6), P(0xe2493f, .55))
    tit(c, u-.1, 'DOENÇA', 'ESCONDIDA', ca=VERMELHO)

def p_bolha(c, t, u, d):
    with cam(c, 1.0+.18*ease(u/d), 360, 850):
        raios(c, t, 0x8a5a2c, 0xd9ad6a, 360, 800)
        pe(c, 330, 850, 1.6, 0, True)
        p = skia.Path(); p.moveTo(110, 720); p.lineTo(150, 1040); p.lineTo(690, 1040); p.quadTo(720, 920, 560, 900)
        k = ease((u-Q(6, 'sapato')+.2)/.6)
        c.saveLayerAlpha(None, int(150*k)); c.drawPath(p, P(0x3d8bff)); c.restore()
        if k > .5: c.drawPath(p, P(INK, stroke=9))
    tit(c, u-.1, 'UMA BOLHA...', 'VIRA FERIDA')

def p_existe(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        banheiro(c, t)
        elipse(c, 500, 660, 150, 220, 0xbfefff, 14); linha(c, (420, 560), (470, 500), 0xffffff, 14)
        maria(c, 250, 1085, 1.1, t, mouth='flat', look=(0, 1), hr=(60, -170))
        c.drawCircle(560, 900, 60, P(0xbfefff, .6)); c.drawCircle(560, 900, 60, P(INK, stroke=12)); linha(c, (600, 944), (670, 1020), INK, 26)
    tit(c, u-.1, 'ISSO EXISTE!')
    selo(c, 'PRECISAM SE EXAMINAR TODO DIA', 360, 320, u-Q(7, 'examinar')+.4, tam=36)

def p_inteiro(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        raios(c, t, 0x1d6f55, 0x52c98a, 360, 800)
        forma(c, [(360, 480), (610, 580), (560, 900), (360, 1060), (160, 900), (110, 580)], 0xffd83d, 14)
        guy(c, 360, 1010, 1.0, t, mouth='happy', sombra=False, hr=(130, -310))
    tit(c, u-.1, 'DOR PROTEGE')

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 900):
        banheiro(c, t)
        guy(c, 360, 1085, 1.15, t, mouth='o', eye=1.5, look=(0, 1), brow=1.0)
        for i in range(30):
            k = (u*1.2+i/30) % 1; c.drawCircle(200+(i*53) % 320, 420+k*640, 7, P(0x52c4ff, .8))
        c.drawCircle(400, 970, 34+6*math.sin(t*6), P(0xe2493f, .75))
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)

def ex(c, t, u): c.save(); c.translate(590, 700); sirene(c, 0, 0, t); c.restore()

PLANOS = [(0.0, p_topada), (A(2), p_super), (A(3), p_alarme), (A(4), p_panela), (A(5), p_osso), (A(6), p_barriga),
          (A(6, 'bolha'), p_bolha), (A(7), p_existe), (A(8), p_inteiro), (A(9), p_japensou), (A(9, 'Me'), fim(sala, 'QUAL DOR', 'VOCÊ APAGARIA?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    raios(c, .5, 0x4a1a2a, 0x9a3a3a, 360, 800)
    c.save(); c.translate(360, 600); c.scale(1.3, 1.3); sirene(c, 0, 0, .4, False); c.restore()
    guy(c, 360, 1150, 1.2, .4, mouth='happy', hr=(130, -300))
    tit(c, 1.0, 'SEM SENTIR', 'DOR', y=190)

def SONS(): return sons(PLANOS)
