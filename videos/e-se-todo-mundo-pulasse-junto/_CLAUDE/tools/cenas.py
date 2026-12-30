SAIDA = 'e-se-todo-mundo-pulasse-junto_v01.mp4'
CORES = (0xe2493f, 0x3d8bff, 0x52c95a, 0xffd83d, 0xc08bff, 0xff9d3d, 0x2fd0c8, 0xff6fb5)

def gente(c, x, y, s, i, bracos=0.0):
    cor = CORES[i % len(CORES)]
    c.save(); c.translate(x, y); c.scale(s, s)
    for d in (-9, 9): c.drawLine(d*.6, -30, d, 0, P(INK, stroke=11))
    for d in (-1, 1):
        c.drawLine(d*12, -58, d*mix(24, 26, bracos), mix(-30, -92, bracos), P(INK, stroke=10))
    rect(c, -15, -68, 30, 42, P(cor), 12); rect(c, -15, -68, 30, 42, P(INK, stroke=4), 12)
    c.drawCircle(0, -84, 17, P((0xf6e7cf, 0xc98a5a, 0x8a5a3c)[i % 3])); c.drawCircle(0, -84, 17, P(INK, stroke=4))
    for d in (-6, 6): c.drawCircle(d, -86, 2.6, P(INK))
    c.restore()

def multidao(c, t, y0, linhas, alt=0.0, s=1.0, bracos=0.0):
    i = 0
    for j in range(linhas):
        for k in range(-1, 12):
            i += 1
            x = k*66+(j % 2)*33+10
            gente(c, x, y0+j*46-alt+math.sin(t*5+i)*3, s*(.82+j*.05), i*7, bracos)

def mundo_gente(c, t, cx, cy, R, alt):
    planeta(c, cx, cy, R, t*.15, t)
    for i in range(30):
        g = i*TAU/30
        c.save(); c.translate(cx+math.cos(g)*(R+alt), cy+math.sin(g)*(R+alt)); c.rotate(math.degrees(g)+90)
        gente(c, 0, 0, .55, i, clamp(alt/40)); c.restore()

def pulo(u, per=1.1):
    return abs(math.sin(u*math.pi/per))

def s1(c, t, u, d):
    with cam(c, 1.0+.09*ease(u/d), 360, 720):
        espaco(c, t)
        mundo_gente(c, t, 360, 750, 220, 46*pulo(u))
    letreiro(c, 'E SE TODO MUNDO', 360, 140, u+.2, 76, 0xffffff)
    letreiro(c, 'PULASSE JUNTO?', 360, 250, u-Q(1, 'pulassem')+.1, 88)
    selo(c, 'A TERRA SAI DO LUGAR?', 360, 1045, u-Q(1, 'Será')+.1, tam=48)

def s2(c, t, u, d):
    bi = Q(2, 'oito'); sp = Q(2, 'região')
    k = ease(u/(bi+1.2))
    with cam(c, 1.0+.06*ease(u/d), 360, 750):
        ceu_dia(c, t)
        rect(c, -60, 560, W+120, H, P(0x8ed16a)); c.drawLine(-60, 560, W+60, 560, P(INK, stroke=7))
        n = int(k*12)
        for j in range(n):
            for q in range(-1, 12): gente(c, q*66+(j % 2)*33+10, 620+j*48, .72, j*13+q, 0)
    letreiro(c, 'JUNTANDO TODOS', 360, 140, u-.1, 78, 0xffffff)
    selo(c, f'{8.2*ease((u-bi+.6)/1.6):.1f} BILHÕES'.replace('.', ','), 360, 275, u-bi+.6, tam=70)
    if u > sp-.2: selo(c, 'CABEM NA GRANDE SP', 360, 400, u-sp+.2, 0xe2493f, 0xffffff, 50)

def s3(c, t, u, d):
    tres, dois, um, pula_ = Q(3, 'três'), Q(3, 'dois'), Q(3, 'um'), Q(3, 'pula')
    v = u-pula_
    alt = 90*math.sin(math.pi*clamp(v/.9)) if v > 0 else 0
    with cam(c, 1.0+.07*ease(u/d), 360, 850, 0, 16*math.sin(v*40)*math.exp(-max(0, v-.9)*6)*(v > .9)):
        ceu_dia(c, t)
        rect(c, -60, 640, W+120, H, P(0x8ed16a)); c.drawLine(-60, 640, W+60, 640, P(INK, stroke=7))
        multidao(c, t, 720, 4, alt, 1.0, clamp(alt/40))
        guy(c, 360, 1050-alt, .62, t, mouth='happy' if v > 0 else 'smile', hl=(-150, -330) if v > 0 else None, hr=(150, -330) if v > 0 else None, crouch=0 if v > -.3 else 0)
    letreiro(c, 'TODOS JUNTOS', 360, 140, u-.1, 90, 0xffffff)
    for ini, fim, s in ((tres, dois, '3'), (dois, um, '2'), (um, pula_, '1')):
        if ini <= u < fim: letreiro(c, s, 360, 340, u-ini+.12, 230, 0xff5a3d)
    if v >= 0: letreiro(c, 'PULA!', 360, 340, v+.1, 170, 0x52e07a)

