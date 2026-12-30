# Cenas do vídeo dos 5 segundos. Carregado por render.py.

def L(n): return T['shots'][n-1]['start']

NUMEROS = [('5', 'Cinco'), ('4', 'quatro'), ('3', 'três'), ('2', 'dois'), ('1', 'um')]

def c2(c, t, u, d):     # contagem
    ini = T['shots'][1]['start']-.1
    atual = [(n, W_(2, p)) for n, p in NUMEROS if W_(2, p) <= t+.06]
    k = len(atual)
    treme = (1 if k < 4 else 2.4)*k
    with cam(c, 1.0+.16*ease(u/d), 360, 800, math.sin(t*70)*treme*.8, math.cos(t*83)*treme*.5):
        cidade(c, t)
        arvore(c, 150, 960, .9); carro(c, 590, 1010, .85); cachorro(c, 150, 1048, .9, 0, 0)
        guy(c, 370, 1005, .72, t, mouth='grit' if k >= 4 else 'o', eye=1.25, brow=1.0, sweat=True, look=(0, -1),
            hl=(-150, -150-22*k), hr=(150, -150-22*k), crouch=5*k)
    if atual:
        n, quando = atual[-1]; q = t-quando+.06
        z = 1+.9*(1-ease(q/.18))
        c.save(); c.translate(360, 330); c.scale(z, z)
        cor = [0xffffff, 0xffffff, AMARELO, 0xff9d3d, 0xff4d3d][k-1]
        glow(c, 0, 0, 260, 0xffffff, .5)
        text(c, n, 6, 128, 340, INK, INK, 34); text(c, n, 0, 118, 340, cor, INK, 30)
        c.restore()

def c3(c, t, u, d):     # parou
    with cam(c, 1.0+.04*ease(u/d), 360, 640, math.sin(u*90)*26*math.exp(-u*6), 0):
        espaco(c, 3.0)
        R, cy = 235, 850
        planeta(c, 360, cy, R, (W_(2, 'para'))*.55, 0, True)
        guy(c, 360, cy-R+8, .46, 3.0, mouth='o', eye=1.35, brow=1.0, hl=(-130, -260), hr=(130, -260))
        for i in range(14):
            g = i*TAU/14; a, b = R+40+u*220, R+110+u*300
            c.drawLine(360+math.cos(g)*a, cy+math.sin(g)*a, 360+math.cos(g)*b, cy+math.sin(g)*b, P(0xffffff, clamp(1-u*1.6), stroke=12))
    c.drawRect(skia.Rect.MakeWH(W, H), P(0xffffff, clamp(1-u/.22)))
    letreiro(c, 'A TERRA PARA', 360, 230, u, 100, 0xff5a3d, -6)

def c4(c, t, u, d):     # só que você não parou
    v = max(0, u)
    with cam(c, 1.0+.05*ease(u/d), 360, 640, math.sin(u*55)*9, math.cos(u*47)*5):
        cidade(c, t, vento=1)
        arr = ease(v/1.2)
        arvore(c, 150+520*arr*1.1, 960-260*arr, .9, 1.0, 40*arr*2)
        carro(c, 140+640*ease(v/1.35), 1000-420*math.sin(min(1, v/1.35)*2.2), .85, 0x3d8bff, v*230)
        cachorro(c, 90+560*ease(v/1.6), 940-330*ease(v/1.1), .95, v*190, t)
        x = 170+330*ease(v/1.5); y = 1000-360*ease(v/.7)
        c.save(); c.translate(x, y-100); c.rotate(24+v*75); c.translate(-x, -(y-100))
        guy(c, x, y, .68, t, mouth='o', eye=1.35, brow=1.0, hl=(-170, -300), hr=(150, -130), fl=(-110, -40), fr=(70, -10), lean=12)
        c.restore()
        rastros(c, t, .9)
    letreiro(c, 'MAS VOCÊ', 360, 200, u, 100, 0xffffff)
    letreiro(c, 'NÃO!', 360, 330, u-(W_(2, 'não')-W_(2, 'mas'))+.05, 170)


