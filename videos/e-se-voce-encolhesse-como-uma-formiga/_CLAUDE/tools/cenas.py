carrega(AQUI/'kit.py')
SAIDA = 'e-se-voce-encolhesse-como-uma-formiga_v01.mp4'

def mesa_close(c, t):
    """visto de perto: toalha xadrez enorme"""
    vgrad(c, -60, H+60, [0xbfe8d8, 0xe8fbe8], -60, W+120)
    caixa(c, -40, 330, 260, 620, 0xd9e4f5, 60, 10); caixa(c, 560, 420, 300, 540, 0xffb52e, 40, 10)
    chao(c, 930, 0xe2493f)
    for x in range(-60, 780, 120): rect(c, x, 934, 56, 400, P(0xffffff, .55))
    for y in (980, 1100, 1220): rect(c, -60, y, W+120, 46, P(0xffffff, .4))

def migalha(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    forma(c, [(-190, 0), (-210, -120), (-130, -230), (-20, -270), (110, -240), (200, -140), (180, 0)], 0xe8b45a, 9)
    forma(c, [(-150, -20), (-165, -110), (-100, -190), (0, -215), (100, -185), (150, -100), (135, -20)], 0xffe0a0, 5)
    for dx, dy, r in ((-90, -90, 16), (30, -140, 22), (70, -60, 12), (-30, -40, 14)): oval(c, dx, dy, r, r*.8, P(0xe8b45a))
    c.restore()

def gota(c, x, y, r, t):
    w = math.sin(t*4)*.03
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x-r*(1+w), y-r*1.55*(1-w), x+r*(1+w), y+10))
    c.drawPath(p, P(0x52c4ff, .6)); c.drawPath(p, P(INK, stroke=8)); c.drawPath(p, P(0xffffff, .7, stroke=4))
    quad(c, (x-r*.62, y-r*.9), (x-r*.5, y-r*1.3), (x-r*.1, y-r*1.36), P(0xffffff, .9, stroke=16))

def formiga(c, x, y, s, t, d=1, anda=True, cor=0x7a3a22):
    c.save(); c.translate(x, y); c.scale(s*d, s)
    for i, dx in enumerate((-40, 0, 40)):
        for lado in (-1, 1):
            k = math.sin(t*14+i*2+lado)*22 if anda else 0
            for p_ in (P(INK, stroke=18), P(cor, stroke=9)):
                c.drawLine(dx*.6, -70, dx+lado*14+k*.4, -100, p_); c.drawLine(dx+lado*14+k*.4, -100, dx+lado*30+k, -4, p_)
    for cx, rx, ry in ((-95, 70, 52), (0, 44, 34), (80, 52, 46)):
        oval(c, cx, -80, rx, ry, P(cor)); oval(c, cx, -80, rx, ry, P(INK, stroke=7))
    for dx in (78, 108):
        c.drawCircle(dx, -92, 14, P(0xffffff)); c.drawCircle(dx, -92, 14, P(INK, stroke=4)); c.drawCircle(dx+4, -90, 6, P(INK))
    for dx in (80, 110): quad(c, (dx, -122), (dx+10, -180), (dx+46, -176+math.sin(t*6+dx)*12), P(INK, stroke=9))
    quad(c, (92, -62), (108, -50), (126, -66), P(INK, stroke=6))
    c.restore()

