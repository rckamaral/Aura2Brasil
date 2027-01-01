carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'abertura.mp4'

def jarro(c, x, y, s, brilho=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if brilho > 0: glow(c, 0, -90, 260, 0xffc93d, .7*brilho)
    p = skia.Path(); p.moveTo(-52, -190); p.cubicTo(-150, -120, -110, 0, -50, 0); p.lineTo(50, 0); p.cubicTo(110, 0, 150, -120, 52, -190); p.close()
    c.drawPath(p, P(0xc8743a)); c.drawPath(p, P(INK, stroke=9))
    caixa(c, -66, -222, 132, 40, 0xa85a28, 14, 8)
    caixa(c, -48, -120, 96, 56, 0xfff1d6, 12, 6); text(c, 'MEL', 0, -78, 44, INK, 0xfff1d6, 0)
    c.restore()

def cova(c, t):
    ceu_dia(c, t)
    for i, (y, cor) in enumerate(((820, 0xd9a86a), (940, 0xb9804a), (1070, 0x8f5c34))):
        rect(c, -60, y, W+120, H, P(cor)); linha(c, (-60, y), (W+60, y), INK, 7)
    for i in range(22): c.drawCircle((i*137) % 720, 850+(i*71) % 380, 6+(i % 3)*3, P(0x6b3f2c, .55))

def p_cava(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 900):
        cova(c, t)
        jarro(c, 500, 1090, .95)
        forma(c, [(380, 1100), (420, 990+20*ease(u/d)), (610, 1010+30*ease(u/d)), (640, 1100)], 0x8f5c34, 7)
        guy(c, 200, 1090, .85, t, mouth='o', eye=1.3, look=(1, .5), hr=(150, -170+math.sin(t*14)*26))
        for i in range(6):
            k = (t*1.8+i/6) % 1; bola(c, 340+k*90+i*6, 930-math.sin(k*math.pi)*90, 9, 0xd9a86a, 4)
    letreiro(c, 'ESCAVAÇÕES', 360, 190, u+.15, 100, BRANCO)
    letreiro(c, 'ANTIGAS', 360, 310, u-.35, 118)

def p_achado(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        raios(c, t, 0x8a4a12, 0xffb52e, 360, 850)
        chao(c, 1100, 0x8f5c34)
        jarro(c, 360, 1095, 2.0+.1*math.sin(t*3), 1.0)
    letreiro(c, 'MEL COM', 360, 210, u, 108, BRANCO)
    letreiro(c, 'MILHARES DE ANOS', 360, 330, u-Q(1, 'milhares')+.3, 84)

def p_prova(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        cova(c, t)
        jarro(c, 530, 1100, 1.1, .7)
        guy(c, 250, 1100-abs(math.sin(u*6))*22, 1.05, t, mouth='happy', hr=(100, -300), hl=(-140, -260))
    letreiro(c, 'AINDA DAVA', 360, 210, u, 108, BRANCO)
    letreiro(c, 'PRA COMER!', 360, 330, u-.25, 108, VERDE_T)

PLANOS = [(0.0, p_cava), (A(1, 'mel'), p_achado), (A(1, 'ainda'), p_prova)]
SCENES = montar(PLANOS)

def CAPA(c): p_achado(c, 1.0, 2.0, 3.0)
def SONS(): return sons(PLANOS)[:-len(final())] if final() else sons(PLANOS)
