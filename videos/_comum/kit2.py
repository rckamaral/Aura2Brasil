# Ajudas do segundo lote. Uso: carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')

def tit(c, u, a, b=None, ca=BRANCO, cb=AMARELO, y=200):
    for i, (s, cor) in enumerate(((a, ca), (b, cb))):
        if s:
            tam = min(108, int(108*640/max(1, skia.Font(TF, 108).measureText(s))))
            letreiro(c, s, 360, y+i*118, u-i*.3, tam, cor)

def rua(c, t):
    ceu_dia(c, t)
    for i, (x, w, h, cor) in enumerate(((-20, 170, 380, 0xffb8a0), (170, 150, 280, 0xb8d8ff), (340, 180, 430, 0xfff0a8), (540, 200, 320, 0xc8f0c0))):
        predio(c, x, 960, w, h, cor, i+3)
    chao(c, 960, 0x6b6f82)

def campo(c, t, noite=False):
    if noite:
        vgrad(c, -60, H+60, [0x0c1650, 0x2b2a6e, 0x5a3f9e], -60, W+120)
        for x, y, r, f in ESTRELAS[:90]: c.drawCircle(x, y, r, P(0xffffff, .3+.5*abs(math.sin(t*2+f))))
    else:
        ceu_dia(c, t)
    chao(c, 960, 0x2f6a4a if noite else 0x8ed16a)
    for x, s in ((50, 1.6), (670, 1.9)): arvore(c, x, 1000, s)

def bola(c, x, y, r, cor, borda=8):
    c.drawCircle(x, y, r, P(cor))
    if borda: c.drawCircle(x, y, r, P(INK, stroke=borda))

def elipse(c, x, y, rx, ry, cor, borda=8):
    oval(c, x, y, rx, ry, P(cor)); oval(c, x, y, rx, ry, P(INK, stroke=borda))

def linha(c, a, b, cor=INK, esp=10):
    c.drawLine(a[0], a[1], b[0], b[1], P(cor, stroke=esp))

def cama(c, t, x=360):
    caixa(c, x-270, 960, 540, 120, 0x9c5f34, 16, 8); caixa(c, x-220, 930, 460, 90, 0x3d8bff, 26, 8)

def banheiro(c, t):
    vgrad(c, -60, H+60, [0x8fd8e8, 0xd8f6fa], -60, W+120)
    for x in range(-60, 780, 80): linha(c, (x, -60), (x, 960), 0xffffff, 4)
    for y in range(400, 960, 80): linha(c, (-60, y), (780, y), 0xffffff, 4)
    chao(c, 960, 0x6fb8c8)

def relogio(c, x, y, r, t, vel=1.0):
    bola(c, x, y, r, 0xffffff, 10)
    for v, k in ((vel, .72), (vel/12, .48)):
        linha(c, (x, y), (x+math.cos(t*v*TAU-math.pi/2)*r*k, y+math.sin(t*v*TAU-math.pi/2)*r*k), INK, 10)

def coisa_voa(c, x, y, t, i, desenha):
    c.save(); c.translate(x+math.sin(t*1.7+i)*26, y+math.sin(t*2.3+i*2)*30); c.rotate(math.sin(t+i)*40)
    desenha(c); c.restore()

def fim(fundo, l1, l2, n=9, extra=None):
    def f(c, t, u, d):
        with cam(c, 1.0+.08*ease(u/d), 360, 850):
            fundo(c, t)
            if extra: extra(c, t, u)
            guy(c, 290, 1085-abs(math.sin(u*5))*30, 1.05, t, mouth='happy', hr=(120, -320+math.sin(t*9)*22), hl=(-130, -190))
        fim_perguntas(c, t, u, l1, l2, n)
    return f

def sons(planos):
    return [(('pop', 660, 'baque', 'pop', 523)[i % 5], a+.15) for i, (a, _) in enumerate(planos[1:])]+final()