def c5(c, t, u, d):     # a velocidade do chão no Brasil
    mil = W_(3, 'mil')-W_(3, 'Aqui')
    k = ease((u-mil+.5)/1.7)
    with cam(c, 1.0+.1*ease(u/d), 360, 560):
        espaco(c, t)
        R, cy = 260, 560
        giro = math.sin(u*.9)*.05
        planeta(c, 360, cy, R, giro, t, True)
        seta_giro(c, 360, cy, R+48, t*2.2)
        px, py = 360+(.08-giro)*R, cy+.06*R
        z = pop((u-.25)/.3)
        if z > 0:
            c.save(); c.translate(px, py); c.scale(z, z)
            c.drawCircle(0, -86, 40, P(0xe2493f)); forma(c, [(-26, -60), (26, -60), (0, 0)], 0xe2493f, 0); c.drawCircle(0, -86, 40, P(INK, stroke=6)); c.drawCircle(0, -86, 14, P(0xffffff))
            text(c, 'VOCÊ', 0, -140, 44, 0xffffff, INK, 10); c.restore()
    letreiro(c, 'NO BRASIL', 360, 150, u, 100, 0xffffff)
    # velocímetro
    z = pop((u-.9)/.35)
    if z > 0:
        c.save(); c.translate(360, 920); c.scale(z, z)
        caixa(c, -270, -78, 540, 172, 0x171e4a, 36, 8)
        for i in range(21):
            a = i/20
            rect(c, -236+i*23.2, -58, 16, 30, P((0x52e07a, 0xffd83d, 0xff5a3d)[min(2, int(a*3))], 1.0 if a <= k+.001 else .18), 5)
        text(c, f'{int(1500*k):,}'.replace(',', '.')+' km/h', 0, 62, 78, 0xffffff, INK, 8); c.restore()

def c6(c, t, u, d):     # você continua, mais rápido que um avião
    trava = max(0, W_(3, 'para')-W_(3, 'Quando'))
    with cam(c, 1.02, 360, 620, math.sin(u*48)*6, math.cos(u*39)*5):
        ceu_dia(c, t*14)
        for k in range(-1, 4):
            x = k*330-(u*520) % 330
            oval(c, x+120, 1085, 230, 120, P(0x6fc25a)); oval(c, x+120, 1085, 230, 120, P(INK, stroke=6))
        rect(c, -60, 1070, W+120, 260, P(0x6fc25a))
        for k in range(-1, 9):
            x = k*120-(u*900) % 120
            casa(c, x, 1100+(k % 3)*40, .34)
        rastros(c, t, .75, 20)
        pa = W_(3, 'mais', 1)-W_(3, 'Quando')
        aviao(c, mix(520, 250, ease((u-pa+.3)/1.8))-max(0, u-pa-.9)*330, 940, .95)
        x = mix(110, 390, ease(u/2.6)); y = 770+math.sin(u*7)*14
        c.save(); c.translate(x, y-100); c.rotate(68+math.sin(u*9)*5); c.translate(-x, -(y-100))
        guy(c, x, y, .62, t, mouth='happy' if u > pa+.8 else 'o', eye=1.3, brow=.8, hl=(-150, -330), hr=(150, -330), fl=(-60, -6), fr=(62, -18))
        c.restore()
    letreiro(c, 'VOCÊ CONTINUA', 360, 170, u-trava, 82, 0xffffff)
    letreiro(c, 'MAIS RÁPIDO', 360, 280, u-pa, 92)
    letreiro(c, 'QUE UM AVIÃO', 360, 380, u-pa-.45, 82)

def boneco_voando(c, x, y, s, t, rot, **face):
    c.save(); c.translate(x, y-100); c.rotate(rot); c.translate(-x, -(y-100))
    face.setdefault('mouth', 'o'); face.setdefault('eye', 1.3)
    guy(c, x, y, s, t, hl=(-150, -320), hr=(140, -200), fl=(-90, -20), fr=(70, -10), **face)
    c.restore()

def chao_cidade(c, t, ceu=None):
    ceu_dia(c, t)
    predio(c, 10, 930, 150, 330, 0xff9d6c, 1); predio(c, 560, 930, 160, 400, 0x8d7be0, 2)
    rect(c, -60, 925, W+120, H, P(0x8ed16a)); c.drawLine(-60, 925, W+60, 925, P(INK, stroke=7))

