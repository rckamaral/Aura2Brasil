carrega(AQUI/'kit.py')
SAIDA = 'e-se-voce-nunca-mais-cortasse-as-unhas_v01.mp4'

def unha(c, x, y, comp, larg, ang, curva=0.0, cor=0xf6c9c0):
    """unha saindo de (x,y) na direção ang; curva enrola como mola"""
    pts, a, px, py = [(x, y)], ang, x, y
    n = 40
    for i in range(n):
        a += curva*(1+i/n)/n*math.pi
        px += math.cos(a)*comp/n; py += math.sin(a)*comp/n
        pts.append((px, py))
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    c.drawPath(p, P(INK, stroke=larg+12)); c.drawPath(p, P(cor, stroke=larg)); c.drawPath(p, P(0xffffff, .5, stroke=larg*.25))
    return pts[-1]

def mao(c, x, y, s, comp, curva, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    caixa(c, -90, 100, 180, 500, SKIN, 60, 9)
    dedos = ((-112, 30, -2.0, 120), (-60, -70, -1.66, 170), (8, -96, -1.54, 190), (76, -74, -1.43, 170), (148, 100, -.6, 120))
    for i, (dx, dy, a, h) in enumerate(dedos):
        bx, by = dx*.55, 90
        tx, ty = bx+math.cos(a)*h, by+math.sin(a)*h
        c.drawLine(bx, by, tx, ty, P(INK, stroke=72)); c.drawLine(bx, by, tx, ty, P(SKIN, stroke=56))
        unha(c, tx+math.cos(a)*8, ty+math.sin(a)*8, 18+comp, 30, a, curva*(1 if i % 2 else -1))
    oval(c, 0, 130, 108, 96, P(SKIN))
    quad(c, (-50, 110), (0, 160), (60, 100), P(0xd9bb94, stroke=8))
    c.restore()

def garras(comp, curva=0.0):
    """unhas compridas nas mãos do boneco (usado com hold)"""
    def f(c, er, el):
        for (hx, hy), lado in ((er, 1), (el, -1)):
            for i in range(4):
                unha(c, hx, hy, comp*(1-.08*i), 8, math.pi/2-lado*(.9-i*.3), curva*lado)
    return f

def calendario(c, x, y, txt, sub, k):
    z = pop(k/.3)
    if z <= 0: return
    c.save(); c.translate(x, y); c.scale(z, z)
    caixa(c, -130, -120, 260, 240, 0xffffff, 26, 9); caixa(c, -130, -120, 260, 66, 0xe2493f, 26, 7)
    for dx in (-70, 70): caixa(c, dx-10, -148, 20, 50, 0x8a93b8, 8, 6)
    text(c, txt, 0, 46, 100, INK, 0xffffff, 6); text(c, sub, 0, 96, 40, INK, 0xffffff, 4)
    c.restore()

def banheiro(c, t):
    vgrad(c, -60, H+60, [0x8fd8e8, 0xd8f6fb], -60, W+120)
    for x in range(-60, 780, 100): c.drawLine(x, -60, x, 960, P(0xffffff, .6, stroke=5))
    for y in range(120, 960, 100): c.drawLine(-60, y, 780, y, P(0xffffff, .6, stroke=5))
    oval(c, 540, 620, 130, 170, P(0xbfefff)); oval(c, 540, 620, 130, 170, P(INK, stroke=12)); c.drawLine(480, 560, 520, 510, P(0xffffff, .9, stroke=16))
    caixa(c, 420, 840, 240, 60, 0xffffff, 26, 8); caixa(c, 510, 900, 60, 90, 0xf4f7ff, 8, 7)
    chao(c, 980, 0x6fb8c8, 0x52a0b0)

def tesoura(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    ab = 20+math.sin(t*6)*8
    for lado in (-1, 1):
        c.save(); c.rotate(lado*ab)
        forma(c, [(-14, -10), (14, -10), (4, -190), (-4, -190)], 0xc9d3ea, 6)
        c.drawCircle(lado*26, 66, 44, P(0, 0)); c.drawCircle(lado*26, 66, 44, P(INK, stroke=30)); c.drawCircle(lado*26, 66, 44, P(0xe2493f, stroke=16))
        c.drawLine(0, 0, lado*14, 30, P(INK, stroke=26)); c.drawLine(0, 0, lado*14, 30, P(0xe2493f, stroke=14))
        c.restore()
    c.drawCircle(0, 0, 12, P(INK))
    c.restore()

def proibido(c, x, y, r, k):
    z = pop(k/.25)
    if z <= 0: return
    c.save(); c.translate(x, y); c.scale(z, z)
    c.drawCircle(0, 0, r, P(INK, stroke=42)); c.drawCircle(0, 0, r, P(0xe2493f, stroke=26))
    d = r*.7; c.drawLine(-d, -d, d, d, P(INK, stroke=42)); c.drawLine(-d, -d, d, d, P(0xe2493f, stroke=26))
    c.restore()

# ---------------------------------------------------------------- planos
def p_decidiu(c, t, u, d):
    with cam(c, 1.2-.2*ease(u/.6), 360, 750):
        banheiro(c, t)
        guy(c, 250, 1085, 1.2, t, mouth='happy' if u > 1 else 'smile', brow=.3, hr=(150, -320+math.sin(t*5)*12), hold=garras(24))
        tesoura(c, 470, 760, 1.0, t)
        proibido(c, 470, 720, 150, u-Q(1, 'nunca')+.2)
    letreiro(c, 'NUNCA MAIS', 360, 190, u+.15, 110, BRANCO)
    letreiro(c, 'CORTAR AS UNHAS', 360, 310, u-.3, 80)

def p_ninguem(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        banheiro(c, t)
        guy(c, 200, 1085, 1.0, t, mouth='smile', eye=1.1, look=(1, 0), hold=garras(34))
        amigo(c, 540, 1085, .9, t+1, mouth='flat', eye=.8, look=(math.sin(t*2), 0), flip=True)
    letreiro(c, 'NINGUÉM NOTA?', 360, 220, u-Q(1, 'nem', 0)+.3, 92, BRANCO)

def p_cresce(c, t, u, d):
    k = ease((u-.4)/(d-.6))
    with cam(c, 1.0+.08*ease(u/d), 360, 750):
        raios(c, t, 0x6a4fd0, 0xc08bff, 360, 800)
        mao(c, 360, 720, 1.25, 8+60*k, 0, t)
    letreiro(c, '3 MILÍMETROS', 360, 200, u-Q(2, 'três')+.2, 100)
    letreiro(c, 'POR MÊS', 360, 320, u-Q(2, 'mês')+.2, 100, BRANCO)

def p_pes(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 900):
        raios(c, t, 0x1d6f55, 0x52c98a, 360, 900)
        chao(c, 1040, 0xf2cf8b)
        oval(c, 320, 960, 230, 92, P(SKIN)); oval(c, 320, 960, 230, 92, P(INK, stroke=10))
        caixa(c, 90, 620, 190, 330, SKIN, 80, 10)
        for i, r in enumerate((56, 42, 37, 32, 28)):
            x, y = 520-i*8, 900+i*34 if i else 880
            x = 530+math.sin(i*.6)*14
            y = 850+i*48
            c.drawCircle(x, y, r, P(SKIN)); c.drawCircle(x, y, r, P(INK, stroke=8))
            unha(c, x+r*.5, y, 24+18*ease(u/d), r*.6, 0, .05)
    letreiro(c, 'NOS PÉS', 360, 220, u-Q(2, 'pés')+.3, 120, BRANCO)
    selo(c, 'METADE DA VELOCIDADE', 360, 350, u-Q(2, 'metade')+.2, tam=48)

def p_ano(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        raios(c, t, 0xff9d3d, 0xffd27a, 360, 800)
        mao(c, 300, 800, 1.05, 150*ease((u-.3)/.8), .08, t)
        calendario(c, 560, 560, '1', 'ANO', u-.1)
        k = pop((u-Q(3, 'clipe')+.2)/.35)
        if k > 0:
            c.save(); c.translate(570, 900); c.scale(k, k); c.rotate(12)
            p = skia.Path(); p.moveTo(20, -60); p.lineTo(20, 90); p.quadTo(20, 130, -20, 130); p.quadTo(-60, 130, -60, 90); p.lineTo(-60, -110); p.quadTo(-60, -150, -5, -150); p.quadTo(50, -150, 50, -110); p.lineTo(50, 100)
            c.drawPath(p, P(INK, stroke=30)); c.drawPath(p, P(0xc9d3ea, stroke=16)); c.restore()
    letreiro(c, '4 CENTÍMETROS', 360, 200, u-Q(3, 'quatro')+.2, 92, BRANCO)
    selo(c, 'UM CLIPE GRANDE', 360, 330, u-Q(3, 'clipe')+.2, tam=50)

def p_botao(c, t, u, d):
    with cam(c, 1.3+.1*ease(u/d), 360, 850, math.sin(t*30)*3):
        sala(c, t, sofa=False)
        guy(c, 360, 1085, 1.25, t, mouth='grit', eye=1.2, brow=.8, hl=(-20, -220+math.sin(t*14)*8), hr=(30, -225-math.sin(t*14)*8), hold=garras(90, .1), sweat=True)
    letreiro(c, 'ABOTOAR?', 360, 210, u-Q(4, 'abotoar')+.3, 120, BRANCO)

def p_celular(c, t, u, d):
    moeda = Q(4, 'moeda')-.4
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        if u < moeda:
            raios(c, t, 0x101a4f, 0x3a4ab0, 360, 750)
            caixa(c, 210, 450, 300, 600, 0x1d1d28, 46, 10); caixa(c, 232, 490, 256, 500, 0xf4fbff, 14, 0)
            txt = 'BOA NOITE'; errado = 'BOOA NPOITEE'
            text(c, errado[:int(u*12)], 360, 620, 44, INK, 0xffffff, 4)
            for i in range(20):
                caixa(c, 244+(i % 5)*48, 780+(i//5)*48, 40, 40, 0xd9dcec, 8, 3)
            unha(c, 640, 1000, 300, 26, -2.55+math.sin(t*9)*.07, -.04)
        else:
            raios(c, t, 0x1d6f55, 0x52c98a, 360, 900)
            chao(c, 900, 0x8a5a3c, 0x6b3f2c)
            esc = abs(math.sin(t*7))*26
            c.drawCircle(360+math.sin(t*7)*40, 960, 74, P(0xffd83d)); c.drawCircle(360+math.sin(t*7)*40, 960, 74, P(INK, stroke=9)); text(c, '1', 360+math.sin(t*7)*40, 990, 80, 0xc08a10, INK, 0)
            unha(c, 150, 620+esc, 300, 30, .9, .05); unha(c, 570, 620-esc, 300, 30, 2.25, -.05)
    if u < moeda: letreiro(c, 'DIGITAR?', 360, 240, u-.1, 120, BRANCO)
    else: letreiro(c, 'PEGAR MOEDA?', 360, 230, u-moeda, 100)

def p_enrola(c, t, u, d):
    k = ease((u-.3)/(d-.4))
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        raios(c, t, 0x8a1f5a, 0xff6fb5, 360, 800)
        mao(c, 360, 800, 1.0, 150+330*k, .25+1.2*k, t)
        calendario(c, 600, 460, str(1+int(9*k)), 'ANO' if int(9*k) == 0 else 'ANOS', u)
    letreiro(c, 'ELAS ENROLAM', 360, 200, u-Q(5, 'curvando')+.3, 90, BRANCO)
    selo(c, 'COMO MOLAS', 360, 320, u-Q(5, 'molas')+.3, tam=56)

def p_quebra(c, t, u, d):
    q = Q(6, 'quebrar')-.1
    cai = max(0, u-q)
    with cam(c, 1.1, 360, 750, math.sin(u*60)*18*math.exp(-cai*6)*(u > q)):
        raios(c, t, 0x3a1030, 0x8a1f2a, 360, 750)
        unha(c, -20, 760, 380, 60, -.05, .05)
        c.save(); c.translate(0, min(600, 900*cai*cai))
        unha(c, 390, 750+cai*40, 330, 60, -.05+min(1, cai*2)*.6, .2)
        c.restore()
        if u > q and cai < .7: text(c, 'CRAC!', 360, 620, 140, AMARELO, INK, 15)
    letreiro(c, 'QUEBRA', 360, 220, u-q, 130, BRANCO)
    letreiro(c, 'E MACHUCA', 360, 980, u-Q(6, 'machucar')+.2, 96, VERMELHO)

def germe(c, x, y, s, t, cor):
    c.save(); c.translate(x, y+math.sin(t*4+x)*10); c.scale(s, s)
    for i in range(10):
        a = i*TAU/10+t; c.drawLine(math.cos(a)*44, math.sin(a)*44, math.cos(a)*70, math.sin(a)*70, P(INK, stroke=16))
        c.drawCircle(math.cos(a)*70, math.sin(a)*70, 11, P(cor))
    c.drawCircle(0, 0, 52, P(cor)); c.drawCircle(0, 0, 52, P(INK, stroke=8))
    for dx in (-18, 18): c.drawCircle(dx, -8, 13, P(0xffffff)); c.drawCircle(dx, -6, 6, P(INK))
    c.drawLine(-32, -28, -6, -18, P(INK, stroke=7)); c.drawLine(32, -28, 6, -18, P(INK, stroke=7))
    quad(c, (-22, 24), (0, 6), (22, 24), P(INK, stroke=7))
    c.restore()

def p_germes(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 750):
        raios(c, t, 0x2f4a1a, 0x7fae3a, 360, 750)
        unha(c, -40, 900, 820, 170, -.28, -.05)
        for i, (x, y, s) in enumerate(((170, 700, 1.0), (400, 600, 1.25), (580, 520, .8), (300, 930, .7), (520, 880, .9))):
            k = pop((u-.3-i*.22)/.3)
            if k > 0: germe(c, x, y, s*k, t, (0x52e07a, 0xc08bff, 0xff9d3d)[i % 3])
    letreiro(c, 'SUJEIRA', 360, 200, u-Q(6, 'sujeira')+.3, 120, BRANCO)
    selo(c, 'E INFECÇÕES', 360, 320, u-Q(6, 'infecções')+.3, 0xe2493f, BRANCO, 56)

def p_queratina(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        raios(c, t, 0x2b4ab0, 0x7fd0ff, 360, 750)
        unha(c, 130, 880, 380, 90, -1.35, .06)
        k = pop((u-Q(7, 'cabelo')+.3)/.35)
        if k > 0:
            for i in range(9):
                p = skia.Path(); x = 440+i*24; p.moveTo(x, 880); p.cubicTo(x-60+math.sin(t*2+i)*30, 740, x+70, 640, x+math.sin(t*2)*40, 500)
                c.drawPath(p, P(INK, stroke=20*k)); c.drawPath(p, P(0x8a4a2a, stroke=11*k))
        text(c, '=', 340, 760, 180, AMARELO, INK, 16, clamp(k))
    letreiro(c, 'QUERATINA', 360, 210, u-Q(7, 'queratina')+.2, 120)
    selo(c, 'PARECIDA COM A DO CABELO', 360, 340, u-Q(7, 'cabelo')+.2, tam=50)

def p_naodoi(c, t, u, d):
    corta = (u*1.6) % 1
    with cam(c, 1.1, 360, 800):
        banheiro(c, t)
        guy(c, 220, 1085, 1.1, t, mouth='happy', hr=(140, -290), hold=garras(20))
        tesoura(c, 470, 800, .9, t*2)
        for i in range(5):
            k = (u*1.3+i/5) % 1
            unha(c, 470+i*30-60, 720+k*330, 44, 14, k*9+i, .3)
    letreiro(c, 'NÃO DÓI!', 360, 220, u-Q(7, 'dói')+.4, 130, VERDE_T)

def p_recorde(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        raios(c, t, 0x3a2000, 0xd9952a, 360, 800)
        chao(c, 1085, 0x8a1f2a)
        k = ease(u/1.6)
        guy(c, 300, 1085, 1.0, t, mouth='happy', hl=(-110, -330), hr=(130, -330), hold=garras(40+420*k, .7))
    calendario(c, 580, 520, '20+', 'ANOS', u-Q(8, 'décadas')+.2)
    letreiro(c, 'RECORDE!', 360, 200, u-.1, 130)
    selo(c, 'VÁRIOS METROS DE UNHA', 360, 320, u-Q(8, 'metros')+.2, tam=44)

def p_japensou(c, t, u, d):
    k = ease((u-.5)/1.0)
    with cam(c, 1.2+.2*ease(u/d), 360, 700):
        sala(c, t, True, sofa=False, deco=False)
        guy(c, 250, 1100, 1.4, t, mouth='o', eye=1.2, look=(1, -.3), brow=.7, hr=(150, -300), sweat=True)
        unha(c, 455, 680, mix(30, 300, k), 24, -2.9+math.sin(t*14)*.05*k, .16)
    letreiro(c, 'JÁ PENSOU?', 360, 190, u+.1, 124)
    selo(c, 'COÇAR O NARIZ ASSIM', 360, 320, u-Q(9, 'nariz')+.2, tam=46)

def p_conta(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        sala(c, t)
        guy(c, 360, 1085-abs(math.sin(u*5))*30, 1.1, t, mouth='happy', hr=(130, -320+math.sin(t*9)*22), hl=(-130, -200), hold=garras(130, .35))
    fim_perguntas(c, t, u, 'QUANTO TEMPO', 'VOCÊ AGUENTA?', 9)

PLANOS = [(0.0, p_decidiu), (A(1, 'e'), p_ninguem),
          (A(2), p_cresce), (A(2, 'e'), p_pes),
          (A(3), p_ano),
          (A(4), p_botao), (A(4, 'digitar'), p_celular),
          (A(5), p_enrola),
          (A(6), p_quebra), (A(6, 'e', 1), p_germes),
          (A(7), p_queratina), (A(7, 'e'), p_naodoi),
          (A(8), p_recorde),
          (A(9), p_japensou), (A(9, 'Me'), p_conta)]
SCENES = montar(PLANOS)

def CAPA(c):
    raios(c, .5, 0x8a1f5a, 0xff6fb5, 360, 800)
    guy(c, 360, 1190, 1.15, .4, mouth='o', eye=1.5, brow=1.0, hl=(-150, -310), hr=(150, -310), hold=garras(280, .8))
    letreiro(c, 'NUNCA CORTAR', 360, 200, 1.0, 104, BRANCO)
    letreiro(c, 'AS UNHAS?', 360, 340, 1.0, 120)

def SONS():
    return [('pop', W_(1, 'nunca')), (440, W_(2, 'três')), ('pop', W_(2, 'pés')), (660, W_(3, 'quatro')), ('pop', W_(3, 'clipe')),
            (330, W_(4, 'abotoar')), ('pop', W_(4, 'moeda')), (523, W_(5, 'curvando')), ('pop', W_(5, 'molas')), ('baque', W_(6, 'quebrar')), (392, W_(6, 'sujeira')),
            (784, W_(7, 'queratina')), ('pop', W_(7, 'dói')), (880, W_(8, 'décadas')), ('pop', W_(8, 'metros')), ('baque', W_(9, 'nariz')), (660, W_(9, 'conta'))] + final()
