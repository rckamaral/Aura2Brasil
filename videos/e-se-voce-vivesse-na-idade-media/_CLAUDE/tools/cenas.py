carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-voce-vivesse-na-idade-media_v01.mp4'

def vila(c, t, noite=False):
    campo(c, t, noite)
    forma(c, [(470, 960), (470, 640), (500, 640), (500, 690), (540, 690), (540, 640), (580, 640), (580, 690), (620, 690), (620, 640), (650, 640), (650, 960)], 0xaeb6c8, 9)
    caixa(c, 535, 860, 60, 100, 0x6b3a22, 28, 7); linha(c, (560, 640), (560, 560), INK, 10); forma(c, [(565, 562), (640, 585), (565, 610)], 0xe2493f, 6)
    forma(c, [(40, 960), (40, 820), (260, 820), (260, 960)], 0xd9a86a, 9); forma(c, [(10, 828), (150, 710), (290, 828)], 0xb89a4a, 9)

def pedra(c, t):
    vgrad(c, -60, H+60, [0x6a6458, 0x8a8272], -60, W+120)
    for y in range(380, 960, 90):
        for x in range(-90+(y//90 % 2)*60, 780, 120): caixa(c, x, y, 112, 82, 0x8a8478, 14, 5)
    chao(c, 960, 0x7a5a3c)

def galo(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-14, 16): linha(c, (dx, 40), (dx, 84), 0xffa52e, 10)
    for i, cor in enumerate((0x2a5a4a, 0x3d8bff, 0x2a5a4a)): quad(c, (-40, -10), (-130-i*10, -90+i*30), (-96, 20+i*14), P(cor, stroke=26))
    elipse(c, 0, 0, 64, 52, 0xc9582a); bola(c, 46, -50, 36, 0xf29a3d)
    for dx in (30, 46, 62): bola(c, dx, -88, 12, 0xe2493f, 5)
    ab = 8+14*abs(math.sin(t*6))
    forma(c, [(74, -62), (118, -56-ab), (78, -48)], 0xffd83d, 5); forma(c, [(74, -46), (112, -40+ab*.5), (72, -34)], 0xffd83d, 5)
    bola(c, 54, -58, 8, 0xffffff, 3); c.drawCircle(56, -58, 4, P(INK))
    c.restore()

def vela(c, x, y, s, t):
    glow(c, x, y-130*s, 190*s, 0xffc34d, .55)
    caixa(c, x-24*s, y-100*s, 48*s, 100*s, 0xf6f0dc, 10, 7)
    f = math.sin(t*11)*6
    forma(c, [(x-20*s, y-108*s), (x+f, y-180*s), (x+20*s, y-108*s)], 0xffa52e, 6)

def balde(c, x, y, s=1.0):
    quad(c, (x-44*s, y-60*s), (x, y-130*s), (x+44*s, y-60*s), P(INK, stroke=9))
    forma(c, [(x-52*s, y-64*s), (x+52*s, y-64*s), (x+38*s, y+20*s), (x-38*s, y+20*s)], 0x9c5f34, 8)
    elipse(c, x, y-64*s, 52*s, 12*s, 0x52c4ff, 6)

def p_acorda(c, t, u, d):
    k = u > Q(1, 'Idade')-.3
    with cam(c, 1.0+.14*ease(u/d), 360, 850, math.sin(t*50)*5*(u > Q(1, 'galo'))*(u < Q(1, 'galo')+.8)):
        pedra(c, t)
        caixa(c, 60, 960, 480, 110, 0xd9b84a, 30, 8)
        for i in range(24): linha(c, (80+i*19, 960+i % 3*8), (100+i*19, 930+i % 5*9), 0xb8952a, 6)
        guy(c, 280, 970, 1.0, t, mouth='o' if u > Q(1, 'galo') else 'flat', eye=1.5 if u > Q(1, 'galo') else .2, sombra=False)
        galo(c, 560, 850-abs(math.sin(t*5))*18, 1.1, t)
        if u > Q(1, 'galo'): text(c, 'CÓCÓRICÓ!', 470, 640, 62, AMARELO, INK, 10)
    if not k: tit(c, u+.15, 'CAMA DE', 'PALHA?!')
    else: tit(c, u-Q(1, 'Idade')+.3, 'IDADE MÉDIA!', ca=VERMELHO)

def p_vela(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 800):
        rect(c, -60, -60, W+120, H+120, P(0x14101c))
        janela(c, 420, 440, 220, 240, t, True)
        caixa(c, 120, 930, 480, 40, 0x6b3a22, 10, 8)
        for x in (160, 560): linha(c, (x, 970), (x, 1120), 0x6b3a22, 24)
        vela(c, 450, 930, 1.2, t)
        guy(c, 250, 1085, 1.0, t, mouth='flat', eye=1.3, look=(1, 0))
    tit(c, u-.1, 'SEM LUZ', 'ELÉTRICA', ca=AZUL_C)

def p_poco(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        vila(c, t)
        caixa(c, 390, 920, 260, 170, 0xaeb6c8, 30, 9); elipse(c, 520, 922, 130, 34, 0x1a2a4a, 9)
        for x in (410, 630): linha(c, (x, 920), (x, 740), 0x6b3a22, 20)
        forma(c, [(370, 750), (520, 660), (670, 750)], 0x9c5f34, 9)
        x = 200+math.sin(u*1.3)*70
        guy(c, x, 1085, .95, t, mouth='grit', walk=True, crouch=18, hl=(-110, -130), hr=(110, -130))
        balde(c, x-105, 990, .9); balde(c, x+105, 990, .9)
    tit(c, u-.1, 'SEM TORNEIRA')

def p_campo(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        ceu_dia(c, t)
        k = ease(u/d)
        bola(c, mix(90, 630, k), 640-math.sin(k*math.pi)*220, 56, 0xffd83d)
        chao(c, 920, 0x9a7a3a)
        for i in range(30):
            x = (i*53) % 720; y = 950+i % 5*46
            linha(c, (x, y), (x+math.sin(t*2+i)*8, y-70), 0xe8c24a, 8); elipse(c, x+math.sin(t*2+i)*8, y-80, 9, 18, 0xe8c24a, 4)
        a = math.sin(t*5)
        guy(c, 250, 1100, 1.0, t, mouth='grit', lean=a*14, hl=(30+a*60, -190), hr=(90+a*60, -170))
        linha(c, (250+40+a*60, 930), (250+190+a*70, 1060), 0x6b3a22, 16); quad(c, (440+a*70, 1060), (520+a*70, 1040), (490+a*70, 960), P(0xaeb6c8, stroke=18))
    tit(c, u-.1, 'DO NASCER', 'AO PÔR DO SOL')

def p_comida(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 850):
        pedra(c, t)
        caixa(c, 60, 940, 600, 44, 0x6b3a22, 10, 8)
        elipse(c, 260, 900, 130, 80, 0x8a5a3c); elipse(c, 260, 860, 130, 34, 0xd9642f)
        for i in range(6): bola(c, 180+i*34, 856+i % 2*10, 14, (0x52c95a, 0xffd83d)[i % 2], 4)
        elipse(c, 520, 900, 110, 60, 0xd9a05a)
        for dx in (-50, 0, 50): linha(c, (520+dx-14, 860), (520+dx+10, 900), 0x9c5f34, 10)
        for i in range(3):
            k = (t*.5+i/3) % 1; quad(c, (210+i*50, 830-k*90), (240+i*50, 790-k*90), (210+i*50, 750-k*90), P(0xffffff, .7*(1-k), stroke=10))
    tit(c, u-.1, 'PÃO E', 'ENSOPADO')
    selo(c, 'CARNE ERA RARIDADE', 360, 440, u-Q(5, 'carne')+.3, tam=44)

def p_nada(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        raios(c, t, 0x2b2460, 0x5a4ab0, 360, 780)
        for i, (x, y, w) in enumerate(((180, 640, 'Batata'), (540, 640, 'tomate'), (360, 930, 'chocolate'))):
            k = pop((u-Q(6, w)+.3)/.35)
            if k <= 0: continue
            c.save(); c.translate(x, y); c.scale(k, k); bola(c, 0, 0, 120, 0xffffff, 10)
            if i == 0: elipse(c, 0, 0, 80, 58, 0xc99a52); [c.drawCircle(a, b, 6, P(0x8a5a2a)) for a, b in ((-30, -10), (20, 14), (34, -20))]
            elif i == 1: bola(c, 0, 8, 70, 0xe2493f); forma(c, [(-34, -52), (0, -86), (34, -52), (0, -46)], 0x52c95a, 5)
            else:
                caixa(c, -62, -76, 124, 152, 0x6b3a22, 12, 8)
                for a in (-36, 0, 36): linha(c, (-62, a), (62, a), INK, 4)
                linha(c, (0, -76), (0, 76), INK, 4)
            x1 = ease((u-Q(6, w)-.1)/.3)
            if x1 > 0: linha(c, (-84, -84), (-84+168*x1, -84+168*x1), 0xe2493f, 26)
            c.restore()
    tit(c, u-.1, 'ISSO NÃO', 'TINHA!', ca=VERMELHO)

def p_ler(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        vila(c, t)
        x = mix(820, 480, ease(u/2.0))
        amigo(c, x, 1085, .95, t, mouth='happy', walk=u < 2.0, hl=(-110, -230))
        guy(c, 200, 1085, .95, t, mouth='o', eye=1.3, look=(1, 0))
        caixa(c, x-200, 760, 120, 150, 0xf6e7b0, 12, 8)
        for i in range(6): linha(c, (x-182, 785+i*20), (x-100, 785+i*20+i % 2*6), INK, 5)
        if u > Q(7, 'notícias'): text(c, '?!', 200, 660, 90, AMARELO, INK, 11)
    tit(c, u-.1, 'QUASE NINGUÉM', 'SABIA LER')

def p_viagem(c, t, u, d):
    with cam(c, 1.0+.06*ease(u/d), 360, 850):
        vila(c, t)
        x = mix(-60, 480, u/d)
        guy(c, x+175, 985, .6, t, mouth='flat', sombra=False, legs=False)
        caixa(c, x+80, 900, 190, 100, 0x9c5f34, 12, 9)
        for dx in (120, 240):
            bola(c, x+dx, 1030, 52, 0x6b3a22)
            for i in range(4): a = i*math.pi/4+t*4; linha(c, (x+dx-math.cos(a)*44, 1030-math.sin(a)*44), (x+dx+math.cos(a)*44, 1030+math.sin(a)*44), INK, 7)
        linha(c, (x+80, 960), (x-10, 1000), 0x6b3a22, 14)
        relogio(c, 600, 500, 80, t, 1.6)
    tit(c, u-.1, 'DE CARROÇA')
    selo(c, 'O DIA INTEIRO VIAJANDO', 360, 320, u-Q(7, 'dia')+.4, tam=42)

def p_lava(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850, math.sin(t*36)*4):
        pedra(c, t)
        caixa(c, 180, 900, 360, 190, 0x9c5f34, 60, 10); elipse(c, 360, 902, 180, 42, 0x52c4ff)
        maria(c, 360, 1010, .9, t, mouth='grit', sombra=False, legs=False, hl=(-90, -200+math.sin(t*9)*20), hr=(70, -270-math.sin(t*9)*20))
        caixa(c, 180, 940, 360, 150, 0x9c5f34, 40, 10)
        for x in (260, 360, 460): linha(c, (x, 946), (x, 1084), 0x6b3a22, 8)
        for i in range(8): bola(c, 210+i*44, 902+math.sin(t*3+i)*7, 17, 0xffffff, 4)
    tit(c, u-.1, 'BANHO', 'TINHA, SIM!')
    selo(c, 'SEM CHUVEIRO QUENTE', 360, 440, u-Q(8, 'chuveiro')+.3, tam=42)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850, math.sin(t*34)*4):
        vila(c, t, True)
        for i in range(40): bola(c, (i*113+t*30) % 720, (i*197+t*90) % 1100, 6, 0xffffff, 0)
        guy(c, 360, 1085, 1.15, t, mouth='grit', eye=1.1, hl=(30, -200), hr=(-30, -215))
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)
    selo(c, 'SEM CHUVEIRO E SEM INTERNET', 360, 320, u-Q(9, 'internet')+.6, tam=38)

def ex(c, t, u): galo(c, 590, 1040, 1.0, t)

PLANOS = [(0.0, p_acorda), (A(2), p_vela), (A(3), p_poco), (A(4), p_campo), (A(5), p_comida), (A(6), p_nada),
          (A(7), p_ler), (A(7, 'viajar'), p_viagem), (A(8), p_lava), (A(9), p_japensou), (A(9, 'Me'), fim(vila, 'QUANTO TEMPO', 'VOCÊ AGUENTA?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    vila(c, .5)
    galo(c, 560, 1100, 1.2, .4); guy(c, 260, 1150, 1.2, .4, mouth='o', eye=1.5, brow=1.0)
    tit(c, 1.0, 'VIVER NA', 'IDADE MÉDIA', y=190)

def SONS(): return sons(PLANOS)
