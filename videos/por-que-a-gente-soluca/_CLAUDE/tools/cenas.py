carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py'); carrega(AQUI/'kit3.py')
SAIDA = 'por-que-a-gente-soluca_v01.mp4'

def coz(c, t): cozinha(c, t)
def pulo_hic(t, per=1.1):
    k = (t % per)/per
    return math.sin(math.pi*k/.25)*60 if k < .25 else 0
def hic(c, t, x, y, per=1.1, tam=100):
    k = (t % per)/per
    if k < .6: text(c, 'HIC!', x, y-k*80, tam*(.7+.5*pop(k/.2)), AMARELO, INK, 12, 1-max(0, k-.35)*3)
def mesa(c, x, y):
    caixa(c, x-240, y, 480, 44, 0x9c5f34, 10, 8)
    for dx in (-210, 180): caixa(c, x+dx, y+44, 30, 150, 0x8a5a3c, 6, 6)
    elipse(c, x, y-6, 110, 24, 0xffffff); bola(c, x-30, y-30, 30, 0xe2493f); bola(c, x+26, y-26, 34, 0x52c95a)
def torso(c, t, baixo, fecha=0.0):
    caixa(c, 130, 500, 460, 640, 0xffd0a8, 130, 11)
    for lado in (-1, 1): elipse(c, 360+lado*105, 690, 85, 140+26*baixo, 0xff9aa8)
    linha(c, (360, 500), (360, 640), 0xd9707a, 34)
    y = 850+46*baixo
    p = skia.Path(); p.moveTo(150, y+60); p.quadTo(360, y-110+120*baixo, 570, y+60)
    c.drawPath(p, P(INK, stroke=46)); c.drawPath(p, P(0xe2493f, 1, stroke=30))
def cordas(c, x, y, fecha):
    bola(c, x, y, 150, 0xffd0a8, 11)
    for lado in (-1, 1):
        a = 62*(1-fecha)
        forma(c, [(x+lado*a, y-110), (x+lado*(a+46), y-60), (x+lado*(a+46), y+60), (x+lado*a, y+110), (x+lado*4, y+100), (x+lado*4, y-100)] if fecha > .7 else [(x+lado*18, y-110), (x+lado*(a+46), y+90), (x+lado*a, y+100)], 0xff9aa8, 8)
def p_almoco(c, t, u, d):
    q = Q(1, 'hic')
    with cam(c, 1.0+.12*ease(u/d), 360, 900):
        coz(c, t)
        salto = 60*math.sin(math.pi*clamp((u-q)/.25))
        guy(c, 360, 1080-salto, .95, t, mouth='o' if u > q else 'happy', eye=1.6 if u > q else 1, hr=(60, -240+math.sin(t*5)*30), hl=(-100, -200))
        mesa(c, 360, 980)
        if u > q: text(c, 'HIC!', 520, 620, 130*pop((u-q)/.2), AMARELO, INK, 14)
    tit(c, u, 'ALMOÇO', 'TRANQUILO...', y=200)
def p_deonde(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 850):
        fundo(c, t, 0x4a2b8a, 0xff8a7a); chao(c, 1090, 0x2fd0c8)
        guy(c, 360, 1110-pulo_hic(t), 1.05, t, mouth='o', eye=1.5, brow=1, hl=(-150, -250), hr=(150, -250))
        hic(c, t, 150, 700); hic(c, t+.55, 580, 640)
    tit(c, u, 'DE ONDE VEM', 'O SOLUÇO?', y=200)
