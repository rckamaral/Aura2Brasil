carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-o-plastico-desaparecesse_v01.mp4'

def puf(c, x, y, u, s=1.0):
    if 0 < u < .7:
        k = u/.7
        for i in range(7):
            a = i*TAU/7; bola(c, x+math.cos(a)*80*k*s, y+math.sin(a)*80*k*s, 34*(1-k)*s, 0xffffff, 5)
        text(c, 'PUF!', x, y-60*s, 70*s, AMARELO, INK, 9, 1-k)

def escova(c, x, y, s=1.0, rot=-30):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    caixa(c, -110, -12, 200, 26, 0x3d8bff, 13, 7); caixa(c, 60, -44, 60, 36, 0xffffff, 6, 6)
    c.restore()

def garrafa(c, x, y, s=1.0, vidro=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    cor = 0x3f9e6a if vidro else 0xbfefff
    caixa(c, -22, -140, 44, 60, cor, 10, 7); caixa(c, -50, -90, 100, 180, cor, 30, 8); caixa(c, -24, -158, 48, 24, 0xd9a05a, 6, 6)
    c.drawLine(-30, -60, -30, 60, P(0xffffff, .6, stroke=10)); c.restore()

def sacola(c, x, y, s, t, cor=0xffffff):
    c.save(); c.translate(x, y); c.rotate(math.sin(t*1.6+x)*22); c.scale(s, s)
    for dx in (-24, 24): c.drawCircle(dx, -52, 20, P(INK, stroke=12))
    forma(c, [(-50, -44), (50, -44), (62, 46), (20, 36), (-20, 52), (-62, 40)], cor, 6); c.restore()

def p_escova(c, t, u, d):
    some = Q(1, 'sumiram')-.15
    with cam(c, 1.0+.16*ease(u/d), 360, 800):
        banheiro(c, t)
        hr = (110, -290+math.sin(t*16)*14*(u < some))
        guy(c, 300, 1085, 1.2, t, mouth='happy' if u < some else 'o', eye=1.0 if u < some else 1.6, hr=hr)
        if u < some: escova(c, 300+1.2*70, 1085-1.2*282, .8)
        puf(c, 300+1.2*110, 1085-1.2*290, u-some)
    if u < some: tit(c, u+.15, 'ESCOVANDO', 'OS DENTES')
    else: tit(c, u-some, 'SUMIU TUDO!', ca=VERMELHO)

def p_tudo(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        sala(c, t, False, sofa=False, deco=False)
        coisas = ((150, 620, lambda x, y: escova(c, x, y, 1.0)), (560, 600, lambda x, y: garrafa(c, x, y, .8, False)),
                  (170, 860, lambda x, y: sacola(c, x, y, 1.2, t)), (560, 860, lambda x, y: (caixa(c, x-50, y-80, 100, 170, 0x2a2a38, 18, 8), caixa(c, x-38, y-66, 76, 132, 0x52c4ff, 8, 4))),
                  (360, 560, lambda x, y: (bola(c, x, y, 56, 0xe2493f, 8), linha(c, (x-56, y), (x+56, y), 0xffffff, 14))))
        guy(c, 360, 1110, 1.0, t, mouth='o', eye=1.4, look=(0, -1))
        for i, (x, y, f) in enumerate(coisas):
            quando = .8+i*.55
            if u < quando: f(x, y)
            puf(c, x, y, u-quando)
    tit(c, u-.1, 'TODO O', 'PLÁSTICO!')

def p_celular(c, t, u, d):
    carro_ = u > Q(3, 'carros')-.2
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        if not carro_:
            sala(c, t)
            guy(c, 240, 1085, 1.0, t, mouth='sad', look=(1, 0), hr=(130, -240))
            for i in range(7):
                k = clamp((u-.3-i*.1)/.8)
                caixa(c, 420+(i % 3-1)*70*k+i*8, 830+k*220-(i % 2)*30*(1-k), 40, 30, (0x2a2a38, 0xffd83d, 0x52c95a, 0xaeb6c8)[i % 4], 6, 5)
        else:
            rua(c, t)
            carro(c, 380, 1060, 3.0, 0xaeb6c8)
            for i in range(5): caixa(c, 180+i*110, 1080+(i % 2)*40, 70, 36, 0x2a2a38, 8, 6)
            guy(c, 130, 1085, .8, t, mouth='o', eye=1.4)
    if not carro_: tit(c, u-.1, 'CELULAR AOS', 'PEDAÇOS')
    else: tit(c, u-Q(3, 'carros')+.2, 'E OS CARROS?')

def p_roupa(c, t, u, d):
    k = ease((u-.8)/1.6)
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        banheiro(c, t)
        x = 360
        guy(c, x, 1085, 1.2, t, mouth='o' if k > .2 else 'happy', eye=1.5, hl=(-20, -200) if k > .5 else None, hr=(20, -200) if k > .5 else None)
        if k > .3:
            caixa(c, x-80, 800, 160, 190, 0xffffff, 30, 9)
            for i in range(6): c.drawCircle(x-52+(i % 3)*52, 850+(i//3)*66, 16, P(0xe2493f))
        for i in range(24):
            r = random.Random(i); xx = x+r.uniform(-120, 120); y0 = 1085-r.uniform(100, 320)
            if k > 0: linha(c, (xx+math.sin(t*3+i)*30, y0+k*(1180-y0)), (xx+40, y0+k*(1180-y0)+12), (0xc99a52, 0xd8452e)[i % 2], 8)
    tit(c, u-.1, 'ATÉ A ROUPA!', ca=VERMELHO)
    selo(c, 'POLIÉSTER É PLÁSTICO', 360, 320, u-Q(4, 'poliéster')+.3, tam=44)

def p_hospital(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        vgrad(c, -60, H+60, [0xbfe8f8, 0xeaf8fc], -60, W+120); chao(c, 960, 0xaeb6c8)
        caixa(c, 280, 500, 160, 40, 0xe2493f, 10, 7); caixa(c, 340, 440, 40, 160, 0xe2493f, 10, 7)
        maria(c, 220, 1085, 1.1, t, mouth='sad', brow=.8, hr=(130, -250))
        for i, (x, y) in enumerate(((440, 720), (580, 820), (520, 940))):
            q = 1.0+i*.9
            if u < q:
                if i == 0: caixa(c, x-70, y-18, 130, 36, 0xbfefff, 8, 7); linha(c, (x+60, y), (x+110, y), INK, 7)
                elif i == 1: caixa(c, x-50, y-60, 100, 140, 0xbfefff, 22, 8); quad(c, (x, y+80), (x+60, y+160), (x-20, y+200), P(0xaeb6c8, stroke=8))
                else:
                    caixa(c, x-50, y-30, 100, 90, 0x52c4ff, 30, 8)
                    for j in range(4): caixa(c, x-46+j*25, y-90, 22, 70, 0x52c4ff, 11, 6)
            puf(c, x, y, u-q)
    tit(c, u-.1, 'NO HOSPITAL', 'É SÉRIO', ca=VERMELHO)

def mar(c, t):
    vgrad(c, -60, H+60, [0x2aa7e0, 0x0b5a94, 0x062a4f], -60, W+120)
    forma(c, [(-60, 1050), (300, 1000), (780, 1060), (780, 1340), (-60, 1340)], 0xd9b47a, 9)

def p_mar(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        mar(c, t)
        for i in range(9):
            q = .6+i*.28
            x, y = 90+(i*233) % 560, 520+(i*149) % 440
            if u < q: (sacola(c, x, y, .9, t) if i % 2 else garrafa(c, x, y, .55, False))
            puf(c, x, y, u-q, .7)
        for i in range(3): peixe(c, ((u*140+i*260) % 900)-90, 640+i*130, 1.3, (0xff9d3d, 0xffd83d, 0xc08bff)[i], 1, t)
    tit(c, u-.1, 'MAR LIMPO!', ca=VERDE_T)

def p_praia(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        mar(c, t)
        c.save(); c.translate(230+u*20, 800+math.sin(t*2)*20)
        for dx in (-70, 60):
            for dy in (-52, 52): elipse(c, dx+math.sin(t*5+dx+dy)*14, dy, 44, 22, 0x7ac06a, 6)
        bola(c, 118, -6, 44, 0x7ac06a, 7); c.drawCircle(134, -18, 9, P(INK)); quad(c, (112, 14), (136, 30), (156, 10), P(INK, stroke=6))
        elipse(c, 0, 0, 100, 74, 0x3f8a5a); linha(c, (-60, 0), (60, 0), INK, 5); c.restore()
        for i in range(2): peixe(c, 480+math.sin(t+i)*60, 620+i*330, 1.5, (0xff9d3d, 0xc08bff)[i], -1, t)
    tit(c, u-.1, 'SEM COMIDA', 'FALSA')

def p_volta(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        raios(c, t, 0x1d6f55, 0x52c98a, 360, 780)
        for i, (w, x, y, txt) in enumerate((('vidro', 190, 640, 'VIDRO'), ('metal', 530, 640, 'METAL'), ('papel', 190, 900, 'PAPEL'), ('tecido', 530, 900, 'TECIDO'))):
            k = back(clamp((u-Q(7, w)+.3)/.3))
            if k <= 0: continue
            c.save(); c.translate(x, y); c.scale(k, k); bola(c, 0, -10, 110, 0xffffff, 9)
            if i == 0: garrafa(c, 0, 0, .7)
            elif i == 1: caixa(c, -50, -70, 100, 130, 0xaeb6c8, 16, 8); elipse(c, 0, -70, 50, 14, 0xd9e4f5, 6)
            elif i == 2: caixa(c, -56, -76, 112, 140, 0xfff6d0, 8, 8); [linha(c, (-36, -46+j*30), (36, -46+j*30), INK, 5) for j in range(4)]
            else: forma(c, [(-30, -70), (-80, -40), (-58, -5), (-38, -18), (-38, 60), (38, 60), (38, -18), (58, -5), (80, -40), (30, -70), (0, -46)], 0x3d8bff, 7)
            c.restore(); selo(c, txt, x, y+125, u-Q(7, w), tam=36)
    tit(c, u-.1, 'DE VOLTA AO...')

def p_uso(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        campo(c, t)
        caixa(c, 390, 860, 220, 220, 0x3f9e6a, 20, 10); caixa(c, 370, 830, 260, 50, 0x2f7e52, 14, 8)
        sacola(c, mix(250, 500, ease((u-1)/1)), mix(780, 800, ease((u-1)/1))-math.sin(ease((u-1)/1)*math.pi)*200, 1.2, t, 0xffffff)
        guy(c, 190, 1085, 1.0, t, mouth='happy', hr=(100, -260))
        relogio(c, 560, 600, 90, t, 1.8)
    tit(c, u-.1, 'MINUTOS DE USO', 'SÉCULOS NO MUNDO')

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0xd8b48a, 0xf0d8b0], -60, W+120); chao(c, 940, 0x8a5a3c, 0x6b3f2c)
        janela(c, 390, 440, 250, 260, t)
        caixa(c, 60, 940, 300, 90, 0x9c5f34, 14, 9); caixa(c, 80, 910, 120, 50, 0xffffff, 20, 7)
        guy(c, 470, 1085, 1.05, t, mouth='flat', eye=1.3, look=(-1, 0), hl=(-120, -200))
        for i, x in enumerate((150, 250)): text(c, '?', x, 760-abs(math.sin(t*3+i))*30, 110, AMARELO, INK, 11)
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)

def ex(c, t, u): garrafa(c, 590, 990, 1.0)

PLANOS = [(0.0, p_escova), (A(2), p_tudo), (A(3), p_celular), (A(4), p_roupa), (A(5), p_hospital), (A(6), p_mar),
          (A(6, 'praias'), p_praia), (A(7), p_volta), (A(8), p_uso), (A(9), p_japensou), (A(9, 'Me'), fim(banheiro, 'O QUE FARIA', 'MAIS FALTA?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    banheiro(c, .5)
    guy(c, 360, 1150, 1.3, .4, mouth='o', eye=1.6, brow=1.0, hl=(-150, -320), hr=(150, -320))
    puf(c, 560, 700, .15, 1.6); puf(c, 150, 720, .2, 1.3)
    tit(c, 1.0, 'SEM NENHUM', 'PLÁSTICO', y=190)

def SONS(): return sons(PLANOS)