def s4(c, t, u, d):     # a casa sai voando
    voa = W_(5, 'arrancadas')-L(5)
    k = ease((u-voa+.5)/2.2)
    with cam(c, 1.0+.06*ease(u/d), 360, 640, math.sin(u*60)*(3+10*k), math.cos(u*51)*5*k):
        chao_cidade(c, t*6)
        caixa(c, 250, 905, 220, 40, 0x9a9fb5, 6, 6)          # alicerce que fica
        x, y, rot = mix(360, 500, k), mix(915, 520, k), 24*k+math.sin(u*9)*3*k
        casa(c, x, y, 1.45, t, rot)
        if k < .25:
            guy(c, 140, 1005, .62, t, mouth='o', eye=1.2, look=(1, -.3), hr=(120, -250))
        else:
            r = random.Random(5)
            for i, cor in enumerate((0x3d8bff, 0xe2493f, 0x52c95a, 0xffd83d, 0xc98a52, 0x8d7be0, 0xffffff, 0x3fb6c8)):
                q = clamp((u-voa-.1-i*.12)/1.6)
                if q <= 0: continue
                c.save(); c.translate(x-60+q*r.uniform(160, 420), y-90+r.uniform(-190, 120)*q); c.rotate(q*r.uniform(-500, 500))
                if i % 3 == 0: caixa(c, -36, -22, 72, 44, cor, 12, 5)        # sofá
                elif i % 3 == 1: caixa(c, -28, -34, 56, 68, cor, 6, 5); c.drawCircle(0, 0, 12, P(0xffffff))  # tv, geladeira
                else: oval(c, 0, 0, 30, 18, P(cor)); oval(c, 0, 0, 30, 18, P(INK, stroke=5))
                c.restore()
            boneco_voando(c, mix(140, 250, k), mix(1005, 760, k), .62, t, -18+u*55)
        if k > .1: rastros(c, t, .8*k)
    letreiro(c, 'AS CASAS VOAM', 360, 290, u-voa+.4, 86, 0xff5a3d)


def xis(c, x, y, k, r=52):
    if k <= 0: return
    z = pop(k/.22)
    for cor, w in ((INK, 36), (0xff3b30, 22)):
        c.drawLine(x-r*z, y-r*z, x+r*z, y+r*z, P(cor, stroke=w)); c.drawLine(x+r*z, y-r*z, x-r*z, y+r*z, P(cor, stroke=w))

def s5(c, t, u, d):     # no porão: segura, mas o vento leva a cidade
    vento = W_(6, 'vento')-L(6)
    arr = W_(6, 'varrendo')-L(6)
    k = clamp((u-vento)/1.0)
    with cam(c, 1.0+.08*ease(u/d), 360, 700, math.sin(u*47)*7*k, math.cos(u*38)*4*k):
        vgrad(c, -60, 700, [0x6d86c9, 0xcfd8ee], -60, W+120)
        for i in range(5):
            x = (i*230-u*(120+600*k)) % (W+300)-150; nuvem(c, x, 150+i*55, 1.0)
        # prédios que tombam e voam
        for i, (x, w, h, cor) in enumerate(((60, 140, 260, 0xff9d6c), (250, 130, 330, 0x8d7be0), (430, 150, 230, 0x58b8d8), (600, 120, 300, 0xf2c14e))):
            q = ease((u-arr-i*.18)/1.3)
            c.save(); c.translate(x+w/2+q*520, 660-q*330); c.rotate(q*(70+i*30)); c.translate(-(x+w/2), -660)
            predio(c, x, 660, w, h, cor, i+3); c.restore()
        arvore(c, 200+ease((u-vento)/1.4)*560, 665-ease((u-vento)/1.4)*260, .7, 1.0, k*40+ease((u-vento)/1.4)*220)
        carro(c, 80+ease((u-arr)/1.3)*800, 660-ease((u-arr)/1.3)*420, .7, 0x3d8bff, ease((u-arr)/1.3)*400)
        if k: rastros(c, t, .85*k, 22)
        # corte do terreno com o porão
        rect(c, -60, 660, W+120, 40, P(0x8ed16a)); c.drawLine(-60, 660, W+60, 660, P(INK, stroke=7))
        rect(c, -60, 700, W+120, H, P(0x8a5a3c))
        r = random.Random(12)
        for _ in range(70): oval(c, r.uniform(0, W), r.uniform(715, 1280), r.uniform(6, 20), r.uniform(5, 13), P(r.choice((0x6e4530, 0xa87350)), .9))
        caixa(c, 130, 730, 460, 320, 0x454a66, 18, 9)
        rect(c, 320, 690, 110, 46, P(0x2a2e45)); caixa(c, 300, 672, 150, 26, 0xc98a52, 6, 6)
        for y in range(760, 1040, 44): c.drawLine(470, y, 530, y, P(0xc98a52, stroke=10))
        c.drawLine(470, 735, 470, 1045, P(INK, stroke=8)); c.drawLine(530, 735, 530, 1045, P(INK, stroke=8))
        caixa(c, 150, 950, 80, 90, 0xb9773f, 6, 5); caixa(c, 232, 985, 60, 55, 0xd9995a, 6, 5)
        for x in (170, 205, 240): caixa(c, x, 780, 26, 44, 0x8fd0a0, 6, 4)
        c.drawLine(155, 826, 290, 826, P(INK, stroke=8))
        glow(c, 360, 780, 260, 0xffd27a, .45); c.drawLine(360, 735, 360, 770, P(INK, stroke=5)); c.drawCircle(360, 782, 15, P(0xfff3b0))
        c.drawLine(372, 915, 470, 915, P(INK, stroke=16))                  # barra em que ele se agarra
        guy(c, 385, 1042, .62, t, hr=(135, -205), hl=(100, -175), mouth='grit', eye=1.15, brow=.9, look=(0, -1), sweat=True)
    letreiro(c, 'VEM O VENTO', 360, 290, u-vento+.2, 92, 0xffffff)
    letreiro(c, 'ARRASA CIDADES', 360, 395, u-arr, 80)


