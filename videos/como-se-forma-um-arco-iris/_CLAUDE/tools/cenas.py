carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py'); carrega(AQUI/'kit3.py')
SAIDA = 'como-se-forma-um-arco-iris_v01.mp4'

def pos(c, t):
    ceu_dia(c, t); chao(c, 960, 0x8ed16a)
    for x, s in ((40, 1.2), (690, 1.5)): arvore(c, x, 1000, s)
def gotaG(c, x=360, y=780, R=230):
    bola(c, x, y, R, 0x9fdcff, 12); bola(c, x-80, y-90, 34, 0xffffff, 0)
def chove(c, t, x0=360, x1=720, a=1.0):
    for i in range(34):
        k = (t*1.4+i*.31) % 1; x = x0+(i*53) % int(x1-x0); y = 420+k*560
        linha(c, (x, y), (x-8, y+30), 0x52c4ff, 6)
def p_corre(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        pos(c, t); arco_iris(c, 460, 1000, 340, ease((u-.3)/1.4), 26)
        nuvemx(c, mix(200, -200, ease(u/d)), 500, .9, 0xb8c4d8, u < 1.0, t); solx(c, 110, 560, 50, t)
        guy(c, mix(0, 380, ease((u-1.0)/(d-1.0))), 1110, .8, t, walk=u > 1.0, mouth='happy', hr=(140, -320))
    tit(c, u, 'PAROU DE', 'CHOVER!', y=200)
def p_fim(c, t, u, d):
    with cam(c, 1.0+.18*ease(u/d), 360, 850):
        pos(c, t); arco_iris(c, 360, 1000, 340, 1, 26)
        guy(c, 150, 1110, .8, t, mouth='o', eye=1.4, hr=(150, -300))
        text(c, '?', 620, 960+math.sin(t*4)*14, 190, AMARELO, INK, 14)
    tit(c, u, 'DÁ PARA CHEGAR', 'NO FIM?', y=200)
def p_gotinhas(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        pos(c, t); solx(c, 100, 540, 60, t)
        r = random.Random(5)
        for i in range(30):
            x = r.uniform(240, 700); y = r.uniform(450, 940)+math.sin(t*3+i)*12; gota(c, x, y, .22+r.random()*.12)
        for i in range(4): linha(c, (180, 560+i*40), (mix(180, 520, ease(u/1.2)), 600+i*90), 0xfff6a0, 10)
    tit(c, u, 'LUZ + GOTINHAS', y=200)
def p_dentro(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 780):
        fundo(c, t, 0x101a4f, 0x2b4ab0); gotaG(c)
        a = ease(u/.9); b = ease((u-1.1)/.7); cc = ease((u-2.0)/.8)
        linha(c, (20, 640), (mix(20, 180, a), mix(640, 690, a)), 0xffffff, 22)
        if b > 0: linha(c, (180, 690), (mix(180, 560, b), mix(690, 830, b)), 0xffffff, 18)
        if cc > 0:
            for i, cor in enumerate(ARCO): linha(c, (560, 830), (mix(560, 190+i*10, cc), mix(830, 860+i*34, cc)), cor, 10)
    tit(c, u, 'DENTRO DA GOTA', None, y=190)
    selo(c, 'ENTRA, BATE E VOLTA', 360, 320, u-1.2, tam=46)
def p_cores(c, t, u, d):
    nomes = ('VERMELHO', 'LARANJA', 'AMARELO', 'VERDE', 'AZUL', 'VIOLETA')
    cores = (0xe2493f, 0xff9d3d, 0xffd83d, 0x52c95a, 0x3d8bff, 0x9b6fd6)
    pal = ('vermelho', 'laranja', 'amarelo', 'verde', 'azul', 'violeta')
    with cam(c, 1.0+.05*ease(u/d), 360, 800):
        fundo(c, t, 0x101a4f, 0x2b4ab0)
        for i in range(6):
            k = pop((u-Q(4, pal[i])+.15)/.25)
            if k <= 0: continue
            y = 430+i*108; c.save(); c.translate(360, y); c.scale(k, k)
            caixa(c, -250, -45, 500, 94, cores[i], 26, 9); text(c, nomes[i], 0, 22, 58, BRANCO, INK, 10); c.restore()
    tit(c, u, 'AS CORES', 'SE SEPARAM', y=190)
def p_costas(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        pos(c, t); solx(c, 100, 620, 66, t)
        arco_iris(c, 540, 1000, 190, ease((u-1.6)/1.0), 18); chove(c, t, 380, 700)
        guy(c, 270, 1110, .85, t, mouth='happy', look=(1, -.6), hr=(140, -340))
        for i in range(3): linha(c, (170, 660+i*60), (mix(170, 400, ease(u/1.0)), 690+i*70), 0xffd83d, 10)
    letreiro(c, 'SOL ATRÁS', 360, 200, u-Q(5, 'Sol')+.3, 110)
    letreiro(c, 'CHUVA NA FRENTE', 360, 320, u-Q(5, 'chuva')+.3, 82, AZUL_C)
def p_anda(c, t, u, d):
    x = mix(110, 430, ease(u/d))
    with cam(c, 1.0+.06*ease(u/d), 360, 850):
        pos(c, t); arco_iris(c, x+170, 1000, 260, 1, 20)
        guy(c, x, 1110, .75, t, walk=True, mouth='flat', brow=1, hr=(150, -300))
    tit(c, u, 'ELE ANDA', 'O ARCO TAMBÉM', y=200)
def p_circulo(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        ceu_dia(c, t)
        arco_iris(c, 360, 800, 300, 1, 24)
        c.save(); c.translate(360, 800); c.rotate(180); c.translate(-360, -800); arco_iris(c, 360, 800, 300, ease((u-.4)/1.4), 24); c.restore()
        a = 1-.75*ease((u-Q(7, 'chão')+.5)/.8)
        rect(c, -60, 820, W+120, H, P(0x8ed16a, a)); linha(c, (-60, 820), (780, 820), INK, 8)
    tit(c, u, 'É UM', 'CÍRCULO!', y=200)
def p_aviao(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        ceu_dia(c, t)
        c.save(); k = ease((u-.4)/1.4)
        arco_iris(c, 360, 800, 280, k, 22, 360); c.restore()
        for i in range(6):
            x = (i*190-t*80) % 900-90; nuvemx(c, x, 1050+(i % 3)*50, .8, 0xffffff)
        aviao(c, mix(-80, 360, ease(u/(d*.7))), 800+math.sin(t*3)*8, 1.4)
    tit(c, u, 'DE UM AVIÃO', None, y=200)
    selo(c, 'CÍRCULO INTEIRO', 360, 330, u-Q(8, 'inteiro')+.6, 0x1d9e5a, BRANCO, 50)
def p_duplo(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        pos(c, t); arco_iris(c, 360, 1000, 240, 1, 22)
        k = ease((u-.2)/1.2)
        if k > 0:
            c.saveLayerAlpha(None, 130)
            for i, cor in enumerate(reversed(ARCO)):
                r = 360-i*14
                c.drawArc(skia.Rect.MakeXYWH(360-r, 1000-r, 2*r, 2*r), 180, 180*k, False, P(cor, 1, stroke=16))
            c.restore()
        guy(c, 360, 1120, .7, t, mouth='o', eye=1.5, look=(0, -1), hl=(-150, -300), hr=(150, -300))
    tit(c, u, 'UM SEGUNDO', 'ARCO', y=200)
    selo(c, 'CORES AO CONTRÁRIO', 360, 440, u-Q(8, 'contrária')+.8, tam=46)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        pos(c, t)
        arco_iris(c, 190, 1000, 200, ease(u/1.0), 14); arco_iris(c, 540, 1000, 200, ease((u-.5)/1.0), 14)
        guy(c, 190, 1110, .7, t, mouth='happy', hr=(140, -320)); maria(c, 540, 1110, .7, t+1, mouth='happy', hl=(-140, -320))
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
def fundo_fim(c, t): pos(c, t); arco_iris(c, 360, 1000, 340, 1, 26)
PLANOS = [(0.0, p_corre), (A(1, 'Será'), p_fim), (A(2), p_gotinhas), (A(3), p_dentro), (A(4), p_cores), (A(5), p_costas),
    (A(6), p_anda), (A(7), p_circulo), (A(8), p_aviao), (A(8, 'às'), p_duplo), (A(9), p_japensou),
    (A(9, 'Me'), fim(fundo_fim, 'ONDE VOCÊ', 'VIU O MAIS BONITO?'))]
def CAPA(c):
    pos(c, .4); arco_iris(c, 360, 1000, 340, 1, 30)
    guy(c, 360, 1130, .95, .4, mouth='happy', hl=(-160, -330), hr=(160, -330))
    tit(c, 2, 'COMO NASCE', 'O ARCO-ÍRIS?', y=190)

SCENES = montar(PLANOS)
def SONS(): return sons(PLANOS)
