SAIDA = 'e-se-voce-descesse-ao-fundo-do-mar_v01.mp4'

# ---------------------------------------------------------------- água, medidor e submarino
NIVEIS = [(0, 0x6fe0ff, 0x1d8fd6), (200, 0x2a8fd0, 0x12508f), (1000, 0x0d2f66, 0x07163a), (4000, 0x07132f, 0x030a1c), (11000, 0x050a1e, 0x02040d)]

def mistura(a, b, k):
    return sum(int(mix((a >> d) & 255, (b >> d) & 255, k)) << d for d in (16, 8, 0))

def agua(c, t, prof, raios=True):
    for (p0, a0, b0), (p1, a1, b1) in zip(NIVEIS, NIVEIS[1:]):
        if prof <= p1: break
    k = clamp((prof-p0)/(p1-p0))
    vgrad(c, -60, H+60, [mistura(a0, a1, k), mistura(b0, b1, k)], -60, W+120)
    if raios and prof < 700:
        forca = .2*(1-prof/700)
        for i in range(5):
            x = 60+i*160+math.sin(t*.7+i)*40
            poly(c, [(x, -60), (x+70, -60), (x+210, 900), (x+40, 900)], P(0xffffff, forca*.7, add=True))
    r = random.Random(11)                        # partículas subindo: dá a sensação de descida
    for _ in range(60):
        x, y, v = r.uniform(0, W), r.uniform(0, H), r.uniform(60, 220)
        c.drawCircle(x+math.sin(t*2+y)*6, (y-v*t) % H, r.uniform(1.5, 4), P(0xffffff, r.uniform(.15, .5)))

def medidor(c, prof):
    prof = int(prof)
    txt = f'{prof:,}'.replace(',', '.')+' m'
    caixa(c, 20, 44, 230, 72, 0x171e4a, 24, 7); text(c, txt, 135, 96, 44, AMARELO, INK, 7)
    caixa(c, 30, 470, 16, 440, 0x171e4a, 8, 5)
    y = 476+clamp((prof/11000)**.55)*428
    rect(c, 33, 476, 10, y-476, P(0xffd83d), 5)
    c.drawCircle(38, y, 17, P(0xe2493f)); c.drawCircle(38, y, 17, P(INK, stroke=6))

def submarino(c, x, y, s, t, facho=0.0, rot=0.0, **face):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if facho > 0:
        poly(c, [(190, 0), (560, -170), (560, 210)], P(0xfff3b0, .2*facho, add=True))
        glow(c, 200, 10, 80, 0xfff3b0, facho)
    c.save(); c.translate(-205, 0); c.scale(1, math.sin(t*14))
    oval(c, 0, -40, 20, 44, P(0x8a93b8)); oval(c, 0, -40, 20, 44, P(INK, stroke=6)); oval(c, 0, 40, 20, 44, P(0x8a93b8)); oval(c, 0, 40, 20, 44, P(INK, stroke=6))
    c.restore()
    caixa(c, -205, -18, 40, 36, 0x8a93b8, 8, 6)
    caixa(c, -60, -172, 120, 70, 0xffb52e, 20, 8); c.drawLine(10, -170, 10, -220, P(INK, stroke=22)); c.drawLine(10, -170, 10, -220, P(0xffb52e, stroke=10)); caixa(c, 2, -232, 46, 22, 0xffb52e, 8, 6)
    oval(c, 0, 0, 190, 122, P(0xffd83d)); oval(c, 0, 0, 190, 122, P(INK, stroke=9))
    c.drawCircle(30, -2, 94, P(0xaeb6c8)); c.drawCircle(30, -2, 94, P(INK, stroke=8))
    c.drawCircle(30, -2, 76, P(0x9fe4ff))
    clip = skia.Path(); clip.addCircle(30, -2, 76)
    c.save(); c.clipPath(clip, True)
    caixa(c, -10, 46, 80, 60, 0xc99a52, 20, 5); rect(c, -2, 38, 64, 22, P(SCARF), 10)
    c.save(); c.translate(30, 8); c.scale(.72, .72); head(c, 0, 0, t, **face); c.restore()
    c.restore()
    c.drawCircle(30, -2, 76, P(INK, stroke=7)); quad(c, (-30, -20), (-22, -60), (16, -68), P(0xffffff, .7, stroke=10))
    for i in range(10):
        a = i*TAU/10; c.drawCircle(30+math.cos(a)*85, -2+math.sin(a)*85, 6, P(INK))
    c.drawCircle(-130, 14, 22, P(0xffffff)); c.drawCircle(-130, 14, 22, P(INK, stroke=6))
    c.restore()

def bolhas(c, t, x, y, n=9, alt=260):
    for i in range(n):
        k = (t*.8+i/n) % 1
        c.drawCircle(x+math.sin(t*5+i)*18-k*40, y-k*alt, 6+k*12, P(0xffffff, .9*(1-k), stroke=4))

