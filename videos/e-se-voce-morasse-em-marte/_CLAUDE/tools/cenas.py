carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-voce-morasse-em-marte_v01.mp4'

def marte(c, t, noite=False):
    vgrad(c, -60, H+60, [0x3a1a2a, 0x8a3a2a] if noite else [0xc9775a, 0xf2b48a], -60, W+120)
    c.drawCircle(590, 440, 30, P(0xfff0e0, .9))
    for pts, cor in (([(-60, 900), (90, 760), (230, 830), (420, 720), (600, 850), (780, 790), (780, 960), (-60, 960)], 0xa8452a),):
        forma(c, pts, cor, 8)
    chao(c, 920, 0xc95a32)
    for i in range(12): oval(c, (i*137) % 720, 960+(i*71) % 260, 26+i % 3*10, 12, P(0x9c3f22))

def domo(c, x, y, r):
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x-r, y-r, x+r, y+r), 180, 180); p.close()
    c.drawPath(p, P(0xbfefff, .5)); c.drawPath(p, P(INK, stroke=10))
    for k in (-.5, 0, .5): quad(c, (x+k*r*1.6, y), (x+k*r, y-r*.9), (x, y-r), P(INK, stroke=5))

def astro(c, x, y, s, t, **kw):
    """o Zé com traje espacial"""
    global SHIRT, SCARF, PANTS, BOOT
    antes = SHIRT, SCARF, PANTS, BOOT
    SHIRT, SCARF, PANTS, BOOT = 0xe8eef8, 0xe2493f, 0xc8d0e0, 0x8a93b8
    kw['hat'] = False
    try: guy(c, x, y, s, t, **kw)
    finally: SHIRT, SCARF, PANTS, BOOT = antes
    cy = y-s*318
    c.drawCircle(x, cy, s*92, P(0xbfefff, .25)); c.drawCircle(x, cy, s*92, P(INK, stroke=9*s))
    quad(c, (x-s*62, cy-s*34), (x-s*44, cy-s*68), (x-s*8, cy-s*74), P(0xffffff, .8, stroke=10*s))

def p_janela(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 700):
        vgrad(c, -60, H+60, [0xbfc8e0, 0xdfe6f4], -60, W+120); chao(c, 940, 0x8a93b8, 0x6b7290)
        caixa(c, 130, 410, 460, 430, 0xc9775a, 20, 14)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(136, 416, 448, 418)); c.translate(0, -60); marte(c, t); c.restore()
        linha(c, (360, 410), (360, 840), INK, 12)
        guy(c, mix(110, 190, ease(u/1.0)), 1085, 1.05, t, mouth='happy' if u < Q(1, 'viu') else 'o', eye=1.3, hr=(150, -270))
    if u < Q(1, 'viu'): tit(c, u+.15, 'CASA NOVA', 'EM MARTE', y=170)
    else: tit(c, u-Q(1, 'viu'), 'SÓ DESERTO!', ca=VERMELHO)

