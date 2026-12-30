SAIDA = 'e-se-voce-caisse-num-buraco-pela-terra_v01.mp4'

def corte(c, t, cx, cy, R, tunel=True):
    glow(c, cx, cy, R*1.5, 0x63c8ff, .5)
    for q, cor in ((1.0, 0x2389e0), (.94, 0x9c5f34), (.80, 0xd9642e), (.55, 0xff9d2e), (.30, 0xffe14d)):
        c.drawCircle(cx, cy, R*q, P(cor)); c.drawCircle(cx, cy, R*q, P(INK, stroke=4))
    for g in (-2.5, -.6, .9, 2.3):
        forma(c, [(cx+math.cos(g+d)*R*q, cy+math.sin(g+d)*R*q) for d, q in ((-.3, 1), (0, 1.0), (.28, 1), (.2, .95), (-.18, .95))], 0x52c95a, 4)
    glow(c, cx, cy, R*.5, 0xfff1a8, .35+.1*math.sin(t*4))
    if tunel:
        rect(c, cx-R*.075, cy-R-4, R*.15, 2*R+8, P(0x151233))
        for d in (-1, 1): c.drawLine(cx+d*R*.075, cy-R, cx+d*R*.075, cy+R, P(0xdfe6ff, stroke=6))

def tunel(c, t, v, quente=0.0):
    vgrad(c, -60, H+60, [0x6e4530, 0x8a5a3c, 0x58361f], -60, W+120)
    r = random.Random(12)
    for _ in range(90):
        x, y = r.uniform(-40, W+40), (r.uniform(0, H+100)-v*t) % (H+100)-50
        oval(c, x, y, r.uniform(10, 30), r.uniform(8, 16), P(r.choice((0x4a2c18, 0xa06c48, 0x3d2414))))
    if quente > 0: c.drawRect(skia.Rect.MakeWH(W, H), P(0xff5a1f, .45*quente))
    rect(c, 150, -60, 420, H+120, P(0x151233))
    for x in (150, 570): c.drawLine(x, -60, x, H+60, P(INK, stroke=16)); c.drawLine(x, -60, x, H+60, P(0xdfe6ff, stroke=7))
    for i in range(7):
        y = (i*230-v*t) % 1610-100
        for x in (162, 530): caixa(c, x, y, 28, 70, 0x8a93b8, 10, 5)

def vento(c, t, a=.6):
    r = random.Random(9)
    for _ in range(14):
        x, v = r.uniform(190, 530), r.uniform(900, 1700); y = (r.uniform(0, 1400)-v*t) % 1400-60
        c.drawLine(x, y, x, y+r.uniform(50, 130), P(0xffffff, a*r.uniform(.3, .9), stroke=5))

def s1(c, t, u, d):
    preso = Q(1, 'preso')
    with cam(c, 1.0+.1*ease(u/d), 360, 700):
        espaco(c, t); corte(c, t, 360, 800, 260)
        guy(c, 272, 560, .5, t, mouth='o', eye=1.35, brow=1.0, look=(1, 1), lean=30, hl=(-130, -250), hr=(150, -190), sweat=True)
    letreiro(c, 'E SE VOCÊ PULASSE', 360, 140, u+.2, 74, 0xffffff)
    letreiro(c, 'NESSE BURACO?', 360, 250, u-Q(1, 'buraco')+.1, 92)
    k = pop((u-preso+.1)/.3)
    if k > 0: letreiro(c, '?', 360, 800, u-preso+.1, 180, 0xff5a3d)

def s2(c, t, u, d):
    vel = ease(u/d)
    salto = clamp(u/.7)
    with cam(c, 1.0+.06*ease(u/d), 360, 640):
        tunel(c, t, 300+900*vel); vento(c, t, vel)
        voa(c, 360, mix(230, 690, ease(salto)), .62, t, math.sin(t*3)*10, mouth='o', eye=1.3, brow=.8)
    letreiro(c, 'CADA VEZ', 360, 130, u-Q(2, 'cada')+.1, 90, 0xffffff)
    letreiro(c, 'MAIS RÁPIDO', 360, 240, u-Q(2, 'rápido')+.3, 96, 0xff5a3d)
    selo(c, f'{int(2000+9000*vel):,}'.replace(',', '.')+' km/h', 360, 1000, u-.8)

