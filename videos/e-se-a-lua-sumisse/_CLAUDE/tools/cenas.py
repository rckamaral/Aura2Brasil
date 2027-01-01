SAIDA = 'e-se-a-lua-sumisse_v01.mp4'

def campo(c, t, luz=1.0, cidade_longe=True):
    noite(c, t)
    forma(c, [(-60, 900), (130, 780), (330, 900), (520, 760), (780, 900), (780, H+60), (-60, H+60)], 0x1c3b52, 6)
    if cidade_longe:
        for i, (x, h) in enumerate(((560, 60), (590, 95), (622, 50), (650, 75))):
            caixa(c, x, 862-h, 28, h, 0x26305c, 4, 4); glow(c, x+14, 862-h+20, 26, 0xffe9a0, .7)
    forma(c, [(-60, 930), (200, 895), (480, 940), (780, 900), (780, H+60), (-60, H+60)], 0x24584a, 7)
    arvore(c, 110, 940, 1.0, .03*math.sin(t*2))
    if luz < 1: c.drawRect(skia.Rect.MakeWH(W, H), P(0x02040f, .55*(1-luz)))

def tartaruga(c, x, y, s, ang, t):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for dx, dy, f in ((-34, -20, 0), (34, -20, 2), (-34, 22, 2), (34, 22, 0)):
        oval(c, dx, dy+math.sin(t*10+f)*7, 15, 9, P(0x6fbf73)); oval(c, dx, dy+math.sin(t*10+f)*7, 15, 9, P(INK, stroke=4))
    c.drawCircle(0, -46, 17, P(0x6fbf73)); c.drawCircle(0, -46, 17, P(INK, stroke=4))
    for d in (-6, 6): c.drawCircle(d, -51, 3.5, P(INK))
    oval(c, 0, 0, 34, 42, P(0x2f7d4f)); oval(c, 0, 0, 34, 42, P(INK, stroke=5)); oval(c, 0, 0, 17, 23, P(0x3f9a62)); oval(c, 0, 0, 17, 23, P(INK, stroke=3))
    c.restore()

def beira(c, t, nivel, luar=1.0):
    noite(c, t)
    rect(c, -60, 560, W+120, 500, P(0x123a6e)); c.drawLine(-60, 560, W+60, 560, P(INK, stroke=6))
    if luar > .02:
        for i in range(10): rect(c, 500-(i*9) % 50-i*3, 575+i*28, 70+(i*17) % 60, 9, P(0xdfe8ff, .55*luar), 4)
    for i in range(16):
        x, y = (i*197+t*35) % (W+100)-50, 590+(i*83) % 260
        quad(c, (x, y), (x+24, y-11), (x+48, y), P(0x6aa8e8, stroke=5))
    y = nivel
    path = skia.Path(); path.moveTo(-60, y)
    for i in range(14): path.quadTo(-60+i*62+31, y+(-22 if i % 2 else 22)*math.sin(t*3), -60+(i+1)*62, y)
    path.lineTo(W+60, H+60); path.lineTo(-60, H+60); path.close()
    c.drawPath(path, P(0xc9a86a)); c.drawPath(path, P(INK, stroke=7))
    c.drawPath(path, P(0xffffff, .5, stroke=3))

def s1(c, t, u, d):
    some = Q(1, 'desaparecesse')+.4
    a = 1-clamp((u-some)/.5)
    with cam(c, 1.0+.09*ease(u/d), 360, 700):
        campo(c, t, a)
        lua(c, 450, 520, 110, a)
        if a < 1:
            for i in range(24):
                g = i*TAU/24; q = 120+(u-some)*120
                c.drawCircle(450+math.cos(g)*q, 520+math.sin(g)*q, 5, P(0xffffff, .8*(1-clamp((u-some)/1.2))))
        guy(c, 290, 1055, .7, t, mouth='o' if u > some else 'smile', eye=1.35 if u > some else 1.0, brow=1.0 if u > some else 0, look=(1, -1), hr=(140, -330))
    letreiro(c, 'E SE A LUA', 360, 160, u+.2, 104, 0xffffff)
    letreiro(c, 'DESAPARECESSE?', 360, 280, u-Q(1, 'desaparecesse')+.2, 88)
    selo(c, 'MUDA MUITA COISA', 360, 420, u-Q(1, 'mas')+.1, tam=52)

