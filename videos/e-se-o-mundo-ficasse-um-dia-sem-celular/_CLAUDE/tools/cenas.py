carrega(AQUI/'kit.py')
SAIDA = 'e-se-o-mundo-ficasse-um-dia-sem-celular_v01.mp4'

def fone(c, x, y, s, rot=0.0, apagado=True, tela=None):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    caixa(c, -100, -190, 200, 380, 0x2a2a38, 36, 10)
    caixa(c, -84, -168, 168, 336, 0x10101a if apagado else (tela or 0xbfefff), 14, 0)
    if apagado:
        c.drawLine(-60, -130, -20, -150, P(0xffffff, .35, stroke=10))
        for dx in (-30, 30): c.drawLine(dx-10, -10, dx+10, 10, P(0x8a93b8, stroke=8)); c.drawLine(dx+10, -10, dx-10, 10, P(0x8a93b8, stroke=8))
        quad(c, (-32, 66), (0, 38), (32, 66), P(0x8a93b8, stroke=8))
    c.restore()

def relogio(c, x, y, r, hora, t):
    for lado in (-1, 1): c.drawCircle(x+lado*r*.7, y-r*.8, r*.34, P(0xffd83d)); c.drawCircle(x+lado*r*.7, y-r*.8, r*.34, P(INK, stroke=7))
    c.drawCircle(x, y, r, P(0xffffff)); c.drawCircle(x, y, r, P(0xe2493f, stroke=14)); c.drawCircle(x, y, r+7, P(INK, stroke=6))
    for i in range(12):
        a = i*TAU/12; c.drawLine(x+math.cos(a)*r*.78, y+math.sin(a)*r*.78, x+math.cos(a)*r*.88, y+math.sin(a)*r*.88, P(INK, stroke=6))
    am = hora*TAU-math.pi/2; ah = hora*TAU/12-math.pi/2
    c.drawLine(x, y, x+math.cos(ah)*r*.45, y+math.sin(ah)*r*.45, P(INK, stroke=14)); c.drawLine(x, y, x+math.cos(am)*r*.7, y+math.sin(am)*r*.7, P(INK, stroke=9))

def pessoa(c, x, y, s, t, i=0, **kw):
    guy(c, x, y, s, t+i, **kw)

def cidade_rua(c, t):
    ceu_dia(c, t)
    for i, (x, w, h, cor) in enumerate(((-20, 170, 380, 0xffb8a0), (170, 150, 280, 0xb8d8ff), (340, 180, 430, 0xfff0a8), (540, 200, 320, 0xc8f0c0))):
        predio(c, x, 960, w, h, cor, i+3)
    chao(c, 960, 0x6b6f82)

def balao(c, x, y, txt, k, tam=44, cor=0xffffff):
    z = pop(k/.3)
    if z <= 0: return
    w = skia.Font(TF, tam).measureText(txt)+50
    c.save(); c.translate(x, y); c.scale(z, z)
    forma(c, [(-18, 30), (6, 72), (24, 30)], cor, 6)
    caixa(c, -w/2, -42, w, 84, cor, 36, 7)
    text(c, txt, 0, tam*.36, tam, INK, 0xffffff, 0)
    c.restore()

def p_atrasado(c, t, u, d):
    acorda = u > 1.0
    with cam(c, 1.0+.12*ease(u/d), 360, 700, math.sin(u*55)*14*math.exp(-max(0, u-1.0)*6)*acorda):
        sala(c, t, False, sofa=False, deco=False)
        relogio(c, 180, 540, 130, .42, t)
        if not acorda:
            caixa(c, 130, 960, 520, 120, 0x9c5f34, 16, 8); caixa(c, 170, 920, 450, 90, 0x3d8bff, 26, 8)
            c.save(); c.translate(220, 930); head(c, 0, 0, t, mouth='happy'); c.restore()
            zz(c, t, 260, 860)
        else:
            guy(c, 390, 1085, 1.15, t, mouth='o', eye=1.5, brow=1.0, hl=(-80, -350), hr=(80, -350), sweat=True)
    letreiro(c, 'ATRASADO!', 360, 190, u+.15, 120, VERMELHO)
    selo(c, 'NENHUM CELULAR LIGA', 360, 310, u-Q(1, 'celulares')+.2, tam=46)