def s4(c, t, u, d):
    peso = Q(4, 'pesada')
    k = back(clamp((u-peso+.8)/.9))
    with cam(c, 1.0+.05*ease(u/d), 360, 750):
        espaco(c, t)
        ang = mix(0, -16, k)
        forma(c, [(360, 800), (300, 1000), (420, 1000)], 0x8a93b8, 7)
        c.save(); c.translate(360, 800); c.rotate(ang)
        c.drawLine(-260, 0, 260, 0, P(INK, stroke=26)); c.drawLine(-260, 0, 260, 0, P(AMARELO, stroke=14))
        planeta(c, -200, -125, 115, t*.2, t)
        for i in range(22): gente(c, 130+(i % 6)*26, -12-(i//6)*30, .5, i)
        c.restore()
    letreiro(c, 'A TERRA', 360, 140, u-.1, 90, 0xffffff)
    letreiro(c, 'NEM PERCEBE', 360, 250, u-Q(4, 'percebe')+.3, 92)
    selo(c, '10 TRILHÕES DE VEZES', 360, 380, u-Q(4, 'trilhões')+.3, tam=50)
    selo(c, 'MAIS PESADA', 360, 1045, u-peso+.1, tam=58)

def s5(c, t, u, d):
    atomo = Q(5, 'átomo'); volta = Q(5, 'volta')
    with cam(c, 1.0+.07*ease(u/d), 360, 700):
        espaco(c, t)
        dx = math.sin(u*5)*3*(1 if u < volta else math.exp(-(u-volta)*3))
        planeta(c, 360+dx, 1220, 330, .15, t)
        cx, cy = 360, 640
        c.drawLine(cx+120, cy+120, cx+220, cy+240, P(INK, stroke=52)); c.drawLine(cx+120, cy+120, cx+220, cy+240, P(0x9c5f34, stroke=32))
        c.drawCircle(cx, cy, 170, P(0x171e4a)); c.drawCircle(cx, cy, 170, P(INK, stroke=30)); c.drawCircle(cx, cy, 170, P(0x8fe4ff, stroke=14))
        c.drawCircle(cx, cy, 26, P(0xff5a3d)); c.drawCircle(cx, cy, 26, P(INK, stroke=5))
        for i in range(3):
            c.save(); c.translate(cx, cy); c.rotate(i*60); oval(c, 0, 0, 125, 46, P(0xffffff, .8, stroke=5))
            a = t*3+i*2; c.drawCircle(math.cos(a)*125, math.sin(a)*46, 13, P(AMARELO)); c.restore()
    letreiro(c, 'ELA SE MEXE', 360, 140, u-.1, 90, 0xffffff)
    letreiro(c, 'MENOS QUE UM ÁTOMO', 360, 260, u-atomo+.8, 68)
    selo(c, 'E DEPOIS VOLTA', 360, 390, u-volta+.1, tam=52)

def s6(c, t, u, d):
    tre = Q(6, 'tremor'); bar = Q(6, 'barulho')
    f = clamp((u-tre+.2)/.3)*(1-.5*clamp((u-bar-1)/1.5))
    with cam(c, 1.0+.06*ease(u/d), 360, 800, math.sin(u*55)*13*f, math.sin(u*47)*8*f):
        cidade(c, t)
        r = random.Random(5)
        for i in range(26):
            x, y = r.uniform(0, W), r.uniform(900, 1060)
            c.drawCircle(x, y-((u*60+i*9) % 60), r.uniform(10, 28), P(0xd9c7a0, .6*f))
        guy(c, 360, 1050, .65, t, mouth='grit' if u > tre else 'smile', brow=.7, hl=(-70, -290) if u > bar else None, hr=(70, -290) if u > bar else None)
        if u > bar:
            for i in range(3):
                q = 90+((u*220+i*80) % 240)
                p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(360-q, 820-q, 2*q, 2*q), -40, 80); c.drawPath(p, P(0xffffff, .8, stroke=9))
                p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(360-q, 820-q, 2*q, 2*q), 140, 80); c.drawPath(p, P(0xffffff, .8, stroke=9))
    letreiro(c, 'UM TREMOR', 360, 140, u-tre+.3, 100, 0xffffff)
    letreiro(c, 'E MUITO BARULHO', 360, 260, u-bar+.2, 68, 0xff9d3d)
    selo(c, 'O PLANETA AGUENTA', 360, 390, u-Q(6, 'nada')+.1, tam=48)

