carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-chovesse-um-ano-sem-parar_v01.mp4'

def nuvem(c, x, y, s, cor=0x6b7290):
    for dx, dy, r in ((-70, 10, 48), (-10, -20, 70), (60, 6, 54), (0, 26, 56)): bola(c, x+dx*s, y+dy*s, r*s, cor, 7)
    for dx, dy, r in ((-70, 10, 42), (-10, -20, 64), (60, 6, 48), (0, 26, 50)): c.drawCircle(x+dx*s, y+dy*s, r*s, P(cor))

def cinza(c, t, chao_cor=0x5a6478):
    vgrad(c, -60, H+60, [0x4a5578, 0x8a93b8], -60, W+120)
    for i in range(5): nuvem(c, (i*190+t*14) % 960-120, 430+i % 2*50, 1.0)
    chao(c, 960, chao_cor)

def chuva(c, t, n=80, a=.7):
    for i in range(n):
        x = (i*97+t*60) % 780-30; y = (i*163+t*900) % 1340-40
        c.drawLine(x, y, x-8, y+34, P(0xcfe8ff, a, stroke=5))

def agua(c, y, t, cor=0x8a7a5a, a=1.0):
    p = skia.Path(); p.moveTo(-60, y)
    for i in range(10): p.quadTo(-20+i*90, y-18+math.sin(t*3+i*2)*14, 30+i*90, y)
    p.lineTo(800, H+60); p.lineTo(-60, H+60); p.close()
    c.drawPath(p, P(cor, a)); c.drawPath(p, P(0xffffff, stroke=6))

def guarda(c, x, y, s=1.0):
    linha(c, (x, y), (x, y-170*s), INK, 14)
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x-150*s, y-250*s, x+150*s, y-90*s), 180, 180); p.close()
    c.drawPath(p, P(0xe2493f)); c.drawPath(p, P(INK, stroke=9))

