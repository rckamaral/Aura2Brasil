carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-voce-ficasse-um-ano-sem-banho_v01.mp4'

def chuveiro(c, t, ligado=True, cor=0x52c4ff):
    caixa(c, 490, 440, 110, 44, 0xaeb6c8, 12, 8); linha(c, (600, 460), (760, 460), 0xaeb6c8, 26)
    if ligado:
        for i in range(34):
            k = (t*1.6+i/34) % 1; x = 500+(i*37) % 90-k*80; y = 490+k*560
            linha(c, (x, y), (x-4, y+28), cor, 7)

def bacteria(c, x, y, s, t, i=0, cor=0x9fd04a):
    c.save(); c.translate(x+math.sin(t*3+i)*12, y+math.cos(t*4+i)*10); c.scale(s, s); c.rotate(math.sin(t*2+i)*20)
    for k in range(7):
        a = k*TAU/7; linha(c, (math.cos(a)*40, math.sin(a)*30), (math.cos(a)*66, math.sin(a)*52), INK, 7)
    elipse(c, 0, 0, 50, 38, cor)
    for dx in (-16, 16): bola(c, dx, -8, 11, 0xffffff, 3); c.drawCircle(dx, -6, 5, P(INK))
    quad(c, (-18, 12), (0, 28), (18, 12), P(INK, stroke=6))
    c.restore()

def fedor(c, x, y, t, n=4):
    for i in range(n):
        k = (t*.5+i/n) % 1; xx = x+(i-n/2)*70
        quad(c, (xx, y-k*180), (xx+40, y-40-k*180), (xx, y-90-k*180), P(0x7ab83a, 1-k, stroke=16))
        quad(c, (xx, y-90-k*180), (xx-40, y-130-k*180), (xx, y-170-k*180), P(0x7ab83a, 1-k, stroke=16))

def sujo(c, x, y, s, t, n=14):
    """manchas por cima do Zé"""
    for i in range(n):
        r = random.Random(i+7)
        c.drawCircle(x+r.uniform(-45, 45)*s, y-r.uniform(20, 340)*s, r.uniform(7, 17)*s, P(0x5a3a1a, .6))

def p_promessa(c, t, u, d):
    nao = u > Q(1, 'prometeu')
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        banheiro(c, t); chuveiro(c, t, not nao)
        guy(c, 270, 1085, 1.15, t, mouth='happy', hr=(150, -280) if nao else None)
        if nao:
            k = ease((u-Q(1, 'prometeu'))/.4)
            for a, b in (((450, 400), (690, 640)), ((690, 400), (450, 640))): linha(c, a, (mix(a[0], b[0], k), mix(a[1], b[1], k)), 0xe2493f, 34)
    if not nao: tit(c, u+.15, 'ECONOMIA', 'DE ÁGUA')
    else: tit(c, u-Q(1, 'prometeu'), '1 ANO SEM', 'BANHO!', ca=VERMELHO)