def onda(c, t, x, alt, cor, base=1000):
    path = skia.Path(); path.moveTo(-80, H+40); path.lineTo(-80, base-alt*.75)
    path.cubicTo(x*.5-80, base-alt*.9, x-60, base-alt*1.25, x+90, base-alt)
    path.cubicTo(x+210, base-alt*.78, x+170, base-alt*.45, x+80, base-alt*.55)
    path.cubicTo(x+120, base-alt*.25, x+150, base-60, x+260, base+20)
    path.lineTo(x+260, H+40); path.close()
    c.drawPath(path, P(cor)); c.drawPath(path, P(INK, stroke=8))
    for i in range(11):
        px = x+90-i*34; py = base-alt+math.sin(t*9+i)*9+i*7
        c.drawCircle(px, py, 24-i, P(0xffffff, .95))
    for i in range(1, 4):
        quad(c, (-60, base-alt*.55+i*70), (x*.55, base-alt*.7+i*70+math.sin(t*5+i)*16), (x+60, base-alt*.5+i*60), P(0xbfefff, .6, stroke=9))

def s6(c, t, u, d):     # o mar não para
    vem = W_(7, 'ondas')-L(7)
    k = ease((u-vem+.3)/2.4)
    with cam(c, 1.0+.07*ease(u/d), 360, 700, math.sin(u*40)*8*k, 0):
        ceu_dia(c, t)
        for x, w, h, cor, sd in ((250, 110, 250, 0xff9d6c, 1), (380, 130, 340, 0x8d7be0, 2), (530, 120, 280, 0x58b8d8, 3), (660, 90, 210, 0xf2c14e, 4)):
            predio(c, x, 940, w, h, cor, sd)
        rect(c, -60, 935, W+120, H, P(0xf2cf8b)); c.drawLine(-60, 935, W+60, 935, P(INK, stroke=7))
        guy(c, 630, 1020, .5, t, mouth='o', eye=1.4, brow=1.0, look=(-1, -1), hl=(-120, -300), hr=(110, -300))
        onda(c, t, mix(-150, 330, k), mix(170, 690, k), 0x1f7fd6, 1010)
        onda(c, t+2, mix(-330, 130, k), mix(120, 400, k), 0x2f9be8, 1080)
    letreiro(c, 'O MAR AVANÇA', 360, 290, u-.2, 90, 0xffffff)
    letreiro(c, 'ONDAS GIGANTES', 360, 395, u-vem, 78)


def pinguim(c, x, y, s, t, fase=0):
    c.save(); c.translate(x, y); c.rotate(math.sin(t*3+fase)*5); c.scale(s, s)
    for dx in (-24, 24): oval(c, dx, 0, 22, 9, P(0xffa62e)); oval(c, dx, 0, 22, 9, P(INK, stroke=4))
    oval(c, 0, -66, 50, 68, P(0x25304f)); oval(c, 0, -66, 50, 68, P(INK, stroke=6))
    oval(c, 0, -52, 34, 50, P(0xffffff))
    for lado in (-1, 1):
        c.drawLine(lado*46, -86, lado*66, -44+math.sin(t*6+fase)*12, P(0x25304f, stroke=18))
        c.drawCircle(lado*16, -102, 11, P(0xffffff)); c.drawCircle(lado*16, -102, 5.5, P(INK))
    forma(c, [(-12, -86), (12, -86), (0, -68)], 0xffa62e, 4)
    c.restore()