def s3(c, t, u, d):
    astro = Q(3, 'astronauta')
    with cam(c, 1.0+.1*ease(u/d), 360, 640):
        tunel(c, t, 1200); vento(c, t, .35)
        voa(c, 360, 660+math.sin(t*2)*24, .66, t, u*38, mouth='happy')
        # chapéu extra, maçã e relógio flutuando junto
        for i, (x, y) in enumerate(((220, 470), (505, 560), (240, 900))):
            yy = y+math.sin(t*2.3+i*2)*22
            if i == 0: c.drawCircle(x, yy, 34, P(0xff5a3d)); c.drawCircle(x, yy, 34, P(INK, stroke=6)); quad(c, (x, yy-32), (x+4, yy-52), (x+22, yy-56), P(0x3fb65a, stroke=10))
            elif i == 1: caixa(c, x-26, yy-40, 52, 80, 0x2a2e45, 10, 5); caixa(c, x-19, yy-30, 38, 56, 0x7cc8ee, 4, 3)
            else: oval(c, x, yy, 46, 24, P(0x8a5230)); oval(c, x, yy, 46, 24, P(INK, stroke=6))
    letreiro(c, 'SEM CHÃO', 360, 140, u-.1, 100, 0xffffff)
    letreiro(c, 'VOCÊ FLUTUA', 360, 260, u-Q(3, 'flutua')+.1, 96)
    selo(c, 'IGUAL ASTRONAUTA', 360, 1000, u-astro+.3, tam=50)

def s4(c, t, u, d):
    centro = Q(4, 'centro')
    k = clamp(u/(centro+.2))
    with cam(c, 1.0+.05*ease(u/d), 360, 700):
        espaco(c, t); corte(c, t, 360, 700, 300)
        voa(c, 360, mix(420, 700, k*k*.4+k*.6), .2, t, mouth='o')
        if u > centro: glow(c, 360, 700, 140, 0xffffff, .5*math.exp(-(u-centro)*3))
    selo(c, f'{int(round(21*k))} MIN', 360, 180, 1.0, tam=96)
    letreiro(c, 'PELO CENTRO', 360, 320, u-centro+.3, 82, 0xffffff)
    selo(c, f'{int(28000*ease(k)):,}'.replace(',', '.')+' km/h', 360, 1045, u-Q(4, 'quase')+.3, tam=60)

def s5(c, t, u, d):
    sol_ = Q(5, 'Sol'); tun = Q(5, 'túnel'); ar = Q(5, 'ar')
    with cam(c, 1.0+.07*ease(u/d), 360, 700, math.sin(t*40)*3, 0):
        tunel(c, t, 700, 1.0)
        for x in (150, 570): glow(c, x, 700, 260, 0xff8a2e, .5+.2*math.sin(t*6))
        k = pop((u-tun+.1)/.35)
        voa(c, 360, 700+math.sin(t*2)*14, .5, t, math.sin(t*2)*8, mouth='o' if u < tun else 'smile', sweat=u < tun)
        if k > 0:
            c.drawCircle(360, 700, 165*k, P(0x9fe8ff, .22)); c.drawCircle(360, 700, 165*k, P(0xdff8ff, .9, stroke=9))
    if u < tun-.2:
        letreiro(c, 'QUENTE COMO', 360, 140, u-.2, 88, 0xffffff)
        letreiro(c, 'O SOL', 360, 260, u-sol_+.3, 130, 0xff9d3d)
        selo(c, '5.000 °C', 360, 1000, u-sol_, 0xe2493f, 0xffffff)
    else:
        letreiro(c, 'TÚNEL SUPER', 360, 140, u-tun+.2, 88, 0xffffff)
        letreiro(c, 'RESISTENTE', 360, 260, u-tun, 100, 0x8fe4ff)
        selo(c, 'E SEM AR', 360, 1000, u-ar+.3)

def s6(c, t, u, d):
    devagar = Q(6, 'velocidade')
    k = ease(u/d)
    with cam(c, 1.0+.05*ease(u/d), 360, 700):
        espaco(c, t); corte(c, t, 360, 700, 300)
        y = mix(720, 930, k)
        voa(c, 360, y, .2, t, mouth='o')
        for x in (250, 470):
            yy = 900+math.sin(t*6)*8
            c.drawLine(x, yy, x, yy-110, P(INK, stroke=34)); c.drawLine(x, yy, x, yy-110, P(0xff5a3d, stroke=20))
            forma(c, [(x-40, yy-105), (x+40, yy-105), (x, yy-165)], 0xff5a3d, 7)
    letreiro(c, 'A TERRA', 360, 160, u-.1, 90, 0xffffff)
    letreiro(c, 'PUXA DE VOLTA', 360, 275, u-Q(6, 'puxar')+.2, 86, 0xff5a3d)
    selo(c, f'{int(mix(28000, 8000, k)):,}'.replace(',', '.')+' km/h', 360, 1045, u-devagar+1.0, tam=60)

