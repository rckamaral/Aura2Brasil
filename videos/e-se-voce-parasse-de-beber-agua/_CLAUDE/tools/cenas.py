carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py'); carrega(AQUI/'kit3.py')
SAIDA = 'e-se-voce-parasse-de-beber-agua_v01.mp4'

def trilha(c, t):
    vgrad(c, -60, H+60, [0xffa45c, 0xffe0a0], -60, W+120); solx(c, 580, 500, 80, t); chao(c, 960, 0xd9995a)
    for x, h in ((70, 170), (660, 120)):
        linha(c, (x, 980), (x, 980-h), 0x35a853, 44); linha(c, (x, 900), (x+44, 870), 0x35a853, 26)
def suor(c, t, x, y, n=3):
    for i in range(n):
        k = (t*.9+i/n) % 1; gota(c, x+(i-1)*90, y+k*140, .2)
def corpo_agua(c, t, nivel):
    p = skia.Path(); p.addCircle(360, 560, 90); p.addRoundRect(skia.Rect.MakeXYWH(250, 660, 220, 280), 70, 70)
    p.addRoundRect(skia.Rect.MakeXYWH(262, 900, 80, 220), 40, 40); p.addRoundRect(skia.Rect.MakeXYWH(378, 900, 80, 220), 40, 40)
    c.drawPath(p, P(INK, stroke=22)); c.drawPath(p, P(0xe8f6ff))
    c.save(); c.clipPath(p, True); agua(c, t, mix(1130, 470, nivel), 0x3da9ff, 10); c.restore()
def vovo(c, x, y, s, t, **kw):
    global SHIRT, SCARF
    antes = SHIRT, SCARF
    SHIRT, SCARF = 0x7a8a6a, 0x8a5a3c
    try: guy(c, x, y, s, t, hat=False, **kw)
    finally: SHIRT, SCARF = antes
    c.save(); c.translate(x, y-s*318); c.scale(s, s)
    for dx, dy, r in ((-52, -34, 24), (-22, -62, 27), (18, -64, 28), (52, -36, 23)): bola(c, dx, dy, r, 0xe4e4ec, 6)
    for dx in (-26, 26): c.drawCircle(dx, -6, 22, P(INK, stroke=5))
    linha(c, (-5, -6), (5, -6), INK, 5)
    c.restore()
    linha(c, (x+s*120, y-s*180), (x+s*140, y), 0x6b3f2c, 16*s)

