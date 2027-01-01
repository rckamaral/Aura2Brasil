carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py'); carrega(AQUI/'kit3.py')
SAIDA = 'por-que-o-ceu-e-azul_v01.mp4'

def dia(c, t):
    ceu_dia(c, t); chao(c, 960, 0x8ed16a)
    for x, s in ((50, 1.4), (670, 1.7)): arvore(c, x, 1000, s)
def ondas(c, t, y, cor, freq, x0, x1, amp=34, esp=14):
    prev = None
    for i in range(0, int(x1-x0)+1, 8):
        p = (x0+i, y+math.sin(i*freq-t*9)*amp)
        if prev: linha(c, prev, p, cor, esp)
        prev = p
def moleculas(c, t):
    r = random.Random(9)
    for i in range(22):
        x = r.uniform(140, 680)+math.sin(t*2+i)*18; y = r.uniform(520, 1100)+math.cos(t*2.4+i)*18
        bola(c, x, y, 17, 0xe8f8ff, 5); bola(c, x+20, y+8, 13, 0xbfefff, 5)
def p_olha(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        dia(c, t); guy(c, 360, 1110, 1.05, t, mouth='flat', eye=1.3, look=(0, -1), brow=.8, hr=(70, -340))
    tit(c, u, 'UMA PERGUNTA', 'BOBA?', y=200)
def p_porque(c, t, u, d):
    with cam(c, 1.0+.2*ease(u/d), 360, 750):
        vgrad(c, -60, H+60, [0x2f8fe8, 0xbfe8ff], -60, W+120)
        for i, (x, y) in enumerate(((140, 900), (560, 1020), (360, 820))):
            text(c, '?', x+math.sin(t*3+i)*16, y, 190, BRANCO, INK, 14)
    letreiro(c, 'POR QUE O CÉU', 360, 260, u, 100, BRANCO); letreiro(c, 'É AZUL?', 360, 400, u-.3, 140)
def p_branca(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 750):
        fundo(c, t, 0x101a4f, 0x2b4ab0); solx(c, 360, 760, 150, t)
        bola(c, 360, 760, 150, 0xffffff)
    tit(c, u, 'A LUZ PARECE', 'BRANCA', y=200)
def p_cores(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        fundo(c, t, 0x101a4f, 0x2b4ab0); solx(c, 130, 620, 66, t)
        k = ease((u-.2)/1.4)
        for i, cor in enumerate(ARCO): linha(c, (200, 640+i*8), (mix(200, 700, k), mix(640, 520+i*92, k)), cor, 30)
    tit(c, u, 'VÁRIAS CORES', 'MISTURADAS', y=200)
def p_moleculas(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 800):
        fundo(c, t, 0x0d3f7a, 0x3fa9ff); solx(c, 90, 520, 50, t)
        ondas(c, t, 760, 0xffffff, .05, 60, 60+640*ease(u/1.2), 40, 18); moleculas(c, t)
    tit(c, u, 'ESBARRA NO', 'AR', y=200)
def p_espalha(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        fundo(c, t, 0x0d2a5f, 0x1d6fc0)
        ondas(c, t, 820, 0xff5a3d, .025, 0, 720, 44, 20)
        for i in range(14):
            a = i*TAU/14; k = (t*.9+i/14) % 1
            linha(c, (360+math.cos(a)*(70+k*250), 820+math.sin(a)*(70+k*250)), (360+math.cos(a)*(110+k*250), 820+math.sin(a)*(110+k*250)), 0x52c4ff, 18)
        bola(c, 360, 820, 60, 0xe8f8ff)
    letreiro(c, 'AZUL ESPALHA', 360, 200, u-.1, 104, AZUL_C)
    selo(c, 'POR TODO O CÉU', 360, 340, u-Q(4, 'todos')+.4, tam=52)
def p_roxo(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        vgrad(c, -60, H+60, [0x6a2bc0, 0xc08bff], -60, W+120); chao(c, 960, 0x5a7a6a)
        guy(c, 360, 1110, 1.05, t, mouth='o', eye=1.5, brow=1, hl=(-170, -260), hr=(170, -260))
    tit(c, u, 'ENTÃO POR QUE', 'NÃO É ROXO?', y=200)
def p_olho(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        fundo(c, t, 0x101a4f, 0x2b4ab0)
        elipse(c, 360, 720, 250, 140, 0xffffff, 12); bola(c, 360+math.sin(t*2)*30, 720, 90, 0x3d8bff); bola(c, 360+math.sin(t*2)*30, 720, 42, INK, 0)
        for x, cor, h, nome in ((230, 0x3d8bff, 190, 'AZUL'), (490, 0xc08bff, 90, 'VIOLETA')):
            hh = h*ease((u-.3)/1.0); caixa(c, x-60, 1100-hh, 120, hh+4, cor, 10, 8); text(c, nome, x, 1090-hh, 46, BRANCO, INK, 9)
    tit(c, u, 'VEMOS MELHOR', 'O AZUL', y=200)
def p_tarde(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        k = ease(u/d)
        vgrad(c, -60, H+60, [0x3f6fd0, 0xffa45c, 0xffd08a], -60, W+120)
        solx(c, 600, mix(620, 900, k), 70, t); chao(c, 960, 0x3f6a4a)
        guy(c, 160, 1110, .85, t, mouth='smile', look=(1, -.3), hr=(130, -260))
        ondas(c, t, 820, 0x3d8bff, .05, mix(600, 420, k), 600, 20, 10)
        ondas(c, t, 900, 0xff5a3d, .03, 220, 600, 20, 12)
    tit(c, u, 'NO FIM DA TARDE:', 'MAIS AR NO CAMINHO', y=190)
def p_por(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 800):
        vgrad(c, -60, H+60, [0x5a2b7a, 0xe2493f, 0xff9d3d, 0xffd08a], -60, W+120)
        solx(c, 360, 820+60*ease(u/d), 130, t); agua(c, t, 900, 0x7a3a5a)
        maria(c, 240, 1130, .55, t, mouth='happy', hr=(140, -220)); guy(c, 460, 1130, .6, t, mouth='happy', hl=(-150, -220))
    letreiro(c, 'PÔR DO SOL', 360, 220, u-Q(8, 'pôr')+.3, 130)
def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        dia(c, t)
        for i in range(12):
            a = i*TAU/12+t*.4; k = (t*.5+i/12) % 1
            bola(c, 360+math.cos(a)*k*380, 620+math.sin(a)*k*300, 20*(1-k)+5, 0xffffff, 0)
        guy(c, 360, 1110, 1.0, t, mouth='happy', look=(0, -1), hl=(-180, -350), hr=(180, -350))
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
PLANOS = [(0.0, p_olha), (A(1, 'Por'), p_porque), (A(2), p_branca), (A(2, 'mistura'), p_cores), (A(3), p_moleculas),
    (A(4), p_espalha), (A(5), p_roxo), (A(6), p_olho), (A(7), p_tarde), (A(8), p_por), (A(9), p_japensou),
    (A(9, 'Me'), fim(dia, 'QUAL COR', 'VOCÊ PREFERE?'))]
def CAPA(c):
    dia(c, .4); arco_iris(c, 360, 1000, 340, 1, 26)
    guy(c, 360, 1110, 1.1, .4, mouth='o', eye=1.4, look=(0, -1), hr=(80, -350))
    tit(c, 2, 'POR QUE O CÉU', 'É AZUL?', y=190)

SCENES = montar(PLANOS)
def SONS(): return sons(PLANOS)
