SAIDA = 'e-se-o-oxigenio-sumisse_v01.mp4'

def bochechas(c, x, y, s):
    """bochechas cheias de ar sobre o boneco em pé em (x, y)"""
    for d in (-1, 1):
        cx, cy = x+d*46*s, y-296*s
        c.drawCircle(cx, cy, 25*s, P(0xf6c3ae)); c.drawCircle(cx, cy, 25*s, P(INK, stroke=4*s))

def relogio5(c, n, k):
    selo(c, f'00:0{n}', 360, 170, k, 0x171e4a, 0xff5a3d, 100)

def estrelinha(c, x, y, r, cor=AMARELO):
    pts = [(x+math.cos(i*TAU/16)*(r if i % 2 == 0 else r*.45), y+math.sin(i*TAU/16)*(r if i % 2 == 0 else r*.45)) for i in range(16)]
    forma(c, pts, cor, 5)

def chama(c, x, y, s, t):
    if s <= .03: return
    glow(c, x, y-20*s, 80*s, 0xffa12e, .8)
    h = 1+.12*math.sin(t*17+x)
    for w, a, cor in ((22, 56, 0xff7a1f), (12, 34, 0xffe14d)):
        p = skia.Path(); p.moveTo(x, y-a*s*h); p.quadTo(x+w*s*1.4, y-10*s, x, y); p.quadTo(x-w*s*1.4, y-10*s, x, y-a*s*h)
        c.drawPath(p, P(cor))
    p = skia.Path(); p.moveTo(x, y-56*s*h); p.quadTo(x+31*s, y-10*s, x, y); p.quadTo(x-31*s, y-10*s, x, y-56*s*h); c.drawPath(p, P(INK, stroke=4))

def fumaca(c, x, y, u):
    if u <= 0: return
    for i in range(4):
        k = (u*.8+i*.25) % 1
        c.drawCircle(x+math.sin(k*7+i)*14, y-30-k*120, 10+k*18, P(0xd8dbe8, .7*(1-k)))

def cozinha(c, t):
    vgrad(c, -60, H+60, [0xffe4b8, 0xffd08a], -60, W+120)
    for x in range(-40, W+40, 80): c.drawLine(x, -60, x, 940, P(0xf2c07a, stroke=6))
    rect(c, -60, 940, W+120, H, P(0x9c5f34)); c.drawLine(-60, 940, W+60, 940, P(INK, stroke=7))

def bolo_e_fogao(c, t, vela, fogo, u_apaga=0.0):
    caixa(c, 60, 850, 260, 24, 0xb9773f, 8, 6); c.drawLine(90, 874, 90, 1040, P(INK, stroke=18)); c.drawLine(290, 874, 290, 1040, P(INK, stroke=18))
    caixa(c, 100, 760, 180, 90, 0xff8fb8, 20, 7); caixa(c, 100, 752, 180, 30, 0xffffff, 14, 6)
    caixa(c, 180, 690, 18, 62, 0x3d8bff, 4, 4); chama(c, 189, 690, vela, t); fumaca(c, 189, 690, u_apaga if vela < .1 else 0)
    caixa(c, 420, 760, 240, 280, 0xdfe6f2, 18, 8); caixa(c, 455, 850, 170, 130, 0x2a2e45, 12, 6); rect(c, 405, 748, 270, 24, P(0x8a93b8), 8)
    for x in (490, 590): chama(c, x, 748, fogo, t); fumaca(c, x, 748, u_apaga-.2 if fogo < .1 else 0)

def s1(c, t, u, d):
    so = Q(1, 'prender')
    with cam(c, 1.0+.09*ease(u/d), 360, 850):
        ceu_dia(c, t)
        rect(c, -60, 940, W+120, H, P(0x8ed16a)); c.drawLine(-60, 940, W+60, 940, P(INK, stroke=7))
        arvore(c, 610, 945, 1.2, .04*math.sin(t*2))
        for i in range(14):                      # o ar indo embora
            k = (u*.55+i/14) % 1
            c.drawCircle(60+(i*97) % 600, 900-k*640, 16, P(0xffffff, .7*(1-k), stroke=6))
        preso = u > so-.2
        guy(c, 320, 1055, .85, t, mouth='flat' if preso else 'o', eye=1.35, brow=1.0 if preso else .4)
        if preso: bochechas(c, 320, 1055, .85)
    letreiro(c, 'E SE O OXIGÊNIO', 360, 140, u+.2, 80, 0xffffff)
    letreiro(c, 'SUMISSE?', 360, 255, u-Q(1, 'sumisse')+.2, 120)
    selo(c, '5 SEGUNDOS', 360, 390, u-Q(1, 'cinco')+.1, 0xe2493f, 0xffffff, 62)