def s7(c, t, u, d):     # perto do Polo Sul
    with cam(c, 1.0+.12*ease(u/d), 360, 780):
        vgrad(c, -60, H+60, [0x1b2a6b, 0x4a78c8, 0xbfe8ff], -60, W+120)
        for i, cor in enumerate((0x52f0b0, 0x7ad0ff, 0xc08bff)):          # aurora
            path = skia.Path(); path.moveTo(-60, 230+i*70)
            path.cubicTo(200, 110+i*60+math.sin(t+i)*50, 430, 380+i*40-math.sin(t*1.3+i)*50, 780, 190+i*80)
            c.drawPath(path, P(cor, .42, stroke=70, blur=26))
        for x, h, w in ((90, 330, 200), (330, 240, 170), (600, 370, 220)):
            forma(c, [(x-w, 900), (x, 900-h), (x+w, 900)], 0x9fd0ee, 6)
            forma(c, [(x-w*.33, 900-h*.67), (x, 900-h), (x+w*.33, 900-h*.67), (x+w*.1, 900-h*.72), (x-w*.08, 900-h*.62)], 0xffffff, 0)
        rect(c, -60, 890, W+120, H, P(0xf4fbff)); c.drawLine(-60, 890, W+60, 890, P(INK, stroke=7))
        for x, y in ((120, 1040), (520, 1100), (300, 1190), (650, 990)): oval(c, x, y, 70, 14, P(0xc7e4f7))
        guy(c, 355, 1000, .7, t, mouth='happy' if u > 2.2 else 'smile', hr=(130, -235+math.sin(u*8)*24) if u > 2.2 else None)
        pinguim(c, 160, 1010, 1.0, t, 0); pinguim(c, 545, 985, 1.15, t, 2); pinguim(c, 635, 1070, .7, t, 4)
        r = random.Random(6)
        for _ in range(90):
            x, y, v = r.uniform(0, W), r.uniform(0, H), r.uniform(40, 120)
            c.drawCircle((x+math.sin(t+y)*14) % W, (y+v*t) % H, r.uniform(2, 5), P(0xffffff, .9))
    letreiro(c, 'POLO SUL', 360, 170, u-(W_(10, 'Polo')-L(10))+.6, 120, 0xffffff)
    letreiro(c, 'A MELHOR CHANCE', 360, 290, u-(W_(10, 'melhor')-L(10)), 76)

def cronometro(c, x, y, s, txt, cor=AMARELO):
    c.save(); c.translate(x, y); c.scale(s, s)
    caixa(c, -16, -112, 32, 30, 0xaeb6c8, 6, 6)
    c.drawCircle(0, 0, 96, P(0xe2493f)); c.drawCircle(0, 0, 96, P(INK, stroke=8))
    c.drawCircle(0, 0, 76, P(0x171e4a)); c.drawCircle(0, 0, 76, P(INK, stroke=5))
    text(c, txt, 0, 18, 50, cor, INK, 6); c.restore()

def c1(c, t, u, d):     # e se a Terra parasse por 5 segundos?
    with cam(c, 1.0+.09*ease(u/d), 360, 620):
        espaco(c, t)
        R, cy = 235, 860
        planeta(c, 360, cy, R, t*.55, t, True)
        seta_giro(c, 360, cy, R+52, t)
        guy(c, 360, cy-R+8, .46*pop(u/.35), t, mouth='o' if u > 1.6 else 'smile', hl=(-130, -250), eye=1.15)
    letreiro(c, 'E SE A TERRA', 360, 130, u, 82, 0xffffff)
    letreiro(c, 'PARASSE?', 360, 240, u-(W_(1, 'parasse')-.15), 130)
    letreiro(c, 'POR 5 SEGUNDOS', 360, 345, u-(W_(1, 'por')-.1), 72, 0xff5a3d)
    q = u-(W_(1, 'cinco')-.15)
    if q > 0: cronometro(c, 590, 500, .85*pop(q/.25), '00:05')

