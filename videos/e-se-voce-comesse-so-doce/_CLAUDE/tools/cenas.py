carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-voce-comesse-so-doce_v01.mp4'

def brigadeiro(c, x, y, s=1.0):
    forma(c, [(x-52*s, y+6*s), (x+52*s, y+6*s), (x+36*s, y+48*s), (x-36*s, y+48*s)], 0xff6fb5, 6)
    bola(c, x, y-12*s, 46*s, 0x5a3018, 7)
    for i in range(9):
        a = i*2.4; r = 30*s*((i % 3)/3+.3); linha(c, (x+math.cos(a)*r, y-12*s+math.sin(a)*r), (x+math.cos(a)*r+9*s, y-12*s+math.sin(a)*r+5*s), 0xc9925a, 6*s)

def sorvete(c, x, y, s=1.0):
    forma(c, [(x-44*s, y), (x+44*s, y), (x, y+110*s)], 0xd9a05a, 6)
    for dx, dy, cor in ((-26, -14, 0xff9ab8), (26, -14, 0x9fe0c0), (0, -58, 0xfff0c8)): bola(c, x+dx*s, y+dy*s, 38*s, cor, 6)

def bolo(c, x, y, s=1.0):
    caixa(c, x-90*s, y-60*s, 180*s, 100*s, 0xd9925a, 16*s, 7); caixa(c, x-96*s, y-86*s, 192*s, 44*s, 0x6b3a22, 18*s, 7)
    linha(c, (x-88*s, y-10*s), (x+88*s, y-10*s), 0xfff0c8, 12*s); bola(c, x, y-104*s, 20*s, 0xe2493f, 5)

def doces(c, t):
    for i in range(14):
        x = (i*167) % 720; y = (i*241+t*120) % 1300-60
        (brigadeiro, sorvete, bolo)[i % 3](c, x, y, .5)

