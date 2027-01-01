carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-a-gravidade-sumisse_v01.mp4'

def xicara(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawCircle(52, -6, 26, P(INK, stroke=26)); c.drawCircle(52, -6, 26, P(0xe2493f, stroke=12))
    caixa(c, -50, -44, 100, 90, 0xe2493f, 16, 8); elipse(c, 0, -44, 50, 14, 0x6b3a22, 6)
    c.restore()

def gota(c, x, y, r, t, i, cor=0x6b3a22):
    elipse(c, x, y, r*(1+.12*math.sin(t*6+i)), r*(1-.12*math.sin(t*6+i)), cor, 6); c.drawCircle(x-r*.35, y-r*.35, r*.2, P(0xffffff, .7))

def bolinhas(c, t, x, y, k, cor=0x6b3a22, n=9):
    for i in range(n):
        a = i*TAU/n+t*.4; dist = (60+(i % 3)*70)*k
        gota(c, x+math.cos(a)*dist, y+math.sin(a)*dist-k*80, 16+(i % 3)*9, t, i, cor)

def p_cafe(c, t, u, d):
    folga = Q(1, 'resolveu')-.2
    k = ease((u-folga)/.8)
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        cozinha(c, t)
        guy(c, 250, 1085-k*120, 1.1, t, mouth='happy' if k == 0 else 'o', eye=1+k*.4, hr=(130, -230))
        xicara(c, 250+1.1*150, 1085-k*240-1.1*235, 1.0, k*-50)
    if k == 0: tit(c, u+.15, 'HORA DO CAFÉ', ca=BRANCO)
    else: tit(c, u-folga, 'GRAVIDADE', 'DE FOLGA!', y=190)

def p_cinco(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        raios(c, t, 0x101a4f, 0x3a4ab0, 360, 760)
        voa(c, 360, 800, 1.0, t, math.sin(t*1.4)*30, mouth='o', eye=1.4)
    n = max(1, 5-int(u/d*5)); text(c, str(n), 360, 500, 220, AMARELO, INK, 18)
    tit(c, u, 'SEM GRAVIDADE', y=200)

def p_puxa(c, t, u, d):
    solta = Q(2, 'sem')-.1
    with cam(c, 1.0+.08*ease(u/d), 360, 750):
        espaco(c, t)
        planeta(c, 360, 760, 210, .2+t*.05, t)
        for i in range(6):
            a = i*TAU/6+t*.15; r = 330 if u < solta else 330+(u-solta)*120
            x, y = 360+math.cos(a)*r, 760+math.sin(a)*r
            caixa(c, x-28, y-28, 56, 56, (0xe2493f, 0x3d8bff, 0x52c95a)[i % 3], 10, 7)
            if u < solta:
                p0 = (360+math.cos(a)*285, 760+math.sin(a)*285); p1 = (360+math.cos(a)*230, 760+math.sin(a)*230)
                linha(c, p0, p1, AMARELO, 14); c.drawCircle(*p1, 15, P(AMARELO))
    if u < solta: tit(c, u, 'ELA PUXA TUDO')
    else: tit(c, u-solta, 'SEM ELA...', 'NADA PARA!')

def p_bolinhas(c, t, u, d):
    k = ease((u-.2)/1.2)
    with cam(c, 1.05+.2*ease(u/d), 360, 780):
        cozinha(c, t)
        xicara(c, 360, 1000-k*60, 1.8, -20*k)
        bolinhas(c, t, 360, 860, k)
    tit(c, u-.1, 'CAFÉ EM BOLAS')

def p_astronauta(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        rect(c, -60, -60, W+120, H+120, P(0x3b4468))
        for x in range(-60, 780, 180): caixa(c, x, 300, 160, 800, 0x4a5580, 30, 8)
        bola(c, 360, 560, 150, 0x0c1238, 22)
        for x, y, r, f in ESTRELAS[:60]:
            if math.dist((x, y), (360, 560)) < 135: c.drawCircle(x, y, r, P(0xffffff))
        planeta(c, 420, 640, 60, t*.1, t)
        voa(c, 260+math.sin(t)*40, 900, .85, t, 20+math.sin(t*.8)*25, mouth='happy')
        for i in range(5): gota(c, 500+math.sin(t+i*2)*80, 850+i*45+math.cos(t*1.3+i)*20, 18+i*3, t, i, 0x52c4ff)
    tit(c, u-Q(3, 'astronautas')+.4, 'IGUAL NO ESPAÇO')

def p_pulo(c, t, u, d):
    k = clamp((u-Q(4, 'pulinho')+.1)/max(.8, d-Q(4, 'pulinho')-.6))
    bate = k >= 1
    with cam(c, 1.0, 360, 750, 0, math.sin(u*60)*16*math.exp(-max(0, u-d+.5)*8)*bate):
        sala(c, t, False, sofa=False)
        rect(c, -60, 380, W+120, 60, P(0x8a5a3c)); linha(c, (-60, 440), (780, 440), INK, 9)
        y = mix(1085, 830, k)
        guy(c, 360, y, 1.0, t, mouth='happy' if k < .5 else 'o', eye=1+k*.4, sombra=False, hl=(-140, -300), hr=(140, -300))
        if bate:
            for i in range(5): text(c, '*', 260+i*50, 500+math.sin(t*9+i)*14, 70, AMARELO, INK, 8)
    tit(c, u, 'UM PULINHO...' if not bate else 'TOC! NO TETO', y=210)

def p_carros(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        rua(c, t)
        for i, (x, cor) in enumerate(((120, 0x3d8bff), (380, 0xe2493f), (610, 0x52c95a))):
            k = ease((u-.3-i*.25)/1.5)
            carro(c, x+k*30, 960-k*(220+i*70), 1.4, cor, k*(20 if i % 2 else -25))
        guy(c, 250, 1085-ease((u-1)/2)*70, .7, t, mouth='o', eye=1.4)
    tit(c, u-.1, 'SEM FREIO!', ca=VERMELHO)

def p_cao(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 780):
        sala(c, t, False)
        cachorro(c, 360, 760+math.sin(t*2)*20, 2.6, (t*90) % 360, t)
        coisa_voa(c, 140, 640, t, 1, lambda c: caixa(c, -40, -30, 80, 60, 0xff6fb5, 14, 7))
        coisa_voa(c, 600, 900, t, 3, lambda c: bola(c, 0, 0, 34, 0x52c95a))
    tit(c, u-.1, 'ATÉ O CACHORRO', ca=BRANCO)

def p_piscina(c, t, u, d):
    k = ease((u-.3)/1.5)
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        campo(c, t)
        caixa(c, 90, 900, 540, 180, 0xd9e4f5, 30, 10); caixa(c, 115, 915, 490, 80, 0x2fb4ff, 20, 6)
        for i in range(7):
            gota(c, 130+i*80, 900-k*(150+(i % 3)*170)+math.sin(t*2+i)*16, 30+(i % 3)*18, t, i, 0x2fb4ff)
        guy(c, 615, 1085, .65, t, mouth='o', eye=1.4, look=(-1, -1))
    tit(c, u-.1, 'PISCINA VOADORA')

def p_cai(c, t, u, d):
    cai = Q(7, 'cai')-.1
    k = ease((u-cai)/.35); bate = max(0, u-cai-.35)
    molha = u > Q(7, 'café')
    with cam(c, 1.08, 360, 850, 0, math.sin(u*60)*18*math.exp(-bate*7)*(u > cai+.35)):
        cozinha(c, t)
        y = mix(940+math.sin(t*3)*14, 1085, k)
        guy(c, 300, y, 1.05, t, mouth='flat' if molha else 'o', eye=1.3, brow=.6 if molha else 0)
        yc = mix(560, 1085-1.05*330, ease((u-Q(7, 'café')+.3)/.3))
        xicara(c, mix(500, 300, ease((u-Q(7, 'café')+.3)/.3)), yc, 1.2, 180 if molha else 30)
        if molha:
            for i in range(6): gota(c, 240+i*26, 1085-1.05*300+((u*200+i*60) % 250), 11, t, i)
    if u < cai: tit(c, u, 'ACABOU O TEMPO')
    else: tit(c, u-cai, 'TUDO CAI!', ca=VERMELHO)

def p_calma(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        espaco(c, t)
        planeta(c, 360, 870, 220, .2+t*.06, t)
        guy(c, 360, 655, .55, t, mouth='happy', hr=(120, -330+math.sin(t*9)*20), sombra=False)
    tit(c, u, 'CALMA!', cb=BRANCO, ca=VERDE_T)
    selo(c, 'ISSO NÃO ACONTECE', 360, 320, u-Q(8, 'acontecer')+.3, tam=48)

def p_banho(c, t, u, d):
    sobe = ease((u-Q(9, 'flutuando')+.2)/1.5)
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        banheiro(c, t)
        caixa(c, 500, 330, 90, 40, 0xaeb6c8, 12, 7); linha(c, (590, 345), (740, 345), 0xaeb6c8, 26)
        for i in range(16):
            k = (u*.8+i/16) % 1
            x = 540+math.sin(i*2.1)*90*(1+sobe); y = 390+k*520 if sobe < .5 else 420+(i*41) % 500+math.sin(t*2+i)*30
            gota(c, x, y, 11+sobe*(i % 4)*8, t, i, 0x52c4ff)
        voa(c, 280, mix(900, 700, sobe), .95, t, sobe*math.sin(t*1.3)*40, mouth='o' if sobe > .3 else 'happy', eye=1.3)
        for i in range(9): bola(c, 200+i*26+math.sin(t*2+i)*14, mix(930, 790, sobe)+math.cos(t*3+i)*16, 26, 0xffffff, 5)
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)

def ex(c, t, u):
    xicara(c, 560, 700+math.sin(t*2)*40, 1.3, math.sin(t)*30); bolinhas(c, t, 560, 650, .6, n=6)

PLANOS = [(0.0, p_cafe), (A(1, 'cinco'), p_cinco), (A(2), p_puxa), (A(3), p_bolinhas), (A(3, 'astronautas'), p_astronauta),
          (A(4), p_pulo), (A(5), p_carros), (A(5, 'cachorro'), p_cao), (A(6), p_piscina), (A(7), p_cai), (A(8), p_calma),
          (A(9), p_banho), (A(9, 'Me'), fim(cozinha, 'O QUE VOCÊ', 'SEGURARIA?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    raios(c, .5, 0x101a4f, 0x3a4ab0, 360, 800)
    voa(c, 360, 800, 1.1, .4, 25, mouth='o', eye=1.5, brow=.9)
    xicara(c, 580, 560, 1.4, -40); bolinhas(c, .5, 560, 600, .7, n=7)
    tit(c, 1.0, 'SEM', 'GRAVIDADE!', y=190)

def SONS(): return sons(PLANOS)