def s2(c, t, u, d):
    ag = Q(2, 'aguenta')
    with cam(c, 1.0+.06*ease(u/d), 360, 800):
        noite(c, t)
        cx, cy = 360, 560
        c.drawCircle(cx, cy, 160, P(0xf4f7ff)); c.drawCircle(cx, cy, 160, P(INK, stroke=10)); caixa(c, cx-28, cy-198, 56, 34, 0xaeb6c8, 8, 7)
        for i in range(12):
            g = i*TAU/12; c.drawLine(cx+math.cos(g)*132, cy+math.sin(g)*132, cx+math.cos(g)*146, cy+math.sin(g)*146, P(INK, stroke=7))
        seg = clamp((u-1.0)/max(1.0, ag-.6), 0, 1)*5
        g = -math.pi/2+seg/12*TAU
        c.drawLine(cx, cy, cx+math.cos(g)*118, cy+math.sin(g)*118, P(0xff5a3d, stroke=14)); c.drawCircle(cx, cy, 14, P(INK))
        guy(c, 360, 1060, .66, t, mouth='happy' if u > ag else 'flat', hl=(-135, -270), hr=(135, -270))
        if u <= ag: bochechas(c, 360, 1060, .66)
    letreiro(c, 'RESPIRAR É', 360, 150, u-.1, 90, 0xffffff)
    letreiro(c, 'O DE MENOS', 360, 265, u-Q(2, 'menor')+.2, 96, 0x52e07a)

def s3(c, t, u, d):
    some = Q(3, 'some'); cai = Q(3, 'cai')
    k = ease((u-some)/.8)
    with cam(c, 1.0+.05*ease(u/d), 360, 700, math.sin(u*60)*8*math.exp(-max(0, u-cai)*5)*(u > cai), 0):
        noite(c, t)
        caixa(c, 90, 520, 540, 170, 0x8fd8ff, 30, 9)
        x = 90+540*.79
        rect(c, x, 525+k*260, 540*.21-6, 160, P(0xff5a3d, 1-.6*k), 22); rect(c, x, 525+k*260, 540*.21-6, 160, P(INK, 1-k*.5, stroke=7), 22)
        if k > 0: rect(c, x, 525, 540*.21-6, 160, P(0x171e4a, k), 22)
        text(c, 'RESTO DO AR', 300, 625, 46, 0xffffff, INK, 8); text(c, '21%', x+55, 625+k*260, 50, 0xffffff, INK, 8)
        guy(c, 360, 1060, .62, t, mouth='o' if u > some else 'smile', eye=1.3 if u > some else 1.0, look=(0, -1), hr=(130, -330))
    letreiro(c, 'O OXIGÊNIO É', 360, 150, u-.1, 84, 0xffffff)
    letreiro(c, '1/5 DO AR', 360, 265, u-Q(3, 'quinto')+.3, 100)
    selo(c, 'A PRESSÃO CAI', 360, 390, u-cai+.3, 0xe2493f, 0xffffff, 58)

def s4(c, t, u, d):
    est = Q(4, 'estala'); mont = Q(4, 'montanha')
    with cam(c, 1.0+.1*ease(u/d), 360, 800, math.sin(u*70)*10*math.exp(-max(0, u-est)*6)*(u > est), 0):
        ceu_dia(c, t)
        k = back(clamp((u-mont+.6)/.8))
        base = 940
        forma(c, [(-40, base), (240, base-520*k), (330, base-430*k), (450, base-600*k), (780, base)], 0x6f7fb0, 7)
        forma(c, [(400, base-500*k), (450, base-600*k), (515, base-485*k), (470, base-505*k), (445, base-470*k)], 0xffffff, 5)
        rect(c, -60, 940, W+120, H, P(0x8ed16a)); c.drawLine(-60, 940, W+60, 940, P(INK, stroke=7))
        guy(c, 360, 1070, .95, t, mouth='o' if u > est else 'smile', eye=1.35 if u > est else 1.0, brow=1.0 if u > est else 0,
            hl=(-85, -318) if u > est else None, hr=(85, -318) if u > est else None)
        if u > est:
            for x in (225, 495):
                q = 1+.15*math.sin(u*20)
                estrelinha(c, x, 735, 48*q*pop((u-est)/.25))
    relogio5(c, 1, u-.05)
    if u > est: letreiro(c, 'PLEC!', 360, 300, u-est, 120, 0xff5a3d)

