carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-o-megalodonte-voltasse_v01.mp4'

COR, BAR = 0x6f8fa8, 0xe8f0f4

def tubarao(c, x, y, s, t, d=1, boca=0.0, sombra=False):
    """x,y = centro do corpo; d=1 nada para a direita"""
    c.save(); c.translate(x, y); c.scale(s*d, s)
    cor = 0x0a2a48 if sombra else COR
    r = math.sin(t*3)*36
    def peca(pts, k=cor):
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]:
            if len(q) == 4: p.quadTo(*q)
            else: p.lineTo(*q)
        p.close(); c.drawPath(p, P(k))
        if not sombra: c.drawPath(p, P(INK, stroke=10))
    peca([(-230, -10), (-380, -130+r), (-330, r*.6), (-370, 90+r), (-230, 30)])
    peca([(-60, -90), (-40, -220), (60, -96)])
    peca([(20, 60), (-30, 200), (110, 70)])
    peca([(-260, 0), (-80, -130, 90, -110), (250, -90, 320, 0), (220, 100, 40, 100), (-150, 80, -260, 20)])
    if not sombra:
        p = skia.Path(); p.moveTo(-200, 30); p.quadTo(30, 40, 300, 10); p.quadTo(200, 96, 40, 96); p.quadTo(-100, 84, -200, 30); c.drawPath(p, P(BAR))
        ab = 14+boca*80
        forma(c, [(160, 26), (312, 6), (262, 40+ab), (180, 46+ab*.5)], 0x7a1f2a, 8)
        for i in range(7):
            px = 176+i*19; py = 25-i*2.6
            poly(c, [(px, py), (px+9, py+22), (px+17, py-2)], P(0xffffff)); poly(c, [(px+4, 44+ab*(1-i/9)), (px+12, 24+ab*(1-i/9)), (px+19, 42+ab*(1-i/9))], P(0xffffff))
        bola(c, 214, -40, 20, 0xffffff, 6); c.drawCircle(220, -38, 10, P(INK))
        linha(c, (188, -70), (240, -56), INK, 10)
        for i in range(3): quad(c, (90-i*26, -40), (76-i*26, -5), (90-i*26, 30), P(INK, stroke=7))
    c.restore()

def oceano(c, t, topo=None):
    vgrad(c, -60, H+60, [0x2aa7e0, 0x0b5a94, 0x062a4f], -60, W+120)
    for i in range(5):
        x = 40+i*170+math.sin(t*.6+i)*40; poly(c, [(x, -60), (x+60, -60), (x+200, 900), (x+40, 900)], P(0xffffff, .1, add=True))
    for i in range(14):
        k = (t*.15+i*.137) % 1; c.drawCircle((i*97) % 720, 1200-k*1100, 4+i % 5*2, P(0xffffff, .5, stroke=3))

def superficie(c, t, y=760):
    ceu_dia(c, t)
    p = skia.Path(); p.moveTo(-60, y)
    for i in range(10): p.quadTo(-20+i*90+(t*40) % 90-45, y-20+math.sin(t*3+i)*8, 30+i*90, y)
    p.lineTo(W+60, H+60); p.lineTo(-60, H+60); p.close()
    c.drawPath(p, P(0x1479c0)); c.drawPath(p, P(0xffffff, stroke=8))