def fila(c, t, u, anda=26):
    for j in range(5):
        for q in range(-1, 13):
            x = (q*62+(j % 2)*31+u*anda*(1 if j % 2 else -1)) % (W+120)-60
            gente(c, x, 700+j*78, .78+j*.06, j*11+q)

def s7(c, t, u, d):
    casa_ = Q(7, 'casa')
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        ceu_dia(c, t)
        rect(c, -60, 620, W+120, H, P(0xd9c7a0)); c.drawLine(-60, 620, W+60, 620, P(INK, stroke=7))
        fila(c, t, u)
        guy(c, 360, 1070, .6, t, mouth='flat' if u < casa_ else 'o', eye=1.3, brow=.6, sweat=True)
    letreiro(c, 'O PROBLEMA É', 360, 140, u-.1, 86, 0xffffff)
    letreiro(c, 'VOLTAR PRA CASA', 360, 260, u-casa_+.6, 78, 0xff5a3d)

def s8(c, t, u, d):
    onibus, comida, banh, anos = Q(8, 'ônibus'), Q(8, 'comida'), Q(8, 'banheiro'), Q(8, 'anos')
    with cam(c, 1.0+.06*ease(u/d), 360, 800):
        ceu_dia(c, t)
        rect(c, -60, 930, W+120, H, P(0x5a6080)); c.drawLine(-60, 930, W+60, 930, P(INK, stroke=7))
        y = 880+math.sin(t*9)*3
        caixa(c, 100, y-250, 520, 250, 0xffa62e, 40, 8)
        for i in range(5):
            caixa(c, 125+i*96, y-220, 80, 90, 0xbfefff, 10, 5)
            for k in range(2): gente(c, 150+i*96+k*30, y-105, .8, i*3+k)
        for x in (200, 520): c.drawCircle(x, y+5, 52, P(INK)); c.drawCircle(x, y+5, 20, P(0xaeb6c8))
        for i in range(8): gente(c, 180+i*52, y-258, .7, i*5, 1.0)
        for q in range(12): gente(c, q*64+20, 1075, .9, q*9)
    letreiro(c, 'NÃO TEM ÔNIBUS', 360, 140, u-onibus+.2, 78, 0xffffff)
    letreiro(c, 'NEM COMIDA', 360, 250, u-comida+.2, 92)
    letreiro(c, 'NEM BANHEIRO', 360, 360, u-banh+.2, 86, 0xff5a3d)
    selo(c, 'MUITOS ANOS', 360, 470, u-anos+.3, tam=58)

def s9(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        espaco(c, t)
        mundo_gente(c, t, 360, 1180, 270, 18*pulo(u))
        guy(c, 360, 912, .66, t, mouth='happy', hl=(-150, -330+math.sin(t*7)*18), sombra=False)
    pergunta(c, t, u, ['QUEM VOCÊ IA', 'QUERER DO LADO?'], Q(9, 'segue'))

SCENES = [(0.0, s1)] + [(L(n)-.1, f) for n, f in enumerate((s2, s3, s4, s5, s6, s7, s8, s9), start=2)]

def SONS():
    return [('pop', W_(1, 'pulassem')), ('baque', W_(1, 'Será')), ('pop', W_(2, 'oito')), ('pop', W_(2, 'região')),
            ('tique', W_(3, 'três')), ('tique', W_(3, 'dois')), ('tique', W_(3, 'um')), (880, W_(3, 'pula')), ('baque', W_(3, 'pula')+.9),
            (520, W_(4, 'percebe')), ('baque', W_(4, 'pesada')), (880, W_(5, 'átomo')), ('pop', W_(5, 'volta')),
            ('baque', W_(6, 'tremor')), ('baque', W_(6, 'barulho')), ('pop', W_(7, 'casa')),
            ('pop', W_(8, 'ônibus')), ('pop', W_(8, 'comida')), ('pop', W_(8, 'banheiro')), (390, W_(8, 'anos'))] + final()

def titulos(c, a, b, tag):
    letreiro(c, a, 360, 240, 1.0, 110, 0xffffff)
    letreiro(c, b, 360, 370, 1.0, 140)
    letreiro(c, tag, 360, 1010, 1.0, 92, 0xff5a3d)

def CAPA(c):
    espaco(c, .5); mundo_gente(c, .4, 360, 850, 180, 40)
    guy(c, 360, 632, .42, .4, mouth='happy', hl=(-150, -330), hr=(150, -330), sombra=False)
    titulos(c, 'TODO MUNDO', 'PULANDO!', 'A TERRA MEXE?')