def c1b(c, t, u, d):    # parece pouco... mas acaba com quase tudo
    mas = W_(1, 'Mas')-W_(1, 'Parece')
    k = clamp((u-mas)/.4)
    with cam(c, 1.0+.08*ease(u/d), 360, 700, math.sin(t*70)*12*k, math.cos(t*83)*8*k):
        cidade(c, t)
        arvore(c, 110, 960, .8); carro(c, 620, 1010, .75); cachorro(c, 150, 1050, .8, 0, 0)
        if k > 0: guy(c, 360, 1005, .72, t, mouth='o', eye=1.3, brow=1.0, sweat=True, hl=(-150, -280), hr=(150, -280))
        else: guy(c, 360, 1005, .72, t, mouth='smile', hl=(-135, -200), hr=(135, -200))
        cronometro(c, 360, 560+math.sin(t*4)*8, 1.1, '00:05')
    if k > 0: c.drawRect(skia.Rect.MakeWH(W, H), P(0xff2d1e, .22*k))
    if u < mas: letreiro(c, 'PARECE POUCO, NÉ?', 360, 220, u, 80, 0xffffff)
    else:
        letreiro(c, 'MAS ACABA COM', 360, 200, u-mas, 82, 0xffffff)
        letreiro(c, 'QUASE TUDO', 360, 310, u-mas-.3, 108, 0xff5a3d)

def cama(c, x, y, s, rot, t):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    caixa(c, -130, -92, 30, 120, 0x9c5f34, 8, 6); caixa(c, 104, -40, 26, 68, 0x9c5f34, 8, 6)
    caixa(c, -106, -34, 214, 44, 0xffffff, 14, 6); caixa(c, -96, -62, 66, 34, 0xbfefff, 14, 5)
    caixa(c, -36, -48, 146, 56, 0x3d8bff, 18, 6)
    for i in range(3): c.drawCircle(-6+i*44, -20, 9, P(AMARELO))
    c.restore()

def s_solto(c, t, u, d):     # o que está solto sai voando
    def q(p): return ease((u-(W_(4, p)-L(4))+.15)/1.5)
    k = clamp((u-.3)/.6)
    with cam(c, 1.0+.05*ease(u/d), 360, 640, math.sin(u*55)*6*k, math.cos(u*47)*4*k):
        cidade(c, t)
        a = q('carro'); carro(c, 150+620*a, 1000-520*a+math.sin(t*30)*2*k, .8, 0x3d8bff, a*260)
        a = q('cachorro'); cachorro(c, 330+420*a, 1040-500*a, .85, a*320, t)
        a = q('gente')
        if a > 0: boneco_voando(c, 420+240*a, 1005-340*a, .62, t, 20+a*200)
        else: guy(c, 420, 1005, .62, t, mouth='o', eye=1.2, look=(1, -.4), hr=(130, -230))
        a = q('cama'); cama(c, 600-430*a, 1010-430*a, .85, -a*140+math.sin(t*24)*1.5*k, t)
        rastros(c, t, .7*k)
    letreiro(c, 'TUDO SOLTO VOA', 360, 290, u-.3, 82, 0xffffff)
    for palavra, rotulo in (('cama', 'SUA CAMA!'), ('gente', 'GENTE'), ('cachorro', 'CACHORRO'), ('carro', 'CARRO')):
        ini = W_(4, palavra)-L(4)
        if u >= ini-.05:
            letreiro(c, rotulo, 360, 400, u-ini+.05, 84); break

