SAIDA = 'trecho.mp4'

def abelha(c, x, y, s, t, fase=0.0, lado=1):
    c.save(); c.translate(x, y); c.scale(s*lado, s); c.rotate(math.sin(t*5+fase)*6)
    bate = math.sin(t*34+fase)*8
    for dx in (-14, 14): oval(c, dx, -42+bate, 15, 30, P(0xdfe8ff, .92)); oval(c, dx, -42+bate, 15, 30, P(INK, stroke=4))
    for dx in (-18, 4, 26): c.drawLine(dx, 24, dx+4, 44, P(INK, stroke=6))
    forma(c, [(-44, -8), (-66, 2), (-44, 12)], INK, 0)
    oval(c, 0, 0, 48, 34, P(0xffc62e))
    clip = skia.Path(); clip.addOval(skia.Rect.MakeXYWH(-48, -34, 96, 68))
    c.save(); c.clipPath(clip, True)
    for dx in (-22, 4): rect(c, dx, -40, 14, 80, P(INK))
    c.restore(); oval(c, 0, 0, 48, 34, P(INK, stroke=6))
    c.drawCircle(46, -4, 26, P(0xffd84d)); c.drawCircle(46, -4, 26, P(INK, stroke=6))
    for dx in (40, 58): c.drawCircle(dx, -10, 8, P(0xffffff)); c.drawCircle(dx+2, -10, 4, P(INK))
    quad(c, (38, 6), (48, 15), (58, 6), P(INK, stroke=4))
    for dx in (38, 56): c.drawLine(dx, -28, dx+6, -50, P(INK, stroke=4)); c.drawCircle(dx+6, -52, 5, P(INK))
    c.restore()

def jardim(c, t):
    ceu_dia(c, t)
    rect(c, -60, 900, W+120, H, P(0x8ed16a)); c.drawLine(-60, 900, W+60, 900, P(INK, stroke=7))

def s1(c, t, u, d):
    dois = Q(1, 'dois')
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        jardim(c, t)
        r = random.Random(5)
        n = int(12+38*ease(u/(dois+.8)))
        pts = sorted(((r.uniform(10, 710), r.uniform(960, 1240)) for _ in range(50)), key=lambda p: p[1])
        for i, (x, y) in enumerate(pts[:n]):
            flor(c, x, y, (0xff6fb5, 0xff5a3d, 0x7ad0ff, 0xc08bff)[i % 4], 0, .55+(y-960)/600)
        for i in range(6):
            abelha(c, 360+math.cos(t*1.6+i*1.05)*(150+i*22), 640+math.sin(t*2.2+i*1.7)*150, .8, t, i, 1 if math.sin(t*1.6+i*1.05) < 0 else -1)
    letreiro(c, 'MEIO QUILO DE MEL =', 360, 150, u-.2, 64, 0xffffff)
    letreiro(c, '2 MILHÕES', 360, 270, u-dois+.2, 120)
    letreiro(c, 'DE FLORES', 360, 390, u-dois-.2, 96, 0xffffff)

def s2(c, t, u, d):
    menos = Q(2, 'menos')
    with cam(c, 1.0+.09*ease(u/d), 360, 760):
        jardim(c, t)
        abelha(c, 250+math.sin(t*2)*30, 560+math.sin(t*3)*20, 2.0, t)
        k = pop((u-menos+.4)/.4)
        if k > 0:
            c.save(); c.translate(440, 860); c.scale(k, k); c.rotate(-8)
            c.drawLine(40, 0, 210, 0, P(INK, stroke=40)); c.drawLine(40, 0, 210, 0, P(0xc9d3ea, stroke=26))
            oval(c, -20, 0, 80, 46, P(0xc9d3ea)); oval(c, -20, 0, 80, 46, P(INK, stroke=8))
            oval(c, -20, 4, 34, 17, P(0xffa81f)); oval(c, -28, -1, 9, 5, P(0xfff1a8))
            c.restore()
        guy(c, 190, 1085, .55, t, mouth='o' if u > menos else 'smile', look=(.7, -.6))
    letreiro(c, 'UMA ABELHA', 360, 150, u-.1, 100, 0xffffff)
    letreiro(c, 'A VIDA INTEIRA:', 360, 260, u-Q(2, 'vida')+.2, 80, 0xffffff)
    letreiro(c, 'MENOS DE 1 COLHER', 360, 375, u-menos+.1, 76)

SCENES = [(0.0, s1), (L(2)-.1, s2)]

def SONS():
    return [('pop', .1), (784, W_(1, 'dois')), ('pop', L(2)), ('pop', W_(2, 'menos'))]

def CAPA(c):
    vgrad(c, -60, H+60, [0x3b1d66, 0x6a2f8f, 0xb35a2e], -60, W+120)
    glow(c, 450, 720, 420, 0xffc93d, .6)
    rect(c, -60, 930, W+120, H, P(0x4a2a3c)); c.drawLine(-60, 930, W+60, 930, P(INK, stroke=7))
    caixa(c, 340, 590, 250, 340, 0xffb21f, 46, 10)
    caixa(c, 360, 540, 210, 62, 0xe2493f, 18, 9)
    caixa(c, 390, 700, 150, 90, 0xfff1d6, 16, 7); text(c, 'MEL', 465, 767, 66, INK, 0xfff1d6, 0)
    c.drawLine(375, 640, 375, 860, P(0xfff1a8, .8, stroke=20))
    abelha(c, 560, 490, 1.0, .1, 0, -1)
    guy(c, 190, 930, .9, .4, mouth='o', eye=1.45, brow=1.0, look=(1, -.3), hl=(-130, -250), hr=(150, -270))
    letreiro(c, 'MEL DE', 360, 240, 1.0, 120, 0xffffff)
    letreiro(c, 'MILHARES DE ANOS?', 360, 385, 1.0, 92)
    letreiro(c, 'AINDA PRESTA?', 360, 1030, 1.0, 84, 0xff5a3d)