def p_despertador(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 750):
        raios(c, t, 0x2b2460, 0x6a4fd0, 360, 750)
        fone(c, 360, 760, 1.6, math.sin(t*3)*3)
    letreiro(c, 'NEM O ALARME', 360, 230, u-.1, 96, BRANCO)

def p_costume(c, t, u, d):
    pega = (u*1.5) % 1
    with cam(c, 1.1, 360, 800):
        cidade_rua(c, t)
        for i, x in enumerate((130, 360, 590)):
            k = math.sin(clamp(((u*1.5+i*.33) % 1)*1.8)*math.pi)
            (guy, maria, amigo)[i](c, x, 1085, .85, t+i, mouth='flat', eye=1.1, brow=.4, look=(0, k), hr=(mix(80, 44, k), mix(-170, -270, k)))
            if k > .2: fone(c, x+.85*44, 1085-.85*290, .2*k, 0, True)
    letreiro(c, 'DE NOVO...', 360, 210, u-Q(2, 'várias')+.3, 100, BRANCO)
    selo(c, 'PURO COSTUME', 360, 330, u-Q(2, 'costume')+.2, tam=54)

def p_apagada(c, t, u, d):
    with cam(c, 1.0+.2*ease(u/d), 360, 750, math.sin(t*40)*4):
        raios(c, t, 0x101018, 0x2a2a48, 360, 750)
        fone(c, 360, 760, 1.9)
    letreiro(c, 'TELA APAGADA', 360, 230, u-.1, 96, VERMELHO)

