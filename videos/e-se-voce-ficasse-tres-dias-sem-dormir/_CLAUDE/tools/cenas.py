SAIDA = 'e-se-voce-ficasse-tres-dias-sem-dormir_v01.mp4'

# ---------------------------------------------------------------- cenários
def quarto(c, t, hora=0.0, quadro=True):
    """hora: 0 = madrugada, 1 = manhã"""
    k = clamp(hora)
    vgrad(c, -60, H+60, [0x2a2560, 0x3d3278] if k < .5 else [0xffcf8a, 0xffe6bd], -60, W+120)
    for x in range(-20, W+60, 100): c.drawLine(x, -60, x, 940, P(0xffffff, .05, stroke=26))
    # janela com céu que muda
    caixa(c, 390, 430, 270, 260, 0x8fd4ff if k >= .5 else 0x0b1138, 14, 10)
    if k >= .5: sol(c, 525, 690-150*(k-.5)*2, 46, t)
    else:
        lua(c, 590, 500, 34)
        for x, y, r, f in ESTRELAS[:14]: c.drawCircle(405+x % 240, 445+y % 225, r, P(0xffffff, .4+.5*abs(math.sin(t*3+f))))
    c.drawLine(525, 430, 525, 690, P(INK, stroke=9)); c.drawLine(390, 560, 660, 560, P(INK, stroke=9))
    # cortinas
    for x, lado in ((372, 1), (678, -1)):
        forma(c, [(x-26, 405), (x+26, 405), (x+26+lado*8*math.sin(t*1.4), 720), (x-26, 720)], 0xe2493f, 6)
    c.drawLine(340, 405, 710, 405, P(INK, stroke=14))
    if quadro:
        caixa(c, 60, 430, 210, 160, 0xfff6d0, 10, 9); forma(c, [(78, 570), (140, 480), (185, 540), (215, 505), (252, 570)], 0x52c95a, 5); c.drawCircle(225, 465, 18, P(0xffd83d))
        caixa(c, 50, 690, 240, 22, 0x9c5f34, 6, 6)
        for i, (cor, h) in enumerate(((0x3d8bff, 70), (0xe2493f, 86), (0x52c95a, 62), (0xc08bff, 78))): caixa(c, 66+i*30, 690-h, 26, h, cor, 4, 5)
        caixa(c, 222, 648, 40, 42, 0xd9995a, 6, 5)
        for dx in (-14, 0, 14): quad(c, (242+dx*.4, 648), (242+dx, 624), (242+dx*1.8+math.sin(t*2)*3, 612), P(0x3fb65a, stroke=9))
    rect(c, -60, 940, W+120, H, P(0x6b3f2c)); c.drawLine(-60, 940, W+60, 940, P(INK, stroke=8))
    for y in (1010, 1100, 1200): c.drawLine(-60, y, W+60, y, P(0x4a2a1c, stroke=5))
    oval(c, 360, 1085, 300, 62, P(0x2fd0c8)); oval(c, 360, 1085, 300, 62, P(INK, stroke=7)); oval(c, 360, 1085, 220, 42, P(0xfff6d0, stroke=10))
    if k < .5: glow(c, 640, 860, 220, 0xffd98a, .35)