def p_vermelho(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        marte(c, t)
        astro(c, 220, 1085, .9, t, mouth='happy', hr=(140, -220))
        k = pop((u-Q(2, 'prego')+.4)/.4)
        if k > 0:
            bola(c, 520, 700, 160*k, 0xfff6d0, 10)
            c.save(); c.translate(520, 700); c.scale(k, k); c.rotate(35)
            caixa(c, -90, -16, 170, 32, 0xb0603a, 6, 7); caixa(c, 70, -52, 26, 104, 0xb0603a, 8, 7); forma(c, [(-90, -16), (-130, 0), (-90, 16)], 0xb0603a, 7)
            for dx in (-60, -10, 40): c.drawCircle(dx, dx % 3*5-5, 9, P(0x7a2f1a))
            c.restore()
    tit(c, u-.1, 'POR QUE', 'VERMELHO?')
    selo(c, 'FERRO ENFERRUJADO', 360, 440, u-Q(2, 'ferro')+.2, tam=46)

def p_traje(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        marte(c, t)
        astro(c, 360, 1085, 1.25, t, mouth='flat', eye=1.2, hr=(130, -300+math.sin(t*4)*20))
        for i in range(7):
            k = (t*.25+i*.143) % 1; x, y = k*820-50, 520+(i*83) % 380
            text(c, 'CO2', x, y, 46, BRANCO, INK, 7, .85)
    tit(c, u-.1, 'SÓ DE TRAJE')
    selo(c, 'QUASE SÓ GÁS CARBÔNICO', 360, 320, u-Q(3, 'gás')+.3, tam=42)

def p_frio(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800, math.sin(t*34)*4):
        marte(c, t, True)
        astro(c, 260, 1085, 1.0, t, mouth='grit', eye=.9, hl=(20, -200), hr=(-20, -215))
        caixa(c, 470, 760, 190, 320, 0xd9e4f5, 24, 10); linha(c, (470, 880), (660, 880), INK, 8); caixa(c, 492, 910, 16, 90, 0x8a93b8, 6, 5)
        caixa(c, 535, 790, 60, 40, 0xbfefff, 8, 5)
        for i in range(24):
            x = (i*113+t*30) % 720; y = (i*197+t*110) % 1100
            for a in (0, 1, 2): linha(c, (x-math.cos(a*1.05)*11, y-math.sin(a*1.05)*11), (x+math.cos(a*1.05)*11, y+math.sin(a*1.05)*11), 0xffffff, 4)
    tit(c, u-.1, 'MUITO FRIO!', ca=AZUL_C)
    selo(c, 'PIOR QUE CONGELADOR', 360, 320, u-Q(4, 'congelador')+.5, tam=46)

def p_peso(c, t, u, d):
    pulo = abs(math.sin(u*2.6))
    with cam(c, 1.0+.06*ease(u/d), 360, 800):
        marte(c, t)
        caixa(c, 240, 1000, 240, 50, 0x8a93b8, 14, 8)
        astro(c, 360, 1000-pulo*220, .85, t, mouth='happy', sombra=False, hl=(-140, -300), hr=(140, -300))
        kg = 70 if u < Q(5, 'vinte')-.3 else 26
        caixa(c, 480, 640, 200, 80, 0x2a2a38, 14, 7); text(c, f'{kg} kg', 580, 698, 56, AMARELO, INK, 4)
    tit(c, u-.1, 'BEM MAIS LEVE')
    selo(c, '70 KG VIRAM UNS 26', 360, 320, u-Q(5, 'vinte')+.3, tam=46)

def p_tempo(c, t, u, d):
    ano = u > Q(6, 'ano')-.1
    with cam(c, 1.0+.08*ease(u/d), 360, 750):
        espaco(c, t)
        bola(c, 360, 760, 80, 0xffd83d)
        for r, cor, v in ((170, 0x3d8bff, 2.0), (290, 0xc95a32, 1.06)):
            c.drawCircle(360, 760, r, P(0xffffff, .35, stroke=5))
            bola(c, 360+math.cos(t*v)*r, 760+math.sin(t*v)*r, 34, cor)
    if not ano: tit(c, u, 'O DIA', '+40 MINUTOS')
    else: tit(c, u-Q(6, 'ano')+.1, 'O ANO', 'QUASE O DOBRO')

def p_liga(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        marte(c, t, True)
        astro(c, 200, 1085, .9, t, mouth='flat' if u > Q(7, 'minutos') else 'happy', hr=(70, -270))
        planeta(c, 570, 560, 80, t*.1, t)
        k = ease((u-.4)/max(1, Q(7, 'minutos')))
        x, y = mix(280, 520, k), mix(760, 610, k)-math.sin(k*math.pi)*120
        caixa(c, x-50, y-34, 100, 68, 0xffffff, 10, 7); linha(c, (x-50, y-34), (x, y+6), INK, 6); linha(c, (x, y+6), (x+50, y-34), INK, 6)
        relogio(c, 600, 900, 70, t, .6)
    tit(c, u-.1, 'ALÔ, FAMÍLIA?')
    selo(c, 'DEMORA VÁRIOS MINUTOS', 360, 320, u-Q(7, 'minutos')+.3, tam=44)

def p_conserta(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        marte(c, t); domo(c, 540, 940, 150)
        astro(c, 240, 1085, 1.0, t, mouth='grit', eye=1.0, hr=(150, -200+math.sin(t*10)*30))
        linha(c, (390, 885+math.sin(t*10)*30), (440, 840+math.sin(t*10)*50), 0xaeb6c8, 22); bola(c, 445, 832+math.sin(t*10)*52, 24, 0xaeb6c8)
    tit(c, u, 'QUEBROU?', 'VOCÊ CONSERTA')

def p_estufa(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        marte(c, t)
        domo(c, 360, 1060, 340)
        caixa(c, 90, 960, 540, 100, 0x8a5a3c, 16, 8)
        for i in range(6):
            x = 130+i*92; h = 60+90*ease((u-.3-i*.2)/1.5)
            linha(c, (x, 965), (x, 965-h), 0x3f9e4a, 12)
            for lado in (-1, 1): elipse(c, x+lado*22, 965-h*.6, 22, 11, 0x52c95a, 5)
            if h > 130: bola(c, x, 965-h, 18, 0xe2493f, 6)
        guy(c, 615, 1150, .55, t, mouth='happy', hl=(-150, -260))
        k = (u*.9) % 1
        oval(c, 360, 640+k*200, 16, 24, P(0x52c4ff)); oval(c, 360, 640+k*200, 16, 24, P(INK, stroke=5))
    tit(c, u-.1, 'PLANTE A', 'SUA COMIDA')
    selo(c, 'CADA GOTA VALE OURO', 360, 450, u-Q(8, 'gota')+.3, tam=44)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 820):
        marte(c, t); domo(c, 560, 940, 150)
        astro(c, 250, 1085, 1.0, t, mouth='flat', eye=.8)
        caixa(c, 400, 930, 190, 110, 0xff9ab8, 18, 9); caixa(c, 400, 915, 190, 40, 0xffffff, 16, 8)
        linha(c, (495, 915), (495, 860), 0x3d8bff, 14); elipse(c, 495, 838+math.sin(t*9)*3, 14, 24, 0xffd83d, 5)
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)
    selo(c, 'ANIVERSÁRIO A CADA 2 ANOS', 360, 320, u-Q(9, 'aniversário')+.4, tam=40)

def ex(c, t, u): domo(c, 560, 950, 140)

PLANOS = [(0.0, p_janela), (A(2), p_vermelho), (A(3), p_traje), (A(4), p_frio), (A(5), p_peso), (A(6), p_tempo), (A(7), p_liga),
          (A(7, 'aprender'), p_conserta), (A(8), p_estufa), (A(9), p_japensou), (A(9, 'Me'), fim(marte, 'VOCÊ SE', 'MUDARIA?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    marte(c, .5); domo(c, 540, 960, 180)
    astro(c, 290, 1150, 1.25, .4, mouth='o', eye=1.4, hr=(140, -300))
    tit(c, 1.0, 'MORAR EM', 'MARTE', y=190)

def SONS(): return sons(PLANOS)
