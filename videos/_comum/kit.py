# Cenários e ajudas compartilhados pelos vídeos. Uso no cenas.py: carrega(AQUI/'kit.py')
BRANCO, VERMELHO, VERDE_T, ROXO, AZUL_C = 0xffffff, 0xff5a3d, 0x52e07a, 0xc08bff, 0xbfefff

def A(n, p=None, k=0): return (W_(n, p, k) if p else L(n))-.12

INICIO = 0.0
def Q(n, p, k=0): return W_(n, p, k)-INICIO
def montar(planos):
    def plano(a, fn):
        def f(c, t, u, d):
            global INICIO
            INICIO = a; fn(c, t, u, d)
        return f
    return [(a, plano(a, fn)) for a, fn in planos]

def raios(c, t, c0, c1, cx=360, cy=700):
    vgrad(c, -60, H+60, [c0, c1], -60, W+120)
    for i in range(12):
        a = i*TAU/12+t*.25
        c.drawLine(cx+math.cos(a)*220, cy+math.sin(a)*220, cx+math.cos(a)*760, cy+math.sin(a)*760, P(0xffffff, .12, stroke=44))

def chao(c, y, cor, listras=None):
    rect(c, -60, y, W+120, H, P(cor)); c.drawLine(-60, y, W+60, y, P(INK, stroke=8))
    if listras:
        for d in (90, 200): c.drawLine(-60, y+d, W+60, y+d, P(listras, stroke=5))

def janela(c, x, y, w, h, t, noite=False):
    caixa(c, x, y, w, h, 0x0c1238 if noite else 0x9fdcff, 12, 10)
    if noite:
        for i in range(12): c.drawCircle(x+20+(i*67) % (w-40), y+20+(i*43) % (h-40), 2.5, P(0xffffff, .5+.5*abs(math.sin(t*2+i))))
        c.drawCircle(x+w*.7, y+h*.28, 24, P(0xf4f6ff))
    else:
        c.drawCircle(x+w*.72, y+h*.3, 30, P(0xffe14d)); c.drawCircle(x+w*.72, y+h*.3, 30, P(INK, stroke=4))
    c.drawLine(x+w/2, y, x+w/2, y+h, P(INK, stroke=8)); c.drawLine(x, y+h/2, x+w, y+h/2, P(INK, stroke=8))
    for bx in (x-6, x+w+6): forma(c, [(bx-22, y-14), (bx+22, y-14), (bx+22+math.sin(t*1.4+bx)*8, y+h+26), (bx-22, y+h+26)], 0xe2493f, 6)
    c.drawLine(x-44, y-14, x+w+44, y-14, P(INK, stroke=13))

def quadro(c, x, y):
    caixa(c, x, y, 190, 145, 0xfff6d0, 10, 9); forma(c, [(x+16, y+127), (x+74, y+48), (x+118, y+100), (x+146, y+70), (x+174, y+127)], 0x52c95a, 5); c.drawCircle(x+150, y+34, 16, P(0xffd83d))

def sala(c, t, noite=False, parede=None, sofa=True, deco=True):
    cores = parede or ([0x2b2460, 0x3d3478] if noite else [0xffd08a, 0xffe6b8])
    vgrad(c, -60, H+60, cores, -60, W+120)
    for x in range(0, 720, 90): rect(c, x, -60, 40, 1000, P(0xffffff, .05 if noite else .16))
    janela(c, 390, 440, 250, 260, t, noite)
    if deco:
        quadro(c, 70, 440)
        caixa(c, 60, 700, 240, 22, 0x9c5f34, 6, 6)
        for i, (cor, h) in enumerate(((0x3d8bff, 68), (0xe2493f, 84), (0x52c95a, 60), (0xc08bff, 76))): caixa(c, 76+i*30, 700-h, 26, h, cor, 4, 5)
    chao(c, 940, 0x8a5a3c, 0x6b3f2c)
    if sofa:
        caixa(c, 20, 800, 300, 150, 0x3d8bff, 50, 8); caixa(c, 0, 870, 70, 130, 0x2f6fd0, 30, 8); caixa(c, 270, 870, 70, 130, 0x2f6fd0, 30, 8)
        caixa(c, 50, 890, 240, 90, 0x5aa0ff, 26, 8)
    oval(c, 360, 1100, 290, 56, P(0x2fd0c8)); oval(c, 360, 1100, 290, 56, P(INK, stroke=7))

def cozinha(c, t):
    vgrad(c, -60, H+60, [0xbfe8d8, 0xe8fbe8], -60, W+120)
    for x in range(-60, 780, 90): c.drawLine(x, -60, x, 940, P(0xffffff, .5, stroke=4))
    for y in range(400, 940, 90): c.drawLine(-60, y, 780, y, P(0xffffff, .5, stroke=4))
    for i in range(3): caixa(c, 30+i*150, 430, 140, 190, 0xffb52e, 12, 8); c.drawCircle(150+i*150, 525, 8, P(INK))
    caixa(c, 500, 480, 190, 470, 0xd9e4f5, 20, 8); c.drawLine(500, 640, 690, 640, P(INK, stroke=8)); caixa(c, 524, 670, 18, 100, 0x8a93b8, 8, 5)
    caixa(c, -60, 770, 520, 40, 0x8a5a3c, 8, 8)
    for i in range(3): caixa(c, -20+i*160, 810, 150, 140, 0xd9995a, 10, 7); c.drawCircle(55+i*160, 850, 9, P(INK))
    chao(c, 950, 0xd9995a, 0xc0804a)