def barco(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(math.sin(t*2)*4); c.scale(s, s)
    forma(c, [(-150, -40), (150, -40), (100, 40), (-110, 40)], 0x9c5f34, 9); linha(c, (0, -40), (0, -210), INK, 14)
    forma(c, [(8, -205), (110, -130), (8, -110)], 0xffffff, 8)
    c.restore()

def baleia(c, x, y, s, t, d=1):
    c.save(); c.translate(x, y); c.scale(s*d, s)
    forma(c, [(-130, 0), (-210, -60+math.sin(t*4)*16), (-180, 0), (-210, 60+math.sin(t*4)*16)], 0x4f6fd0, 8)
    elipse(c, 0, 0, 150, 80, 0x4f6fd0); oval(c, 20, 40, 110, 34, P(0xbfd4ff))
    bola(c, 90, -20, 12, 0xffffff, 5); c.drawCircle(93, -20, 6, P(INK)); quad(c, (80, 20), (110, 36), (148, 10), P(INK, stroke=7))
    c.restore()

def nadador(c, x, y, s, t, ang=0, **kw):
    voa(c, x, y, s, t, ang, **kw)
    bola(c, x+math.sin(math.radians(ang))*170*s, y-math.cos(math.radians(ang))*170*s, 70*s, 0xbfefff, 0) if False else None

def p_sombra(c, t, u, d):
    k = ease((u-Q(1, 'sombra')+.6)/1.6)
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        superficie(c, t, 720)
        tubarao(c, mix(-500, 380, k), 990, 1.25, t, 1, 0, True)
        barco(c, 500, 700, .8, t)
        x = 200
        guy(c, x, 800+math.sin(t*3)*8, .7, t, mouth='happy' if k < .4 else 'o', eye=1+k*.4, look=(0, 1), sombra=False)
        elipse(c, x, 720, 90, 26, 0xff5a3d)
    if k < .4: tit(c, u+.15, 'UM MERGULHO')
    else: tit(c, u-Q(1, 'sombra'), 'QUE SOMBRA', 'É ESSA?!')

def p_megalodon(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        oceano(c, t)
        tubarao(c, mix(-450, 340, ease(u/1.2)), 800, 1.05, t, 1, .4+.3*math.sin(t*4))
        for i in range(5): peixe(c, 700-((u*260+i*120) % 800), 970+i*24, .8, 0xffd83d, -1, t)
    tit(c, u-.2, 'MEGALODONTE', ca=VERMELHO)
    selo(c, 'MILHÕES DE ANOS ATRÁS', 360, 320, u-Q(2, 'milhões')+.2, tam=44)

def p_onibus(c, t, u, d):
    with cam(c, 1.0+.05*ease(u/d), 360, 750):
        oceano(c, t)
        tubarao(c, 390, 620, .9, t, 1, .2)
        x = 70
        caixa(c, x, 860, 520, 170, 0xffb52e, 34, 9)
        for i in range(6): caixa(c, x+22+i*80, 884, 62, 66, 0xbfefff, 10, 6)
        for dx in (110, 410): bola(c, x+dx, 1032, 44, 0x2a2a38)
        k = ease((u-Q(3, 'ônibus')+.5)/.6)
        if k > 0:
            for p_ in (P(INK, stroke=20), P(AMARELO, stroke=10)):
                c.drawLine(50, 420, mix(50, 690, k), 420, p_); c.drawLine(50, 395, 50, 445, p_); c.drawLine(mix(50, 690, k), 395, mix(50, 690, k), 445, p_)
    tit(c, u-.1, 'MAIS DE 15 METROS')

def p_dente(c, t, u, d):
    k = back(clamp(u/.35))
    with cam(c, 1.0+.12*ease(u/d), 360, 780):
        raios(c, t, 0x8a5a2c, 0xd9ad6a, 360, 750)
        chao(c, 1090, 0xf2cf8b)
        c.save(); c.translate(230, 780); c.scale(k, k); c.rotate(math.sin(t*2)*4)
        forma(c, [(-120, -120), (0, -90), (120, -120), (86, -40), (10, 200), (-10, 200), (-86, -40)], 0xf6f0dc, 11)
        forma(c, [(-120, -120), (0, -90), (120, -120), (100, -190), (0, -160), (-100, -190)], 0x6b5a4a, 10)
        c.restore()
        # mão de um adulto, para comparar
        caixa(c, 470, 820, 160, 230, SKIN, 56, 9)
        for i in range(4): caixa(c, 468+i*42, 660+abs(i-1.5)*18, 40, 190, SKIN, 20, 7)
        caixa(c, 424, 830, 60, 130, SKIN, 28, 8)
    tit(c, u-.1, 'UM SÓ DENTE!')
    selo(c, 'DO TAMANHO DE UMA MÃO', 360, 320, u-Q(3, 'mão')+.4, tam=42)

def p_boca(c, t, u, d):
    with cam(c, 1.0+.2*ease(u/d), 360, 800):
        oceano(c, t)
        elipse(c, 360, 790, 330, 370, COR, 12)
        elipse(c, 360, 800, 250, 300, 0x7a1f2a, 10); oval(c, 360, 1010, 150, 60, P(0xe2607a))
        for i in range(11):
            a = math.pi*(1.12+i*.076)
            for sinal in (1, -1):
                x = 360+math.cos(a)*245; y = 800+math.sin(a)*292*sinal
                forma(c, [(x-24, y), (x+24, y), (x, y+62*sinal)], 0xffffff, 5)
        guy(c, 360, 990, .9, t, mouth='o', eye=1.5, brow=1.0, sombra=False, hl=(-130, -330+math.sin(t*9)*20), hr=(130, -330-math.sin(t*9)*20))
    if u < Q(4, 'mordida'): tit(c, u, 'CABE EM PÉ!')
    else: tit(c, u-Q(4, 'mordida'), 'MORDIDA', 'MONSTRO', ca=VERMELHO)

def p_comida(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        oceano(c, t)
        baleia(c, mix(500, 560, ease(u/d))+math.sin(t)*10, 700, 1.0, t, 1)
        tubarao(c, mix(-300, 160, ease(u/d*1.1)), 950, .85, t, 1, .5+.5*math.sin(t*6))
    tit(c, u-.1, 'FOME GIGANTE')
    selo(c, 'BALEIA NO CARDÁPIO', 360, 320, u-Q(5, 'baleias')+.3, tam=46)

def p_petisco(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        oceano(c, t)
        tubarao(c, mix(150, 640, ease((u-Q(6, 'petisco'))/1.5)), 700, .95, t, 1, .1)
        voa(c, 500, 1000, .5, t, math.sin(t*2)*16, mouth='happy' if u > Q(6, 'petisco') else 'o')
    tit(c, u-.1, 'O ZÉ?', 'SÓ PETISCO')
    selo(c, 'NEM VALE A PENA', 360, 440, u-Q(6, 'perseguir')+.4, 0x1d9e5a, BRANCO, 46)

def p_barcos(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800, math.sin(t*30)*5):
        superficie(c, t, 720)
        barco(c, 180, 700, 1.0, t); barco(c, 560, 690, .7, t+1)
        tubarao(c, mix(-300, 420, ease(u/d)), 930, .8, t, 1, .4)
        baleia(c, mix(560, 760, ease(u/d)), 1060, .6, t, 1)
    tit(c, u-.1, 'NOVO VIZINHO', ca=VERMELHO)

def p_extinto(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        oceano(c, t)
        forma(c, [(-60, 1000), (200, 950), (480, 1000), (780, 940), (780, 1340), (-60, 1340)], 0x8a6a4a, 9)
        for x in (140, 420):
            forma(c, [(x, 960), (x+60, 900), (x+90, 970)], 0xf6f0dc, 8)
        guy(c, 600, 960, .7, t, mouth='happy', hr=(110, -320))
    tit(c, u, 'CALMA!', ca=VERDE_T)
    selo(c, 'EXTINTO HÁ MILHÕES DE ANOS', 360, 320, u-Q(8, 'extinto')+.2, tam=42)

def p_japensou(c, t, u, d):
    k = ease((u-Q(9, 'barbatana')+.4)/.6)
    with cam(c, 1.0+.12*ease(u/d), 360, 750):
        superficie(c, t, 760)
        x = mix(800, 520, k)
        forma(c, [(x-130, 766), (x+30, 470), (x+90, 766)], COR, 10)
        guy(c, 230, 850+math.sin(t*3)*10, .8, t, mouth='happy' if k < .5 else 'o', eye=1+k*.5, look=(1, 0), sombra=False)
        elipse(c, 230, 770, 110, 32, 0xff5a3d)
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)

def praia(c, t):
    superficie(c, t, 860)
    p = skia.Path(); p.moveTo(-60, 990); p.quadTo(360, 930, 800, 1010); p.lineTo(800, H+60); p.lineTo(-60, H+60); p.close()
    c.drawPath(p, P(0xf2cf8b)); c.drawPath(p, P(INK, stroke=7))

def ex(c, t, u):
    x = 560+math.sin(t)*40; forma(c, [(x-90, 866), (x+20, 690), (x+60, 866)], COR, 9)

PLANOS = [(0.0, p_sombra), (A(2), p_megalodon), (A(3), p_onibus), (A(3, 'dente'), p_dente), (A(4), p_boca), (A(5), p_comida),
          (A(6), p_petisco), (A(7), p_barcos), (A(8), p_extinto), (A(9), p_japensou), (A(9, 'Me'), fim(praia, 'VOCÊ AINDA', 'ENTRARIA?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    oceano(c, .5)
    tubarao(c, 360, 640, 1.0, .4, 1, .8)
    voa(c, 500, 1020, .6, .4, -20, mouth='o', eye=1.5, brow=1.0)
    tit(c, 1.0, 'ELE VOLTOU!', 'MEGALODONTE', y=190)

def SONS(): return sons(PLANOS)