def p_mapa(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        cidade_rua(c, t)
        carro(c, mix(-160, 210, ease(u/1.2)), 1080, 2.1, 0xe2493f)
        guy(c, 560, 1085, .95, t, mouth='smile', hr=(-150, -300+math.sin(t*6)*30), flip=False)
        balao(c, 250, 720, 'Onde fica?', u-Q(3, 'perguntar')+.4)
        balao(c, 520, 600, 'Vira ali!', u-Q(3, 'rua')+.1, cor=0xffd83d)
    letreiro(c, 'SEM MAPA', 360, 220, u-.1, 130, BRANCO)

def p_paga(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800, math.sin(t*36)*3*ease(u-1.0)):
        raios(c, t, 0x1d6f55, 0x52c98a, 360, 800)
        caixa(c, 200, 620, 320, 440, 0x3a3f5c, 40, 10); caixa(c, 230, 660, 260, 180, 0xff7a6a, 14, 7)
        text(c, 'SEM', 360, 740, 66, 0xffffff, INK, 9); text(c, 'SINAL', 360, 810, 66, 0xffffff, INK, 9)
        for i in range(12): caixa(c, 244+(i % 3)*82, 870+(i//3)*46, 66, 34, 0xd9dcec, 8, 4)
    letreiro(c, 'NÃO PASSA!', 360, 220, u-Q(4, 'parariam')+.5, 120, VERMELHO)
    selo(c, 'PAGAMENTO PELO CELULAR', 360, 340, u-.3, tam=40)

def pao(c, x, y, s):
    oval(c, x, y, 100*s, 56*s, P(0xe8a84a)); oval(c, x, y, 100*s, 56*s, P(INK, stroke=8))
    for dx in (-44, 0, 44): quad(c, (x+(dx-14)*s, y-26*s), (x+dx*s, y-6*s), (x+(dx+16)*s, y-32*s), P(0xffe0a0, stroke=13*s))

def p_pao(c, t, u, d):
    with cam(c, 1.1, 360, 850):
        cozinha(c, t)
        caixa(c, 330, 780, 380, 180, 0x9c5f34, 16, 9)
        for x, y in ((420, 750), (600, 750), (510, 690)): pao(c, x, y, .85)
        guy(c, 170, 1085, 1.1, t, mouth='flat', eye=.9, brow=.8, hl=(-110, -180), hr=(110, -190))
        for i in range(2): c.drawCircle(60+i*220, 900+((t*90+i*60) % 100), 9, P(0xf2c14e, .9))
    letreiro(c, 'ATÉ O PÃO!', 360, 210, u-Q(4, 'pão')+.6, 110, BRANCO)
    selo(c, 'SÓ DINHEIRO OU CARTÃO', 360, 330, u-.2, tam=44)

def p_marca(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        cidade_rua(c, t)
        relogio(c, 560, 640, 100, u*.35, t)
        arvore(c, 620, 1060, 1.8)
        guy(c, 260, 1085, 1.1, t, mouth='smile' if u < 2.5 else 'flat', look=(math.sin(t*1.6), 0), hr=(60, -240))
    letreiro(c, 'COMBINA ANTES', 360, 200, u-Q(5, 'combinar')+.3, 88, BRANCO)
    selo(c, 'E ESPERA...', 360, 320, u-Q(5, 'esperar')+.2, tam=58)

def p_olha(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800, math.sin(t*9)*2):
        rect(c, -60, -60, W+120, H+120, P(0x6fb8c8))
        for i in range(2):
            caixa(c, 60+i*330, 420, 270, 280, 0x9fdcff, 34, 10)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(66+i*330, 426, 258, 268))
            for j in range(4): arvore(c, 60+i*330+310-((t*500+j*110) % 400), 720, 1.2)
            c.restore()
        caixa(c, -60, 930, 840, 110, 0x3d8bff, 40, 9); chao(c, 1090, 0x52606f)
        guy(c, 210, 1085, 1.05, t, mouth='happy', look=(1, 0), hr=(140, -290))
        maria(c, 510, 1085, 1.05, t+2, mouth='happy', look=(-1, 0), flip=True, hr=(140, -270+math.sin(t*7)*20))
        for i in range(3):
            k = (t*.7+i/3) % 1; coracao(c, 360+math.sin(k*9)*26, 760-k*220, .24, t, False, False)
    letreiro(c, 'OLHO NO OLHO', 360, 210, u-Q(6, 'olhar')+.3, 96, BRANCO)

def p_dorme(c, t, u, d):
    with cam(c, 1.3-.3*ease(u/d), 360, 850):
        sala(c, t, True, sofa=False, deco=False)
        caixa(c, 90, 960, 540, 120, 0x9c5f34, 16, 8); caixa(c, 140, 930, 460, 90, 0x3d8bff, 26, 8)
        c.save(); c.translate(200, 930); head(c, 0, 0, t, mouth='happy'); c.restore()
        zz(c, t, 240, 850)
        fone(c, 610, 830, .34)
    letreiro(c, 'DORMIR MELHOR', 360, 200, u-Q(7, 'dormiria')+.3, 92, BRANCO)
    selo(c, 'SEM TELA À NOITE', 360, 320, u-Q(7, 'tela')+.2, 0x1d9e5a, BRANCO, 50)

def p_chegam(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800, math.sin(t*50)*9*ease(u/1.0)):
        raios(c, t, 0x8a1f5a, 0xff6fb5, 360, 800)
        fone(c, 360, 780, 1.7, math.sin(t*40)*3, False, 0xf4fbff)
        r = random.Random(5)
        for i in range(26):
            k = u*2.2-i*.14
            balao(c, r.uniform(90, 630), r.uniform(440, 1040), r.choice(('oi', 'tá aí?', '???', 'me liga', 'viu isso?')), k, 34, r.choice((0xffffff, 0x9dffb0, 0xffd83d)))
    n = int(clamp((u-.2)/max(1, d-.8))*347)
    text(c, str(n), 360, 330, 190, AMARELO, INK, 18)
    letreiro(c, 'MENSAGENS!', 360, 440, u-Q(8, 'mensagens')+.3, 80, BRANCO)

def p_cade(c, t, u, d):
    with cam(c, 1.1+.3*ease(u/d), 360, 750):
        raios(c, t, 0x2b4ab0, 0x7fd0ff, 360, 750)
        chao(c, 1085, 0x52c98a)
        guy(c, 360, 1085, 1.3, t, mouth='o', eye=1.4, brow=.8, hr=(44, -270))
        fone(c, 360+1.3*44, 1085-1.3*285, .32, 8, False)
        balao(c, 360, 455, 'CADÊ VOCÊ?', u-Q(8, 'cadê')+.3, 74, 0xffd83d)
    letreiro(c, 'QUASE TODAS:', 360, 195, u-.1, 90, BRANCO)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        ceu_dia(c, t); nuvem(c, 130+(t*20) % 500, 500, 1.2)
        chao(c, 940, 0x8ed16a)
        for x, s in ((70, 1.8), (640, 2.0)): arvore(c, x, 1000, s)
        guy(c, 360, 1085, 1.15, t, mouth='happy', look=(0, -1), hl=(-150, -300), hr=(150, -300))
        for i in range(4):
            a = t*1.3+i*TAU/4
            oval(c, 360+math.cos(a)*230, 680+math.sin(a*2)*70, 26, 18, P((0xc08bff, 0xffd83d, 0xe2493f, 0x3d8bff)[i])); c.drawCircle(360+math.cos(a)*230, 680+math.sin(a*2)*70, 8, P(INK))
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
    selo(c, '24 HORAS SEM TELA', 360, 330, u-Q(9, 'quatro')+.2, tam=50)

def p_conta(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        sala(c, t)
        fone(c, 560, 1000, .45, 14)
        guy(c, 300, 1085-abs(math.sin(u*5))*30, 1.05, t, mouth='happy', hr=(120, -320+math.sin(t*9)*22), hl=(-130, -190))
    fim_perguntas(c, t, u, 'O QUE VOCÊ', 'FARIA PRIMEIRO?', 9)

PLANOS = [(0.0, p_atrasado), (A(1, 'inclusive'), p_despertador),
          (A(2), p_costume), (A(2, 'e'), p_apagada),
          (A(3), p_mapa),
          (A(4), p_paga), (A(4, 'e'), p_pao),
          (A(5), p_marca),
          (A(6), p_olha),
          (A(7), p_dorme),
          (A(8), p_chegam), (A(8, 'a'), p_cade),
          (A(9), p_japensou), (A(9, 'Me'), p_conta)]
SCENES = montar(PLANOS)

def CAPA(c):
    raios(c, .5, 0x8a1f5a, 0xff6fb5, 360, 800)
    fone(c, 480, 820, 1.35, 10)
    guy(c, 190, 1180, .95, .4, mouth='o', eye=1.5, brow=1.0, hl=(-120, -300), hr=(110, -300))
    letreiro(c, 'UM DIA SEM', 360, 200, 1.0, 120, BRANCO)
    letreiro(c, 'CELULAR?', 360, 350, 1.0, 140)

def SONS():
    return [('baque', 1.0), ('pop', W_(1, 'celulares')), (330, W_(1, 'despertador')), ('pop', W_(2, 'costume')), ('baque', W_(2, 'apagada')),
            (660, W_(3, 'perguntar')), ('pop', W_(3, 'rua')), ('baque', W_(4, 'parariam')), ('pop', W_(4, 'pão')), (523, W_(5, 'combinar')),
            (784, W_(6, 'olhar')), (392, W_(7, 'dormiria')), ('pop', W_(8, 'voltasse')), (880, W_(8, 'centenas')), ('pop', W_(8, 'mensagens')), ('baque', W_(8, 'cadê')), ('pop', W_(9, 'tela')), (660, W_(9, 'conta'))] + final()