def p_festa(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        raios(c, t, 0x6a3a2a, 0xc9825a, 360, 780)
        elipse(c, 360, 1080, 480, 200, SKIN, 10)
        for i in range(30): c.drawCircle((i*97) % 720, 920+(i*53) % 150, 8, P(0xc9a882))
        for i in range(3): oval(c, 180+i*180, 940-((t*60+i*40) % 90), 16, 26, P(0x52c4ff)); oval(c, 180+i*180, 940-((t*60+i*40) % 90), 16, 26, P(INK, stroke=5))
        for i in range(9):
            k = pop((u-.4-i*.3)/.35)
            if k > 0: bacteria(c, 110+(i*163) % 520, 520+(i*107) % 330, .95*k, t, i, (0x9fd04a, 0xc08bff, 0xffd83d)[i % 3])
    tit(c, u-.1, 'FESTA DAS', 'BACTÉRIAS')
    selo(c, '1ª SEMANA', 360, 440, u-.2, tam=44)

def p_cheiro(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 850):
        sala(c, t)
        guy(c, 360, 1085, 1.25, t, mouth='happy', hl=(-150, -360), hr=(150, -360))
        sujo(c, 360, 1085, 1.25, t, 5)
        fedor(c, 230, 720, t, 3); fedor(c, 500, 720, t+.5, 3)
        for i in range(4): bacteria(c, 190+i % 2*340, 800+i*40, .45, t, i)
    tit(c, u-.1, 'QUE CHEIRO!', ca=0x9fd04a)

def p_cabelo(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 750):
        banheiro(c, t)
        c.save(); c.translate(360, 830); c.scale(2.6, 2.6); head(c, 0, 0, t, mouth='grit', eye=.5, brow=-.6, hat=False); c.restore()
        for i in range(17):
            a = math.pi*(1.04+i*.058); x = 360+math.cos(a)*150; y = 830+math.sin(a)*150
            quad(c, (x, y), (x+math.cos(a)*90, y+math.sin(a)*90+20), (x+math.cos(a)*70+((i % 2)*30-15), y+math.sin(a)*60+80), P(0x4a2a16, stroke=24))
        for i in range(10): c.drawCircle(230+(i*61) % 270, 610+(i*37) % 90, 7, P(0xffffff))
        xx = 500+math.sin(t*14)*30
        for i in range(4): caixa(c, xx+i*30, 600-abs(i-1.5)*14, 28, 110, SKIN, 14, 6)
    tit(c, u-.1, 'QUE COCEIRA!')
    selo(c, 'DEPOIS DE 1 MÊS', 360, 320, u-.2, tam=44)

def p_crosta(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        raios(c, t, 0x3a3a2a, 0x8a8a5a, 360, 800)
        guy(c, 360, 1110, 1.5, t, mouth='flat', eye=.7, hr=(130, -250))
        sujo(c, 360, 1110, 1.5, t, int(6+40*ease((u-.5)/(d-1))))
        for i in range(3): mx, my = 150+i*220, 560+(i % 2)*80; bola(c, mx+math.sin(t*9+i)*40, my+math.cos(t*7+i)*30, 12, 0x2a2a38, 3)
    tit(c, u-.1, 'CAMADA', 'ESCURA')

def p_germe(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        raios(c, t, 0x4a1a2a, 0x9a4a3a, 360, 800)
        elipse(c, 360, 1040, 460, 190, SKIN, 10)
        quad(c, (220, 900), (360, 940), (500, 890), P(0xc0302a, stroke=20))
        for i in range(6):
            k = clamp((u-.3-i*.25)/1.6); x = mix(60+(i*241) % 620, 290+i*30, k); y = mix(470+(i % 3)*70, 915, k)
            bacteria(c, x, y, .65, t, i, (0xc08bff, 0x9fd04a)[i % 2])
    tit(c, u-.1, 'PORTA ABERTA', 'PRA GERMES', ca=VERMELHO)

def p_amigos(c, t, u, d):
    foge = ease((u-Q(7, 'amigos')+.3)/.6)
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        rua(c, t)
        guy(c, 360, 1085, 1.0, t, mouth='happy'); sujo(c, 360, 1085, 1.0, t, 16); fedor(c, 360, 700, t)
        maria(c, 170-foge*60, 1085, .9, t, mouth='grit' if foge else 'happy', eye=.4 if foge else 1.0, walk=0 < foge < 1, hr=(20, -300) if foge else None)
        amigo(c, 550+foge*60, 1085, .9, t, mouth='grit' if foge else 'happy', eye=.4 if foge else 1.0, walk=0 < foge < 1, hr=(20, -300) if foge else None, flip=True)
    tit(c, u-.1, 'ELE NÃO SENTE.', 'OS OUTROS SIM')

def p_onibus(c, t, u, d):
    cao = u > Q(7, 'cachorro')-.3
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        rect(c, -60, -60, W+120, H+120, P(0xffb52e))
        for i in range(3): caixa(c, 20+i*240, 430, 200, 240, 0xbfefff, 24, 10)
        chao(c, 960, 0x6b6f82)
        if not cao:
            for x in (40, 200, 560): caixa(c, x, 830, 120, 180, 0x3d8bff, 30, 8)
            guy(c, 360, 1085, 1.0, t, mouth='happy'); sujo(c, 360, 1085, 1.0, t); fedor(c, 360, 700, t)
            maria(c, 90, 1085, .7, t, mouth='grit', eye=.4, hr=(20, -300)); amigo(c, 640, 1085, .7, t, mouth='grit', eye=.4, hr=(20, -300), flip=True)
        else:
            guy(c, 220, 1085, 1.0, t, mouth='sad'); sujo(c, 220, 1085, 1.0, t); fedor(c, 220, 700, t)
            c.save(); c.translate(560, 1040); c.scale(-1, 1); cachorro(c, -math.sin(t)*0, 0, 1.8, -8, t*.1); c.restore()
            text(c, '?!', 560, 850, 100, BRANCO, INK, 12)
    if not cao: tit(c, u-.1, 'ÔNIBUS COM', 'LUGAR VAGO')
    else: tit(c, u-Q(7, 'cachorro')+.3, 'ATÉ O', 'CACHORRO!', ca=VERMELHO)

def p_maos(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 850):
        banheiro(c, t)
        linha(c, (360, 520), (360, 640), 0xaeb6c8, 36); linha(c, (340, 520), (480, 520), 0xaeb6c8, 36)
        for i in range(12): k = (t*1.8+i/12) % 1; linha(c, (350+i % 3*10, 650+k*220), (350+i % 3*10, 676+k*220), 0x52c4ff, 8)
        for l in (-1, 1):
            x = 360+l*(60+math.sin(t*9)*24*l)
            caixa(c, x-70, 850, 140, 120, SKIN, 50, 9)
            for i in range(4): caixa(c, x-66+i*34, 780, 30, 110, SKIN, 15, 6)
            linha(c, (x+l*30, 960), (x+l*190, 1080), SHIRT, 80)
        for i in range(14): bola(c, 250+(i*47) % 230+math.sin(t*3+i)*10, 820+(i*31) % 180, 16+i % 3*9, 0xffffff, 4)
    tit(c, u-.1, 'LAVE AS', 'MÃOS!', ca=VERDE_T)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        banheiro(c, t); chuveiro(c, t, True, 0x52c4ff)
        p = skia.Path(); p.moveTo(80, 1060); p.quadTo(360, 1010, 660, 1060); p.quadTo(360, 1160, 80, 1060)
        k = ease((u-Q(9, 'marrom')+.4)/1.0)
        c.saveLayerAlpha(None, int(255*k)); c.drawPath(p, P(0x7a4a22)); c.restore()
        guy(c, 390, 1070, 1.1, t, mouth='o', eye=1.4, look=(0, 1)); sujo(c, 390, 1070, 1.1, t, int(20-14*k))
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)

def ex(c, t, u): chuveiro(c, t)

PLANOS = [(0.0, p_promessa), (A(2), p_festa), (A(3), p_cheiro), (A(4), p_cabelo), (A(5), p_crosta), (A(6), p_germe),
          (A(7), p_amigos), (A(7, 'ônibus'), p_onibus), (A(8), p_maos), (A(9), p_japensou), (A(9, 'Me'), fim(banheiro, 'QUANTO TEMPO', 'VOCÊ FICOU?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    banheiro(c, .5)
    guy(c, 360, 1150, 1.35, .4, mouth='happy', hl=(-150, -360), hr=(150, -360)); sujo(c, 360, 1150, 1.35, .4, 20); fedor(c, 360, 700, .4)
    tit(c, 1.0, '1 ANO SEM', 'BANHO', y=190)

def SONS(): return sons(PLANOS)