def s_mapa(c, t, u, d):      # a 2 km de onde começou
    ini = W_(8, 'segurasse')-L(8); fim = W_(8, 'começou')-L(8)
    k = ease((u-ini)/max(.5, fim-ini))
    with cam(c, 1.0+.07*ease(u/d), 360, 700):
        rect(c, -60, -60, W+120, H+120, P(0x8ed16a))
        r = random.Random(9)
        for gx in range(-1, 6):
            for gy in range(-1, 10):
                x, y = gx*150+20, gy*150+20
                if r.random() < .2:
                    c.drawCircle(x+55, y+55, 42, P(0x3fb65a)); c.drawCircle(x+55, y+55, 42, P(INK, stroke=4))
                else:
                    for i in range(2): caixa(c, x+8+i*58, y+14+r.uniform(0, 30), 48, 62, r.choice((0xffd9a0, 0xff9d6c, 0xbcb9ec, 0xaecbe8)), 8, 4)
        for gx in range(6): rect(c, gx*150-8, -60, 30, H+120, P(0x5a6080))
        for gy in range(10): rect(c, -60, gy*150-8, W+120, 30, P(0x5a6080))
        quad(c, (-60, 700), (330, 560), (780, 760), P(0x2f9be8, stroke=64))
        x0, y0, x1, y1 = 130, 930, 590, 530
        n = 28
        for i in range(int(n*k)+1):
            f = i/n
            px = mix(x0, x1, f); py = mix(y0, y1, f)-math.sin(f*math.pi)*150
            c.drawCircle(px, py, 11, P(INK)); c.drawCircle(px, py, 7, P(0xffffff))
        casa(c, x0, y0+30, .55)
        caixa(c, x0-92, y0+48, 196, 52, 0xffffff, 16, 5); text(c, 'COMEÇOU AQUI', x0+6, y0+84, 24, INK, 0, 0)
        px = mix(x0, x1, k); py = mix(y0, y1, k)-math.sin(k*math.pi)*150
        if k > .01: boneco_voando(c, px, py+90, .5, t, 40+u*230)
        else: guy(c, x0+80, y0+25, .45, t, mouth='o', eye=1.3, hl=(-130, -260), hr=(130, -260))
    letreiro(c, 'VOCÊ IRIA PARAR', 360, 290, u-.2, 80, 0xffffff)
    z = pop((u-ini+.2)/.3)
    if z > 0:
        c.save(); c.translate(360, 410); c.scale(z, z)
        caixa(c, -190, -62, 380, 124, 0x171e4a, 34, 8)
        text(c, f'{2*k:.1f}'.replace('.', ',')+' km', 0, 32, 88, AMARELO, INK, 8); c.restore()