def s2(c, t, u, d):
    esc = ease(u/(Q(2, 'escuridão')+.6))
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        campo(c, t, 1-.9*esc)
        cone = skia.Path(); cone.moveTo(470, 838); cone.lineTo(780, 930); cone.lineTo(780, 1100); cone.close()
        c.drawPath(cone, P(0xfff1a8, .3+.05*math.sin(t*9)))
        guy(c, 350, 1055, .72, t, mouth='grit', brow=.9, eye=1.3, look=(1, .2), hr=(150, -235))
        caixa(c, 432, 825, 56, 30, 0x8a93b8, 8, 5); glow(c, 490, 840, 50, 0xfff1a8, .8)
    letreiro(c, 'NOITE MUITO', 360, 160, u-.1, 96, 0xffffff)
    letreiro(c, 'MAIS ESCURA', 360, 280, u-Q(2, 'escuridão')+.2, 100)
    selo(c, 'LONGE DAS CIDADES', 360, 420, u-Q(2, 'longe')+.1, tam=48)

def s3(c, t, u, d):
    tart = Q(3, 'tartarugas'); mar = Q(3, 'mar')
    perde = ease((u-tart)/2.0)
    with cam(c, 1.0+.08*ease(u/d), 360, 900):
        beira(c, t, 800, 1-perde)
        lua(c, 560, 470, 56, 1-perde)
        forma(c, [(20, 1000), (95, 955), (190, 1000)], 0xe6c98c, 5)
        for i, (x, y, ang) in enumerate(((160, 960, -110), (330, 1010, 40), (500, 950, 150), (610, 1040, -30), (260, 890, 100))):
            # caminho contínuo: soma passinhos, sem nunca voltar ao ponto de partida
            px, py, g, dt = x, y, math.radians(55), 1/30
            for k in range(int(u/dt)+1):
                q = ease((k*dt-tart)/2.0)
                g = math.radians(mix(55, ang, q))
                px += math.sin(g)*17*dt; py -= math.cos(g)*17*dt
            tartaruga(c, px, py, .75, math.degrees(g), t+i)
    letreiro(c, 'ANIMAIS SE GUIAM', 360, 150, u-.1, 70, 0xffffff)
    letreiro(c, 'PELA LUZ DA LUA', 360, 250, u-.5, 74)
    if u > mar: selo(c, 'CADÊ O MAR?', 360, 390, u-mar, 0xe2493f, 0xffffff, 58)

def s4(c, t, u, d):
    sobe = math.sin(u*2.6)
    with cam(c, 1.0+.06*ease(u/d), 360, 750):
        nivel = 850+sobe*80
        beira(c, t, nivel)
        lua(c, 360, 480, 84)
        for x in (110, 610):
            y = 690+sobe*40
            c.drawLine(x, y+55, x, y-55, P(INK, stroke=34)); c.drawLine(x, y+55, x, y-55, P(AMARELO, stroke=20))
            s_ = -1 if math.cos(u*2.6) < 0 else 1
            forma(c, [(x-38, y+s_*50), (x+38, y+s_*50), (x, y+s_*108)], AMARELO, 7)
        guy(c, 250, 1080, .55, t, mouth='o', hr=(120, -250))
    letreiro(c, 'E O MAR?', 360, 150, u-.1, 110, 0xffffff)
    letreiro(c, 'A LUA FAZ AS MARÉS', 360, 270, u-Q(4, 'Lua')+.2, 64)

def s5(c, t, u, d):
    sol_ = Q(5, 'Sol'); terco = Q(5, 'terço')
    k = ease((u-terco+.5)/1.0)
    with cam(c, 1.0+.05*ease(u/d), 360, 700):
        noite(c, t)
        sol(c, 560, 470, 70, t, pop((u-sol_+.3)/.4))
        caixa(c, 150, 455, 180, 575, 0x26306a, 30, 9)
        alt = 545*mix(1, 1/3, k)
        rect(c, 165, 1015-alt, 150, alt, P(0x35b6ff), 20)
        for i in range(5): quad(c, (175+i*28, 1015-alt), (189+i*28, 1003-alt+math.sin(t*6+i)*8), (203+i*28, 1015-alt), P(0xffffff, stroke=6))
        guy(c, 500, 1050, .62, t, mouth='smile' if u < terco else 'o', look=(-1, 0), hl=(-150, -300))
    letreiro(c, 'ELAS CONTINUAM', 360, 150, u-.1, 76, 0xffffff)
    letreiro(c, 'MAS BEM MAIS FRACAS', 360, 250, u-Q(5, 'mas')+.1, 62)
    if k > .1: selo(c, '1/3 DA FORÇA', 420, 370, u-terco+.3, tam=60)

def globo_piao(c, t, ang, comlua=1.0, cy=700):
    c.save(); c.translate(360, cy); c.rotate(ang)
    c.drawLine(0, -270, 0, 270, P(INK, stroke=24)); c.drawLine(0, -270, 0, 270, P(0xffffff, stroke=12))
    planeta(c, 0, 0, 180, t*.5, t)
    c.restore()

