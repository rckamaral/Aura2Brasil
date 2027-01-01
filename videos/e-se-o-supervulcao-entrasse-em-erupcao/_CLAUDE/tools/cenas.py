carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py'); carrega(AQUI/'kit3.py')
SAIDA = 'e-se-o-supervulcao-entrasse-em-erupcao_v01.mp4'

def parque(c, t):
    ceu_dia(c, t); chao(c, 960, 0x8ed16a)
    for x, s in ((40, 1.5), (150, 1.0), (680, 1.7), (570, 1.1)): arvore(c, x, 990, s)
def geiser(c, x, y, h, t):
    elipse(c, x, y, 90, 24, 0xd9c8a0)
    for i in range(14):
        k = (t*1.1+i/14) % 1
        bola(c, x+math.sin(i*3)*k*60, y-k*h, 14+k*30, 0xe8f8ff, 5)
def corte(c, t, k):
    vgrad(c, -60, H+60, [0x9fdcff, 0xfff0c8], -60, W+120)
    rect(c, -60, 660, W+120, H, P(0x8a5a3c)); rect(c, -60, 820, W+120, H, P(0x6b3f2c))
    linha(c, (-60, 660), (780, 660), 0x52c95a, 26)
    for x in (80, 620): arvore(c, x, 655, .9)
    elipse(c, 360, 1000, 270*(.6+.4*k), 130*(.6+.4*k), 0xff6a2a)
    for i in range(9):
        q = (t*.4+i/9) % 1; bola(c, 200+i*40, 1080-q*160, 14+math.sin(i)*6, 0xffd83d, 0)
def p_abre(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        parque(c, t); geiser(c, 500, 1000, 240, t)
        maria(c, 120, 1100, .6, t, mouth='happy', hr=(140, -300)); amigo(c, 270, 1110, .6, t, mouth='happy', hl=(-140, -300))
    tit(c, u, 'EMBAIXO DESSE', 'PARQUE...', y=190)
def p_vulcao(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        corte(c, t, ease(u/1.5))
        guy(c, 360, 660, .55, t, mouth='o', eye=1.6, look=(0, 1), hl=(-150, -300), hr=(150, -300))
    tit(c, u, 'UM VULCÃO', 'GIGANTE', y=190)
def p_nome(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        parque(c, t); caixa(c, 130, 560, 460, 170, 0x9c5f34, 18, 10); linha(c, (200, 730), (200, 960), 0x6b3f2c, 26); linha(c, (520, 730), (520, 960), 0x6b3f2c, 26)
        text(c, 'YELLOWSTONE', 360, 640, 54, AMARELO, INK, 9); text(c, 'ESTADOS UNIDOS', 360, 700, 36, BRANCO, INK, 7)
        guy(c, 360, 1120, .65, t, mouth='happy', hr=(110, -420))
    tit(c, u, 'YELLOWSTONE', y=200)
def p_geiser(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 800):
        parque(c, t); geiser(c, 400, 1000, 80+440*ease((u-.2)/.8), t)
        guy(c, 140, 1110, .75, t, mouth='o', eye=1.4, look=(1, -1), hr=(140, -340))
    letreiro(c, 'GÊISERES', 360, 200, u-Q(2, 'gêiseres')+.3, 128, BRANCO)
def p_rocha(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 950):
        corte(c, t, 1)
        for x in (220, 500):
            p = skia.Path(); p.moveTo(x, 870)
            for i in range(1, 6): p.lineTo(x+(22 if i % 2 else -22), 870-i*42)
            c.drawPath(p, P(0x9fdcff, 1, stroke=16))
        geiser(c, 220, 660, 190, t); geiser(c, 500, 660, 150, t+.4)
        termometro(c, 140, 1160, ease(u/2), 1.0)
    tit(c, u, 'ROCHA MUITO', 'QUENTE', y=190)
def p_antigo(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0x7a3a5a, 0xff9d5c], -60, W+120); vulcao(c, 360, 1000, 1.0, t, 1.0); chao(c, 1000, 0x5a3a2a)
    tit(c, u, 'HÁ 630 MIL ANOS', y=200)
    selo(c, 'ANTES DAS CIDADES', 360, 330, u-Q(4, 'antes')+.3, tam=46)
def p_cinza(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0x4c505f, 0x9a8a80], -60, W+120)
        for i, (x, w, h) in enumerate(((20, 160, 260), (230, 180, 340), (460, 220, 220))): caixa(c, x, 960-h, w, h, 0x7a7f90, 8, 8)
        chao(c, 960, 0x8a8f9f)
        r = random.Random(3)
        for i in range(140):
            x = r.uniform(0, 720); y = (r.uniform(0, 1200)+t*220) % 1200
            c.drawCircle(x+math.sin(t+i)*14, y, r.uniform(3, 9), P(0x2f323e, .8))
        oval(c, 360, 1200, 520, 60+190*ease(u/d), P(0x6b6f82))
        guy(c, 360, 1110, .85, t, mouth='flat', brow=1.2, eye=.6, hr=(20, -300), hl=(-130, -180))
    tit(c, u, 'CINZAS', 'POR TODO LADO', y=200)
def p_peso(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0x5c6070, 0xb0a090], -60, W+120); chao(c, 960, 0x8a8f9f)
        k = ease((u-Q(6, 'telhados')+.5)/.6)
        casa(c, 210, 1000, 1.5, t, rot=-7*k)
        oval(c, 210, 1000-215-30*(1-k), 130, 40*ease(u/1.5), P(0x6b6f82))
        aviao(c, 550, 520+math.sin(t*2)*10, 1.0); linha(c, (500, 460), (600, 580), 0xe2493f, 18); linha(c, (600, 460), (500, 580), 0xe2493f, 18)
        carro(c, 560, 1060, .9, 0x3d8bff)
        for i in range(3):
            q = (t*.8+i/3) % 1; bola(c, 500-q*40, 1000-q*140, 20+q*30, 0x4c505f, 5)
    tit(c, u, 'PESADA', 'DERRUBA TELHADOS', y=200)