def zz(c, t, x, y):
    for i in range(3):
        k = (t*.6+i/3) % 1
        text(c, 'z', x+k*70, y-k*130, 40+k*40, AZUL_C, INK, 8, 1-k)

def regua_v(c, x, y0, y1, k, txt, tx):
    if k <= 0: return
    y = mix(y0, y1, ease(k))
    for p_ in (P(INK, stroke=22), P(AMARELO, stroke=11)):
        c.drawLine(x, y0, x, y, p_); c.drawLine(x-30, y0, x+30, y0, p_); c.drawLine(x-30, y, x+30, y, p_)
    text(c, txt, tx, (y0+y1)/2+22, 60, AMARELO, INK, 10, ease(k))

def coracao(c, x, y, s, t, bate=True, cara=True):
    z = s*(1+(.09*max(0, math.sin(t*8)) if bate else 0))
    c.save(); c.translate(x, y); c.scale(z, z)
    h = skia.Path(); h.moveTo(0, 90); h.cubicTo(-170, -20, -100, -150, 0, -60); h.cubicTo(100, -150, 170, -20, 0, 90)
    c.drawPath(h, P(0xe2493f)); c.drawPath(h, P(INK, stroke=8))
    quad(c, (-84, -50), (-70, -90), (-36, -88), P(0xffffff, .6, stroke=10))
    if cara:
        for dx in (-32, 32): c.drawCircle(dx, -26, 17, P(0xffffff)); c.drawCircle(dx, -26, 17, P(INK, stroke=4)); c.drawCircle(dx, -23, 8, P(INK))
        quad(c, (-30, 8), (0, 38), (30, 8), P(INK, stroke=8))
    c.restore()

def fim_perguntas(c, t, u, l1, l2, n_linha):
    """letreiro da pergunta, selo de comentar e botão de seguir"""
    letreiro(c, l1, 360, 170, u, 96, BRANCO)
    letreiro(c, l2, 360, 285, u-.3, 88)
    selo(c, 'COMENTA AÍ', 360, 410, u-.6, 0x1d9e5a, BRANCO, 56)
    botao_segue(c, 360, 520, u-Q(n_linha, 'segue')+.2)

def maria(c, x, y, s, t, **kw):
    """a amiga do Zé: cabelo comprido, laço e blusa lilás, sem chapéu"""
    global SHIRT, SCARF
    cabelo = 0x6b3a22
    face = dict(kw); face['hat'] = False
    hx = x+s*face.get('lean', 0)*1.1*(-1 if face.get('flip') else 1)
    hy = y-s*(318-face.get('crouch', 0))
    c.save(); c.translate(hx, hy); c.scale(s, s)
    p = skia.Path(); p.moveTo(-74, -10); p.cubicTo(-90, -100, 90, -100, 74, -10)
    p.cubicTo(82, 50, 108, 90, 92, 132); p.quadTo(62, 116, 40, 130); p.lineTo(-40, 130); p.quadTo(-62, 116, -92, 132)
    p.cubicTo(-108, 90, -82, 50, -74, -10); p.close()
    blob(c, p, cabelo)
    c.restore()
    antes = SHIRT, SCARF
    SHIRT, SCARF = 0x9b6fd6, 0xff6fb5
    try: guy(c, x, y, s, t, **face)
    finally: SHIRT, SCARF = antes
    c.save(); c.translate(hx, hy); c.scale(s, s)
    f = skia.Path(); f.moveTo(-63, -4); f.cubicTo(-80, -92, 80, -92, 63, -4); f.cubicTo(48, -38, 22, -48, 6, -46); f.cubicTo(-12, -30, -40, -28, -63, -4); f.close()
    blob(c, f, cabelo)
    for lado in (-1, 1):
        forma(c, [(34, -62), (34+lado*34, -84), (34+lado*34, -44)], 0xff6fb5, 5)
    c.drawCircle(34, -62, 11, P(0xff6fb5)); c.drawCircle(34, -62, 11, P(INK, stroke=4))
    c.restore()

def amigo(c, x, y, s, t, **kw):
    """um amigo do Zé: cabelo curto e camisa azul, sem chapéu"""
    global SHIRT, SCARF
    face = dict(kw); face['hat'] = False
    antes = SHIRT, SCARF
    SHIRT, SCARF = 0x3d8bff, 0x35b56a
    try: guy(c, x, y, s, t, **face)
    finally: SHIRT, SCARF = antes
    c.save(); c.translate(x, y-s*(318-face.get('crouch', 0))); c.scale(s, s)
    f = skia.Path(); f.moveTo(-62, -12); f.cubicTo(-78, -86, -20, -92, -6, -76); f.cubicTo(6, -98, 34, -88, 36, -74); f.cubicTo(70, -78, 74, -36, 62, -12)
    f.cubicTo(46, -44, 14, -40, 0, -42); f.cubicTo(-18, -38, -44, -44, -62, -12); f.close()
    blob(c, f, 0x2a1d16)
    c.restore()