def aspirador(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for p_ in (P(INK, stroke=44), P(0x8a93b8, stroke=28)): quad(c, (90, -240), (220, -600), (330, -900), p_)
    caixa(c, -60, -300, 290, 250, 0x8a3fd0, 110, 10)
    forma(c, [(-250, 0), (-230, -90), (60, -120), (90, 0)], 0x5a2f90, 10); rect(c, -240, -18, 320, 18, P(0x141018))
    for dx in (60, 190): c.drawCircle(dx, -34, 46, P(INK)); c.drawCircle(dx, -34, 18, P(0xaeb6c8))
    for dx in (30, 130):
        c.drawCircle(dx, -210, 32, P(0xffffff)); c.drawCircle(dx, -210, 32, P(INK, stroke=6)); c.drawCircle(dx-10, -206, 14, P(INK))
    c.drawLine(2, -262, 64, -238, P(INK, stroke=12)); c.drawLine(158, -262, 98, -238, P(INK, stroke=12))
    c.restore()

def vento_suga(c, t, x, y):
    for i in range(16):
        r = random.Random(i); k = (t*1.6+r.random()) % 1
        a = r.uniform(-.9, .5)
        x0, y0 = x-math.cos(a)*520*(1-k), y+math.sin(a)*380*(1-k)
        c.drawLine(x0, y0, x0+math.cos(a)*60, y0-math.sin(a)*44, P(0xffffff, .8*k, stroke=9))

def gato(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    cor = 0xff9d3d
    for p_ in (P(INK, stroke=62), P(cor, stroke=46)): quad(c, (150, -80), (300, -120+math.sin(t*3)*40), (260, -280+math.sin(t*3)*30), p_)
    oval(c, 0, -170, 180, 170, P(cor)); oval(c, 0, -170, 180, 170, P(INK, stroke=10))
    oval(c, 0, -110, 96, 100, P(0xffe0b8))
    cx, cy = 0, -420
    for lado in (-1, 1): forma(c, [(cx+lado*150, cy-40), (cx+lado*160, cy-220), (cx+lado*40, cy-130)], cor, 10); forma(c, [(cx+lado*136, cy-70), (cx+lado*142, cy-170), (cx+lado*72, cy-116)], 0xffb0a0, 4)
    c.drawCircle(cx, cy, 160, P(cor)); c.drawCircle(cx, cy, 160, P(INK, stroke=10))
    for lado in (-1, 1):
        oval(c, cx+lado*66, cy-24, 46, 56, P(0xd8ff5a)); oval(c, cx+lado*66, cy-24, 46, 56, P(INK, stroke=8)); oval(c, cx+lado*66+math.sin(t*1.5)*10, cy-24, 14, 44, P(INK))
        for k in (-1, 0, 1): c.drawLine(cx+lado*60, cy+56+k*14, cx+lado*230, cy+40+k*46, P(INK, stroke=6))
        for dy in (-130, -100): c.drawLine(cx+lado*30, cy+dy, cx+lado*16, cy+dy-30, P(0xc96a1f, stroke=14))
    forma(c, [(-24, cy+34), (24, cy+34), (0, cy+58)], 0xff7a9a, 6)
    quad(c, (-40, cy+84), (-10, cy+100), (0, cy+60), P(INK, stroke=7)); quad(c, (0, cy+60), (10, cy+100), (40, cy+84), P(INK, stroke=7))
    for dx in (-90, 90): oval(c, dx, -12, 62, 34, P(cor)); oval(c, dx, -12, 62, 34, P(INK, stroke=8))
    c.restore()

def tampinha(c, x, y):
    forma(c, [(x-230, y), (x-270, y-300), (x+270, y-300), (x+230, y)], 0xe2493f, 12)
    for i in range(12):
        px = x-250+i*45; c.drawLine(px, y-290, px+12-i*2, y-12, P(0xa82f2a, stroke=10))
    oval(c, x, y-300, 270, 62, P(0x7a1f1f)); oval(c, x, y-300, 270, 62, P(INK, stroke=10))

def p_espirro(c, t, u, d):
    some = ease((u-1.3)/.7)
    with cam(c, 1.0+.1*ease(u/d), 360, 850, math.sin(u*50)*16*math.exp(-abs(u-1.2)*7)):
        cozinha(c, t)
        s = mix(1.15, .14, some)
        boca = 'o' if u < 1.4 else 'happy' if u < 1.6 else 'o'
        guy(c, 360, 1090, s, t, mouth=boca, eye=.4 if .8 < u < 1.3 else 1.3, brow=-.5 if u < 1.3 else .8, hr=(20, -260) if .8 < u < 1.3 else None, sombra=some < .5)
        if 1.1 < u < 1.7: text(c, 'ATCHIM!', 360, 640, 110, AMARELO, INK, 14, clamp((1.7-u)/.2))
        if some > .9:
            for i in range(3): c.drawCircle(360, 1070, 30+((t*1.4+i/3) % 1)*110, P(0xe2493f, 1-((t*1.4+i/3) % 1), stroke=10))
    letreiro(c, 'O ZÉ ENCOLHEU?!', 360, 210, u+.15, 92, BRANCO)
    selo(c, 'TAMANHO DE FORMIGA', 360, 340, u-Q(1, 'tamanho')+.2, tam=48)

def p_deserto(c, t, u, d):
    with cam(c, 1.5-.5*ease(u/(d*.8)), 360, 950):
        mesa_close(c, t)
        x = mix(120, 360, ease(u/d))
        guy(c, x, 1080, .38, t, mouth='o', eye=1.4, walk=True, fl=(-36+passo(u*11)[0], passo(u*11)[1]), fr=(36+passo(u*11+math.pi)[0], passo(u*11+math.pi)[1]))
    letreiro(c, 'UM DESERTO', 360, 220, u-Q(2, 'deserto')+.3, 110, BRANCO)
    selo(c, 'ISSO É SÓ A MESA', 360, 350, u-.4, tam=48)

def p_migalha(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        mesa_close(c, t)
        k = pop(u/.4)
        migalha(c, 430, 1040, 1.3*k)
        guy(c, 140, 1085, .62, t, mouth='happy', hr=(150, -300+math.sin(t*9)*20), hl=(-120, -300-math.sin(t*9)*20))
    letreiro(c, 'UMA MIGALHA', 360, 220, u-Q(2, 'migalha')+.2, 100)
    selo(c, 'COMIDA PRA VÁRIOS DIAS', 360, 350, u-Q(2, 'refeição')+.2, tam=44)

def p_gota(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        mesa_close(c, t)
        gota(c, 480, 1070, 210, t)
        chega = ease(u/1.1)
        guy(c, mix(-80, 170, chega), 1085, .66, t, mouth='happy' if u > 1.2 else 'o', walk=chega < 1, hr=(140, -250) if u > 1.3 else None, sweat=u < 1.3)
    letreiro(c, 'ÁGUA!', 360, 230, u-Q(3, 'gota')+.3, 150, AZUL_C)

def p_gruda(c, t, u, d):
    puxa = math.sin(t*9)*18
    with cam(c, 1.15+.1*ease(u/d), 420, 850, math.sin(t*34)*4):
        mesa_close(c, t)
        gota(c, 470, 1070, 230, t)
        guy(c, 350+puxa, 1010, .62, t, mouth='grit', eye=1.3, brow=.8, hl=(-190, -240), hr=(100, -300+puxa*3), sombra=False, lean=-20)
        c.save(); p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(240, 713, 700, 1080)); c.drawPath(p, P(0x52c4ff, .28)); c.restore()
    letreiro(c, 'CUIDADO!', 360, 210, u, 120, VERMELHO)
    selo(c, 'A ÁGUA GRUDA', 360, 340, u-Q(3, 'gruda')+.2, tam=54)

def p_queda(c, t, u, d):
    cai = ease((u-.3)/max(.6, Q(4, 'sai')-.4))
    pousou = cai >= 1
    with cam(c, 1.05, 360, 700):
        cozinha(c, t)
        caixa(c, -60, 420, 300, 40, 0x8a5a3c, 8, 9); caixa(c, 180, 460, 30, 500, 0x8a5a3c, 6, 8)
        if u < .3: guy(c, 190, 420, .45, t, mouth='o', eye=1.3, lean=40)
        elif not pousou:
            y = mix(420, 1050, cai)
            voa(c, 250+cai*150+math.sin(t*4)*30, y-60, .5, t, math.sin(t*3)*25, mouth='o', eye=1.4)
            for dx in (-60, 0, 60): c.drawLine(250+cai*150+dx, y-200, 250+cai*150+dx, y-260, P(0xffffff, .8, stroke=8))
        else:
            v = max(0, u-Q(4, 'sai'))
            x = min(540, 400+v*90)
            guy(c, x, 1085, .55, t, mouth='happy', walk=True, fl=(-36+passo(t*11)[0], passo(t*11)[1]), fr=(36+passo(t*11+math.pi)[0], passo(t*11+math.pi)[1]))
    if not pousou: letreiro(c, 'CAIU DA MESA!', 360, 220, u-.2, 100, VERMELHO)
    else: letreiro(c, 'NEM SE MACHUCOU', 360, 220, u-Q(4, 'sai')+.2, 84, VERDE_T)
    selo(c, 'CORPO LEVE CAI DEVAGAR', 360, 350, u-Q(4, 'leve')+.3, tam=42)

def p_frio(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 900, math.sin(t*46)*6):
        raios(c, t, 0x1d4f9a, 0x9fdcff, 360, 900)
        chao(c, 1000, 0xeaf6ff)
        guy(c, 360, 1085, 1.0, t, mouth='grit', eye=1.2, brow=.7, hl=(52, -250), hr=(-52, -240))
        r = random.Random(3)
        for i in range(36):
            x, y = r.uniform(0, W), (r.uniform(0, H)+u*r.uniform(80, 200)) % H
            for a in range(3):
                an = a*math.pi/3+t
                c.drawLine(x-math.cos(an)*10, y-math.sin(an)*10, x+math.cos(an)*10, y+math.sin(an)*10, P(0xffffff, stroke=3))
    letreiro(c, 'QUE FRIO!', 360, 220, u-Q(5, 'frio')+.3, 130, BRANCO)
    selo(c, 'CORPO PEQUENO ESFRIA RÁPIDO', 360, 350, u-Q(5, 'calor')+.2, tam=34)

def p_come(c, t, u, d):
    morde = abs(math.sin(t*10))
    with cam(c, 1.1+.1*ease(u/d), 360, 850):
        mesa_close(c, t)
        migalha(c, 470, 1050, 1.1-.25*ease(u/d))
        guy(c, 190, 1085, .8, t, mouth='happy' if morde > .5 else 'o', hr=(110, -290+morde*30), hl=(-40, -260))
    letreiro(c, 'COMER SEM PARAR', 360, 220, u-Q(5, 'comer')+.3, 82)

def p_fila(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        mesa_close(c, t)
        for i in range(4):
            x = -220+((u*120+i*270) % 1080)
            formiga(c, x, 1090+(i % 2)*30, .85, t+i)
        guy(c, 560, 940, .55, t, mouth='o', eye=1.45, brow=1.0, look=(-1, 1), sombra=False)
    letreiro(c, 'FORMIGAS!', 360, 230, u-Q(6, 'formigas')+.2, 130, VERMELHO)

def p_cheiro(c, t, u, d):
    with cam(c, 1.15, 360, 850):
        mesa_close(c, t)
        for i in range(22):
            x = i*40-60; y = 1070+math.sin(i*.7)*26
            a = .5+.5*math.sin(t*5-i*.6)
            glow(c, x, y, 34, 0xc08bff, a); c.drawCircle(x, y, 9, P(ROXO, .4+.6*a))
        formiga(c, mix(80, 520, ease(u/d)), 1060, 1.35, t)
    letreiro(c, 'SEGUEM O CHEIRO', 360, 220, u-Q(6, 'cheiro')+.4, 84, BRANCO)
    selo(c, 'UMA TRILHA INVISÍVEL', 360, 350, u-Q(6, 'deixam')+.3, tam=46)

def p_aspira(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850, math.sin(t*48)*7*ease(u/1.0)):
        cozinha(c, t)
        x = mix(1150, 470, ease(u/(d*.9)))
        aspirador(c, x, 1100, 1.25, t)
        vento_suga(c, t, x-280, 1080)
        guy(c, mix(300, 120, ease(u/d)), 1090, .34, t, mouth='o', eye=1.5, sweat=True, lean=-10, walk=True, fl=(-36+passo(t*13, 66, 46)[0], passo(t*13, 66, 46)[1]), fr=(36+passo(t*13+math.pi, 66, 46)[0], passo(t*13+math.pi, 66, 46)[1]), flip=True)
    letreiro(c, 'O ASPIRADOR!', 360, 210, u-Q(7, 'aspirador')+.3, 100, VERMELHO)

def p_furacao(c, t, u, d):
    with cam(c, 1.2, 360, 850, math.sin(t*55)*11, math.cos(t*47)*9):
        cozinha(c, t)
        aspirador(c, 640, 1110, 1.6, t)
        for i in range(14):
            a = t*9+i*TAU/14; rr = 260*(1-((t*.9+i/14) % 1))+20
            c.drawCircle(250+math.cos(a)*rr, 940+math.sin(a)*rr*.6, 13, P((0xe8b45a, 0x8a93b8, 0xffffff)[i % 3]))
        voa(c, 170+math.sin(t*6)*24, 900, .42, t, t*200, mouth='o', eye=1.5)
    letreiro(c, 'UM FURACÃO', 360, 220, u-.1, 112, BRANCO)
    selo(c, 'COM RODINHAS', 360, 350, u-Q(7, 'rodinhas')+.2, tam=54)

def p_tampinha(c, t, u, d):
    pula = ease(u/.8)
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        mesa_close(c, t)
        oval(c, 360, 800, 270, 62, P(0x7a1f1f))
        if pula < 1: voa(c, mix(60, 360, pula), 760-math.sin(pula*math.pi)*220, .5, t, pula*360, mouth='o')
        else: guy(c, 360, 880, .66, t, mouth='smile', hr=(130, -320+math.sin(t*10)*20), sombra=False)
        tampinha(c, 360, 1100)
    letreiro(c, 'ESCONDERIJO!', 360, 220, u-Q(8, 'esconde')+.2, 100, VERDE_T)
    selo(c, 'UMA TAMPINHA VIRA SALA', 360, 350, u-Q(8, 'sala')+.3, tam=42)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 760):
        sala(c, t, True, sofa=False, deco=False)
        sobe = ease(u/.9)
        gato(c, 440, 1200+(1-sobe)*600, 1.4, t)
        guy(c, 110, 1100, .34, t, mouth='o', eye=1.5, brow=1.0, look=(1, -1), sweat=True)
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
    selo(c, 'SEU GATO, UM MONSTRO', 360, 330, u-Q(9, 'monstro')+.2, tam=44)

def p_conta(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        mesa_close(c, t)
        tampinha(c, 560, 1100)
        formiga(c, 160, 1090, .8, t)
        guy(c, 360, 1085-abs(math.sin(u*5))*30, .95, t, mouth='happy', hr=(120, -320+math.sin(t*9)*22), hl=(-130, -190))
    fim_perguntas(c, t, u, 'ONDE VOCÊ', 'SE ESCONDERIA?', 9)

PLANOS = [(0.0, p_espirro),
          (A(2), p_deserto), (A(2, 'e'), p_migalha),
          (A(3), p_gota), (A(3, 'porque'), p_gruda),
          (A(4), p_queda),
          (A(5), p_frio), (A(5, 'e'), p_come),
          (A(6), p_fila), (A(6, 'que'), p_cheiro),
          (A(7), p_aspira), (A(7, 'que'), p_furacao),
          (A(8), p_tampinha),
          (A(9), p_japensou), (A(9, 'Me'), p_conta)]
SCENES = montar(PLANOS)

def CAPA(c):
    cozinha(c, .5)
    gato(c, 430, 1140, 1.25, .4)
    guy(c, 120, 1180, .5, .4, mouth='o', eye=1.5, brow=1.0, hl=(-120, -300), hr=(120, -300))
    letreiro(c, 'DO TAMANHO', 360, 190, 1.0, 110, BRANCO)
    letreiro(c, 'DE FORMIGA', 360, 330, 1.0, 110)

def SONS():
    return [('baque', 1.2), ('pop', W_(1, 'tamanho')), (440, W_(2, 'deserto')), ('pop', W_(2, 'migalha')), (660, W_(3, 'gota')), ('pop', W_(3, 'gruda')),
            (880, W_(4, 'cai')), ('baque', W_(4, 'sai')), (330, W_(5, 'frio')), ('pop', W_(5, 'comer')), ('baque', W_(6, 'formigas')), (784, W_(6, 'cheiro')),
            ('baque', W_(7, 'aspirador')), (330, W_(7, 'furacão')), ('pop', W_(8, 'esconde')), ('baque', W_(9, 'monstro')), (660, W_(9, 'conta'))] + final()