def p_diafragma(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        fundo(c, t, 0x101a4f, 0x2b4ab0); torso(c, t, .5+.5*math.sin(t*2.6))
        k = ease((u-Q(2, 'diafragma')+.4)/.4)
        if k > 0: linha(c, (640, 1050), (500, 890), AMARELO, 14*k); bola(c, 500, 890, 18*k, AMARELO)
    tit(c, u, 'O DIAFRAGMA', y=200)
    selo(c, 'AJUDA A RESPIRAR', 360, 330, u-Q(2, 'respirar')+.5, tam=46)
def p_puxao(c, t, u, d):
    q = Q(3, 'puxão')
    baixo = pop(clamp((u-q)/.18)) if u > q else 0
    with cam(c, 1.0+.06*ease(u/d), 360+(math.sin(t*60)*8 if q < u < q+.25 else 0), 800):
        fundo(c, t, 0x2a0f3f, 0x7a2b6a); torso(c, t, baixo)
        if u > q:
            for i in range(4):
                k = (u*1.6+i/4) % 1; forma(c, [(325, 380+k*240), (395, 380+k*240), (360, 430+k*240)], 0xffffff, 6)
    tit(c, u, 'UM PUXÃO', 'SOZINHO', y=200)
def p_cordas(c, t, u, d):
    q = Q(4, 'fecham')
    f = clamp((u-q)/.15)
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        fundo(c, t, 0x101a4f, 0x2b4ab0); cordas(c, 360, 800, f)
    tit(c, u, 'AS CORDAS', 'VOCAIS FECHAM', y=200)
    q2 = Q(4, 'hic')
    if u > q2: text(c, 'HIC!', 360, 1070, 170*pop((u-q2)/.2), AMARELO, INK, 16)
def p_causas(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        coz(c, t)
        rapido = u < Q(5, 'encher')
        guy(c, 360, 1090, .95, t, mouth='o' if math.sin(t*22) > 0 else 'flat', eye=.8, hr=(50, -270+math.sin(t*(18 if rapido else 7))*36), hl=(-130, -220))
        mesa(c, 360, 990)
        if u > Q(5, 'gás')-.6:
            copo(c, 600, 975, .9)
            for i in range(8):
                k = (t*1.1+i/8) % 1; bola(c, 575+(i*17) % 55, 960-k*230, 8+i % 3*3, 0xffffff, 3)
    letreiro(c, 'COMER RÁPIDO', 360, 200, u-Q(5, 'rápido')+.5, 94, BRANCO)
    letreiro(c, 'BARRIGA CHEIA', 360, 310, u-Q(5, 'barriga')+.3, 88)
    letreiro(c, 'BEBIDA COM GÁS', 360, 420, u-Q(5, 'gás')+.5, 82, AZUL_C)
def p_parar(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 900):
        sala(c, t, sofa=False)
        agua_ = u > Q(6, 'beber')-.2
        guy(c, 360, 1110, 1.05, t, mouth='flat', eye=.3 if not agua_ else 1.0, brow=.8, hr=(50, -305), hl=(-130, -190))
        if agua_: copo(c, 420, 830, .55, 1-.7*ease((u-Q(6, 'beber'))/1.2))
    tit(c, u, 'PRENDER O AR', None, y=200)
    letreiro(c, 'OU BEBER ÁGUA', 360, 320, u-Q(6, 'beber')+.3, 88, AZUL_C)
    selo(c, 'NEM SEMPRE FUNCIONA', 360, 440, u-Q(6, 'Nenhuma')+.3, 0xb8341d, BRANCO, 46)
def p_susto(c, t, u, d):
    q = Q(7, 'resolve')
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        fundo(c, t, 0xc8431d, 0xffb52e); chao(c, 1090, 0x8a5a3c)
        s = ease((u-.4)/.25)
        guy(c, 230, 1110-60*math.sin(math.pi*clamp((u-.5)/.4)), .85, t, mouth='o', eye=1.7, brow=1, hl=(-150, -320), hr=(150, -320))
        amigo(c, mix(800, 520, s), 1110, .85, t, mouth='happy', hl=(-170, -330), hr=(110, -360))
        if s > .9: text(c, 'BU!', 520, 620+math.sin(t*30)*8, 140, BRANCO, INK, 14)
    tit(c, u, 'E SUSTO?', 'SEM GARANTIA', y=200)
def p_medico(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        fundo(c, t, 0x0d4f6f, 0x2fd0c8)
        caixa(c, 150, 520, 420, 380, 0xfff6d0, 24, 10); caixa(c, 150, 520, 420, 90, 0xe2493f, 24, 9)
        text(c, 'MAIS DE', 360, 690, 56, INK, BRANCO, 3); text(c, '2 DIAS?', 360, 810, 110, 0xe2493f, INK, 9)
        bola(c, 360, 1010, 70, 0xffffff); linha(c, (360, 965), (360, 1055), 0xe2493f, 30); linha(c, (315, 1010), (405, 1010), 0xe2493f, 30)
        guy(c, 100, 1130, .6, t, mouth='flat'); hic(c, t, 120, 880, 1.1, 60)
    letreiro(c, 'QUASE SEMPRE PASSA', 360, 210, u-.1, 76, VERDE_T)
    selo(c, 'PROCURE UM MÉDICO', 360, 360, u-Q(8, 'médico')+1.0, tam=48)
def p_japensou(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        sala(c, t, noite=True, sofa=False); cama(c, t, 360)
        guy(c, 360, 1090-pulo_hic(t, .9)*.6, .95, t, legs=False, mouth='flat', eye=1.5, brow=1, hl=(-150, -200), hr=(150, -200))
        caixa(c, 120, 950, 480, 130, 0x3d8bff, 40, 9); hic(c, t, 560, 680, .9)
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
PLANOS = [(0.0, p_almoco), (A(1, 'De'), p_deonde), (A(2), p_diafragma), (A(3), p_puxao), (A(4), p_cordas),
    (A(5), p_causas), (A(6), p_parar), (A(7), p_susto), (A(8), p_medico), (A(9), p_japensou),
    (A(9, 'Me'), fim(coz, 'QUAL É O', 'SEU TRUQUE?'))]
def CAPA(c):
    coz(c, .4); guy(c, 360, 1110, 1.15, .4, mouth='o', eye=1.6, brow=1, hl=(-160, -270), hr=(160, -270))
    text(c, 'HIC!', 570, 640, 120, AMARELO, INK, 14)
    tit(c, 2, 'POR QUE A GENTE', 'SOLUÇA?', y=190)

SCENES = montar(PLANOS)
def SONS(): return sons(PLANOS)