def dente(c, x, y, s, t, furo=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    forma(c, [(-130, -130), (-60, -175), (0, -140), (60, -175), (130, -130), (120, 0), (80, 60), (60, 190), (25, 70), (-25, 70), (-60, 190), (-80, 60), (-120, 0)], 0xf8f8f0, 11)
    for dx in (-44, 44): bola(c, dx, -54, 17, 0xffffff, 5); c.drawCircle(dx, -50, 8, P(INK))
    quad(c, (-34, 24), (0, -6 if furo > .3 else 46), (34, 24), P(INK, stroke=9))
    if furo > 0: elipse(c, 66, -112, 42*furo, 32*furo, 0x5a3a1a, 6)
    c.restore()

def p_sonho(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        cozinha(c, t)
        guy(c, 360, 1085, 1.05, t, mouth='happy', hl=(-120, -260), hr=(120, -260))
        caixa(c, 40, 960, 640, 40, 0x8a5a3c, 10, 8)
        for i, (w, f, txt) in enumerate((('brigadeiro', brigadeiro, 'CAFÉ'), ('sorvete', sorvete, 'ALMOÇO'), ('bolo', bolo, 'JANTAR'))):
            k = back(clamp((u-Q(1, w)+.2)/.3))
            if k > 0:
                f(c, (100, 360, 620)[i], 915 if i != 1 else 865, .85*k)
                selo(c, txt, (115, 360, 590)[i], 990, u-Q(1, w), tam=36)
    tit(c, u+.15, 'O SONHO DE', 'CRIANÇA')

def p_alegria(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 750):
        raios(c, t, 0x8a2a6a, 0xff7ab0, 360, 750)
        doces(c, t)
        guy(c, 360, 1085-abs(math.sin(u*7))*40, 1.45, t, mouth='happy', eye=.3, hl=(-150, -330), hr=(150, -330))
        for i in range(8):
            a = i*TAU/8+t*2; text(c, '*', 360+math.cos(a)*270, 700+math.sin(a)*250, 90, AMARELO, INK, 9)
    tit(c, u-.1, 'QUE ALEGRIA!')

def p_energia(c, t, u, d):
    cai = u > Q(3, 'embora')-.2
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        sala(c, t)
        if not cai: guy(c, 360, 1085-abs(math.sin(u*9))*80, 1.1, t, mouth='happy', hl=(-150, -340), hr=(150, -340))
        else: guy(c, 360, 1085, 1.1, t, mouth='sad', eye=.4, crouch=50, lean=14)
        nivel = .15 if cai else .95
        caixa(c, 590, 560, 80, 260, 0x2a2a38, 14, 8); caixa(c, 602, 808-236*nivel, 56, 236*nivel, VERMELHO if cai else VERDE_T, 8, 0)
        if u > Q(3, 'fome'): balao_txt = None; selo(c, 'FOME DE NOVO', 250, 620, u-Q(3, 'fome'), tam=44)
    if not cai: tit(c, u-.1, 'ENERGIA', 'NA HORA')
    else: tit(c, u-Q(3, 'embora')+.2, 'E ACABA', 'NA HORA', ca=VERMELHO)

def p_falta(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        raios(c, t, 0x2b2460, 0x5a4ab0, 360, 780)
        for i, (w, x, y, txt) in enumerate((('proteína', 190, 620, 'PROTEÍNA'), ('fibra', 530, 620, 'FIBRA'), ('vitaminas', 360, 800, 'VITAMINAS'))):
            selo(c, txt, x, y, u-Q(4, w)+.3, tam=50)
            x1 = ease((u-Q(4, w)-.1)/.25)
            if x1 > 0: linha(c, (x-130, y), (x-130+260*x1, y), 0xe2493f, 16)
        guy(c, 360, 1120, .95, t, mouth='o', eye=1.4, brow=1.0)
    tit(c, u-.1, 'FALTA QUASE', 'TUDO', ca=VERMELHO)

def p_barriga(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 850, math.sin(t*40)*4):
        banheiro(c, t)
        caixa(c, 420, 520, 230, 480, 0xd9a05a, 14, 10); bola(c, 450, 770, 16, 0x6b3a22, 5); text(c, 'WC', 535, 620, 72, BRANCO, INK, 9)
        guy(c, 210, 1085, 1.1, t, mouth='grit', eye=.3, crouch=44, lean=16, hl=(10, -150), hr=(50, -150))
        for i in range(3):
            k = (t*1.2+i/3) % 1; text(c, 'RONC', 190+i*50, 700-k*150, 44, AMARELO, INK, 7, 1-k)
    tit(c, u-.1, 'SEM FIBRA...')
    selo(c, 'MISSÃO COMPLICADA', 360, 320, u-Q(5, 'missão')+.3, tam=42)

def p_dentes(c, t, u, d):
    furo = ease((u-Q(6, 'ácido'))/max(1, d-Q(6, 'ácido')-.5))
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        raios(c, t, 0x7a2a3a, 0xc95a6a, 360, 780)
        dente(c, 360, 800, 1.5, t, furo)
        for i in range(6):
            a = i*TAU/6+t*.6; x, y = 360+math.cos(a)*270, 800+math.sin(a)*300
            elipse(c, x, y, 44, 34, 0x9fd04a, 6)
            for dx in (-14, 14): c.drawCircle(x+dx, y-4, 6, P(INK))
    if u < Q(6, 'ácido'): tit(c, u-.1, 'NA SUA BOCA')
    else: tit(c, u-Q(6, 'ácido'), 'ÁCIDO NO', 'DENTE!', ca=VERMELHO)

def p_pancreas(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        raios(c, t, 0x8a5a2c, 0xd9ad6a, 360, 800)
        forma(c, [(130, 820), (230, 730), (420, 750), (620, 700), (640, 780), (430, 880), (230, 930), (140, 900)], 0xffb86a, 12)
        for dx in (260, 340): bola(c, dx, 800, 26, 0xffffff, 6); c.drawCircle(dx, 806, 12, P(INK))
        quad(c, (262, 866), (300, 842), (340, 866), P(INK, stroke=9))
        for i in range(3): k = (t*.9+i/3) % 1; oval(c, 180+i*26, 740+k*110, 12, 18, P(0x52c4ff, 1-k))
        for i in range(8):
            k = (t*.5+i/8) % 1; x = 720-k*400; caixa(c, x, 540+(i % 3)*60, 46, 46, 0xffffff, 8, 5)
    tit(c, u-.1, 'TRABALHO', 'EM DOBRO')
    selo(c, 'PÂNCREAS SEM DESCANSO', 360, 1020, u-Q(6, 'pâncreas')+.2, tam=40)

def prato(c, x, y):
    elipse(c, x, y, 190, 66, 0xffffff)
    elipse(c, x-70, y-12, 66, 32, 0xfffaf0, 5); elipse(c, x+36, y-20, 70, 30, 0x6b3a22, 5)
    for i in range(8): elipse(c, x+30+(i*29) % 120-30, y+18+(i*7) % 22, 26, 14, 0x52c95a, 4)

def p_salada(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        cozinha(c, t)
        guy(c, 220, 1085, 1.0, t, mouth='sad', eye=.6, look=(1, 0))
        c.save(); c.translate(500, 640+math.sin(t*2)*10)
        for dx, dy, r in ((-90, 20, 80), (0, -30, 110), (100, 20, 84)): bola(c, dx, dy, r, 0xffffff, 8)
        for dx, dy, r in ((-90, 20, 74), (0, -30, 104), (100, 20, 78)): c.drawCircle(dx, dy, r, P(0xffffff))
        c.scale(.85, .85); prato(c, 0, 0); c.restore()
        for i, r in enumerate((14, 22)): bola(c, 330+i*44, 800-i*36, r, 0xffffff, 6)
    tit(c, u-.1, 'SÓ QUERO', 'ARROZ E FEIJÃO')

def p_perigo(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        raios(c, t, 0x8a1a1a, 0xd9452e, 360, 780)
        forma(c, [(360, 520), (620, 960), (100, 960)], 0xffd83d, 14)
        text(c, '!', 360, 900, 300, INK, 0xffd83d, 0)
        guy(c, 600, 1140, .7, t, mouth='flat', hr=(-30, -300))
    tit(c, u-.1, 'NÃO TENTE', 'EM CASA')
    selo(c, 'PIOR PARA QUEM TEM DIABETES', 360, 1060, u-Q(8, 'diabetes')+.4, tam=34)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        sala(c, t)
        guy(c, 280, 1085, 1.15, t, mouth='grit', eye=.35, brow=-.5, hr=(150, -240), look=(-1, 0))
        brigadeiro(c, 280+1.15*185, 1085-1.15*250, 1.4)
        for i in range(12): brigadeiro(c, 60+(i*97) % 620, 1120-(i % 3)*14, .55)
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)

def ex(c, t, u): bolo(c, 560, 1000, 1.2); brigadeiro(c, 120, 1100, 1.0)

PLANOS = [(0.0, p_sonho), (A(2), p_alegria), (A(3), p_energia), (A(4), p_falta), (A(5), p_barriga), (A(6), p_dentes),
          (A(6, 'corpo'), p_pancreas), (A(7), p_salada), (A(8), p_perigo), (A(9), p_japensou), (A(9, 'Me'), fim(cozinha, 'QUAL DOCE', 'PRIMEIRO?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    raios(c, .5, 0x8a2a6a, 0xff7ab0, 360, 800); doces(c, .5)
    guy(c, 360, 1150, 1.35, .4, mouth='happy', hl=(-140, -300), hr=(140, -300))
    tit(c, 1.0, '1 MÊS SÓ', 'DE DOCE', y=190)

def SONS(): return sons(PLANOS)