def predio_quebrado(c, x, base, w, h, cor, seed):
    r = random.Random(seed)
    topo = [(x+w*i/4, base-h+r.uniform(-45, 45)) for i in range(5)]
    forma(c, [(x, base)]+topo+[(x+w, base)], cor, 6)
    for j in range(int((h-90)//50)):
        for i in range(int((w-24)//40)):
            caixa(c, x+16+i*40, base-h+70+j*50, 24, 30, r.choice((0x46508a, 0x46508a, 0xbfefff)), 4, 3)
    quad(c, (x+w*.5, base-h+60), (x+w*.3, base-h*.6), (x+w*.6, base-h*.35), P(INK, stroke=6))

def destruida(c, t):
    ceu_dia(c, t)
    for x, w, h, cor, s in ((-10, 150, 300, 0xff9d6c, 1), (170, 130, 190, 0xbcb9ec, 5), (430, 130, 250, 0xaecbe8, 7), (575, 160, 340, 0x8d7be0, 2)):
        predio_quebrado(c, x, 930, w, h, cor, s)
    rect(c, -60, 925, W+120, H, P(0x8ed16a)); c.drawLine(-60, 925, W+60, 925, P(INK, stroke=7))
    caixa(c, -60, 958, W+120, 150, 0x5a6080, 0, 6)
    casa(c, 300, 940, .9, t, -17)
    carro(c, 590, 960, .75, 0x3d8bff, 172)
    arvore(c, 70, 1030, .65, 0, 86)
    cama(c, 180, 1085, .6, 12, t)
    r = random.Random(21)
    for _ in range(36):
        x, y = r.uniform(0, W), r.uniform(950, 1200)
        caixa(c, x, y, r.uniform(14, 40), r.uniform(10, 24), r.choice((0xc98a52, 0x8a8fa8, 0xe2493f, 0xffd9a0)), 4, 4)
    for i, x in enumerate((130, 470, 640)):
        for j in range(4): c.drawCircle(x+math.sin(t*1.5+j+i)*22, 800-j*55-(t*30 % 55), 30+j*9, P(0x8a8fa8, .5-j*.1))

def s_volta(c, t, u, d):     # volta a girar; nada no lugar
    so = W_(9, 'Só')-L(9)
    if u < so:
        with cam(c, 1.0+.08*ease(u/d), 360, 700):
            espaco(c, t)
            gira = ease((u-.6)/1.2)
            planeta(c, 360, 790, 250, u*.5*gira, t, True)
            seta_giro(c, 360, 790, 298, u*2, clamp(gira*2))
        letreiro(c, 'AÍ ELA VOLTA', 360, 200, u-.1, 96, 0xffffff)
        letreiro(c, 'A GIRAR', 360, 320, u-(W_(9, 'girar')-L(9))+.1, 120, 0x52e07a)
    else:
        v = u-so
        with cam(c, 1.12-.1*ease(v/1.6), 360, 800):
            destruida(c, t)
            guy(c, 430, 1035, .66, t, mouth='o', eye=1.1, brow=1.0, crouch=26, look=(math.sin(v*4), 0), hl=(-90, -90), hr=(60, -300))
        letreiro(c, 'QUASE NADA', 360, 210, v, 108, 0xffffff)
        letreiro(c, 'FICOU NO LUGAR', 360, 325, v-.35, 88, 0xff5a3d)

def s_fim(c, t, u, d):       # calma + pergunta
    mas = W_(11, 'Mas')-L(11)
    if u < mas:
        with cam(c, 1.0+.08*ease(u/d), 360, 700):
            espaco(c, t)
            planeta(c, 360, 790, 250, t*.5, t, True)
            seta_giro(c, 360, 790, 298, t)
            guy(c, 360, 546, .46, t, mouth='smile', hr=(100, -250+math.sin(u*7)*20))
        letreiro(c, 'CALMA!', 360, 200, u, 140, 0x52e07a)
        letreiro(c, 'NÃO VAI ACONTECER', 360, 330, u-.5, 70, 0xffffff)
    else:
        v = u-mas
        with cam(c, 1.0+.09*ease(v/max(1, d-mas)), 360, 700):
            cidade(c, t)
            guy(c, 360, 1005, .72, t, look=(math.sin(v*5), 0), mouth='o', eye=1.2, brow=.6, hl=(-118, -205), hr=(118, -205))
            for i, (x, nome) in enumerate(((125, 'CASA'), (360, 'PORÃO'), (595, 'POLO SUL'))):
                z = pop((v-.3-i*.18)/.3)
                if z <= 0: continue
                c.save(); c.translate(x, 485+math.sin(t*3+i)*8); c.scale(z, z)
                caixa(c, -106, -100, 212, 200, 0xffffff, 26, 8)
                if nome == 'CASA': casa(c, 0, 40, .62)
                elif nome == 'PORÃO': caixa(c, -70, -16, 140, 62, 0x8a5230, 6, 6); forma(c, [(-70, -16), (-42, -68), (98, -68), (70, -16)], 0xc98a52, 6)
                else: pinguim(c, 0, 46, .92, t)
                text(c, nome, 0, 82, 34, INK, 0, 0); c.restore()
        letreiro(c, 'ONDE VOCÊ', 360, 125, v, 92, 0xffffff)
        letreiro(c, 'QUERIA ESTAR?', 360, 232, v-.35, 92)
        letreiro(c, 'COMENTA AÍ', 360, 332, u-(W_(11, 'nesses')-L(11)), 62, 0x52e07a)
        seg = u-(W_(11, 'segue')-L(11))+.15
        if seg > 0:
            z = .82*pop(seg/.3)*(1+.05*math.sin(seg*9))
            c.save(); c.translate(360, 665); c.scale(z, z)
            caixa(c, -250, -62, 500, 124, 0xe2493f, 62, 9)
            text(c, '+ ME SEGUE', 0, 24, 66, 0xffffff, INK, 10); c.restore()

def hud(c, n, u):            # relógio dos 5 segundos
    z = 1+.35*(1-ease(u/.25))
    c.save(); c.translate(360, 118); c.scale(z, z)
    caixa(c, -250, -78, 500, 156, 0x171e4a, 40, 9)
    text(c, f'00:0{n}', -82, 30, 84, 0xff5a3d if n == 5 else AMARELO, INK, 8)
    text(c, 'SEGUNDO', 138, -14, 32, 0xffffff, INK, 6); text(c, str(n), 138, 40, 54, 0xffffff, INK, 6)
    for i in range(5): rect(c, -226+i*91.2, 54, 87, 13, P(0xff5a3d if i < n else 0x4a548c), 6)
    c.restore()

def com_hud(fn, n):
    def cena(c, t, u, d):
        fn(c, t, u, d); hud(c, n, u)
    return cena

SCENES = [(0.0, c1), (W_(1, 'Parece')-.12, c1b), (L(2)-.1, c2), (W_(2, 'a')-.05, c3), (W_(2, 'mas')-.08, c4),
          (L(3)-.1, c5), (W_(3, 'Quando')-.1, c6), (L(4)-.1, com_hud(s_solto, 1)), (L(5)-.1, com_hud(s4, 2)),
          (L(6)-.1, com_hud(s5, 3)), (L(7)-.1, com_hud(s6, 4)), (L(8)-.1, com_hud(s_mapa, 5)),
          (L(9)-.1, s_volta), (L(10)-.1, s7), (L(11)-.1, s_fim)]