def p_caminha(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        trilha(c, t)
        guy(c, mix(80, 360, ease(u/d)), 1110, .9, t, walk=True, mouth='happy' if u < Q(1, 'esqueceu') else 'o', eye=1 if u < Q(1, 'esqueceu') else 1.6)
        if u > Q(1, 'garrafa')-.3:
            bola(c, 590, 760, 120, 0xffffff); garrafa(c, 590, 850, 1.0); linha(c, (510, 690), (670, 830), 0xe2493f, 22)
    tit(c, u, 'DIA QUENTE', y=200)
    letreiro(c, 'SEM GARRAFA', 360, 320, u-Q(1, 'garrafa')+.3, 100, VERMELHO)
def p_sem(c, t, u, d):
    with cam(c, 1.0+.18*ease(u/d), 360, 850):
        trilha(c, t); guy(c, 360, 1110, 1.1, t, mouth='flat', brow=1.2, look=(math.sin(u*3), 0), hl=(-140, -220), hr=(70, -340))
        suor(c, t, 360, 700)
    tit(c, u, 'E SE NÃO', 'BEBER NADA?', y=200)
def p_perde(c, t, u, d):
    with cam(c, 1.0+.06*ease(u/d), 360, 850):
        fundo(c, t, 0x0d3f7a, 0x3fa9ff); corpo_agua(c, t, mix(.85, .45, ease(u/d)))
        for i in range(6):
            k = (t*.8+i/6) % 1; lado = -1 if i % 2 else 1; gota(c, 360+lado*(130+k*200), 620+(i % 3)*150+k*60, .3*(1-k)+.08)
    tit(c, u, 'O CORPO PERDE', 'ÁGUA SEMPRE', y=200)
def p_sede(c, t, u, d):
    with cam(c, 1.0+.3*ease(u/d), 360, 830):
        trilha(c, t); guy(c, 360, 1120, 1.25, t, mouth='o', eye=.8, brow=1, hr=(40, -300), hl=(-140, -200))
    tit(c, u, '1º AVISO:', 'SEDE', y=200)
    selo(c, 'BOCA SECA', 360, 440, u-Q(3, 'boca')+.3, tam=56)
def p_xixi(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        banheiro(c, t)
        k = ease((u-Q(4, 'escuro')+.6)/1.2)
        for x, cor, nome in ((210, 0xfff3a0, 'NORMAL'), (500, 0xc8861d, 'ESCURO')):
            if x > 300 and k <= 0: continue
            c.save(); c.translate(x, 960)
            forma(c, [(-75, -280), (75, -280), (60, 0), (-60, 0)], 0xe8f6ff, 9); forma(c, [(-68, -190), (68, -190), (58, -6), (-58, -6)], cor, 0)
            linha(c, (-75, -280), (-60, 0), INK, 9); linha(c, (75, -280), (60, 0), INK, 9); c.restore()
            text(c, nome, x, 1040, 50, BRANCO, INK, 10)
    tit(c, u, 'O XIXI', 'FICA ESCURO', y=200)
def p_rins(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        fundo(c, t, 0x7a2b4a, 0xe2607a)
        for x, s in ((230, -1), (490, 1)):
            c.save(); c.translate(x, 780); c.scale(s, 1)
            p = skia.Path(); p.moveTo(-10, -160); p.cubicTo(140, -150, 140, 150, -10, 160); p.cubicTo(-100, 150, -20, 60, -30, 0); p.cubicTo(-20, -60, -100, -160, -10, -160); p.close()
            c.drawPath(p, P(0xb8432d)); c.drawPath(p, P(INK, stroke=10)); c.restore()
            gota(c, x, 790+math.sin(t*4+x)*10, .6)
    tit(c, u, 'OS RINS', 'SEGURAM A ÁGUA', y=200)
def p_cabeca(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        trilha(c, t)
        tonto = u > Q(5, 'tontura')-.2
        guy(c, 360+(math.sin(t*4)*40 if tonto else 0), 1110, 1.05, t, lean=math.sin(t*4)*14 if tonto else 0, mouth='flat', eye=.35, brow=1, hl=(-55, -320), hr=(55, -320))
        if tonto:
            for i in range(5):
                a = t*5+i*TAU/5; bola(c, 360+math.cos(a)*120, 690+math.sin(a)*34, 16, 0xffd83d, 5)
    letreiro(c, 'DOR DE CABEÇA', 360, 200, u-Q(5, 'dor')+.3, 94, BRANCO)
    letreiro(c, 'CANSAÇO', 360, 310, u-Q(5, 'cansaço')+.3, 100)
    letreiro(c, 'TONTURA', 360, 420, u-Q(5, 'tontura')+.3, 100, VERMELHO)
def p_grave(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        fundo(c, t, 0x5a0f1f, 0xc8243d)
        coracao(c, 360, 720, 1.4, t*2.2, cara=False)
        guy(c, 360, 1140, .7, t, mouth='o', eye=.5, brow=1, lean=math.sin(t*3)*10, hl=(-130, -200), hr=(40, -250))
    letreiro(c, 'CASO GRAVE', 360, 200, u-.1, 116, BRANCO)
    selo(c, 'MÉDICO COM URGÊNCIA', 360, 330, u-Q(6, 'atendimento')+.3, tam=46)
def p_dias(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0x2b2460, 0x5a3f9e], -60, W+120)
        caixa(c, 160, 520, 400, 380, 0xfff6d0, 24, 10); caixa(c, 160, 520, 400, 90, 0xe2493f, 24, 9)
        text(c, 'SÓ', 360, 690, 60, INK, BRANCO, 3); text(c, 'POUCOS', 360, 780, 82, 0xe2493f, INK, 8); text(c, 'DIAS', 360, 865, 72, INK, BRANCO, 3)
        guy(c, 110, 1130, .6, t, mouth='flat', brow=1, hr=(120, -260))
    tit(c, u, 'SEM ÁGUA:', None, y=200)
    selo(c, 'NÃO TESTE!', 360, 1030, u-Q(7, 'testar')+.8, 0xb8341d, BRANCO, 66)
def p_familia(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 900):
        sala(c, t, sofa=True, deco=True)
        maria(c, 360, 1110, .8, t, mouth='happy', hr=(110, -230), hl=(-110, -230)); copo(c, 450, 930, .5)
        guy(c, 140, 1110, .52, t, mouth='happy', hr=(140, -260))
        vovo(c, 590, 1110, .74, t, mouth='happy', hr=(120, -180), hl=(-130, -250))
    tit(c, u, 'CRIANÇAS', 'E IDOSOS', y=200)
    selo(c, 'OFEREÇA ÁGUA', 360, 430, u-Q(8, 'oferecer')+.3, tam=52)
def p_japensou(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 850):
        cozinha(c, t); k = ease((u-1.0)/1.4)
        guy(c, 330, 1110, 1.05, t, mouth='happy', eye=.3 if 0 < k < 1 else 1, hr=(60, -300), hl=(-130, -190))
        copo(c, 420, 830, .65, 1-k)
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
PLANOS = [(0.0, p_caminha), (A(1, 'que'), p_sem), (A(2), p_perde), (A(3), p_sede), (A(4), p_xixi), (A(4, 'porque'), p_rins),
    (A(5), p_cabeca), (A(6), p_grave), (A(7), p_dias), (A(8), p_familia), (A(9), p_japensou),
    (A(9, 'Vai'), fim(cozinha, 'JÁ BEBEU', 'ÁGUA HOJE?'))]
def CAPA(c):
    trilha(c, .4); guy(c, 360, 1120, 1.15, .4, mouth='o', eye=.7, brow=1.2, hr=(50, -320), hl=(-150, -200)); suor(c, .3, 360, 690)
    tit(c, 2, 'E SE VOCÊ NÃO', 'BEBESSE ÁGUA?', y=190)

SCENES = montar(PLANOS)
def SONS(): return sons(PLANOS)
