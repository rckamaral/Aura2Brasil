carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py'); carrega(AQUI/'kit3.py')
SAIDA = 'e-se-todos-os-humanos-sumissem_v01.mp4'

def mato(c, t, k, y=1000):
    for i in range(22):
        x = -20+i*36; h = (60+(i*37) % 70)*k
        forma(c, [(x-18, y+40), (x+math.sin(t*2+i)*8, y+40-h), (x+18, y+40)], 0x35a853, 5)
def bicho(c, x, y, s, t, d=1):
    c.save(); c.translate(x, y); c.scale(s*d, s)
    for i, px in enumerate((-60, -30, 30, 60)): linha(c, (px, 0), (px+math.sin(t*9+i*2)*18, 70), 0x8a5a3c, 18)
    elipse(c, 0, -14, 90, 50, 0xc8864a); bola(c, 92, -60, 42, 0xc8864a)
    for dx in (70, 108): forma(c, [(dx, -92), (dx+8, -140), (dx+26, -90)], 0xc8864a, 6)
    bola(c, 106, -68, 7, INK, 0); c.restore()
def ruinas(c, t, k):
    for i, (x, w, h, cor) in enumerate(((10, 160, 380, 0xc89a88), (220, 140, 260, 0x98b0cc), (420, 170, 420, 0xd8cc90), (610, 130, 300, 0xa8c8a0))):
        h2 = h*(1-.4*k)
        forma(c, [(x, 960), (x, 960-h2), (x+w*.3, 960-h2-30*k), (x+w*.5, 960-h2+60*k), (x+w, 960-h2+20*k), (x+w, 960)], cor, 8)
        for j in range(3):
            for m in range(2): caixa(c, x+24+m*(w-80), 940-h2*.75+j*h2*.22, 34, 40, 0x3a3f5c, 4, 5)
        if k > .3:
            for j in range(5): bola(c, x+w*(j/4), 960-h2*(.25+.5*((j*3) % 4)/4), 34*k, 0x35a853, 5)

