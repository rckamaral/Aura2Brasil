carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-voce-ficasse-invisivel_v01.mp4'

def roupas(c, x, y, s, t, hr=None):
    """só as roupas, sem cabeça nem mãos"""
    global head
    cab = head
    def nada(*a, **k): pass
    head = nada
    try: guy(c, x, y, s, t, hr=hr, maos=False)
    finally: head = cab
    c.save(); c.translate(x, y-s*318); c.scale(s, s)
    p = skia.Path(); p.moveTo(-56, -38); p.cubicTo(-54, -112, 54, -112, 56, -38); p.close(); blob(c, p, HAT)
    elipse(c, 0, -37, 84, 11, HAT, 6)
    c.restore()

def fantasma(c, x, y, s, t, alfa=.28, **kw):
    """contorno transparente do Zé"""
    c.saveLayerAlpha(None, int(255*alfa)); guy(c, x, y, s, t, **kw); c.restore()

def p_espelho(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        banheiro(c, t)
        elipse(c, 360, 680, 210, 290, 0xbfefff, 16)
        linha(c, (250, 520), (310, 460), 0xffffff, 16)
        if u < Q(1, 'viu'): guy(c, 360, 1085, 1.0, t, mouth='happy')
        else: roupas(c, 360, 1085+math.sin(t*3)*12, 1.0, t, hr=(150, -260+math.sin(t*4)*40))
    if u < Q(1, 'viu'): tit(c, u+.15, 'BOM DIA!')
    else: tit(c, u-Q(1, 'viu'), 'CADÊ EU?!', ca=VERMELHO)

def p_susto(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850, math.sin(t*30)*5*(u > Q(2, 'susto'))):
        sala(c, t)
        pulo = math.sin(clamp((u-Q(2, 'susto'))/.45)*math.pi)*140
        maria(c, 500, 1085-pulo, 1.0, t, mouth='o' if u > Q(2, 'susto') else 'smile', eye=1.5 if u > Q(2, 'susto') else 1.0, hl=(-140, -310) if u > Q(2, 'susto') else None, hr=(140, -310) if u > Q(2, 'susto') else None)
        fantasma(c, 190+ease(u/d)*60, 1085, 1.0, t, .22, mouth='happy', hr=(150, -300))
        if u > Q(2, 'susto'): text(c, 'BU!', 250, 640, 150, BRANCO, INK, 16)
    tit(c, u-.1, 'HORA DO', 'SUSTO')

def p_frio(c, t, u, d):
    pe = u > Q(3, 'sola')-.2
    with cam(c, 1.0+.14*ease(u/d), 360, 850, math.sin(t*36)*5):
        if not pe:
            vgrad(c, -60, H+60, [0x3a5a9e, 0x9fc8f0], -60, W+120); chao(c, 960, 0x8a93b8)
            fantasma(c, 360, 1085, 1.25, t, .35, mouth='grit', hl=(20, -205), hr=(-20, -215))
            for i in range(26): bola(c, (i*113+t*30) % 720, (i*197+t*130) % 1100, 7, 0xffffff, 0)
        else:
            vgrad(c, -60, H+60, [0x7fd0ff, 0xfff0c8], -60, W+120); chao(c, 940, 0xaeb6c8)
            sol(c, 570, 460, 60, t)
            for i, x in enumerate((230, 460)):
                elipse(c, x, 1000+math.sin(t*9+i*3)*30, 80, 42, SKIN, 8)
                for k in range(4): bola(c, x+40+k*14, 975+math.sin(t*9+i*3)*30+k*11, 16, SKIN, 5)
            for i in range(14): elipse(c, i*55+20, 1055+(i % 3)*9, 22, 14, 0x6b6f82, 5)
    if not pe: tit(c, u, 'QUE FRIO!', ca=AZUL_C)
    else: tit(c, u-Q(3, 'sola')+.2, 'AI, MEU PÉ!')

def p_rua(c, t, u, d):
    chega = ease((u-.8)/max(.8, d-1.6))
    with cam(c, 1.0+.08*ease(u/d), 360, 850, math.sin(t*26)*6*chega):
        rua(c, t)
        fantasma(c, 470, 1085, .9, t, .3, mouth='o', eye=1.5, hl=(-130, -300), hr=(130, -300))
        carro(c, mix(-250, 230, chega), 1100, 2.4, 0xe2493f)
        if chega > .3: text(c, 'BIBI!', 200, 700, 100, AMARELO, INK, 12)
    tit(c, u-.1, 'PERIGO!', ca=VERMELHO)
    selo(c, 'NINGUÉM VAI FREAR', 360, 320, u-Q(4, 'motorista')+.3, tam=46)

def p_lanche(c, t, u, d):
    come = ease((u-.3)/1.2)
    with cam(c, 1.0+.18*ease(u/d), 360, 850):
        cozinha(c, t)
        fantasma(c, 360, 1085, 1.35, t, .3, mouth='happy')
        y = mix(1085-1.35*285, 1085-1.35*195, ease((u-1.5)/.8)); x = mix(560, 360, come)
        c.save(); c.translate(x, y)
        for dy, cor in ((-24, 0xe8a84a), (-4, 0x52c95a), (10, 0x8a4a2a), (28, 0xe8a84a)): caixa(c, -56, dy-12, 112, 24, cor, 12, 5)
        c.restore()
    tit(c, u-.1, 'O LANCHE', 'APARECE!')

def p_olho(c, t, u, d):
    passa = u > Q(6, 'invisível')-.2
    with cam(c, 1.0+.12*ease(u/d), 360, 750):
        raios(c, t, 0x101a4f, 0x3a4ab0, 360, 750)
        elipse(c, 420, 760, 190, 190, 0xffffff if not passa else 0x4a5aa0, 12)
        if not passa: bola(c, 350, 760, 78, 0x3d8bff); c.drawCircle(350, 760, 36, P(INK))
        for i in range(4):
            y = 650+i*72; k = (t*1.2+i*.25) % 1
            fim_x = 700 if passa else 260
            linha(c, (-60, y), (fim_x, y), 0xfff3a0, 8)
            bola(c, mix(-60, fim_x, k), y, 16, 0xffd83d, 4)
    if not passa: tit(c, u-.1, 'O OLHO PRECISA', 'DE LUZ')
    else: tit(c, u-Q(6, 'invisível')+.2, 'INVISÍVEL...', 'NÃO VÊ NADA')

def p_cego(c, t, u, d):
    bate = u % 1.1
    with cam(c, 1.1, 360, 850, math.sin(u*60)*14*math.exp(-bate*7)):
        rect(c, -60, -60, W+120, H+120, P(0x101018))
        chao(c, 960, 0x22222e)
        x = 360+math.sin(u*1.7)*150
        guy(c, x, 1085, 1.1, t, mouth='o', eye=.2, walk=True, hl=(-60, -300+math.sin(t*5)*20), hr=(170, -290))
        if bate < .4: text(c, 'TUM!', x+(180 if math.cos(u*1.7) > 0 else -180), 640, 90, AMARELO, INK, 11)
    tit(c, u-.1, 'NO ESCURO')

def p_ciencia(c, t, u, d):
    k = ease((u-Q(8, 'objetos')+.2)/.8)
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        raios(c, t, 0x1d6f55, 0x52c98a, 360, 780)
        caixa(c, 100, 930, 520, 50, 0xd9e4f5, 12, 9)
        c.saveLayerAlpha(None, int(255*(1-.9*k))); bola(c, 360, 860, 66, 0xe2493f); c.restore()
        for x in (230, 490):
            forma(c, [(x-30, 720), (x+30, 750), (x+30, 930), (x-30, 900)], 0xbfefff, 8)
        for y in (790, 860): quad(c, (-60, y), (360, y-200*k), (780, y), P(0xfff3a0, stroke=9))
        amigo(c, 640, 1150, .7, t, mouth='happy', hl=(-160, -300))
    tit(c, u-.1, 'A CIÊNCIA TENTA')
    selo(c, 'SÓ COM COISAS PEQUENAS', 360, 320, u-Q(8, 'pequenos')+.3, tam=42)

def p_filme(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        rect(c, -60, -60, W+120, H+120, P(0x14101c))
        caixa(c, 80, 450, 560, 420, 0xd9e4f5, 16, 14)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(90, 460, 540, 400)); roupas(c, 360, 1000, .9, t, hr=(150, -300)); c.restore()
        for i in range(5):
            x = 90+i*135
            elipse(c, x, 1080, 58, 66, 0x2a2440, 7)
    tit(c, u-.1, 'SÓ NO FILME!')

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        sala(c, t)
        maria(c, 430, 1085, .95, t, mouth='happy', flip=True, hr=(110, -280))
        amigo(c, 610, 1085, .95, t+1, mouth='happy', look=(-1, 0))
        fantasma(c, 150, 1085, .95, t, .25, mouth='o', eye=1.4)
        for i, (x, y, txt) in enumerate(((360, 560, 'O Zé...'), (540, 660, 'é mesmo!'))):
            k = pop((u-1.0-i*.8)/.3)
            if k > 0:
                c.save(); c.translate(x, y); c.scale(k, k); caixa(c, -120, -46, 240, 92, 0xffffff, 40, 8); text(c, txt, 0, 16, 46, INK, 0xffffff, 0); c.restore()
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)

def ex(c, t, u): fantasma(c, 560, 1085, .9, t, .3, mouth='happy', hr=(130, -320))

PLANOS = [(0.0, p_espelho), (A(2), p_susto), (A(3), p_frio), (A(4), p_rua), (A(5), p_lanche), (A(6), p_olho), (A(7), p_cego),
          (A(8), p_ciencia), (A(8, 'filme'), p_filme), (A(9), p_japensou), (A(9, 'Me'), fim(sala, 'AONDE VOCÊ', 'IRIA PRIMEIRO?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    banheiro(c, .5)
    roupas(c, 360, 1150, 1.35, .4, hr=(160, -300))
    tit(c, 1.0, 'INVISÍVEL', 'POR UM DIA', y=200)

def SONS(): return sons(PLANOS)
