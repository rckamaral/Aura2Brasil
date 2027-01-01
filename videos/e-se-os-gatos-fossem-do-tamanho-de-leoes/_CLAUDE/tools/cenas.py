carrega(AQUI/'kit.py')
SAIDA = 'e-se-os-gatos-fossem-do-tamanho-de-leoes_v01.mp4'

LARANJA = 0xff9d3d

def cara_gato(c, x, y, s, t, humor='feliz', lingua=0.0, cor=LARANJA, juba=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    if juba:
        for i in range(18):
            a = i*TAU/18; c.drawCircle(math.cos(a)*180, math.sin(a)*180, 64, P(0xb8622f)); c.drawCircle(math.cos(a)*180, math.sin(a)*180, 64, P(INK, stroke=8))
    for lado in (-1, 1):
        forma(c, [(lado*150, -40), (lado*160, -220), (lado*40, -130)], cor, 10); forma(c, [(lado*136, -70), (lado*142, -170), (lado*72, -116)], 0xffb0a0, 4)
    c.drawCircle(0, 0, 160, P(cor)); c.drawCircle(0, 0, 160, P(INK, stroke=10))
    for lado in (-1, 1):
        if humor == 'dorme': quad(c, (lado*30, -20), (lado*66, 14), (lado*102, -20), P(INK, stroke=10))
        else:
            oval(c, lado*66, -24, 46, 56, P(0xd8ff5a)); oval(c, lado*66, -24, 46, 56, P(INK, stroke=8))
            oval(c, lado*66+math.sin(t*1.5)*10, -24, 30 if humor == 'brinca' else 14, 44, P(INK)); c.drawCircle(lado*66+14, -46, 10, P(0xffffff))
        for k in (-1, 0, 1): c.drawLine(lado*60, 56+k*14, lado*230, 40+k*46+math.sin(t*3+k)*6, P(INK, stroke=6))
        for dy in (-130, -100): c.drawLine(lado*30, dy, lado*16, dy-30, P(0xc96a1f, stroke=14))
    forma(c, [(-24, 34), (24, 34), (0, 58)], 0xff7a9a, 6)
    if humor == 'ruge':
        oval(c, 0, 104, 78, 62, P(0x7a1f2a)); oval(c, 0, 104, 78, 62, P(INK, stroke=9))
        for dx in (-46, -16, 16, 46): forma(c, [(dx-13, 54), (dx+13, 54), (dx, 88)], 0xffffff, 4)
    else:
        quad(c, (-40, 84), (-10, 100), (0, 60), P(INK, stroke=7)); quad(c, (0, 60), (10, 100), (40, 84), P(INK, stroke=7))
    if lingua > 0:
        p = skia.Path(); p.moveTo(-50, 84); p.cubicTo(-70, 84+lingua*190, 70, 84+lingua*190, 50, 84); p.close()
        c.drawPath(p, P(0xff7a9a)); c.drawPath(p, P(INK, stroke=8))
    c.restore()

def gatao(c, x, y, s, t, humor='feliz', lingua=0.0, pata=0.0, d=1):
    """gato sentado; x,y = chão; pata levanta a pata da frente"""
    c.save(); c.translate(x, y); c.scale(s*d, s)
    for p_ in (P(INK, stroke=62), P(LARANJA, stroke=46)): quad(c, (150, -80), (300, -120+math.sin(t*3)*40), (260, -280+math.sin(t*3)*30), p_)
    oval(c, 0, -170, 180, 170, P(LARANJA)); oval(c, 0, -170, 180, 170, P(INK, stroke=10))
    oval(c, 0, -110, 96, 100, P(0xffe0b8))
    oval(c, 90, -12, 62, 34, P(LARANJA)); oval(c, 90, -12, 62, 34, P(INK, stroke=8))
    cara_gato(c, 0, -420+(30 if humor == 'dorme' else 0), 1.0, t, humor, lingua)
    px, py = -90-pata*150, -12-pata*230
    if pata > 0:
        for p_ in (P(INK, stroke=80), P(LARANJA, stroke=62)): c.drawLine(-80, -150, px, py, p_)
    oval(c, px, py, 62, 40, P(LARANJA)); oval(c, px, py, 62, 40, P(INK, stroke=8))
    c.restore()

def gatinho(c, x, y, s, t):
    gatao(c, x, y, s, t)

def sofa(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    caixa(c, -150, -150, 300, 150, 0x3d8bff, 50, 9); caixa(c, -175, -90, 66, 120, 0x2f6fd0, 30, 9); caixa(c, 109, -90, 66, 120, 0x2f6fd0, 30, 9)
    caixa(c, -120, -60, 240, 80, 0x5aa0ff, 26, 9)
    c.restore()

def caixa_papel(c, x, y, w, h):
    forma(c, [(x-w/2, y), (x-w/2, y-h), (x+w/2, y-h), (x+w/2, y)], 0xc99a52, 10)
    for lado in (-1, 1): forma(c, [(x+lado*w/2, y-h), (x+lado*(w/2+60), y-h-40), (x+lado*(w/2-20), y-h-14)], 0xd9ad6a, 7)
    text(c, 'CAIXA', x, y-h/2+20, 56, 0x8a5a2c, INK, 0)

def balanca(c, x, y, valor, cor):
    caixa(c, x-120, y, 240, 90, cor, 24, 9)
    caixa(c, x-90, y+20, 180, 52, 0xf4fbff, 10, 5); text(c, valor, x, y+62, 44, INK, 0xffffff, 3)

# ---------------------------------------------------------------- planos
def p_peso(c, t, u, d):
    with cam(c, 1.3-.3*ease(u/1.2), 360, 700, math.sin(u*40)*12*math.exp(-u*3)):
        sala(c, t, False, sofa=False)
        caixa(c, 40, 930, 640, 130, 0xf4f7ff, 36, 9)
        sobe = math.sin(t*3)*8
        guy(c, 250, 1040, .7, t, mouth='o', eye=1.4, brow=.8, lean=-60, sweat=True, sombra=False)
        gatao(c, 420, 1020+sobe, .9, t, 'feliz')
        caixa(c, 30, 990, 660, 130, 0xe2493f, 40, 9)
    letreiro(c, 'QUE PESO!', 360, 190, u+.15, 120, BRANCO)
    selo(c, 'É O GATINHO?!', 360, 310, u-Q(1, 'gatinho')+.2, tam=54)

def p_leao(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        raios(c, t, 0xff9d3d, 0xffd27a, 360, 800)
        chao(c, 1085, 0x8a5a3c)
        gatao(c, 400, 1085, 1.05, t, 'feliz')
        cara_gato(c, -200+340*back(clamp(u/.8)), 760, .62, t, 'feliz', 0, 0xe8b45a, True)
    letreiro(c, 'TAMANHO DE LEÃO', 360, 200, u-.1, 82, BRANCO)

def p_balanca(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        raios(c, t, 0x2b4ab0, 0x7fd0ff, 360, 800)
        chao(c, 1085, 0x52c98a)
        k = pop((u-Q(2, 'leão')+.3)/.4)
        gatao(c, 180, 940, .34, t)
        balanca(c, 180, 940, '5 kg', 0x8a93b8)
        if k > 0:
            c.save(); c.translate(520, 940); c.scale(k, k)
            gatao(c, 0, 0, .7, t)
            cara_gato(c, 0, -294, .72, t, 'feliz', 0, 0xe8b45a, True)
            c.restore()
            balanca(c, 520, 940, '190 kg', 0xffd83d)
    letreiro(c, '5 QUILOS', 250, 200, u-Q(2, 'quatro')+.3, 82, BRANCO)
    letreiro(c, '190 QUILOS!', 440, 310, u-Q(2, 'duzentos')+.4, 84)

def p_derruba(c, t, u, d):
    bate = ease((u-.3)/.3)
    with cam(c, 1.1, 360, 800, math.sin(u*55)*16*math.exp(-max(0, u-.55)*6)*(u > .55)):
        sala(c, t, False, sofa=False, deco=False)
        gatao(c, mix(700, 500, bate), 1090, .9, t, 'feliz')
        if bate < 1: guy(c, 220, 1085, 1.0, t, mouth='smile', hr=(140, -250))
        else:
            k = ease((u-.6)/.5)
            voa(c, mix(220, 110, k), mix(900, 1040, k), .9, t, -90*k, mouth='o', eye=1.4)
        for i in range(4):
            x = 90+i*46; y = 850+math.sin(t*5+i*2)*18-((t*60+i*40) % 90)
            coracao(c, x+200, y-200, .2, t, False, False)
    letreiro(c, 'CARINHO...', 360, 210, u-.1, 100, BRANCO)
    letreiro(c, 'DERRUBA!', 360, 330, u-Q(2, 'derruba')+.2, 130, VERMELHO)

def p_gancho(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 700):
        raios(c, t, 0x8a1f5a, 0xff6fb5, 360, 700)
        p = skia.Path(); p.moveTo(150, 430); p.cubicTo(120, 900, 180, 1100, 360, 1100); p.cubicTo(540, 1100, 600, 900, 570, 430); p.close()
        c.drawPath(p, P(0xff7a9a)); c.drawPath(p, P(INK, stroke=12))
        for j in range(6):
            for i in range(5):
                x = 200+i*80+(j % 2)*36; y = 520+j*92
                if x < 560:
                    k = pop((u-.3-j*.1)/.3)
                    if k > 0: forma(c, [(x-22*k, y+14), (x+22*k, y+14), (x+6, y-44*k)], 0xffd9e0, 6)
    letreiro(c, 'GANCHINHOS', 360, 210, u-Q(3, 'ganchinhos')+.3, 108, BRANCO)
    selo(c, 'A LÍNGUA DO GATO', 360, 330, u-.2, tam=50)

def p_lixa(c, t, u, d):
    lambe = (u*1.1) % 1
    with cam(c, 1.1, 360, 800, math.sin(t*30)*3):
        sala(c, t, False, sofa=False)
        gatao(c, 470, 1100, 1.0, t, 'feliz', math.sin(min(1, lambe*1.6)*math.pi))
        guy(c, 160, 1085, .85, t, mouth='grit', eye=.5, brow=.8, lean=-20*math.sin(min(1, lambe*1.6)*math.pi), hr=(100, -250))
    letreiro(c, 'IGUAL LIXA!', 360, 220, u-Q(3, 'lixa')+.5, 110, VERMELHO)

def p_tapa(c, t, u, d):
    tapa = Q(4, 'tapinha')
    k = ease((u-tapa)/.2)
    voo = max(0, u-tapa-.15)
    with cam(c, 1.0+.08*ease(u/d), 360, 800, math.sin(u*60)*20*math.exp(-voo*6)*(voo > 0)):
        sala(c, t, False, sofa=False)
        gatao(c, 500, 1090, .85, t, 'brinca', 0, math.sin(clamp((u-tapa+.3)/.6)*math.pi))
        sofa(c, mix(200, -500, ease(voo/1.0)), 1070-math.sin(clamp(voo/1.0)*math.pi)*520, 1.0, -voo*420)
        guy(c, 90, 1090, .55, t, mouth='o', eye=1.5, look=(1, -1))
        if 0 < voo < .4: text(c, 'PAF!', 260, 760, 140, AMARELO, INK, 16)
    letreiro(c, 'UM TAPINHA...', 360, 210, u-tapa+.4, 96, BRANCO)
    letreiro(c, 'E O SOFÁ VOA!', 360, 330, voo-.2, 90)

def p_areia(c, t, u, d):
    with cam(c, 1.15-.15*ease(u/1.0), 360, 800):
        sala(c, t, False, parede=[0x9fdcff, 0xdff6ff], sofa=False, deco=False)
        caixa(c, -20, 850, 760, 260, 0x2f9fe0, 60, 12); caixa(c, 30, 880, 660, 200, 0xf2cf8b, 40, 8)
        for i in range(40): c.drawCircle(60+(i*97) % 600, 900+(i*53) % 160, 6, P(0xc99a52))
        gatao(c, 420, 990, .72, t)
        caixa(c, -20, 1040, 760, 80, 0x2f9fe0, 30, 10)
        guy(c, 110, 1200, .7, t, mouth='flat', eye=.8, brow=.6, sombra=False)
    letreiro(c, 'CAIXA DE AREIA', 360, 200, u-Q(5, 'caixa')+.2, 88, BRANCO)
    selo(c, 'DO TAMANHO DE UMA PISCINA', 360, 320, u-Q(5, 'piscina')+.3, tam=40)

def p_racao(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        cozinha(c, t)
        gatao(c, 540, 1100, .7, t, 'feliz')
        k = ease(u/(d-.2))
        for i in range(int(3+k*9)):
            caixa(c, 40+(i % 3)*100, 990-(i//3)*130, 92, 122, 0xe2493f, 12, 7); text(c, 'ração', 86+(i % 3)*100, 1060-(i//3)*130, 30, 0xffffff, INK, 6)
        forma(c, [(170, 380), (290, 380), (290, 380+k*380), (170, 380+k*380)], 0xffffff, 7)
        for i in range(int(k*9)): c.drawLine(188, 420+i*38, 270, 420+i*38, P(0x8a93b8, stroke=7))
        text(c, '$$$', 230, 420+k*380, 70, 0x1d9e5a, 0xffffff, 8, k)
    letreiro(c, 'E A CONTA?!', 360, 220, u-.1, 110, VERMELHO)

def p_entra(c, t, u, d):
    pula = ease((u-.6)/.6)
    amassa = ease((u-1.2)/.3)
    with cam(c, 1.0+.1*ease(u/d), 360, 850, math.sin(u*50)*14*math.exp(-max(0, u-1.2)*6)*(u > 1.2)):
        sala(c, t, False)
        y = 1090-math.sin(pula*math.pi)*420
        gatao(c, mix(130, 390, pula), y, .85, t, 'feliz')
        if pula >= 1: caixa_papel(c, 390, 1100, 200+amassa*130, 150-amassa*70)
        else: caixa_papel(c, 390, 1100, 200, 150)
    letreiro(c, 'CONTINUA GATO', 360, 210, u-.1, 90, BRANCO)
    selo(c, 'QUER ENTRAR NA CAIXA', 360, 330, u-Q(6, 'caixa')+.2, tam=46)

def p_ronrona(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        raios(c, t, 0x1d6f55, 0x52c98a, 360, 750)
        cara_gato(c, 180, 700, .78, t, 'dorme')
        cara_gato(c, 540, 850, .78, t, 'ruge', 0, 0xe8b45a, True)
        for i in range(3):
            k = (t*.9+i/3) % 1; text(c, 'rrr', 180+k*60, 520-k*130, 46+k*20, 0xffffff, INK, 8, 1-k)
        text(c, 'ROAAAR!', 540, 560+math.sin(t*30)*6, 74, AMARELO, INK, 11, clamp((u-Q(7, 'ruge')+.3)/.2))
    letreiro(c, 'LEÃO NÃO RONRONA', 360, 200, u-Q(7, 'não')+.4, 76, BRANCO)
    selo(c, 'ELE RUGE', 360, 320, u-Q(7, 'ruge')+.2, tam=60)

def p_longe(c, t, u, d):
    with cam(c, 1.3-.3*ease(u/d), 200, 950):
        ceu_dia(c, t)
        for i, (x, s) in enumerate(((330, .7), (470, .5), (580, .36), (660, .26))): predio(c, x, 960, 130*s*1.6, 420*s, 0xb8d8ff, i)
        chao(c, 960, 0x8ed16a)
        cara_gato(c, 130, 860, .5, t, 'ruge', 0, 0xe8b45a, True)
        for i in range(5):
            k = (t*.8+i/5) % 1
            c.drawArc(skia.Rect.MakeLTRB(130-700*k, 860-700*k, 130+700*k, 860+700*k), -60, 80, False, P(AMARELO, 1-k, stroke=14))
    letreiro(c, 'OUVIDO A QUILÔMETROS', 360, 220, u-.1, 70, BRANCO)

def p_dorme(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        sala(c, t, False, sofa=False)
        gatao(c, 470, 1090, .9, t, 'dorme')
        zz(c, t, 420, 640)
        k = ease((u-Q(8, 'sair')+1.4)/1.8)
        x = mix(230, -120, k)
        guy(c, x, 1100, .75, t, mouth='flat', eye=1.2, look=(1, 0), crouch=14, walk=True, fl=(-36+passo(u*7)[0], passo(u*7)[1]), fr=(36+passo(u*7+math.pi)[0], passo(u*7+math.pi)[1]), flip=True)
    letreiro(c, 'GATO DORME MUITO', 360, 210, u-Q(8, 'dormem')+.3, 76, BRANCO)
    selo(c, 'HORA DE SAIR DE FININHO', 360, 330, u-Q(8, 'sair')+.6, tam=42)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.3*ease(u/d), 360, 800, math.sin(u*40)*12*math.exp(-max(0, u-Q(9, 'brinquedo'))*4)*(u > Q(9, 'brinquedo'))):
        sala(c, t, True, sofa=False, deco=False)
        gatao(c, 450, 1100, 1.05, t, 'brinca', 0, .3+.25*math.sin(t*5))
        guy(c, 145, 1100, .6, t, mouth='o', eye=1.5, brow=1.0, look=(1, -1), sweat=True)
    letreiro(c, 'JÁ PENSOU?', 360, 190, u+.1, 124)
    selo(c, 'VOCÊ É O BRINQUEDO', 360, 320, u-Q(9, 'brinquedo')+.2, 0xe2493f, BRANCO, 48)

def p_conta(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        sala(c, t)
        gatao(c, 520, 1100, .55, t)
        guy(c, 260, 1085-abs(math.sin(u*5))*30, 1.0, t, mouth='happy', hr=(120, -320+math.sin(t*9)*22), hl=(-130, -190))
    fim_perguntas(c, t, u, 'QUAL O NOME', 'DO SEU GATO?', 9)

PLANOS = [(0.0, p_peso), (A(1, 'que'), p_leao),
          (A(2), p_balanca), (A(2, 'então'), p_derruba),
          (A(3), p_gancho), (A(3, 'e'), p_lixa),
          (A(4), p_tapa),
          (A(5), p_areia), (A(5, 'e'), p_racao),
          (A(6), p_entra),
          (A(7), p_ronrona), (A(7, 'e', 1), p_longe),
          (A(8), p_dorme),
          (A(9), p_japensou), (A(9, 'Me'), p_conta)]
SCENES = montar(PLANOS)

def CAPA(c):
    sala(c, .5, False, sofa=False)
    gatao(c, 430, 1150, 1.15, .4, 'brinca')
    guy(c, 120, 1190, .7, .4, mouth='o', eye=1.5, brow=1.0, hl=(-120, -300), hr=(120, -300))
    letreiro(c, 'GATOS DO', 360, 190, 1.0, 120, BRANCO)
    letreiro(c, 'TAMANHO DE LEÃO', 360, 330, 1.0, 82)

def SONS():
    return [('baque', .1), ('pop', W_(1, 'gatinho')), (440, W_(2, 'quatro')), ('pop', W_(2, 'duzentos')), ('baque', W_(2, 'derruba')),
            (660, W_(3, 'ganchinhos')), ('pop', W_(3, 'lixa')), ('baque', W_(4, 'tapinha')), ('pop', W_(4, 'voando')), (523, W_(5, 'piscina')), ('pop', W_(5, 'conta')),
            ('pop', W_(6, 'caixa')), (330, W_(7, 'não')), ('baque', W_(7, 'ruge')), (784, W_(8, 'dormem')), ('pop', W_(8, 'sair')), ('baque', W_(9, 'brinquedo')), (660, W_(9, 'conta'))] + final()