def s7(c, t, u, d):
    sai = Q(7, 'outro'); sp = Q(7, 'Partindo'); jp = Q(7, 'Japão')
    with cam(c, 1.0+.06*ease(u/d), 360, 750):
        ceu_dia(c, t)
        rect(c, -60, 700, W+120, H, P(0x2389e0)); c.drawLine(-60, 700, W+60, 700, P(INK, stroke=7))
        for i in range(22):
            x, y = (i*173+t*30) % (W+100)-50, 730+(i*97) % 420
            quad(c, (x, y), (x+26, y-12), (x+52, y), P(0xbfefff, stroke=6))
        forma(c, [(520, 705), (560, 640), (600, 600), (635, 655), (680, 705)], 0x52c95a, 6)
        forma(c, [(578, 622), (600, 600), (618, 630), (600, 622)], 0xffffff, 4)
        k = back(clamp((u-sai+.6)/.8))
        caixa(c, 250, 770, 220, 120, 0x8a93b8, 30, 8); oval(c, 360, 775, 110, 34, P(0x151233)); oval(c, 360, 775, 110, 34, P(INK, stroke=7))
        if u > sai-.6:
            voa(c, 360, mix(790, 520, k)+math.sin(t*3)*8, .5, t, math.sin(t*2)*8, mouth='happy')
    letreiro(c, '40 MINUTOS', 360, 140, u-Q(7, 'quarenta')+.1, 104)
    if u < sp: letreiro(c, 'DO OUTRO LADO', 360, 260, u-sai+.3, 80, 0xffffff)
    else: letreiro(c, 'PERTO DO JAPÃO', 360, 260, u-jp+.5, 80, 0xffffff)
    selo(c, 'DE SÃO PAULO', 360, 1000, u-sp)

def s8(c, t, u, d):
    cai = Q(8, 'cai'); sempre = Q(8, 'indo')
    with cam(c, 1.0+.05*ease(u/d), 360, 700):
        espaco(c, t); corte(c, t, 360, 700, 300)
        y = 700-math.cos(max(0, u-cai)*3.2)*285
        voa(c, 360, y, .22, t, 0 if u < cai else u*200, mouth='o', eye=1.3)
    letreiro(c, 'NÃO SEGUROU?', 360, 160, u-.2, 88, 0xffffff)
    letreiro(c, 'CAI DE NOVO', 360, 275, u-cai+.1, 96, 0xff5a3d)
    selo(c, 'INDO E VOLTANDO', 360, 1045, u-sempre+.1, tam=56)

def s9(c, t, u, d):
    mas = Q(9, 'Mas')
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        espaco(c, t); corte(c, t, 360, 1180, 270)
        guy(c, 360, 912, .66, t, mouth='happy' if u > mas else 'smile', hl=(-150, -300), hr=(150, -300) if u > mas else (118, -205))
    if u < mas:
        letreiro(c, 'CALMA!', 360, 200, u, 140, 0x52e07a)
        letreiro(c, 'ESSE BURACO NÃO EXISTE', 360, 330, u-.6, 56, 0xffffff)
    else:
        pergunta(c, t, u-mas, ['VOCÊ TERIA', 'CORAGEM?'], Q(9, 'segue')-mas)

SCENES = [(0.0, s1)] + [(L(n)-.1, f) for n, f in enumerate((s2, s3, s4, s5, s6, s7, s8, s9), start=2)]

def SONS():
    return [('baque', .1), ('pop', W_(1, 'buraco')), (520, W_(1, 'preso')), ('pop', W_(2, 'pula')), (660, W_(2, 'rápido')),
            ('pop', W_(3, 'flutua')), (880, W_(3, 'astronauta')), ('baque', W_(4, 'centro')), (587, W_(4, 'quase')),
            ('baque', W_(5, 'Sol')), (784, W_(5, 'túnel')), (390, W_(6, 'puxar')), ('pop', W_(7, 'outro')), (880, W_(7, 'Japão')),
            ('baque', W_(8, 'cai')), ('pop', W_(8, 'indo'))] + final()

def titulos(c, a, b, tag):
    letreiro(c, a, 360, 240, 1.0, 110, 0xffffff)
    letreiro(c, b, 360, 370, 1.0, 140)
    letreiro(c, tag, 360, 1010, 1.0, 92, 0xff5a3d)

def CAPA(c):
    espaco(c, .5); corte(c, .5, 360, 760, 250)
    voa(c, 360, 640, .55, .4, 18, mouth='o', eye=1.4, brow=1.0)
    titulos(c, 'UM BURACO', 'NA TERRA?', 'VOCÊ PULA?')