def peixes(c, t, n, seed, y0=350, y1=1000, s=1.0):
    r = random.Random(seed)
    for i in range(n):
        d = r.choice((-1, 1)); v = r.uniform(70, 170)
        x = (r.uniform(0, 1000)+d*v*t) % 1000-140
        peixe(c, x, r.uniform(y0, y1)+math.sin(t*2+i)*16, s*r.uniform(.5, .95), r.choice((0xff9d3d, 0xe2493f, 0xffd83d, 0xc08bff, 0x2fd0c8)), d, t)

def coral(c, x, y, cor, t, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx, h in ((-60, 130), (-22, 190), (20, 150), (58, 110)):
        topo = (dx*1.5+math.sin(t*1.6+dx)*10, -h)
        for p in (P(INK, stroke=40), P(cor, stroke=26)):
            quad(c, (dx*.3, 0), (dx, -h*.5), topo, p); c.drawLine(dx*.9, -h*.55, dx*1.9, -h*.8, p)
    c.restore()

def fundo_areia(c, t, y=1010, cor=0xf2cf8b):
    p = skia.Path(); p.moveTo(-60, y)
    for i in range(9): p.quadTo(-10+i*100, y-40+(i % 2)*70, 40+i*100, y)
    p.lineTo(W+60, H+60); p.lineTo(-60, H+60); p.close()
    c.drawPath(p, P(cor)); c.drawPath(p, P(INK, stroke=7))

def alga(c, x, y, t, h, cor):
    p = skia.Path(); p.moveTo(x, y); w = math.sin(t*1.8+x)*40
    p.cubicTo(x-40+w, y-h*.35, x+50+w, y-h*.65, x+w*.6, y-h)
    c.drawPath(p, P(INK, stroke=34)); c.drawPath(p, P(cor, stroke=20))

def tartaruga(c, x, y, s, t, d=1):
    c.save(); c.translate(x, y); c.scale(s*d, s)
    for dx, dy, a in ((60, -50, -35), (60, 50, 35), (-60, -44, -130), (-60, 44, 130)):
        c.save(); c.translate(dx, dy); c.rotate(a+math.sin(t*4+dx)*18); oval(c, 42, 0, 48, 18, P(0x6fd36f)); oval(c, 42, 0, 48, 18, P(INK, stroke=6)); c.restore()
    c.drawCircle(108, -6, 34, P(0x6fd36f)); c.drawCircle(108, -6, 34, P(INK, stroke=6)); c.drawCircle(118, -14, 9, P(0xffffff)); c.drawCircle(120, -14, 5, P(INK)); quad(c, (112, 8), (124, 16), (136, 4), P(INK, stroke=5))
    oval(c, 0, 0, 88, 64, P(0x2f8a44)); oval(c, 0, 0, 88, 64, P(INK, stroke=8))
    for dx, dy in ((0, 0), (-42, -16), (-40, 22), (40, -18), (38, 22)):
        oval(c, dx, dy, 20, 16, P(0x52c95a)); oval(c, dx, dy, 20, 16, P(INK, stroke=4))
    c.restore()

def agua_viva(c, x, y, s, t, cor):
    c.save(); c.translate(x, y+math.sin(t*2+x)*18); c.scale(s, s)
    glow(c, 0, 0, 140, cor, .7)
    for i in range(5):
        dx = -48+i*24
        quad(c, (dx, 10), (dx+math.sin(t*5+i)*30, 80), (dx+math.sin(t*3+i)*20, 150), P(cor, .9, stroke=9))
    bate = 1+.1*math.sin(t*5)
    p = skia.Path(); p.moveTo(-70*bate, 20); p.cubicTo(-70*bate, -90, 70*bate, -90, 70*bate, 20); p.quadTo(0, -6, -70*bate, 20); p.close()
    c.drawPath(p, P(cor, .85)); c.drawPath(p, P(0xffffff, .8, stroke=5))
    for d in (-20, 20): c.drawCircle(d, -24, 9, P(INK))
    c.restore()

def pescador(c, x, y, s, t, boca=0.0, d=-1):
    c.save(); c.translate(x, y); c.scale(s*d, s)
    lx, ly = 200+math.sin(t*3)*14, -110
    glow(c, lx, ly, 190, 0xbfff8a, .85)
    forma(c, [(-100, 0), (-190, -70+math.sin(t*6)*14), (-190, 70+math.sin(t*6)*14)], 0x5a3f6e, 7)
    oval(c, 0, 0, 130, 108, P(0x6e4f86)); oval(c, 0, 0, 130, 108, P(0xc9a8ff, .8, stroke=6))
    ab = 24+boca*56
    p = skia.Path(); p.moveTo(30, -4); p.lineTo(134, -ab*.5); p.lineTo(124, ab); p.lineTo(40, ab*.7); p.close()
    c.drawPath(p, P(0x2a0d2e)); c.drawPath(p, P(INK, stroke=6))
    for i in range(4):
        px = 52+i*20
        poly(c, [(px, -6-i*ab*.11), (px+8, 16-i*ab*.11), (px+15, -10-i*ab*.11)], P(0xffffff))
        poly(c, [(px, ab*.75+i*3), (px+8, ab*.75-22+i*3), (px+15, ab*.8+i*3)], P(0xffffff))
    c.drawCircle(48, -48, 24, P(0xfff6c8)); c.drawCircle(48, -48, 24, P(INK, stroke=6)); c.drawCircle(56, -46, 9, P(INK))
    quad(c, (20, -100), (110, -230), (lx, ly), P(0xc9a8ff, stroke=10))
    c.drawCircle(lx, ly, 20, P(0xeaff8a)); c.drawCircle(lx, ly, 20, P(0xffffff, stroke=4))
    c.restore()

def titanic(c, x, y, s, incl=0.0):
    c.save(); c.translate(x, y); c.rotate(incl); c.scale(s, s)
    for i in range(4):
        fx = -150+i*96
        forma(c, [(fx, -90), (fx+10, -190), (fx+56, -190), (fx+52, -90)], 0x8a6a4a, 7); rect(c, fx+10, -190, 46, 28, P(0x2a2230))
    caixa(c, -210, -100, 420, 60, 0x9aa4b0, 8, 7)
    forma(c, [(-300, -48), (300, -48), (350, -90), (300, 60), (-270, 60)], 0x4a3f4a, 9)
    rect(c, -285, 14, 590, 30, P(0x8a4a30))
    for i in range(14): c.drawCircle(-240+i*38, -16, 9, P(0xc9e8ff, .8)); c.drawCircle(-240+i*38, -16, 9, P(INK, stroke=4))
    for dx in (-220, -60, 130, 250):
        for k in range(3): quad(c, (dx+k*14, -40), (dx+k*14-8, -5), (dx+k*14, 20+k*12), P(0xb8622f, .9, stroke=7))
    c.restore()

def peixe_fundo(c, x, y, s, t, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    glow(c, 0, 0, 200, 0xffc9e0, .35)
    p = skia.Path(); w = math.sin(t*5)*20
    p.moveTo(110, 0); p.cubicTo(100, -92, -30, -70, -190, -10+w); p.cubicTo(-200, 14+w, -60, 60, 40, 62); p.cubicTo(90, 64, 112, 36, 110, 0); p.close()
    c.drawPath(p, P(0xffc2d4, .8)); c.drawPath(p, P(0xffffff, stroke=6))
    oval(c, 10, 14, 44, 24, P(0xff8fb0, .55))
    for d in (44, 82): c.drawCircle(d, -16, 12, P(INK)); c.drawCircle(d+4, -20, 4, P(0xffffff))
    quad(c, (58, 14), (74, 28), (92, 12), P(INK, stroke=6))
    oval(c, -10, 52, 30, 12, P(0xffa8c2, .9))
    c.restore()

def fundo_abissal(c, t):
    fundo_areia(c, t, 1010, 0x3a3550)
    r = random.Random(4)
    for _ in range(14):
        x, y = r.uniform(20, 700), r.uniform(1040, 1200)
        oval(c, x, y, r.uniform(12, 34), r.uniform(8, 18), P(0x25223a))

# ---------------------------------------------------------------- planos
def p_entra(c, t, u, d):
    k = ease((u-1.2)/(d-1.0))
    with cam(c, 1.15-.15*ease(u/.8), 360, 650):
        ceu_dia(c, t)
        y = 610+k*330+math.sin(t*3)*8
        submarino(c, 360, y, 1.15, t, mouth='happy')
        agua_ = 690
        p = skia.Path(); p.moveTo(-60, agua_)
        for i in range(10): p.quadTo(-20+i*90, agua_-22+math.sin(t*3+i)*14, 25+i*90, agua_)
        p.lineTo(W+60, H+60); p.lineTo(-60, H+60); p.close()
        c.drawPath(p, P(0x1d8fd6, .72)); c.drawPath(p, P(0xffffff, stroke=8))
        if k > 0: bolhas(c, t, 250, y, 10, 220)
    selo(c, 'O ZÉ VAI DESCER', 360, 170, u+.2, tam=62)
    letreiro(c, 'ATÉ O FUNDO?', 360, 300, u+.1, 104, 0xffffff)

def p_janela(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 650):
        agua(c, t, 40)
        submarino(c, 260, 760, 2.4, t, mouth='o', eye=1.35, brow=.6, look=(math.sin(t*2.6), .5))
        bolhas(c, t, 80, 900, 8, 500)
    letreiro(c, 'O QUE TEM', 360, 180, u+.1, 100, 0xffffff)
    letreiro(c, 'LÁ EMBAIXO?', 360, 300, u-.5, 104)

def p_abismo(c, t, u, d):
    with cam(c, 1.0+.5*ease(u/d), 360, 1000):
        agua(c, t, 100+2400*ease(u/d), False)
        for i, (x, y) in enumerate(((150, 930), (520, 1010), (380, 1140))):
            a = ease((u-.2-i*.25)/.3)
            if a > 0:
                for dx in (-26, 26): glow(c, x+dx, y, 44, 0xfff08a, a); oval(c, x+dx, y, 13, 18 if int(t*3+i) % 7 else 3, P(0xfff6c8, a))
        submarino(c, 360, 560+ease(u/d)*90, .8, t, .8, 14, mouth='o', eye=1.4, brow=.8, look=(.3, 1), sweat=True)
    letreiro(c, '???', 360, 220, u, 150, 0xc08bff)

def p_raso(c, t, u, d):
    with cam(c, 1.12-.12*ease(u/d), 360, 750):
        agua(c, t, 8)
        fundo_areia(c, t)
        for x, cor, s in ((80, 0xff5a8a, 1.2), (640, 0xff9d3d, 1.35), (520, 0xc08bff, .8)): coral(c, x, 1030, cor, t, s)
        for x in (200, 260, 440): alga(c, x, 1050, t, 180, 0x3fb65a)
        peixes(c, t, 11, 5)
        submarino(c, mix(-120, 360, ease(u/1.3)), 620+math.sin(t*2)*14, .85, t, mouth='happy')
    medidor(c, mix(0, 30, u/d))
    letreiro(c, 'CLARO E COLORIDO', 360, 210, u-Q(2, 'claro')+.3, 78, 0xffffff)

def p_corais(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 750):
        agua(c, t, 25)
        fundo_areia(c, t, 960)
        for x, cor, s in ((100, 0xff5a8a, 1.9), (610, 0xff9d3d, 2.0), (360, 0xc08bff, 1.1)): coral(c, x, 1010, cor, t, s)
        tartaruga(c, mix(-150, 520, ease(u/d*1.1)), 560+math.sin(t*2.4)*26, 1.25, t)
        peixes(c, t, 7, 9, 380, 900, 1.2)
        bolhas(c, t, 180, 950, 7, 420)
    medidor(c, mix(30, 60, u/d))
    letreiro(c, 'CORAIS', 360, 210, u-Q(2, 'corais')+.2, 110)
    letreiro(c, 'E TARTARUGAS', 360, 330, u-Q(2, 'tartarugas')+.2, 88, 0x52e07a)

def p_penumbra(c, t, u, d):
    prof = mix(60, 200, ease(u/(d*.85)))
    with cam(c, 1.0+.08*ease(u/d), 360, 700):
        agua(c, t, prof*1.6)
        peixes(c, t, 4, 2, 800, 1050, .8)
        submarino(c, 360, mix(480, 720, ease(u/d)), 1.0, t, ease(u/d), 6, mouth='o', look=(0, -1))
        bolhas(c, t, 260, mix(420, 640, ease(u/d)), 9, 300)
    medidor(c, prof)
    letreiro(c, '200 METROS', 360, 210, u-Q(3, 'duzentos')+.2, 108, 0xffffff)
    letreiro(c, 'QUASE SEM SOL', 360, 330, u-Q(3, 'pouca')+.2, 80)

def p_algas(c, t, u, d):
    murcha = ease((u-.6)/1.6)
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        agua(c, t, 260+160*murcha)
        fundo_areia(c, t, 1000, 0x5a6a80)
        for i, x in enumerate((110, 230, 360, 500, 620)):
            alga(c, x, 1040, t, mix(420-(i % 2)*90, 130, murcha), mistura(0x3fb65a, 0x6a6048, murcha))
        k = pop((u-1.0)/.4)
        if k > 0:
            c.save(); c.translate(360, 560); c.scale(k, k); sol(c, 0, 0, 62, t, .25)
            for a, b in (((-90, -90), (90, 90)), ((90, -90), (-90, 90))): c.drawLine(*a, *b, P(INK, stroke=34)); c.drawLine(*a, *b, P(0xe2493f, stroke=20))
            c.restore()
    medidor(c, 200)
    letreiro(c, 'ALGAS NÃO CRESCEM', 360, 210, u-.3, 74, 0xffffff)

def p_mil(c, t, u, d):
    prof = mix(200, 1000, ease(u/d))
    with cam(c, 1.0+.06*ease(u/d), 360, 700):
        agua(c, t, prof)
        a = 1-ease(u/(d*.8))
        if a > 0:
            for i in range(3):
                x = 170+i*190
                poly(c, [(x, -60), (x+60, -60), (x+130, 700), (x+20, 700)], P(0x9fdcff, .28*a, add=True))
        submarino(c, 360+math.sin(t*1.4)*20, mix(500, 760, ease(u/d)), 1.0, t, 1.0, 8, mouth='flat', eye=1.2, brow=.4)
        bolhas(c, t, 250, mix(430, 690, ease(u/d)), 9, 360)
    medidor(c, prof)
    letreiro(c, '1.000 METROS', 360, 220, u-Q(4, 'mil')+.3, 100, 0xffffff)
    letreiro(c, 'ADEUS, SOL', 360, 340, u-Q(4, 'luz')-.3, 92)

def p_escuro(c, t, u, d):
    with cam(c, 1.0+.22*ease(u/d), 360, 700):
        rect(c, -60, -60, W+120, H+120, P(0x01030a))
        glow(c, 360, 700, 380, 0x6fb8ff, .18+.05*math.sin(t*4))
        submarino(c, 300, 700, 1.7, t, 0, mouth='o', eye=1.5, brow=.9, look=(math.sin(t*3.2), 0), sweat=True)
    medidor(c, 1100+u*60)
    letreiro(c, 'ESCURIDÃO', 360, 230, u-.3, 110, 0xffffff)
    letreiro(c, 'TOTAL', 360, 360, u-Q(4, 'completamente')+.2, 130, 0xc08bff)

def p_luzes(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 650):
        agua(c, t, 2000, False)
        r = random.Random(21)
        for i in range(46):
            x, y = r.uniform(20, 700), r.uniform(160, 1060)
            a = ease((u-r.uniform(0, 1.1))/.2)*(.6+.4*math.sin(t*5+i))
            if a > 0:
                cor = r.choice((0x8affd0, 0x8ac8ff, 0xd08aff, 0xfff08a))
                px, py = x+math.sin(t+i)*20, y+math.cos(t*1.3+i)*20
                glow(c, px, py, 40, cor, a); c.drawCircle(px, py, 6, P(cor, a))
        submarino(c, 330, 760, .75, t, 0, mouth='smile', eye=1.3, look=(0, -1))
    medidor(c, 1500+u*120)
    letreiro(c, 'LUZINHAS?!', 360, 240, u-.2, 110, 0x8affd0)

def p_animais(c, t, u, d):
    with cam(c, 1.16-.16*ease(u/d), 360, 650):
        agua(c, t, 2000, False)
        agua_viva(c, 190, 560, 1.2, t, 0x8ac8ff); agua_viva(c, 540, 700-u*40, .95, t+1, 0xd08aff); agua_viva(c, 360, 950-u*60, .7, t+2, 0x8affd0)
        peixes(c, t, 4, 31, 750, 1000, .6)
    medidor(c, 2000+u*100)
    letreiro(c, 'LUZ PRÓPRIA', 360, 220, u-Q(5, 'produzem')+.2, 100, 0xffffff)

def p_pescador(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 680):
        agua(c, t, 2600, False)
        pescador(c, mix(900, 440, ease(u/.9)), 700+math.sin(t*2)*14, 1.45, t, .25+.1*math.sin(t*3))
    medidor(c, 2500+u*90)
    letreiro(c, 'PEIXE-PESCADOR', 360, 220, u-.5, 86, 0xc9a8ff)
    selo(c, 'LANTERNA NA CABEÇA', 360, 350, u-Q(5, 'lanterna')+.2, tam=46)

def p_isca(c, t, u, d):
    morde = ease((u-d+.75)/.18)
    with cam(c, 1.2, 360, 660, math.sin(t*44)*13*morde*math.exp(-max(0, u-d+.55)*5)):
        agua(c, t, 2800, False)
        pescador(c, 520-morde*130, 720, 1.25, t, .15+morde)
        ix, iy = 520-morde*130-200*1.25, 720-110*1.25
        if u < d-.6:
            px = mix(-60, ix-40, ease(u/(d-.7)))
            peixe(c, px, iy+math.sin(t*7)*16, .75, 0xff9d3d, 1, t)
            text(c, '!', px, iy-60, 70, AMARELO, INK, 9, ease((u-.5)/.2))
    medidor(c, 2900)
    letreiro(c, 'É UMA ISCA!', 360, 230, u-.3, 100, 0xffffff)
    if morde > .5: letreiro(c, 'NHAC!', 270, 960, u-d+.57, 120, 0xff5a3d)

def p_quatro(c, t, u, d):
    prof = mix(2900, 3800, ease(u/(d*.9)))
    with cam(c, 1.0+.08*ease(u/d), 360, 700):
        agua(c, t, prof, False)
        submarino(c, mix(120, 420, ease(u/d)), mix(420, 800, ease(u/d)), .9, t, 1.0, 16, mouth='o', eye=1.2)
        bolhas(c, t, mix(20, 320, ease(u/d)), mix(360, 740, ease(u/d)), 9, 300)
        for x, y, f in ((600, 420, 0), (80, 820, 2)): agua_viva(c, x, y-u*60, .5, t+f, 0x8ac8ff)
    medidor(c, prof)
    letreiro(c, '4.000 METROS', 360, 230, u-.6, 100, 0xffffff)

def p_titanic(c, t, u, d):
    with cam(c, 1.3-.3*ease(u/d), 360, 850):
        agua(c, t, 3800, False)
        fundo_abissal(c, t)
        titanic(c, 360, 950, .9, -7)
        sx = mix(-200, 330, ease(u/d))
        submarino(c, sx, 560, .62, t, 1.0, 24, mouth='o', eye=1.4, brow=.8, look=(1, 1))
    medidor(c, 3800)
    letreiro(c, 'O TITANIC', 360, 220, u-Q(6, 'Titanic')+.2, 120)
    selo(c, 'FICOU NESSA PROFUNDIDADE', 360, 350, u-.2, tam=40)

def p_navio(c, t, u, d):
    with cam(c, 1.5+.2*ease(u/d), 360+ease(u/d)*80-40, 900):
        agua(c, t, 3800, False)
        glow(c, 300, 850, 420, 0xfff3b0, .2)
        fundo_abissal(c, t)
        titanic(c, 360, 950, 1.05, -7)
        peixes(c, t, 3, 44, 720, 860, .45)
        bolhas(c, t, 470, 800, 6, 300)
    medidor(c, 3800)
    letreiro(c, 'AFUNDOU HÁ', 360, 220, u-Q(6, 'afundou')+.2, 96, 0xffffff)
    letreiro(c, 'MAIS DE 100 ANOS', 360, 340, u-Q(6, 'cem')+.3, 82)

def p_oito(c, t, u, d):
    prof = mix(3800, 8200, ease(u/(d*.9)))
    with cam(c, 1.0+.08*ease(u/d), 360, 700):
        agua(c, t, prof, False)
        for i in range(14):
            x = (i*97) % 700+10; y = (i*173-t*900) % 1400-80
            c.drawLine(x, y, x, y+90, P(0x9fdcff, .3, stroke=5))
        submarino(c, 360+math.sin(t*9)*6, 720, 1.05, t, 1.0, 10, mouth='grit', eye=1.2, brow=.5)
        bolhas(c, t, 250, 660, 10, 420)
    medidor(c, prof)
    letreiro(c, '8.000 METROS', 360, 220, u-Q(7, 'oito')+.3, 100, 0xffffff)
    letreiro(c, 'AINDA TEM PEIXE!', 360, 340, u-Q(7, 'ainda')+.2, 78)

def p_peixinho(c, t, u, d):
    with cam(c, 1.0+.18*ease(u/d), 360, 700):
        agua(c, t, 8200, False)
        peixe_fundo(c, mix(-160, 390, ease(u/1.1)), 700+math.sin(t*2.2)*24, 1.55, t, math.sin(t*2)*5)
        peixe_fundo(c, 640-u*30, 1010, .55, t+2)
        bolhas(c, t, 520, 640, 5, 260)
    medidor(c, 8200)
    letreiro(c, 'PEQUENO', 360, 210, u-Q(7, 'pequeno')+.2, 100, 0xffffff)
    letreiro(c, 'MOLINHO', 360, 320, u-Q(7, 'molinho')+.2, 92, 0xffc2d4)
    selo(c, 'QUASE TRANSPARENTE', 360, 1000, u-Q(7, 'quase')+.2, tam=48)

def p_peso(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 750, math.sin(t*36)*3):
        agua(c, t, 8200, False)
        aperta = .5+.5*math.sin(t*5)
        peixe_fundo(c, 390, 730, 1.3, t)
        for i in range(5):
            x = 150+i*108; y = 430+aperta*46
            forma(c, [(x-22, y-90), (x+22, y-90), (x+22, y), (x+44, y), (x, y+60), (x-44, y), (x-22, y)], 0x35b6ff, 7)
    medidor(c, 8200)
    letreiro(c, 'PESO ENORME', 360, 220, u-Q(7, 'peso')+.2, 100, 0xffffff)
    selo(c, 'E ELE NEM LIGA', 360, 1000, u-Q(7, 'aguenta')-.6, tam=50)

def p_toca(c, t, u, d):
    toca = Q(8, 'toca')
    k = ease(u/max(.5, toca))
    bate = max(0, u-toca)
    prof = mix(8200, 10935, k)
    with cam(c, 1.0+.1*ease(u/d), 360, 850, 0, math.sin(bate*40)*18*math.exp(-bate*5) if u > toca else 0):
        agua(c, t if u < toca else toca, prof, False)
        fundo_abissal(c, t)
        y = mix(380, 935, k)
        submarino(c, 360, y, 1.0, t, 1.0, 0, mouth='happy' if u > toca+.5 else 'o', eye=1.3)
        if u > toca:
            for i in range(14):
                a = math.pi+i*math.pi/13; q = min(1, bate*1.6)*230
                c.drawCircle(360+math.cos(a)*(150+q), 1040+math.sin(a)*q*.45, 34*(1-min(1, bate/1.6)), P(0x8a80a8, .7))
    medidor(c, prof)
    letreiro(c, 'FUNDO DO MAR!', 360, 230, u-toca, 96, 0x52e07a)
    selo(c, 'QUASE 11 MIL METROS', 360, 360, u-toca-.3, tam=48)

def everest(c, base, alt, larg=330, cx=390):
    topo = base-alt
    forma(c, [(cx-larg, base), (cx-larg*.42, base-alt*.55), (cx-larg*.2, base-alt*.48), (cx, topo), (cx+larg*.24, base-alt*.62), (cx+larg*.44, base-alt*.68), (cx+larg, base)], 0x8a7a9a, 8)
    forma(c, [(cx-larg*.13, base-alt*.66), (cx, topo), (cx+larg*.17, base-alt*.73), (cx+larg*.07, base-alt*.7), (cx, base-alt*.77), (cx-larg*.06, base-alt*.68)], 0xffffff, 6)

def p_everest(c, t, u, d):
    k = back(clamp((u-.3)/1.4))
    linha = 390                                  # superfície do mar
    fundo = 1060
    with cam(c, 1.0+.04*ease(u/d), 360, 750):
        vgrad(c, -60, H+60, [0x9fdcff, 0x9fdcff], -60, W+120)
        rect(c, -60, linha, W+120, H, P(0x14508f)); rect(c, -60, linha+300, W+120, H, P(0x0b2a5a)); c.drawLine(-60, linha, W+60, linha, P(0xffffff, stroke=9))
        altura = (fundo-linha)*8849/10935
        everest(c, fundo+(1-k)*800, altura)
        fundo_abissal(c, t)
        a = Q(8, 'sobrariam')
        if u > a-.2:
            z = ease((u-a+.2)/.4)
            y1 = fundo-altura
            for p_ in (P(INK, stroke=22), P(AMARELO, stroke=12)):
                c.drawLine(390, linha+8, 390, mix(linha+8, y1-4, z), p_); c.drawLine(300, linha+8, 480, linha+8, p_); c.drawLine(300, mix(linha+8, y1-4, z), 480, mix(linha+8, y1-4, z), p_)
            text(c, '2 km', 560, (linha+y1)/2+24, 66, AMARELO, INK, 10, z)
    medidor(c, 10935)
    letreiro(c, 'O EVEREST', 360, 200, u-Q(8, 'Everest')+.4, 100, 0xffffff)
    letreiro(c, 'CABERIA AQUI', 360, 300, u-Q(8, 'caberia')+.2, 82)

def lata(c, x, y, amasso):
    c.save(); c.translate(x, y)
    w, h = 90*(1-amasso*.5), 260*(1-amasso*.3)
    j = 46*amasso
    forma(c, [(-w, -h/2), (w, -h/2), (w-j, -h*.2), (w+j*.3, 0), (w-j*1.1, h*.22), (w, h/2), (-w, h/2), (-w+j, h*.18), (-w-j*.2, -h*.05), (-w+j*1.2, -h*.24)], 0xe2493f, 9)
    rect(c, -w*.55, -h*.1, w*1.1, h*.2, P(0xffffff), 10)
    oval(c, 0, -h/2, w, 18, P(0xd9dcec)); oval(c, 0, -h/2, w, 18, P(INK, stroke=7))
    c.restore()

def p_pressao(c, t, u, d):
    am = ease((u-Q(9, 'pressão')-.2)/1.3)
    with cam(c, 1.0+.1*ease(u/d), 360, 750, math.sin(t*40)*7*am):
        agua(c, t, 10935, False)
        glow(c, 360, 720, 330, 0x6fb8ff, .3)
        lata(c, 360, 730, am*.6)
        for lado, ang in ((-1, 90), (1, -90), (0, 180), (2, 0)):
            c.save(); c.translate(360, 730); c.rotate(ang)
            y = -330+am*80+math.sin(t*9)*10
            forma(c, [(-30, y-80), (30, y-80), (30, y), (60, y), (0, y+70), (-60, y), (-30, y)], 0x35b6ff, 8)
            c.restore()
    medidor(c, 10935)
    letreiro(c, '1.000 VEZES', 360, 230, u-Q(9, 'mil')+.3, 108, 0xff5a3d)
    selo(c, 'A PRESSÃO DA PRAIA', 360, 1010, u-Q(9, 'maior')+.2, tam=48)

def p_reforco(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 700):
        agua(c, t, 10935, False)
        fundo_abissal(c, t)
        for i in range(3):
            k = (t*1.1+i/3) % 1
            oval(c, 360, 780, 290+k*130, 210+k*100, P(0xfff3b0, (1-k)*.7, stroke=9))
        submarino(c, 340, 790, 1.3, t, 1.0, 0, mouth='happy')
    medidor(c, 10935)
    letreiro(c, 'SÓ COM SUBMARINO', 360, 220, u-.1, 74, 0xffffff)
    letreiro(c, 'MUITO REFORÇADO', 360, 330, u-Q(9, 'reforçado')+.4, 78)

def p_japensou(c, t, u, d):
    z = ease(u/d)
    with cam(c, 2.4-1.7*z, 360, 760):
        agua(c, t, 10935, False)
        for i, (x, y) in enumerate(((120, 420), (610, 560), (90, 940), (640, 1010))): glow(c, x+math.sin(t+i)*30, y, 26, 0x8affd0, .9)
        fundo_abissal(c, t)
        submarino(c, 345, 760, 1.0, t, .5, 0, mouth='flat', eye=1.3, brow=.6, look=(0, -1))
    letreiro(c, 'JÁ PENSOU?', 360, 230, u+.1, 124)
    selo(c, '11 KM DE ÁGUA EM CIMA', 360, 370, u-Q(10, 'todo')+.2, tam=42)

def p_conta(c, t, u, d):
    segue = Q(10, 'segue')
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        agua(c, t, 25)
        fundo_areia(c, t)
        for x, cor, s in ((80, 0xff5a8a, 1.2), (640, 0xff9d3d, 1.35)): coral(c, x, 1030, cor, t, s)
        peixes(c, t, 7, 12, 620, 1000)
        submarino(c, 340, 760+math.sin(t*2.6)*20, 1.15, t, mouth='happy')
    letreiro(c, 'VOCÊ IRIA?', 360, 180, u, 110, 0xffffff)
    selo(c, 'COMENTA AÍ', 360, 310, u-.5, 0x1d9e5a, 0xffffff, 60)
    botao_segue(c, 360, 440, u-segue+.2)

def A(n, p=None, k=0): return (W_(n, p, k) if p else L(n))-.12
PLANOS = [(0.0, p_entra), (W_(1, 'O', 1)-.12, p_janela), (A(1, 'encontrar'), p_abismo),
          (A(2), p_raso), (A(2, 'corais'), p_corais),
          (A(3), p_penumbra), (A(3, 'que'), p_algas),
          (A(4), p_mil), (A(4, 'e'), p_escuro),
          (A(5), p_luzes), (A(5, 'São'), p_animais), (A(5, 'como'), p_pescador), (A(5, 'para'), p_isca),
          (A(6), p_quatro), (A(6, 'onde'), p_titanic), (A(6, 'que'), p_navio),
          (A(7), p_oito), (A(7, 'Ele'), p_peixinho), (A(7, 'e', 1), p_peso),
          (A(8), p_toca), (A(8, 'O'), p_everest),
          (A(9), p_pressao), (A(9, 'por'), p_reforco),
          (A(10), p_japensou), (A(10, 'Me'), p_conta)]

# os tempos das falas passam a contar a partir do início de cada plano
INICIO = 0.0
def Q(n, p, k=0): return W_(n, p, k)-INICIO
def _plano(a, fn):
    def f(c, t, u, d):
        global INICIO
        INICIO = a; fn(c, t, u, d)
    return f
SCENES = [(a, _plano(a, fn)) for a, fn in PLANOS]

def CAPA(c):
    agua(c, .5, 1500, False)
    pescador(c, 560, 930, 1.0, .5, .5)
    submarino(c, 260, 640, 1.05, .4, 1.0, 12, mouth='o', eye=1.45, brow=.9, look=(1, 1))
    letreiro(c, 'O FUNDO', 360, 200, 1.0, 150, 0xffffff)
    letreiro(c, 'DO MAR', 360, 360, 1.0, 150)
    letreiro(c, 'O QUE TEM LÁ?', 360, 1100, 1.0, 92, 0xff5a3d)

def SONS():
    return [('baque', .1), ('pop', W_(1, 'descer')), ('pop', W_(1, 'encontrar')), (660, W_(2, 'claro')), (784, W_(2, 'corais')),
            (523, W_(3, 'duzentos')), (330, W_(3, 'algas')), (392, W_(4, 'mil')), ('baque', W_(4, 'escuro')),
            (880, W_(5, 'luzinhas')), (988, W_(5, 'produzem')), ('pop', W_(5, 'lanterna')), ('baque', W_(5, 'comida')),
            (392, W_(6, 'quatro')), ('baque', W_(6, 'Titanic')), (330, W_(7, 'oito')), (880, W_(7, 'pequeno')), ('pop', W_(7, 'peso')),
            ('baque', W_(8, 'toca')), ('pop', W_(8, 'Everest')), (660, W_(8, 'sobrariam')), ('baque', W_(9, 'pressão')),
            ('pop', W_(9, 'reforçado')), ('baque', W_(10, 'Já')), (660, W_(10, 'conta'))] + final()
