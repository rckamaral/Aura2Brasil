carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py'); carrega(AQUI/'kit3.py')
SAIDA = 'por-que-a-gente-boceja_v01.mp4'

def quarto(c, t): sala(c, t, sofa=False)
def cerebro(c, x, y, s, t, quente=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    cor = 0xff7a6a if quente > .5 else 0x9fdcff
    for dx, dy, r in ((-90, 10, 74), (0, -40, 92), (92, 8, 76), (-30, 44, 72), (48, 46, 70)): bola(c, dx, dy, r, cor, 10)
    for dx, dy, r in ((-90, 10, 66), (0, -40, 84), (92, 8, 68), (-30, 44, 64), (48, 46, 62)): bola(c, dx, dy, r, cor, 0)
    for dx, dy in ((-80, 0), (-10, -50), (60, -10), (-20, 40), (60, 50)): quad(c, (dx-30, dy), (dx, dy-34), (dx+30, dy+8), P(INK, stroke=7))
    c.restore()
def p_bocejo(c, t, u, d):
    with cam(c, 1.0+.2*ease(u/d), 360, 850):
        quarto(c, t); bocejo(c, 360, 1120, 1.3, t, ease((u-.3)/.7))
    tit(c, u, 'QUE BOCEJÃO!', y=200)
def p_voce(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 850):
        fundo(c, t, 0x4a2b8a, 0xff8a7a); chao(c, 1080, 0x2fd0c8)
        bocejo(c, 200, 1110, .8, t, ease(u/.6)); bocejo(c, 520, 1110, .75, t, ease((u-1.0)/.6), quem=maria)
    tit(c, u, 'JÁ DEU', 'VONTADE?', y=200)
def p_ar(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        fundo(c, t, 0x2f6fd0, 0x9fdcff)
        for i in range(12):
            k = (t*.7+i/12) % 1; a = i*.52
            bola(c, mix(360+math.cos(a)*420, 360, k), mix(760+math.sin(a)*420, 850, k), 30*(1-k*.6), 0xe8f8ff, 5)
            text(c, 'O2', mix(360+math.cos(a)*420, 360, k), mix(760+math.sin(a)*420, 850, k)+10, 28*(1-k*.6), INK, BRANCO, 0)
        bocejo(c, 360, 1120, 1.1, t, 1)
    tit(c, u, 'É PARA PEGAR', 'OXIGÊNIO?', y=200)
    if u > Q(2, 'não'):
        k = pop((u-Q(2, 'não'))/.3); c.save(); c.translate(360, 760); c.scale(k, k)
        for a, b in (((-170, -170), (170, 170)), ((170, -170), (-170, 170))): linha(c, a, b, INK, 60); linha(c, a, b, 0xe2493f, 38)
        c.restore()
        selo(c, 'NÃO CONFIRMOU', 360, 430, u-Q(2, 'não')-.2, 0xb8341d, BRANCO, 52)
def p_esfria(c, t, u, d):
    k = ease((u-Q(3, 'esfriar')+.2)/1.5)
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        fundo(c, t, 0x101a4f, 0x2b4ab0); cerebro(c, 360, 760, 1.4, t, 1-k)
        termometro(c, 90, 1100, mix(.9, .35, k), 1.0)
        for i in range(5):
            q = (t*.8+i/5) % 1
            if k > .1: linha(c, (720-q*260, 560+i*80), (680-q*260, 560+i*80), 0xbfefff, 16)
    tit(c, u, 'ESFRIAR', 'O CÉREBRO?', y=200)
def p_hipotese(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        fundo(c, t, 0x4a2b8a, 0x8a5ad0); chao(c, 1100, 0x2fd0c8)
        cerebro(c, 360, 640, .8, t, 0)
        amigo(c, 170, 1110, .8, t, mouth='o', brow=1, hr=(150, -320+math.sin(t*6)*20))
        maria(c, 550, 1110, .8, t+1, mouth='flat', brow=1, hl=(-150, -300-math.sin(t*5)*20))
        text(c, '?', 360, 880+math.sin(t*3)*14, 190, AMARELO, INK, 14)
    tit(c, u, 'AINDA É UMA', 'HIPÓTESE', y=200)
def p_sono(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 900):
        sala(c, t, noite=True, sofa=False); cama(c, t, 360)
        guy(c, 360, 1090, .95, t, legs=False, mouth='o' if (u % 2) > 1 else 'flat', eye=.25, hl=(-150, -200), hr=(40, -290))
        caixa(c, 120, 950, 480, 130, 0x3d8bff, 40, 9); zz(c, t, 500, 680)
    tit(c, u, 'SONO OU', 'TÉDIO', y=200)
def p_acordar(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        sala(c, t, sofa=False); relogio(c, 150, 700, 90, t, .2); cama(c, t, 360)
        bocejo(c, 360, 1090, .95, t, 1, legs=False, hl=(-200, -470), hr=(200, -470))
        caixa(c, 120, 950, 480, 130, 0x52c95a, 40, 9)
    tit(c, u, 'E AO', 'ACORDAR', y=200)
def p_pega(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        fundo(c, t, 0xc8641d, 0xffc94a); chao(c, 1080, 0x8a5a3c)
        for i, (quem, x) in enumerate(((guy, 130), (maria, 360), (amigo, 590))):
            bocejo(c, x, 1110, .68, t, ease((u-.3-i*.7)/.5), quem=quem)
    letreiro(c, 'BOCEJO PEGA!', 360, 220, u-Q(6, 'pega')+.4, 112, BRANCO)
def p_ler(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        sala(c, t, sofa=True, deco=False)
        bocejo(c, 360, 1100, 1.0, t, ease((u-1.4)/.6), hr=(80, -230), hl=(-80, -230))
        caixa(c, 210, 880, 300, 180, 0xfff6d0, 14, 9); text(c, 'BOCEJO', 360, 985, 58, INK, BRANCO, 2)
    tit(c, u, 'VER, OUVIR', 'OU ATÉ LER', y=200)
def p_grupo(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        campo(c, t); coracao(c, 360, 560, .8, t, cara=False)
        bocejo(c, 250, 1120, .8, t, 1); bocejo(c, 470, 1120, .78, t, ease((u-.8)/.5), quem=maria)
    tit(c, u, 'MAIS ENTRE', 'QUEM É PRÓXIMO', y=200)
def p_cao(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 950):
        sala(c, t, sofa=False)
        bocejo(c, 230, 1110, .95, t, ease(u/.6))
        k = ease((u-1.4)/.6)
        cachorro(c, 520, 1060, 1.5, 0, t)
        if k > 0: selo(c, 'UAAH', 540, 880-20*k, u-1.4, 0xffffff, INK, 50)
    tit(c, u, 'ATÉ ALGUNS', 'CACHORROS', y=200)
def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        fundo(c, t, 0x1a0f3f, 0x4a2b8a); chao(c, 1090, 0x2fd0c8); cerebro(c, 360, 600, .9, t, 0)
        text(c, '?', 600, 640, 170, AMARELO, INK, 14); guy(c, 360, 1110, .9, t, mouth='o', look=(0, -1), hr=(70, -340))
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
PLANOS = [(0.0, p_bocejo), (A(1, 'aposto'), p_voce), (A(2), p_ar), (A(3), p_esfria), (A(4), p_hipotese),
    (A(5), p_sono), (A(5, 'como'), p_acordar),
    (A(6), p_pega), (A(6, 'Ver'), p_ler), (A(7), p_grupo), (A(8), p_cao), (A(9), p_japensou),
    (A(9, 'Me'), fim(quarto, 'QUANTAS VEZES', 'VOCÊ BOCEJOU?'))]
def CAPA(c):
    quarto(c, .4); bocejo(c, 360, 1130, 1.4, .4, 1)
    tit(c, 2, 'POR QUE A GENTE', 'BOCEJA?', y=190)

SCENES = montar(PLANOS)
def SONS(): return sons(PLANOS)