def s5(c, t, u, d):
    fogo = Q(5, 'fogo'); apaga = Q(5, 'apaga')+.1
    with cam(c, 1.0+.07*ease(u/d), 360, 820):
        cozinha(c, t)
        vela = 1-clamp((u-apaga)/.25); fg = 1-clamp((u-apaga-.15)/.25)
        bolo_e_fogao(c, t, vela, fg, u-apaga)
        guy(c, 355, 1090, .6, t, mouth='o' if u > apaga else 'happy', eye=1.3 if u > apaga else 1.0)
    relogio5(c, 2, u-.05)
    letreiro(c, 'TODO FOGO', 360, 300, u-fogo+.2, 90, 0xffffff)
    letreiro(c, 'APAGA', 360, 410, u-apaga+.1, 130, 0x3d8bff)

def s6(c, t, u, d):
    morre = Q(6, 'morrem'); comb = Q(6, 'combustível')
    anda = min(u, morre)
    with cam(c, 1.0+.06*ease(u/d), 360, 850):
        cidade(c, t)
        for x0, v, y, s, cor in ((150, 90, 1045, 1.0, 0x3d8bff), (590, -80, 1085, .95, 0xe2493f), (330, 55, 970, .7, 0x52c95a)):
            x = x0+v*anda                  # anda em linha, sem voltar ao começo
            carro(c, x, y, s if v > 0 else s, cor)
            if u > morre: fumaca(c, x-70, y-30, u-morre)
        guy(c, 620, 1000, .5, t, mouth='o' if u > morre else 'smile', look=(-1, 0))
    relogio5(c, 3, u-.05)
    letreiro(c, 'OS MOTORES', 360, 300, u-Q(6, 'motores')+.2, 90, 0xffffff)
    letreiro(c, 'MORREM', 360, 410, u-morre+.1, 110, 0xff5a3d)
    selo(c, 'SEM OXIGÊNIO, NÃO QUEIMA', 360, 520, u-comb+.3, tam=42)

def s7(c, t, u, d):
    plan = Q(7, 'planando'); rel = Q(7, 'religar')
    with cam(c, 1.0+.05*ease(u/d), 360, 700):
        ceu_dia(c, t)
        for i in range(6): nuvem(c, (i*190-u*60) % (W+260)-130, 860+(i % 2)*90, 1.5)
        y = 640+math.sin(t*1.8)*18+u*8
        aviao(c, 360, y, 1.45)
        for i in (-1, 1): c.drawCircle(360+i*40, y+90, 6, P(0x8a93b8))
    relogio5(c, 4, u-.05)
    letreiro(c, 'OS AVIÕES', 360, 300, u-.2, 90, 0xffffff)
    letreiro(c, 'FICAM PLANANDO', 360, 410, u-plan+.1, 82)
    selo(c, 'PILOTOS RELIGANDO...', 360, 1000, u-rel+.3, tam=46)

def s8(c, t, u, d):
    volta = Q(8, 'volta'); nao = Q(8, 'não')
    with cam(c, 1.0+.07*ease(u/d), 360, 820):
        cozinha(c, t)
        bolo_e_fogao(c, t, 0, 0, u+1)
        if u > volta-.3:
            r = random.Random(4)
            for i in range(24):
                x0, y = r.uniform(-200, W), r.uniform(200, 900)
                x = x0+(u-volta+.3)*260
                quad(c, (x, y), (x+40, y-18), (x+80, y), P(0xffffff, .8*(1-clamp((u-volta-.8)/1.0)), stroke=7))
        guy(c, 355, 1090, .6, t, mouth='flat' if u > nao else 'happy', brow=.6 if u > nao else 0, hr=(140, -215))
        c.drawLine(437, 960, 470, 925, P(INK, stroke=14)); c.drawLine(437, 960, 470, 925, P(0xe2c389, stroke=7)); c.drawCircle(472, 923, 9, P(0xe2493f))
    letreiro(c, 'O AR VOLTA', 360, 170, u-volta+.3, 100, 0x52e07a)
    letreiro(c, 'MAS NADA ACENDE', 360, 290, u-nao+.2, 76, 0xffffff)
    letreiro(c, 'SOZINHO', 360, 390, u-Q(8, 'sozinho')+.2, 100, 0xff5a3d)