def cama(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    caixa(c, -170, -150, 36, 170, 0x9c5f34, 10, 7)
    caixa(c, -140, -70, 320, 66, 0xf4f7ff, 18, 7); caixa(c, -130, -100, 90, 44, 0xffffff, 20, 6)
    caixa(c, -30, -78, 214, 80, 0x3d8bff, 20, 7)
    for dx in (-130, 165): caixa(c, dx, -6, 20, 36, 0x6b3f2c, 4, 5)
    c.restore()

def relogio_parede(c, x, y, r, horas, t):
    c.drawCircle(x, y, r, P(0xffffff)); c.drawCircle(x, y, r, P(INK, stroke=10))
    for i in range(12):
        a = i*TAU/12; c.drawLine(x+math.cos(a)*r*.78, y+math.sin(a)*r*.78, x+math.cos(a)*r*.9, y+math.sin(a)*r*.9, P(INK, stroke=5))
    for giro, comp, w in ((horas/12, .5, 12), (horas % 1, .76, 7)):
        a = giro*TAU-TAU/4; c.drawLine(x, y, x+math.cos(a)*r*comp, y+math.sin(a)*r*comp, P(INK, stroke=w))
    c.drawCircle(x, y, 9, P(0xe2493f))

def cerebro(c, x, y, s, t, luz=1.0, cara=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    cor = 0xff9db4 if luz > .5 else 0x8d6f86
    bolas = ((-95, 5, 70), (-45, -55, 72), (40, -62, 76), (100, -5, 70), (62, 48, 68), (-30, 52, 76), (0, -5, 90))
    for dx, dy, r in bolas: c.drawCircle(dx, dy, r+8, P(INK))
    for dx, dy, r in bolas: c.drawCircle(dx, dy, r, P(cor))
    for a, b, d in (((-110, -20), (-80, -70), (-30, -40)), ((-10, -90), (20, -50), (70, -70)), ((60, -20), (110, -30), (130, 20)), ((-90, 40), (-40, 20), (-20, 80)), ((20, 70), (40, 30), (90, 60))):
        quad(c, a, b, d, P(0xd76b88 if luz > .5 else 0x5f4a60, stroke=9))
    if cara:
        for d in (-34, 34):
            if cara == 'sono': quad(c, (d-20, 0), (d, 16), (d+20, 0), P(INK, stroke=8))
            else:
                c.drawCircle(d, 0, 22, P(0xffffff)); c.drawCircle(d, 0, 22, P(INK, stroke=6)); c.drawCircle(d+math.sin(t*5)*6, 2, 9, P(INK))
        oval(c, 0, 44, 16, 10 if cara == 'sono' else 18, P(INK))
    c.restore()

def zzz(c, t, x, y, n=3):
    for i in range(n):
        k = (t*.55+i/n) % 1
        text(c, 'Z', x+k*80, y-k*150, 34+k*44, 0xbfefff, INK, 8, 1-k)

def palpebras(c, k):
    """fecha a tela como olhos"""
    if k <= 0: return
    for sinal, y0 in ((1, -80), (-1, H+80)):
        p = skia.Path(); borda = y0+sinal*(80+k*(H/2+40))
        p.moveTo(-60, y0); p.lineTo(W+60, y0); p.lineTo(W+60, borda-sinal*90); p.quadTo(W/2, borda+sinal*90, -60, borda-sinal*90); p.close()
        c.drawPath(p, P(0x07040c))

def fundo_mente(c, t):
    vgrad(c, -60, H+60, [0x14103f, 0x3a2a7a, 0x7a3f8a], -60, W+120)
    for x, y, r, f in ESTRELAS[:90]: c.drawCircle(x, y, r, P(0xffffff, .3+.5*abs(math.sin(t*2+f))))
    for i in range(10):
        a = i*TAU/10+t*.25
        c.drawLine(360+math.cos(a)*250, 670+math.sin(a)*250, 360+math.cos(a)*520, 670+math.sin(a)*520, P(0xb9a6ff, .16, stroke=22))

def caneca(c, x, y, t, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(3):
        k = (t*.7+i/3) % 1
        quad(c, (-18+i*18, -50-k*60), (-30+i*18, -70-k*60), (-16+i*18, -92-k*60), P(0xffffff, 1-k, stroke=7))
    c.drawCircle(36, -12, 18, P(INK, stroke=16)); c.drawCircle(36, -12, 18, P(0xe2493f, stroke=7))
    caixa(c, -34, -46, 68, 72, 0xe2493f, 12, 7)
    c.restore()

def bocejo(u): return 'o' if (u % 2.2) < 1.0 else 'flat'

def dia(c, n, u):
    selo(c, f'DIA {n}', 120, 80, u+.3, 0xe2493f, 0xffffff, 46)

def estrada(c, t, v=1.0):
    ceu_dia(c, t)
    forma(c, [(-60, 640), (150, 560), (330, 640), (540, 540), (780, 640), (780, 700), (-60, 700)], 0x63b85a, 6)
    rect(c, -60, 640, W+120, H, P(0x8ed16a))
    forma(c, [(300, 640), (420, 640), (820, H+60), (-100, H+60)], 0x4a506e, 7)
    for i in range(7):
        k = ((t*v*.9+i/7) % 1)**2
        rect(c, 360-4-10*k, 650+k*640, 8+22*k, 20+90*k, P(0xfff6d0))
    for i in range(4):
        k = ((t*v*.55+i/4) % 1)**2
        for lado in (-1, 1):
            x = 360+lado*(100+420*k); arvore(c, x, 660+k*520, .2+1.0*k)

# ---------------------------------------------------------------- planos
def p_entra(c, t, u, d):
    with cam(c, 1.25-.25*ease(u/.8), 360, 850):
        quarto(c, t, 0)
        anda = u < .9
        x = mix(-60, 360, ease(u/.9))
        guy(c, x, 1085, 1.2, t, mouth='happy', walk=anda, fl=(-36-passo(u*11)[0], passo(u*11)[1]) if anda else None,
            fr=(36+passo(u*11)[0], 0) if anda else None, hr=(150, -330+math.sin(t*12)*22))
    selo(c, 'ESSE É O ZÉ', 360, 150, u+.2, tam=72)
    letreiro(c, '3 DIAS SEM DORMIR?', 360, 280, u-Q(1, 'três')+.2, 80, 0xffffff)

def p_olhos(c, t, u, d):
    with cam(c, 2.3+.25*ease(u/d), 360, 720):
        quarto(c, t, 0)
        guy(c, 360, 1010, 1.1, t, mouth='grit', eye=1.3, brow=-.4, sombra=False, sweat=True)
    letreiro(c, 'SEM DORMIR', 360, 150, u+.3, 92, 0xffffff)
    letreiro(c, 'NEM 1 MINUTO', 360, 270, u-.2, 92)

def p_cansaco(c, t, u, d):
    can = Q(1, 'cansaço')-.1; mas = Q(1, 'Mas')
    if u < can:
        with cam(c, 1.0+.1*ease(u/can), 360, 850):
            quarto(c, t, 0)
            gole = .5+.5*math.sin(t*5)
            guy(c, 330, 1085, 1.15, t, mouth='smile' if gole < .7 else 'o', brow=.2, hr=(96, -250-gole*50))
            caneca(c, 330+1.15*96+10, 1085-1.15*(250+gole*50), t, 1.1)
        letreiro(c, 'É SÓ AGUENTAR?', 360, 170, u-.1, 86, 0xffffff)
    elif u < mas:
        v = u-can
        with cam(c, 2.3+.3*ease(v), 360, 700, math.sin(t*3)*4):
            quarto(c, t, 0, False)
            guy(c, 360, 1010, 1.1, t, mouth=bocejo(v), eye=.35+.25*abs(math.sin(t*3)), brow=-.6, sombra=False)
        palpebras(c, .08+.2*abs(math.sin(t*3)))
        letreiro(c, 'CANSAÇO...', 360, 200, v, 110, 0xbfefff)
    else:
        v = u-mas
        with cam(c, 1.0+.16*ease(v/(d-mas)), 360, 700, math.sin(v*40)*9*math.exp(-v*4)):
            fundo_mente(c, t)
            glow(c, 360, 660, 420, 0xff5a3d, .5+.3*math.sin(t*9))
            cerebro(c, 360, 660, 1.5, t, .8 if int(t*7) % 3 else .2, 'aberto')
        letreiro(c, 'O CÉREBRO', 360, 190, v+.1, 100, 0xffffff)
        letreiro(c, 'COMEÇA A FALHAR', 360, 1010, u-Q(1, 'começa')+.1, 76, 0xff5a3d)

def p_noite(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        quarto(c, t, 0, False)
        relogio_parede(c, 180, 560, 120, 1+u*.9, t)
        guy(c, 420, 1085, 1.15, t, mouth=bocejo(u), eye=.6, brow=-.3, lean=6*math.sin(t*2), hr=(30, -350) if (u % 2.2) < 1 else None)
    dia(c, 1, u)
    letreiro(c, 'MADRUGADA', 360, 200, u-.1, 100, 0xbfefff)
    letreiro(c, 'O SONO APERTA', 360, 320, u-Q(2, 'sono')+.2, 74, 0xffffff)

def p_amanhece(c, t, u, d):
    k = ease(u/(d*.45))
    with cam(c, 1.14-.14*ease(u/d), 525, 600):
        quarto(c, t, k)
        pula = ease((u-1.4)/.4)
        salto = abs(math.sin(u*6.5))*110*pula
        guy(c, 320, 1085-salto, 1.15, t, mouth='happy' if pula > .3 else 'o', eye=1.0, hl=(-150, -340), hr=(150, -340), sombra=salto < 10)
        if pula > .5:
            r = random.Random(3)
            for i in range(34):
                x, v = r.uniform(30, 690), r.uniform(180, 380)
                y = (r.uniform(0, 800)+v*u) % 800+200
                c.save(); c.translate(x, y); c.rotate(t*200+i*40); rect(c, -8, -5, 16, 10, P(r.choice((0xe2493f, 0x3d8bff, 0x52c95a, 0xffd83d)))); c.restore()
    letreiro(c, 'AMANHECEU!', 360, 190, u-Q(2, 'amanhece')+.2, 100)
    selo(c, '"JÁ VENCI!"', 360, 320, u-Q(2, 'acha')+.2, 0x1d9e5a, 0xffffff, 62)

def p_naovenceu(c, t, u, d):
    with cam(c, 1.7-.7*ease(u/.35), 360, 800, math.sin(u*45)*14*math.exp(-u*5)):
        quarto(c, t, 1)
        cai = ease(u/.5)
        guy(c, 360, 1085, 1.2, t, mouth='flat', eye=.45, brow=-.6, lean=38*cai, hl=(-20, -90), hr=(110, -95))
        for i in range(3):
            a = t*4+i*TAU/3
            text(c, '*', 390+math.cos(a)*110, 640+math.sin(a)*30, 90, AMARELO, INK, 8)
    letreiro(c, 'NÃO VENCEU', 360, 220, u+.3, 110, 0xff5a3d)

def p_atencao(c, t, u, d):
    with cam(c, 1.05+.05*math.sin(t*1.7), 360, 800):
        c.save(); c.translate(360, 800); c.rotate(math.sin(t*2.1)*5); c.translate(-360, -800)
        quarto(c, t, 1)
        for dx, a in ((-24, .18), (24, .18)):
            c.saveLayerAlpha(None, int(255*a)); guy(c, 360+math.sin(t*2.6)*90+dx, 1085, 1.15, t-.2, mouth='flat', eye=.6, sombra=False, lean=30*math.sin(t*2.6+1)); c.restore()
        guy(c, 360+math.sin(t*2.6)*90, 1085, 1.15, t, mouth='smile', eye=.6, brow=-.3, lean=30*math.sin(t*2.6+1), hl=(-160, -240+math.sin(t*3)*50), hr=(160, -240-math.sin(t*3)*50))
        # caneca escapando da mão
        k = clamp((u-1.6)/.7)
        cx, cy = mix(530, 610, k), mix(860, 1080, k*k)
        if k < 1:
            c.save(); c.translate(cx, cy); c.rotate(k*200); caixa(c, -30, -36, 60, 72, 0xe2493f, 10); c.restore()
        else:
            for i in range(7):
                a = i*TAU/7; q = 30+min(1, (u-2.3)*4)*55
                forma(c, [(610+math.cos(a)*q, 1080+math.sin(a)*q*.4), (626+math.cos(a)*q, 1070+math.sin(a)*q*.4), (612+math.cos(a)*q, 1094+math.sin(a)*q*.4)], 0xe2493f, 4)
        c.restore()
    dia(c, 1, 1)
    letreiro(c, '24 HORAS ACORDADO', 360, 190, u-.1, 74, 0xffffff)
    letreiro(c, 'ATENÇÃO LÁ EMBAIXO', 360, 300, u-Q(3, 'atenção')+.2, 70)

def p_compara(c, t, u, d):
    doses = Q(3, 'doses')
    with cam(c, 1.0+.08*ease(u/d), 360, 750):
        fundo_mente(c, t)
        for x, cor, nome in ((40, 0x2b6fd6, 'SEM DORMIR'), (380, 0x8b4bb0, 'BEBEU ÁLCOOL')):
            k = pop((u-(0 if x < 300 else .5))/.35)
            if k <= 0: continue
            c.save(); c.translate(x+150, 720); c.scale(k, k); c.translate(-x-150, -720)
            caixa(c, x, 430, 300, 560, cor, 34, 9)
            guy(c, x+150+math.sin(t*3+x)*24, 900, .72, t+x, mouth='flat', eye=.55, brow=-.4, lean=28*math.sin(t*3+x), sombra=False)
            text(c, nome, x+150, 966, 34, 0xffffff, INK, 7)
            c.restore()
        if u > doses-.2:
            for i in range(3):
                k = pop((u-doses+.2-i*.18)/.25)
                if k > 0:
                    c.save(); c.translate(440+i*90, 500); c.scale(k, k); c.rotate(math.sin(t*4+i)*8)
                    forma(c, [(-30, -44), (30, -44), (22, 34), (-22, 34)], 0xffd9a0, 7); rect(c, -20, -18, 40, 46, P(0xe8a23d)); c.restore()
        text(c, '=', 360, 740+math.sin(t*6)*8, 130, AMARELO, INK, 12)
    letreiro(c, 'PARECIDO COM', 360, 190, u+.1, 90, 0xffffff)
    letreiro(c, 'QUEM BEBEU', 360, 310, u-.3, 96)

def p_dia2(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 700):
        fundo_mente(c, t)
        cerebro(c, 360, 690+math.sin(t*2)*10, 1.45, t, 1.0 if u < Q(4, 'desligar')+.4 else .2, 'aberto' if u < Q(4, 'desligar')+.4 else 'sono')
        if u > Q(4, 'desligar')+.4: zzz(c, t, 500, 520)
        # interruptor
        caixa(c, 300, 930, 120, 160, 0xd9dcec, 22, 8)
        on = u < Q(4, 'desligar')+.4
        caixa(c, 332, 950 if on else 1010, 56, 60, 0x52e07a if on else 0xe2493f, 12, 6)
    dia(c, 2, u)
    letreiro(c, 'O CÉREBRO', 360, 190, u-.1, 96, 0xffffff)
    letreiro(c, 'DESLIGA SOZINHO', 360, 310, u-Q(4, 'desligar')+.2, 78)

def p_cochilo(c, t, u, d):
    quando = Q(4, 'cochilo')
    fecha = 0.0
    for t0 in (quando+.1, quando+1.5):
        x = (u-t0)/.75
        if 0 < x < 1: fecha = max(fecha, math.sin(math.pi*x)**.5)
    with cam(c, 1.6+.2*ease(u/d), 360, 760):
        quarto(c, t, 1)
        guy(c, 360, 1100, 1.0, t, mouth='flat', eye=max(.15, .7-fecha), brow=-.4, lean=fecha*22, crouch=fecha*25)
    palpebras(c, fecha*.96)
    letreiro(c, 'COCHILO DE SEGUNDOS', 360, 210, u-quando+.3, 68, 0xffffff)
    letreiro(c, 'E NEM PERCEBE', 360, 320, u-Q(4, 'nem')+.2, 82)

def volante(c, x, y, r, ang):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.drawCircle(0, 0, r, P(INK, stroke=62)); c.drawCircle(0, 0, r, P(0x3a3f5c, stroke=44))
    for a in (0, 120, 240):
        g = math.radians(a+90); c.drawLine(0, 0, math.cos(g)*r, math.sin(g)*r, P(INK, stroke=40)); c.drawLine(0, 0, math.cos(g)*r, math.sin(g)*r, P(0x3a3f5c, stroke=24))
    c.drawCircle(0, 0, 54, P(0x222638)); c.drawCircle(0, 0, 54, P(INK, stroke=8))
    c.restore()

def p_volante(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800, math.sin(t*23)*3):
        estrada(c, t, 1.5)
        rect(c, -60, 1000, W+120, H, P(0x20243a)); c.drawLine(-60, 1000, W+60, 1000, P(INK, stroke=10))
        ang = math.sin(t*2.4)*14
        volante(c, 360, 1130, 190, ang)
        for lado in (-1, 1):
            hx, hy = 360+lado*175, 1070+math.sin(t*2.4)*40*lado
            c.drawCircle(hx, hy, 38, P(SKIN)); c.drawCircle(hx, hy, 38, P(INK, stroke=7))
    letreiro(c, 'E NO VOLANTE?', 360, 200, u+.1, 92, 0xffffff)
    letreiro(c, 'O CARRO CONTINUA', 360, 320, u-Q(5, 'continua')+.2, 64)

def p_motorista(c, t, u, d):
    fecha = ease((u-.2)/(d-.3))
    with cam(c, 1.0+.14*ease(u/d), 360, 750, math.sin(t*19)*3):
        vgrad(c, -60, H+60, [0x2a3050, 0x424a70], -60, W+120)
        for x in (30, 390):
            caixa(c, x, 430, 300, 250, 0x9fdcff, 30, 10)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(x+6, 436, 288, 238))
            for i in range(4): arvore(c, x+340-((t*700+i*100+x) % 400), 700, .9)
            c.restore()
        caixa(c, 180, 640, 360, 520, 0x3a3f5c, 90, 9)
        guy(c, 360, 1190, 1.45, t, mouth='o' if fecha > .5 else 'flat', eye=max(.12, .8-fecha*.75), brow=-.5, lean=30*fecha, legs=False, sombra=False)
        rect(c, -60, 1040, W+120, H, P(0x20243a)); c.drawLine(-60, 1040, W+60, 1040, P(INK, stroke=10))
        volante(c, 360, 1150, 190, fecha*24)
    zzz(c, t, 480, 660)
    letreiro(c, 'O MOTORISTA APAGA', 360, 210, u+.1, 66, 0xffffff)

def p_apaga(c, t, u, d):
    sai = ease(u/(d-.4))
    with cam(c, 1.0+.08*ease(u/d), 360, 800, math.sin(t*31)*6*ease((u-d+1.4)/.3)):
        estrada(c, t, 1.8)
        carro(c, 360+sai*230, 1050, 2.2, 0x3d8bff, sai*18)
        cone = ease((u-.2)/(d-.5))
        for lado in (0, 1):
            x, y = 590+lado*90+cone*40, 760+cone*300+lado*40
            k = .3+cone
            forma(c, [(x-30*k, y), (x, y-90*k), (x+30*k, y)], 0xff7a1f, 6); rect(c, x-40*k, y, 80*k, 14*k, P(0xff7a1f))
        if u > d-1.3:
            for i in range(3): text(c, 'BIII!', 150+i*200, 520+(i % 2)*100+math.sin(t*20+i)*9, 68, AMARELO, INK, 11)
    palpebras(c, max(0, math.sin(min(1, u/.9)*math.pi))*.7)
    letreiro(c, 'SEM VER A ESTRADA', 360, 210, u-.1, 64, 0xffffff)

def p_fome(c, t, u, d):
    fome = Q(6, 'fome')
    abre = ease((u-fome+.5)/.3)
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        quarto(c, t, 1, False)
        caixa(c, 420, 520, 250, 500, 0xd9e4f5, 22, 9)
        if abre > 0:
            caixa(c, 436, 536, 218, 468, 0xf4fbff, 14, 6); glow(c, 545, 760, 260, 0xbfefff, .5*abre)
            for y in (650, 790, 930): c.drawLine(440, y, 650, y, P(INK, stroke=8))
            for x, y, cor in ((470, 600, 0x52c95a), (550, 590, 0xe2493f), (600, 610, 0xffd83d), (480, 730, 0xff9d3d), (580, 740, 0xc08bff), (500, 870, 0x3d8bff), (590, 880, 0xe2493f)):
                caixa(c, x-22, y, 44, 50 if y < 650 else 58, cor, 10, 5)
            forma(c, [(670, 520), (670+70*abre, 490), (670+70*abre, 1050), (670, 1020)], 0xc9d3ea, 8)
        else:
            c.drawLine(420, 700, 670, 700, P(INK, stroke=8)); caixa(c, 444, 730, 20, 110, 0x8a93b8, 8, 5)
        morde = abs(math.sin(t*9)) if u > fome else 0
        guy(c, 260, 1085, 1.1, t, mouth='happy' if morde > .5 else 'o' if u > fome else 'flat', eye=1.2 if u > fome else .7, look=(1, 0),
            hr=(70, -285) if u > fome else (150, -200), hl=(-60, -280) if u > fome+.3 else None)
        if u > fome:
            c.save(); c.translate(340, 790); c.rotate(math.sin(t*9)*10)
            forma(c, [(-52, -40), (52, -40), (0, 62)], 0xffd27a, 7); rect(c, -54, -54, 108, 22, P(0xc9813f), 10); c.restore()
    dia(c, 2, 1)
    letreiro(c, 'O HUMOR MUDA', 360, 200, u+.1, 92, 0xffffff) if u < fome-.3 else letreiro(c, 'MAIS FOME', 360, 200, u-fome+.3, 110)

def p_bravo(c, t, u, d):
    chora = Q(6, 'chorar')-Q(6, 'perde')-.35; briga = Q(6, 'brigar')-Q(6, 'perde')+.35
    if u < chora or u >= briga:
        with cam(c, 1.5+.2*ease(u/d), 360, 820, math.sin(t*38)*7):
            vgrad(c, -60, H+60, [0x8a1f2a, 0xe2493f], -60, W+120)
            for i in range(16):
                a = i*TAU/16+t*.6; c.drawLine(360+math.cos(a)*230, 800+math.sin(a)*230, 360+math.cos(a)*700, 800+math.sin(a)*700, P(0xffd83d, .45, stroke=14))
            if u < chora:
                guy(c, 360, 1100, 1.0, t, mouth='grit', brow=1.0, hl=(-135, -330+math.sin(t*25)*14), hr=(135, -330-math.sin(t*25)*14), sombra=False)
            else:                              # brigando com o despertador
                guy(c, 250, 1100, .95, t, mouth='grit', brow=1.0, lean=22, hl=(-60, -200), hr=(170, -270+math.sin(t*16)*40), sombra=False)
                x, y = 468+math.sin(t*16)*10, 800
                for dx in (-40, 40): c.drawCircle(x+dx, y-70, 30, P(0xffd83d)); c.drawCircle(x+dx, y-70, 30, P(INK, stroke=7))
                relogio_parede(c, x, y, 72, 3, t)
                text(c, 'TRIIIM!', x, y-130+math.sin(t*30)*6, 46, AMARELO, INK, 9)
        if u < chora: letreiro(c, 'SEM PACIÊNCIA', 360, 200, u+.1, 96, 0xffffff)
        else: letreiro(c, 'E BRIGA', 360, 200, u-briga+.1, 130); selo(c, 'POR BOBAGEM', 360, 1010, u-briga, tam=60)
    else:
        v = u-chora
        with cam(c, 1.3+.35*ease(v/(briga-chora)), 360, 780):
            vgrad(c, -60, H+60, [0x1b2a6b, 0x3d5fb8], -60, W+120)
            for i in range(40):
                k = (t*1.3+i*.137) % 1; x = (i*97) % 720
                c.drawLine(x, 300+k*800, x-6, 330+k*800, P(0x9fdcff, .5, stroke=5))
            guy(c, 360, 1100, 1.05, t, mouth='o', eye=.45, brow=-1.0, hl=(-60, -300), hr=(60, -300), sombra=False)
            for i in range(14):
                k = (t*1.6+i/14) % 1; lado = -1 if i % 2 else 1
                oval(c, 360+lado*(30+k*170), 800+k*k*260, 11, 17, P(0x9fdcff, 1-k*.5))
            # biscoito quebrado: o motivo do choro
            for dx, r in ((-40, -14), (36, 18)):
                c.save(); c.translate(360+dx, 1110); c.rotate(r); oval(c, 0, 0, 34, 24, P(0xd9995a)); oval(c, 0, 0, 34, 24, P(INK, stroke=6)); c.restore()
        letreiro(c, 'CHORA', 360, 200, v, 130, 0xbfefff)
        selo(c, 'O BISCOITO QUEBROU', 360, 330, v-.3, tam=44)

def p_dia3(c, t, u, d):
    with cam(c, 1.0+.3*ease(u/d), 360, 800):
        quarto(c, t, 0)
        c.drawRect(skia.Rect.MakeWH(W, H), P(0x05020f, .45))
        for i, (x, y) in enumerate(((90, 660), (640, 820), (130, 900), (610, 560))):
            a = .55*ease((u-.4-i*.35)/.6)
            if a > 0:
                c.saveLayerAlpha(None, int(255*a)); oval(c, x+math.sin(t*1.7+i)*46, y, 60, 120, P(0x07040c))
                for dx in (-18, 18): c.drawCircle(x+math.sin(t*1.7+i)*46+dx, y-40, 9, P(0xffffff))
                c.restore()
        guy(c, 360, 1085, 1.1, t, mouth='o', eye=1.35, brow=.6, look=(math.sin(t*3.4), 0), sweat=True, hl=(-90, -260), hr=(90, -260))
    dia(c, 3, u)
    letreiro(c, 'O CÉREBRO', 360, 190, u-.1, 96, 0xffffff)
    letreiro(c, 'EXAUSTO...' if u < Q(7, 'inventar')-.2 else 'INVENTA COISAS', 360, 310, u-.8 if u < Q(7, 'inventar')-.2 else u-Q(7, 'inventar')+.2, 74, 0xc08bff)

def p_vulto(c, t, u, d):
    casaco = Q(7, 'casaco')-Q(7, 'Ele')
    rev = ease((u-casaco+.15)/.35)
    with cam(c, 1.0+.3*ease(u/casaco) - .3*rev, 500, 800):
        quarto(c, t, 0)
        c.drawRect(skia.Rect.MakeWH(W, H), P(0x05020f, .4*(1-rev)))
        c.drawLine(510, 560, 510, 1040, P(INK, stroke=22)); c.drawLine(440, 1040, 580, 1040, P(INK, stroke=18)); c.drawLine(440, 610, 580, 610, P(INK, stroke=18))
        # casaco (sempre lá) e o "vulto" que o cérebro desenha em cima
        forma(c, [(440, 610), (580, 610), (610, 900), (560, 880), (540, 920), (480, 920), (460, 880), (410, 900)], 0x8a6a42, 8)
        oval(c, 510, 570, 74, 26, P(HAT)); oval(c, 510, 570, 74, 26, P(INK, stroke=7))
        a = 1-rev
        if a > 0:
            c.saveLayerAlpha(None, int(255*a))
            forma(c, [(430, 590), (590, 590), (640, 960), (380, 960)], 0x07040c, 0); c.drawCircle(510, 540, 80, P(0x07040c))
            for dx in (-28, 28): glow(c, 510+dx, 530, 40, 0xffffff, .8); c.drawCircle(510+dx, 530, 13, P(0xffffff))
            c.restore()
        guy(c, 190, 1085, 1.0, t, mouth='o' if rev < .5 else 'flat', eye=1.45 if rev < .5 else .8, brow=.8, look=(1, 0), lean=-18*(1-rev), sweat=rev < .5)
    if rev < .5: letreiro(c, 'TEM ALGUÉM ALI?!', 360, 200, u-.3, 82, 0xffffff)
    else: letreiro(c, 'ERA SÓ O CASACO', 360, 200, u-casaco, 82)

def p_voz(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850, math.sin(t*30)*3):
        quarto(c, t, 0)
        caixa(c, 500, 480, 190, 470, 0x0b0820, 8, 10)
        for i in range(4):
            k = (u*.8+i/4) % 1
            path = skia.Path(); r = 40+k*260; path.addArc(skia.Rect.MakeLTRB(590-r, 700-r, 590+r, 700+r), 130, 100)
            c.drawPath(path, P(0xc08bff, 1-k, stroke=12))
        guy(c, 250, 1085, 1.1, t, mouth='o', eye=1.4, brow=.8, look=(1, -.3), hl=(-60, -330), sweat=True)
    letreiro(c, '"ZÉ...?"', 440, 430, u-.3, 90, 0xc08bff, -8)
    letreiro(c, 'CASA VAZIA', 360, 200, u-Q(7, 'numa')+Q(7, 'ou')+.2, 96, 0xffffff)

def p_dorme(c, t, u, d):
    with cam(c, 1.2-.2*ease(u/d), 360, 900):
        quarto(c, t, 0)
        cama(c, 360, 1060, 1.55)
        c.save(); c.translate(200, 905+math.sin(t*2)*5); c.rotate(-8); head(c, 0, 0, t, mouth='happy'); c.restore()
        caixa(c, 280, 925, 360, 100+math.sin(t*2)*8, 0x3d8bff, 40, 8)
        zzz(c, t, 260, 830, 4)
        for i, x in enumerate((90, 600, 660)):
            a = 1-ease((u-Q(8, 'sumir')+.6-i*.2)/.6)
            if a > 0:
                c.saveLayerAlpha(None, int(150*a)); oval(c, x, 620+i*70-(1-a)*90, 46, 90, P(0x07040c))
                for dx in (-14, 14): c.drawCircle(x+dx, 590+i*70-(1-a)*90, 8, P(0xffffff))
                c.restore()
    letreiro(c, 'BOA NOTÍCIA!', 360, 190, u-.1, 100, 0x52e07a)
    letreiro(c, 'COSTUMA SUMIR', 360, 310, u-Q(8, 'sumir')+.2, 86, 0xffffff)

def p_recupera(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 700):
        fundo_mente(c, t)
        k = ease(u/(d*.75))
        glow(c, 360, 640, 420, 0x52e07a, .5*k)
        cerebro(c, 360, 640+math.sin(t*2)*8, 1.4, t, 1.0, 'sono' if k < .7 else 'aberto')
        caixa(c, 110, 930, 500, 74, 0x171e4a, 30, 8); rect(c, 122, 942, max(20, 476*k), 50, P(0x52e07a), 20)
        for i in range(8):
            a = i*TAU/8+t
            if k > .6: glow(c, 360+math.cos(a)*270, 640+math.sin(a)*200, 34, 0xfff1a8, .8)
    letreiro(c, 'RECUPERANDO...' if u < d*.75 else 'RECUPERADO', 360, 220, u+.1, 86, 0xffffff)

def p_naotente(c, t, u, d):
    pq = Q(9, 'porque')-.1; ac = Q(9, 'causar')-.3
    if u < pq:
        with cam(c, 1.25-.2*ease(u/pq), 420, 750, math.sin(t*34)*8*math.exp(-u*3)):
            quarto(c, t, 1, False)
            guy(c, 210, 1085, 1.05, t, mouth='o', eye=1.3, brow=.5, hr=(150+math.sin(t*11)*26, -330))
            k = pop(u/.3)
            c.save(); c.translate(500, 680); c.scale(k*1.15, k*1.15); c.rotate(math.sin(t*5)*7)
            forma(c, [(-62, -160), (62, -160), (160, -62), (160, 62), (62, 160), (-62, 160), (-160, 62), (-160, -62)], 0xe2493f, 10)
            text(c, 'NÃO', 0, -18, 78, 0xffffff, INK, 9); text(c, 'TENTE', 0, 70, 66, 0xffffff, INK, 9); c.restore()
        letreiro(c, 'EM CASA NÃO!', 360, 230, u, 92, 0xffffff)
    elif u < ac:
        v = u-pq
        with cam(c, 1.0+.14*ease(v/(ac-pq)), 360, 750):
            fundo_mente(c, t)
            bate = 1+.1*max(0, math.sin(t*9))
            c.save(); c.translate(360, 720); c.scale(bate*1.5, bate*1.5)
            h = skia.Path(); h.moveTo(0, 90); h.cubicTo(-170, -20, -100, -150, 0, -60); h.cubicTo(100, -150, 170, -20, 0, 90)
            c.drawPath(h, P(0xe2493f)); c.drawPath(h, P(INK, stroke=8))
            for dx in (-32, 32): c.drawCircle(dx, -24, 16, P(0xffffff)); c.drawCircle(dx, -22, 7, P(INK))
            quad(c, (-30, 30), (0, 6), (30, 30), P(INK, stroke=8)); c.restore()
            pts = [(40+i*40, 1000-(0, 0, 0, 90, -60, 0, 0, 0)[(i+int(t*9)) % 8]) for i in range(17)]
            for a, b in zip(pts, pts[1:]): c.drawLine(*a, *b, P(0x52e07a, stroke=9))
        letreiro(c, 'PREJUDICA', 360, 230, v, 110, 0xffffff); letreiro(c, 'A SAÚDE', 360, 360, v-.3, 110)
    else:
        v = u-ac
        with cam(c, 1.0+.1*ease(v/(d-ac)), 360, 850, math.sin(v*40)*16*math.exp(-v*3)):
            estrada(c, 0 if v > .45 else t, 1.6)
            bat = ease(v/.45)
            arvore(c, 500, 1050, 2.2, 0, 8*bat)
            carro(c, mix(60, 330, bat), 1070, 2.0, 0x3d8bff, -8*math.sin(bat*3.1))
            if v > .45:
                for i in range(9):
                    a = i*TAU/9; q = 60+min(1, (v-.45)*3)*90
                    c.drawLine(470+math.cos(a)*40, 950+math.sin(a)*40, 470+math.cos(a)*q, 950+math.sin(a)*q, P(AMARELO, stroke=14))
        letreiro(c, 'E CAUSA', 360, 210, v, 100, 0xffffff); letreiro(c, 'ACIDENTE', 360, 330, v-.25, 110, 0xff5a3d)

def p_conta(c, t, u, d):
    pensou = Q(10, 'Já'); segue = Q(10, 'segue')
    if u < pensou:
        with cam(c, 1.0+.1*ease(u/pensou), 360, 800):
            quarto(c, t, 0, False)
            relogio_parede(c, 180, 660, 120, u*5, t)
            guy(c, 430, 1085, 1.15, t, mouth='smile', look=(math.sin(t*2), -.6), brow=.3, hr=(22, -305), hl=(-40, -200))
            for i in range(3):
                text(c, '?', 320+i*120, 600-i*30+math.sin(t*4+i*2)*18, 90+i*14, AMARELO, INK, 10, clamp((u-.3-i*.35)/.2))
        letreiro(c, 'QUANTO TEMPO', 360, 170, u, 90, 0xffffff); letreiro(c, 'VOCÊ JÁ FICOU?', 360, 280, u-.3, 90)
        selo(c, 'COMENTA AÍ', 360, 420, u-1.0, 0x1d9e5a, 0xffffff, 60)
    else:
        v = u-pensou
        with cam(c, 1.2-.2*ease(v/.4), 360, 850):
            quarto(c, t, 0)
            salto = abs(math.sin(v*5))*40
            guy(c, 360, 1085-salto, 1.2, t, mouth='happy', hl=(-135, -190), hr=(95, -300+math.sin(t*9)*20))
        letreiro(c, 'JÁ PENSOU?', 360, 220, v+.1, 120)
        botao_segue(c, 360, 420, u-segue+.2)

def A(n, p=None, k=0): return (W_(n, p, k) if p else L(n))-.12
SCENES = [(0.0, p_entra), (A(1, 'sem'), p_olhos), (A(1, 'Parece'), p_cansaco),
          (A(2), p_noite), (A(2, 'Só'), p_amanhece),
          (A(3), p_naovenceu), (A(3, 'Com'), p_atencao), (A(3, 'parecida'), p_compara),
          (A(4), p_dia2), (A(4, 'É'), p_cochilo),
          (A(5), p_volante), (A(5, 'e'), p_motorista), (A(5, 'passa'), p_apaga),
          (A(6), p_fome), (A(6, 'perde'), p_bravo),
          (A(7), p_dia3), (A(7, 'Ele'), p_vulto), (A(7, 'ou'), p_voz),
          (A(8), p_dorme), (A(8, 'porque'), p_recupera),
          (A(9), p_naotente), (A(10), p_conta)]

# os tempos das falas passam a contar a partir do início de cada plano
INICIO = 0.0
def Q(n, p, k=0): return W_(n, p, k)-INICIO
def _plano(a, fn):
    def f(c, t, u, d):
        global INICIO
        INICIO = a; fn(c, t, u, d)
    return f
SCENES = [(a, _plano(a, fn)) for a, fn in SCENES]

def titulos(c):
    letreiro(c, '3 DIAS', 360, 240, 1.0, 180, 0xffffff)
    letreiro(c, 'SEM DORMIR?', 360, 420, 1.0, 110)
    letreiro(c, 'OLHA O QUE ACONTECE', 360, 1040, 1.0, 72, 0xff5a3d)

def CAPA(c):
    quarto(c, .5, 0)
    for x in (80, 640):
        oval(c, x, 700, 56, 110, P(0x07040c, .6))
        for dx in (-17, 17): c.drawCircle(x+dx, 660, 10, P(0xffffff))
    guy(c, 360, 960, 1.0, .4, mouth='grit', eye=1.5, brow=-.5, sweat=True, hl=(-150, -290), hr=(150, -290))
    titulos(c)

def SONS():
    return [('baque', .1), ('pop', W_(1, 'três')), ('baque', W_(1, 'Mas')), (330, W_(2, 'sono')), (784, W_(2, 'amanhece')),
            ('baque', W_(3, 'Mas')), ('pop', W_(3, 'atenção')), ('pop', W_(3, 'doses')), (330, W_(4, 'desligar')),
            ('baque', W_(4, 'cochilo')), ('pop', W_(5, 'volante')), (392, W_(5, 'estrada')), (392, W_(5, 'estrada')+.25),
            ('pop', W_(6, 'fome')), ('baque', W_(6, 'perde')), ('pop', W_(6, 'chorar')), ('pop', W_(6, 'brigar')),
            (294, W_(7, 'inventar')), ('baque', W_(7, 'vulto')), ('pop', W_(7, 'casaco')), (523, W_(7, 'nome')),
            (660, W_(8, 'boa')), (880, W_(8, 'recuperar')), ('baque', W_(9, 'não')), (660, W_(10, 'conta'))] + final()