def p_sai(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        cinza(c, t)
        casa(c, 130, 960, 1.6, t)
        x = mix(200, 420, ease(u/2.5))
        guy(c, x, 1085, .95, t, mouth='happy', walk=u < 2.5, hr=(100, -250))
        guarda(c, x+100*.95, 1085-250*.95, .95)
        chuva(c, t, int(20+60*ease(u/d)))
    if u < Q(1, 'sem'): tit(c, u+.15, 'SÓ UMA', 'GAROA...')
    else: tit(c, u-Q(1, 'sem'), '1 ANO', 'DE CHUVA!', ca=VERMELHO)

def p_semana(c, t, u, d):
    k = ease((u-.5)/max(1, d-1.5))
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        rua(c, t); rect(c, -60, -60, W+120, 1020, P(0x2a3050, .35))
        for i in range(3): nuvem(c, 120+i*250, 430, .9)
        agua(c, 1080-k*190, t)
        carro(c, 230, 1100-k*190+math.sin(t*2)*10, 1.6, 0x3d8bff, math.sin(t*1.5)*6)
        chuva(c, t)
    tit(c, u-.1, 'RUA VIROU', 'RIO')
    selo(c, '1ª SEMANA', 360, 440, u-.4, tam=46)

def p_morro(c, t, u, d):
    k = ease((u-Q(3, 'deslizamentos')+1.0)/1.6)
    with cam(c, 1.0+.1*ease(u/d), 360, 850, math.sin(t*40)*8*k*(k < 1)):
        cinza(c, t, 0x7a5a3c)
        forma(c, [(-60, 960), (300, 520), (780, 960)], 0x6a8a4a, 9)
        forma(c, [(250, 570), (300, 520), (350, 570), (340+k*200, 640+k*260), (240+k*120, 660+k*250)], 0x8a5a3c, 8)
        for i in range(7): bola(c, 290+i*34+k*130, 620+k*250+i % 3*26, 22+i % 3*8, 0x7a4a2a, 6)
        casa(c, 620, 960, 1.0, t)
        chuva(c, t)
    tit(c, u-.1, 'TERRA', 'ENCHARCADA')
    selo(c, 'DESLIZAMENTOS', 360, 440, u-Q(3, 'deslizamentos')+.3, tam=46)

def p_planta(c, t, u, d):
    k = ease((u-.6)/max(1, d-1.5))
    with cam(c, 1.0+.14*ease(u/d), 360, 900):
        cinza(c, t, 0x6a5a4a)
        for i in range(6):
            x = 80+i*112
            quad(c, (x, 1050), (x+k*30, 900), (x+k*80, 850+k*130), P(0x3f9e4a if k < .5 else 0x8a7a3a, stroke=16))
            for l in (-1, 1): elipse(c, x+k*30+l*32, 940+k*50, 30, 14, 0x52c95a if k < .5 else 0xb8a05a, 5)
        agua(c, 1110-k*90, t, 0x7a8a9a, .75)
        chuva(c, t)
    tit(c, u-.1, 'SEM SOL,', 'SEM COLHEITA')

def p_mofo(c, t, u, d):
    mole = u > Q(5, 'biscoito')-.2
    with cam(c, 1.0+.16*ease(u/d), 360, 800):
        sala(c, t, False, sofa=False, deco=False, parede=[0xb8b89a, 0xd8d8b8])
        for i in range(34):
            r = random.Random(i); k = pop((u-i*.12)/.4)
            if k > 0: c.drawCircle(r.uniform(-20, 400), r.uniform(420, 900), r.uniform(12, 40)*k, P(0x4a6a3a, .7))
        linha(c, (30, 520), (330, 520), INK, 8)
        for i, cor in enumerate((0x3d8bff, 0xe2493f)):
            caixa(c, 60+i*140, 524, 100, 130, cor, 14, 7)
            c.drawCircle(110+i*140, 660+((u*150+i*60) % 260), 10, P(0x52c4ff))
        guy(c, 460, 1085, 1.1, t, mouth='sad' if not mole else 'o', eye=1.0 if not mole else 1.4, hr=(130, -270))
        c.save(); c.translate(460+1.1*130, 1085-1.1*270)
        if mole: c.rotate(30)
        bola(c, 0, 0, 42, 0xd9a05a, 7)
        for dx, dy in ((-12, -10), (14, 4), (-6, 16)): c.drawCircle(dx, dy, 6, P(0x6b3a22))
        if mole: elipse(c, 0, 50, 22, 30, 0xd9a05a, 6)
        c.restore()
    if not mole: tit(c, u-.1, 'MOFO EM TUDO')
    else: tit(c, u-Q(5, 'biscoito')+.2, 'BISCOITO', 'MOLE!', ca=VERMELHO)

def barco(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(math.sin(t*2)*4); c.scale(s, s)
    forma(c, [(-170, -40), (170, -40), (110, 46), (-120, 46)], 0x9c5f34, 9); c.restore()

def p_barco(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        cinza(c, t)
        for i, x in enumerate((90, 640)): predio(c, x-80, 1000, 180, 420-i*80, 0x6a7090, i+3)
        agua(c, 900, t)
        x = mix(160, 520, u/d)
        guy(c, x, 990+math.sin(t*2)*8, .75, t, mouth='flat', sombra=False, legs=True, hr=(120, -200+math.sin(t*4)*30))
        linha(c, (x+90, 840+math.sin(t*4)*22), (x+170, 1010), 0x6b3a22, 16); barco(c, x, 960+math.sin(t*2)*8, 1.0, t)
        chuva(c, t)
    tit(c, u-.1, 'VÁ DE BARCO')
    selo(c, 'LUZ FALHANDO', 360, 320, u-.6, tam=46)

def p_bichos(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 900, math.sin(t*34)*3):
        cinza(c, t)
        forma(c, [(60, 800), (360, 660), (660, 800)], 0x9c5f34, 9)
        for x in (100, 620): linha(c, (x, 800), (x, 1060), 0x6b3a22, 22)
        cachorro(c, 270, 1020, 1.9, 0, t*.2)
        c.save(); c.translate(490, 1040); elipse(c, 0, 0, 70, 50, 0x8a93b8); bola(c, 40, -46, 36, 0x8a93b8)
        for dx in (22, 58): forma(c, [(dx-14, -72), (dx, -108), (dx+14, -72)], 0x8a93b8, 6)
        for dx in (30, 52): c.drawCircle(dx, -48, 6, P(INK))
        c.restore()
        chuva(c, t)
    tit(c, u-.1, 'E OS BICHOS?')

def p_triste(c, t, u, d):
    with cam(c, 1.0+.18*ease(u/d), 360, 800):
        sala(c, t, False, sofa=False, deco=False, parede=[0x5a6488, 0x8a93b8])
        janela(c, 390, 440, 250, 260, t, True)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(390, 440, 250, 260)); chuva(c, t, 90); c.restore()
        guy(c, 270, 1085, 1.15, t, mouth='sad', eye=.4, look=(1, 0), brow=.7, hl=(-60, -190), hr=(40, -260))
        if u > Q(7, 'sono'): zz(c, t, 330, 650)
    tit(c, u-.1, 'DESÂNIMO')
    selo(c, 'O SOL REGULA HUMOR E SONO', 360, 320, u-Q(7, 'humor')+.4, tam=40)

def p_calma(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        espaco(c, t)
        planeta(c, 360, 830, 250, .2+t*.06, t)
        nuvem(c, 200+math.sin(t)*20, 650, .8, 0xd9e4f5); nuvem(c, 520-math.sin(t)*20, 980, .7, 0xd9e4f5)
        guy(c, 360, 600, .5, t, mouth='happy', sombra=False, hr=(120, -330))
    tit(c, u-.1, 'CALMA!', ca=VERDE_T)
    selo(c, 'O SOL NÃO EVAPORA TANTO', 360, 320, u-Q(8, 'Sol')+.3, tam=40)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 750):
        vgrad(c, -60, H+60, [0xffd08a, 0xffe6b8], -60, W+120); chao(c, 940, 0x8a5a3c, 0x6b3f2c)
        caixa(c, 130, 420, 460, 430, 0x6a7090, 16, 14)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(136, 426, 448, 418)); chuva(c, t, 140); c.restore()
        linha(c, (360, 420), (360, 850), INK, 12)
        for i, (x, txt) in enumerate(((170, '🎂'), (360, '🎄'), (550, '☀'))):
            pass
        guy(c, 360, 1085, 1.0, t, mouth='sad', eye=1.2, hl=(-70, -260), hr=(70, -260))
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)
    for i, (w, txt) in enumerate((('aniversário', 'ANIVERSÁRIO'), ('Natal', 'NATAL'), ('férias', 'FÉRIAS'))):
        selo(c, txt, 360, 310+i*88, u-Q(9, w)+.1, tam=40)

def ex(c, t, u): guarda(c, 560, 1000, 1.0); chuva(c, t, 50)

PLANOS = [(0.0, p_sai), (A(2), p_semana), (A(3), p_morro), (A(4), p_planta), (A(5), p_mofo), (A(6), p_barco),
          (A(6, 'bichos'), p_bichos), (A(7), p_triste), (A(8), p_calma), (A(9), p_japensou), (A(9, 'Me'), fim(cinza, 'O QUE VOCÊ', 'FARIA EM CASA?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    cinza(c, .5); agua(c, 950, .5)
    guy(c, 360, 1120, 1.2, .4, mouth='o', eye=1.5, brow=1.0, hr=(100, -250)); guarda(c, 480, 820, 1.2)
    chuva(c, .5, 90)
    tit(c, 1.0, '1 ANO DE', 'CHUVA', y=190)

def SONS(): return sons(PLANOS)