def p_acorda(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        sala(c, t, sofa=False); cama(c, t, 360)
        guy(c, 360, 1090, .95, t, legs=False, mouth='o', eye=mix(.15, 1.5, ease(u/.8)), brow=1, hl=(-160, -190), hr=(110, -340), look=(math.sin(u*2.5), 0))
        caixa(c, 120, 950, 480, 130, 0x3d8bff, 40, 9)
    tit(c, u, 'SILÊNCIO...', y=200)
def p_rua_vazia(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        rua(c, t)
        for i in range(5):
            x = (t*90+i*190) % 900-90; oval(c, x, 1010+i % 3*40, 24, 16, P(0xfff6d0)); oval(c, x, 1010+i % 3*40, 24, 16, P(INK, stroke=4))
        guy(c, mix(140, 420, ease(u/d)), 1100, .8, t, walk=True, mouth='o', eye=1.3, look=(math.sin(u*3), 0))
    tit(c, u, 'TODO MUNDO', 'SUMIU', y=200)
def p_ferias(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        rua(c, t); carro(c, 190, 1010, 1.2, 0x3d8bff); carro(c, 560, 1020, 1.0, 0xe2493f)
        guy(c, 360, 900-abs(math.sin(u*6))*70, .8, t, mouth='happy', hl=(-170, -340), hr=(170, -340))
    letreiro(c, 'FÉRIAS?', 360, 200, u-Q(2, 'férias')+.3, 140)
def p_lojas(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0x9fdcff, 0xfff0c8], -60, W+120)
        caixa(c, 60, 460, 600, 520, 0xffd08a, 16, 10)
        for i in range(8): forma(c, [(60+i*75, 460), (135+i*75, 460), (97+i*75, 545)], (0xe2493f, 0xffffff)[i % 2], 6)
        text(c, 'LOJA', 360, 640, 80, INK, 0xffffff, 8)
        caixa(c, 120, 690, 220, 230, 0x9fdcff, 10, 8); caixa(c, 420, 690, 180, 290, 0x8a5a3c, 10, 8)
        caixa(c, 438, 740, 144, 60, 0xffffff, 8, 6); text(c, 'ABERTA', 510, 783, 34, INK, 0xffffff, 2)
        chao(c, 980, 0x6b6f82)
        guy(c, 230, 1110, .75, t, mouth='happy', hr=(140, -280), hl=(-130, -190))
    tit(c, u, 'TUDO VAZIO', y=200)
def p_usina(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        vgrad(c, -60, H+60, [0x6a7ab8, 0xffd08a], -60, W+120); chao(c, 960, 0x5a8f5a)
        for x in (180, 390):
            forma(c, [(x-90, 960), (x-55, 760), (x-70, 620), (x+70, 620), (x+55, 760), (x+90, 960)], 0xd9e4f5, 9)
            for i in range(3):
                k = (t*.35+i/3) % 1
                if u < d*.6: nuvemx(c, x+k*40, 600-k*170, .35+k*.4, 0xffffff)
        linha(c, (600, 960), (600, 560), INK, 16); linha(c, (540, 600), (660, 600), INK, 14)
        for x in (540, 660): bola(c, x, 600, 18, 0xffd83d if u < d*.7 else 0x4c505f)
    tit(c, u, 'AS USINAS', 'PRECISAM DE GENTE', y=200)
def p_apagao(c, t, u, d):
    k = ease((u-.3)/1.0)
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        ceu_estrelado(c, t)
        for i, (x, w, h) in enumerate(((10, 150, 420), (180, 160, 300), (360, 150, 470), (530, 180, 350))):
            caixa(c, x, 1000-h, w, h, 0x232a52, 8, 8)
            for j in range(4):
                for m in range(3):
                    aceso = ((i*5+j*3+m) % 12)/12 > k*1.05
                    caixa(c, x+20+m*(w-66)/2, 1030-h+j*70, 26, 36, 0xffd83d if aceso else 0x10142e, 4, 4)
        chao(c, 1000, 0x2b2f45)
        guy(c, 360, 1110, .65, t, mouth='o', eye=1.4, hl=(-130, -220), hr=(130, -220))
    letreiro(c, 'SEM LUZ', 360, 210, u-Q(3, 'luz')+.4, 140, BRANCO)
def p_metro(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0x2a2f4a, 0x4a5070], -60, W+120)
        for x in range(0, 720, 60): linha(c, (x, 420), (x, 960), 0x3c4260, 4)
        caixa(c, 60, 640, 600, 300, 0xd9e4f5, 60, 10); rect(c, 60, 830, 600, 36, P(0xe2493f))
        for i in range(4): caixa(c, 100+i*135, 690, 100, 110, 0x9fdcff, 14, 7)
        bola(c, 150, 950, 40, 0x232a52); bola(c, 570, 950, 40, 0x232a52); chao(c, 990, 0x5c6078)
        agua(c, t, mix(1120, 780, ease(u/d)), 0x1d8fd6, a=.85)
    tit(c, u, 'O METRÔ', 'ALAGA', y=200)
def p_ano(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 900):
        rua(c, t); mato(c, t, ease(u/1.6), 990); mato(c, t+1, ease((u-.4)/1.6), 1100)
    tit(c, u, '1 ANO', 'DEPOIS', y=200)
def p_animais(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        rua(c, t); mato(c, t, 1, 990)
        bicho(c, mix(-100, 330, ease(u/(d*.8))), 1030, 1.1, t); bicho(c, mix(860, 560, ease(u/d)), 1100, .75, t, -1)
    selo(c, 'NOVOS MORADORES', 360, 300, u-.5, tam=52)
def p_arvores(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        rua(c, t); k = ease(u/2.0)
        for x, s in ((100, 2.0), (370, 2.6), (620, 1.8)): arvore(c, x, 1060, s*k+.05)
        for i, x in enumerate((140, 400, 580)):
            if k > i*.25: linha(c, (x, 1070), (x+60, 1110), INK, 8); linha(c, (x+60, 1110), (x+30, 1180), INK, 8)
    tit(c, u, 'DÉCADAS', 'DEPOIS', y=200)
def p_seculos(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        ceu_dia(c, t); ruinas(c, t, ease(u/(d*.8))); chao(c, 960, 0x4f9f4f); mato(c, t, 1, 975)
        for x, s in ((60, 1.4), (660, 1.6), (300, 1.0)): arvore(c, x, 1100, s)
    tit(c, u, 'CENTENAS', 'DE ANOS', y=200)
def p_piramide(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 800):
        vgrad(c, -60, H+60, [0xffb07a, 0xffe6b8], -60, W+120); solx(c, 590, 500, 60, t); chao(c, 960, 0xe0b060)
        forma(c, [(60, 960), (330, 560), (600, 960)], 0xd9995a, 10)
        for j in range(1, 8): linha(c, (60+j*34, 960-j*50), (600-j*34, 960-j*50), 0x8a5a3c, 5)
        garrafa(c, 610, 1090, .9)
        guy(c, 130, 1110, .7, t, mouth='smile', hr=(150, -280))
    tit(c, u, 'PEDRA E', 'PLÁSTICO FICAM', y=200)
def p_ultimo(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0x3a2b7a, 0xff9d5c], -60, W+120)
        for i, (x, w, h) in enumerate(((0, 150, 330), (170, 130, 240), (420, 140, 380), (580, 160, 260))): caixa(c, x, 960-h, w, h, 0x2b2a5e, 8, 8)
        chao(c, 960, 0x4c505f)
        guy(c, 360, 1100, 1.05, t, mouth='smile', look=(math.sin(u*1.5), -.6), hl=(-170, -250), hr=(170, -250))
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
PLANOS = [(0.0, p_acorda), (A(1, 'Todas'), p_rua_vazia), (A(2), p_ferias), (A(2, 'lojas'), p_lojas),
    (A(3), p_usina), (A(3, 'então'), p_apagao), (A(4), p_metro), (A(5), p_ano), (A(5, 'animais'), p_animais),
    (A(6), p_arvores), (A(7), p_seculos), (A(8), p_piramide), (A(9), p_ultimo),
    (A(9, 'Me'), fim(rua, 'O QUE FARIA', 'PRIMEIRO?'))]
def CAPA(c):
    rua(c, .4); mato(c, .4, 1, 990); bicho(c, 560, 1040, .8, .3, -1)
    guy(c, 290, 1100, 1.15, .4, mouth='o', eye=1.5, hl=(-150, -300), hr=(150, -300))
    tit(c, 2, 'E SE TODO MUNDO', 'SUMISSE?', y=190)

SCENES = montar(PLANOS)
def SONS(): return sons(PLANOS)