def p_clima(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0x6a7ab8, 0xc8d8f0], -60, W+120)
        solx(c, 360, 540, 66, t); k = ease(u/1.5)
        rect(c, -60, 620, W+120, 90, P(0x8a8f9f, .75*k))
        chao(c, 960, 0x9a8a5a)
        for x in range(60, 700, 90):
            m = ease((u-1.0)/1.5)
            linha(c, (x, 970), (x+46*m, 860+70*m), 0x6b8f3a, 12); bola(c, x+50*m, 855+76*m, 16, 0xc8a15a)
        guy(c, 360, 1120, .65, t, mouth='flat', brow=1, hl=(30, -200), hr=(-30, -200), lean=math.sin(t*30)*3)
    tit(c, u, 'CLIMA MAIS FRIO', 'POR ALGUNS ANOS', y=200)
def p_vigia(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        fundo(c, t, 0x0d4f6f, 0x2fd0c8)
        caixa(c, 70, 520, 580, 360, 0x101a3a, 26, 12)
        prev = (90, 760)
        for i in range(1, 55):
            x = 90+i*10; y = 760+math.sin(i*.9+t*5)*12+(math.sin(i*2.7+t*3)*7)
            linha(c, prev, (x, y), VERDE_T, 7); prev = (x, y)
        text(c, 'TUDO CALMO', 360, 630, 52, VERDE_T, INK, 8)
        chao(c, 1100, 0x8a5a3c); maria(c, 360, 1100, .8, t, mouth='happy', hr=(150, -300), hl=(-130, -190))
    letreiro(c, 'BOA NOTÍCIA', 360, 200, u-.1, 104, VERDE_T)
    selo(c, 'SEM SINAL DE ERUPÇÃO', 360, 350, u-Q(8, 'nenhum')+.3, tam=46)
def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        corte(c, t, 1); geiser(c, 600, 660, 220, t)
        guy(c, 300, 660, .75, t, mouth='o', eye=1.6, look=(0, 1), hl=(-150, -280), hr=(150, -280))
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
PLANOS = [(0.0, p_abre), (A(1, 'existe'), p_vulcao), (A(2), p_nome), (A(2, 'famoso'), p_geiser),
    (A(3), p_rocha), (A(4), p_antigo), (A(5), p_cinza), (A(6), p_peso), (A(7), p_clima), (A(8), p_vigia),
    (A(9), p_japensou), (A(9, 'Me'), fim(parque, 'VOCÊ VISITARIA', 'ESSE PARQUE?'))]
def CAPA(c):
    vgrad(c, -60, H+60, [0x7a3a5a, 0xff9d5c], -60, W+120); vulcao(c, 360, 1060, 1.1, .7, 1.0); chao(c, 1060, 0x5a3a2a)
    guy(c, 130, 1150, .7, .4, mouth='o', eye=1.6, hl=(-140, -320), hr=(140, -320))
    tit(c, 2, 'E SE O SUPER', 'VULCÃO ACORDASSE?', y=170)

SCENES = montar(PLANOS)
def SONS(): return sons(PLANOS)