def alga(c, x, base, h, t, fase, cor):
    p = skia.Path(); p.moveTo(x, base)
    for i in range(1, 6):
        p.quadTo(x+math.sin(t*2+fase+i)*42, base-h*(i-.5)/5, x+math.sin(t*2+fase+i*.7)*14, base-h*i/5)
    c.drawPath(p, P(INK, stroke=34)); c.drawPath(p, P(cor, stroke=22))

def s9(c, t, u, d):
    quem = Q(9, 'quem'); algas = Q(9, 'algas')
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        vgrad(c, -60, H+60, [0x35c0e8, 0x1676b8, 0x0a2f62], -60, W+120)
        glow(c, 360, -40, 620, 0xbfefff, .5)
        rect(c, -60, 1040, W+120, H, P(0xd9b878)); c.drawLine(-60, 1040, W+60, 1040, P(INK, stroke=7))
        for i, (x, h, cor) in enumerate(((50, 420, 0x2f9e54), (130, 300, 0x52c95a), (560, 360, 0x52c95a), (650, 470, 0x2f9e54), (330, 210, 0x3fb65a), (450, 260, 0x2f9e54))):
            alga(c, x, 1050, h, t, i, cor)
        r = random.Random(7)
        for i in range(34):
            x, y, v = r.uniform(20, 700), r.uniform(0, 1000), r.uniform(60, 160)
            yy = (y-v*u) % 1000
            c.drawCircle(x+math.sin(t*3+i)*10, yy, r.uniform(6, 18), P(0xe8fbff, .85, stroke=4))
        for i, (y, cor, dr) in enumerate(((560, 0xff9d3d, 1), (700, 0xffd83d, -1))):
            peixe(c, (i*330+dr*80*u) % (W+240)-120, y, .8, cor, dr, t)
    if u < quem-.1:
        letreiro(c, 'CALMA!', 360, 170, u, 130, 0x52e07a)
        letreiro(c, 'ISSO NÃO VAI ACONTECER', 360, 290, u-.5, 56, 0xffffff)
    else:
        letreiro(c, 'QUEM FAZ O OXIGÊNIO?', 360, 170, u-quem, 62, 0xffffff)
        letreiro(c, 'AS ALGAS!', 360, 290, u-algas+.2, 130, 0x52e07a)

def s10(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        praia(c, t)
        guy(c, 385, 1055, .72, t, mouth='happy', hl=(-135, -190), hr=(95, -285+math.sin(t*7)*14))
    pergunta(c, t, u, ['O QUE VOCÊ', 'ESTARIA FAZENDO?'], Q(10, 'segue'), 520)

SCENES = [(0.0, s1)] + [(L(n)-.1, f) for n, f in enumerate((s2, s3, s4, s5, s6, s7, s8, s9, s10), start=2)]

def SONS():
    return [('baque', W_(1, 'sumisse')), ('pop', W_(1, 'cinco')), ('tique', W_(2, 'cinco')), ('pop', W_(2, 'aguenta')),
            ('pop', W_(3, 'some')), ('baque', W_(3, 'cai')), ('tique', T['shots'][3]['start']), ('baque', W_(4, 'estala')),
            ('tique', T['shots'][4]['start']), (390, W_(5, 'apaga')+.1), ('tique', T['shots'][5]['start']), ('baque', W_(6, 'morrem')),
            ('tique', T['shots'][6]['start']), (520, W_(7, 'planando')), (784, W_(8, 'volta')), ('pop', W_(8, 'sozinho')),
            (660, W_(9, 'Calma')), (880, W_(9, 'algas'))] + final()

def titulos(c, a, b, tag):
    letreiro(c, a, 360, 240, 1.0, 110, 0xffffff)
    letreiro(c, b, 360, 370, 1.0, 140)
    letreiro(c, tag, 360, 1010, 1.0, 92, 0xff5a3d)

def CAPA(c):
    ceu_dia(c, .5)
    rect(c, -60, 900, W+120, H, P(0x8ed16a)); c.drawLine(-60, 900, W+60, 900, P(INK, stroke=7))
    guy(c, 360, 900, 1.15, .4, mouth='flat', eye=1.45, brow=1.0, hl=(-80, -250), hr=(80, -250), sweat=True)
    bochechas(c, 360, 900, 1.15)
    titulos(c, 'SEM', 'OXIGÊNIO?', '5 SEGUNDOS')
