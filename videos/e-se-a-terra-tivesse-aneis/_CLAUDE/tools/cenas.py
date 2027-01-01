carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py'); carrega(AQUI/'kit3.py')
SAIDA = 'e-se-a-terra-tivesse-aneis_v01.mp4'

def paisagem(c, t, noite=False):
    if noite: ceu_estrelado(c, t)
    else: ceu_dia(c, t)
def solo(c, t, cor=0x8ed16a):
    chao(c, 960, cor)
    for x, s in ((50, 1.4), (670, 1.7)): arvore(c, x, 1000, s)
def p_olha(c, t, u, d):
    with cam(c, 1.16-.16*ease(u/1.6), 360, 750):
        paisagem(c, t); arco_ceu(c, 360, 1000, 430, ease((u-.2)/1.4), esp=40); solo(c, t)
        guy(c, 360, 1110, .85, t, mouth='o', eye=1.5, look=(0, -1), hl=(-150, -230), hr=(90, -440))
    tit(c, u, 'A TERRA', 'GANHOU ANÉIS!', y=190)
def p_planeta(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 780):
        ceu_estrelado(c, t); terra_aneis(c, 360, 780, 170, t, ease(u/1.2), 0)
        for i in range(int(15*ease((u-.8)/1.0))): linha(c, (196+i*23, 780), (208+i*23, 780), VERMELHO, 9)
    tit(c, u, 'EM VOLTA DA', 'LINHA DO EQUADOR', y=190)
def p_risco(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 750):
        paisagem(c, t); k = ease(u/1.2)
        for cor, w in ((INK, 34), (0xfff0c8, 20)): c.drawLine(360, 960, 360, mix(960, -60, k), P(cor, stroke=w))
        solo(c, t, 0x52b85a); guy(c, 230, 1110, .8, t, mouth='happy', look=(.6, -1), hr=(120, -420))
    tit(c, u, 'NO EQUADOR:', 'UM RISCO FINO', y=190)
def p_arco(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        paisagem(c, t); arco_ceu(c, 300, 1040, 520, ease(u/1.5), esp=54)
        chao(c, 960, 0x8ed16a); casa(c, 190, 1000, 1.1, t); casa(c, 520, 990, .9, t)
        maria(c, 370, 1120, .6, t, mouth='happy', hr=(140, -340), look=(0, -1))
    tit(c, u, 'MAIS LONGE:', 'UM ARCO ENORME', y=190)
def p_iris(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        paisagem(c, t); arco_iris(c, 360, 1000, 330, 1, 22); arco_ceu(c, 360, 1000, 460, ease(u/1.0), esp=30); solo(c, t)
        guy(c, 360, 1110, .75, t, mouth='happy', hl=(-160, -330), hr=(160, -330))
    selo(c, 'QUE NUNCA VAI EMBORA', 360, 280, u-.8, tam=48)
def p_saturno(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        ceu_estrelado(c, t)
        for frente in (False, True):
            if frente: bola(c, 270, 700, 120, 0xe8c078)
            c.save(); c.translate(270, 700); c.rotate(-18); c.clipRect(skia.Rect.MakeXYWH(-400, 0 if frente else -400, 800, 400))
            oval(c, 0, 0, 220, 60, P(0xbfefff, 1, stroke=30)); c.restore()
        solx(c, 640, 480, 56, t)
        k = ease((u-Q(5, 'Sol')+.4)/1.2)
        c.save(); c.translate(520, 940); c.scale(1-.8*k, 1-.8*k); caixa(c, -80, -80, 160, 160, 0xbfefff, 30, 9); c.restore()
        if k > .1:
            for i in range(3):
                q = (t*.7+i/3) % 1; nuvemx(c, 520+(i-1)*70, 900-q*200, .3*(1-q)+.1)
    tit(c, u, 'O GELO', 'NÃO DURARIA', y=190)
def p_pedra(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 800):
        ceu_estrelado(c, t); r = random.Random(4)
        for i in range(46):
            x = (r.uniform(0, 900)+t*70) % 900-90; y = 800+(x-360)*-.22+r.uniform(-120, 120); s = r.uniform(12, 48)
            forma(c, [(x-s, y), (x-s*.4, y-s*.9), (x+s*.7, y-s*.6), (x+s, y+s*.3), (x, y+s*.8)], (0x9c8266, 0x8a8f9f, 0xc8a15a)[i % 3], 6)
    tit(c, u, 'PEDRA E', 'POEIRA', y=200)
def p_noite(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        ceu_estrelado(c, t); arco_ceu(c, 360, 1040, 500, ease(u/1.2), esp=50); chao(c, 960, 0x2f6a4a)
        linha(c, (470, 1090), (500, 1000), INK, 12); linha(c, (530, 1090), (500, 1000), INK, 12)
        c.save(); c.translate(500, 990); c.rotate(-40); caixa(c, -90, -28, 180, 56, 0x8a93b8, 16, 8); c.restore()
        guy(c, 300, 1110, .8, t, mouth='flat', brow=1, hr=(140, -230), hl=(-130, -180))
    tit(c, u, 'MAIS LUZ', 'MENOS ESTRELAS', y=190)
def p_sombra(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        paisagem(c, t); arco_ceu(c, 360, 1040, 520, 1, esp=56); solx(c, 360, mix(380, 520, ease(u/d)), 58, t)
        solo(c, t, 0x9fc8a0); neve(c, t, int(90*ease((u-Q(8, 'inverno')+.6)/.8)))
        k = ease((u-Q(8, 'sombra')+.4)/.8)
        rect(c, -60, -60, W+120, H+120, P(0x101a4a, .45*k))
        guy(c, 360, 1110, .85, t, mouth='flat', brow=.8, hl=(30, -200), hr=(-30, -200), lean=math.sin(t*30)*3*k)
    tit(c, u, 'SOMBRA DOS', 'ANÉIS', y=190)
def p_japensou(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        sala(c, t, noite=True, sofa=False, deco=False)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(390, 440, 250, 260)); arco_ceu(c, 515, 720, 200, ease(u/1.0), esp=24); c.restore()
        guy(c, 270, 1100, 1.0, t, mouth='o', eye=1.4, look=(1, -1), hr=(140, -330), hl=(-130, -190))
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
def fundo_fim(c, t): ceu_dia(c, t); arco_ceu(c, 360, 1000, 500, 1, esp=46); chao(c, 960, 0x8ed16a)
PLANOS = [(0.0, p_olha), (A(2), p_planeta), (A(3), p_risco), (A(4), p_arco), (A(4, 'parecido'), p_iris),
    (A(5), p_saturno), (A(6), p_pedra), (A(7), p_noite), (A(8), p_sombra), (A(9), p_japensou),
    (A(9, 'Me'), fim(fundo_fim, 'BONITO OU', 'ASSUSTADOR?'))]
def CAPA(c):
    ceu_estrelado(c, .3); terra_aneis(c, 360, 760, 200, .4, 1)
    guy(c, 360, 1160, .7, .4, mouth='o', eye=1.5, hl=(-150, -330), hr=(150, -330))
    tit(c, 2, 'E SE A TERRA', 'TIVESSE ANÉIS?', y=170)

SCENES = montar(PLANOS)
def SONS(): return sons(PLANOS)