def s6(c, t, u, d):
    with cam(c, 1.0+.07*ease(u/d), 360, 700):
        noite(c, t)
        ang = 23+math.sin(t*2.2)*2
        globo_piao(c, t, ang, cy=730)
        x, y = 360+math.cos(t*.9)*280, 730+math.sin(t*.9)*110
        lua(c, x, y, 46)
        c.drawLine(360, 730, x, y, P(0xffffff, .45, stroke=6))
    letreiro(c, 'O PROBLEMA MAIOR', 360, 150, u-.1, 68, 0xffffff)
    letreiro(c, 'A LUA SEGURA A TERRA', 360, 250, u-Q(6, 'ajuda')+.2, 60)
    selo(c, 'COMO UM PIÃO', 360, 1045, u-Q(6, 'pião')+.4, tam=52)

def s7(c, t, u, d):
    incl = Q(7, 'inclinação'); clima = Q(7, 'milhões')
    amp = ease(u/(incl+.8))
    fase = int(u*.9) % 2
    with cam(c, 1.0+.07*ease(u/d), 360, 700):
        noite(c, t)
        if u > clima-.6:
            if fase:
                rect(c, -60, 930, W+120, H, P(0xeaf8ff)); neve(c, t, 90)
            else:
                rect(c, -60, 930, W+120, H, P(0xf2cf8b)); glow(c, 620, 500, 260, 0xff8a2e, .8)
            c.drawLine(-60, 930, W+60, 930, P(INK, stroke=7))
        globo_piao(c, t, 23+math.sin(u*2.4)*42*amp, cy=650)
    letreiro(c, 'SEM A LUA...', 360, 140, u-.1, 90, 0xffffff)
    letreiro(c, 'PODE BAMBEAR MAIS', 360, 250, u-incl+.3, 76, 0xff5a3d)
    selo(c, 'QUANTO? AINDA SE DISCUTE', 360, 1000, u-Q(7, 'discutem')+.3, tam=42)

def s8(c, t, u, d):
    afas = Q(8, 'afastando')
    k = ease((u-afas+.2)/(d-afas))
    with cam(c, 1.0+.05*ease(u/d), 360, 700):
        noite(c, t)
        planeta(c, 180, 780, 120, t*.3, t)
        x = mix(440, 590, k)
        lua(c, x, 560, mix(74, 56, k))
        c.drawLine(270, 700, x-70, 600, P(0xffffff, stroke=8))
        forma(c, [(x-70, 600), (x-112, 603), (x-90, 638)], 0xffffff, 4)
        guy(c, 470, 1055, .55, t, mouth='happy', hl=(-150, -320), hr=(150, -250))
    letreiro(c, 'CALMA!', 360, 160, u, 130, 0x52e07a)
    letreiro(c, 'ELA NÃO VAI SUMIR', 360, 280, u-.6, 68, 0xffffff)
    selo(c, '+ 3,8 CM POR ANO', 360, 400, u-Q(8, 'quase')+.3, tam=58)

def s9(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        campo(c, t)
        lua(c, 570, 600, 62)
        guy(c, 340, 1055, .7, t, mouth='happy', look=(.6, -.5), hr=(140, -340+math.sin(t*7)*20))
    pergunta(c, t, u, ['VOCÊ IA SENTIR', 'FALTA DELA?'], Q(9, 'segue'), 525)

SCENES = [(0.0, s1)] + [(L(n)-.1, f) for n, f in enumerate((s2, s3, s4, s5, s6, s7, s8, s9), start=2)]

def SONS():
    return [('baque', W_(1, 'desaparecesse')+.4), ('pop', W_(1, 'mas')), ('baque', W_(2, 'escuridão')), ('pop', W_(2, 'longe')),
            (784, W_(3, 'tartarugas')), ('pop', W_(3, 'mar')), (520, W_(4, 'marés')), ('pop', W_(5, 'Sol')), (390, W_(5, 'terço')),
            (587, W_(6, 'pião')), ('baque', W_(7, 'inclinação')), (330, W_(7, 'discutem')), (660, W_(8, 'Calma')), ('pop', W_(8, 'quase'))] + final()

def titulos(c, a, b, tag):
    letreiro(c, a, 360, 240, 1.0, 110, 0xffffff)
    letreiro(c, b, 360, 370, 1.0, 140)
    letreiro(c, tag, 360, 1010, 1.0, 92, 0xff5a3d)

def CAPA(c):
    campo(c, .5, .55); lua(c, 500, 600, 120)
    for i in range(16):
        g = i*TAU/16; c.drawCircle(500+math.cos(g)*170, 600+math.sin(g)*170, 7, P(0xffffff, .85))
    guy(c, 280, 930, .95, .4, mouth='o', eye=1.45, brow=1.0, look=(1, -1), hl=(-130, -310), hr=(150, -330))
    titulos(c, 'E SE A LUA', 'SUMISSE?', 'HOJE À NOITE')
