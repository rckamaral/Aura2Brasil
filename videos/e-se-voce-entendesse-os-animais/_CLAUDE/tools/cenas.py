carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-voce-entendesse-os-animais_v01.mp4'

def balao(c, x, y, txt, u, tam=46, cor=0xffffff):
    k = back(clamp(u/.3))
    if u <= 0: return
    w = skia.Font(TF, tam).measureText(txt)+60
    c.save(); c.translate(x, y); c.scale(k, k)
    forma(c, [(-30, 36), (20, 36), (-44, 90)], cor, 7)
    caixa(c, -w/2, -48, w, 96, cor, 44, 8); text(c, txt, 0, tam*.35, tam, INK, cor, 0)
    c.restore()

def passaro(c, x, y, s, t, cor=0x3d8bff):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-12, 14): linha(c, (dx, 30), (dx, 62), 0xffa52e, 9)
    forma(c, [(-40, 0), (-96, -24), (-92, 20)], cor, 6)
    elipse(c, 0, 0, 50, 40, cor, 7); bola(c, 36, -34, 30, cor, 7)
    ab = 6+6*abs(math.sin(t*9))
    forma(c, [(62, -44), (94, -36-ab), (64, -32)], 0xffa52e, 5); forma(c, [(62, -30), (90, -26+ab*.4), (60, -20)], 0xffa52e, 5)
    bola(c, 44, -40, 9, 0xffffff, 3); c.drawCircle(46, -40, 4, P(INK))
    c.restore()

def abelha(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    a = abs(math.sin(t*30))
    for dx in (-14, 16): elipse(c, dx, -38, 20, 30*(.5+a*.5), 0xe8faff, 5)
    elipse(c, 0, 0, 52, 36, 0xffd83d, 7)
    for dx in (-18, 8): linha(c, (dx, -32), (dx, 32), INK, 11)
    bola(c, 36, -6, 9, 0xffffff, 4); c.drawCircle(38, -6, 4, P(INK))
    c.restore()

def gato(c, x, y, s, t, mia=True):
    cor = 0xf29a3d
    c.save(); c.translate(x, y); c.scale(s, s)
    quad(c, (70, -20), (170, -40), (130+math.sin(t*3)*20, -160), P(INK, stroke=36)); quad(c, (70, -20), (170, -40), (130+math.sin(t*3)*20, -160), P(cor, stroke=22))
    elipse(c, 0, -60, 90, 100, cor); oval(c, 0, -30, 46, 60, P(0xffe0b0))
    for dx in (-36, 36): elipse(c, dx, 34, 28, 20, cor, 7)
    for dx in (-1, 1): forma(c, [(dx*84, -190), (dx*92, -300), (dx*26, -238)], cor, 8)
    bola(c, 0, -190, 90, cor)
    for dx in (-34, 34): elipse(c, dx, -206, 17, 24, 0x9fe04a, 5); elipse(c, dx, -206, 6, 19, INK, 1)
    forma(c, [(-12, -172), (12, -172), (0, -160)], 0xff7a9a, 4)
    ab = 8+22*abs(math.sin(t*7)) if mia else 4
    elipse(c, 0, -140, 22, ab, 0x7a1f2a, 6)
    for dx in (-1, 1):
        for dy in (-8, 12): linha(c, (dx*40, -156+dy), (dx*128, -168+dy*2), INK, 4)
    c.restore()

def golfinho(c, x, y, s, t, d=1, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s*d, s)
    cor = 0x8fb8d8
    forma(c, [(-130, 0), (-200, -50+math.sin(t*6)*14), (-176, 4), (-200, 50+math.sin(t*6)*14)], cor, 8)
    forma(c, [(-30, -52), (-16, -130), (44, -56)], cor, 8)
    elipse(c, 0, 0, 150, 66, cor); oval(c, 20, 34, 110, 28, P(0xeef6fc))
    forma(c, [(126, -22), (222, 6), (124, 26)], cor, 8); bola(c, 80, -18, 11, 0xffffff, 4); c.drawCircle(83, -18, 6, P(INK))
    c.restore()

def formiga_(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(3):
        for l in (-1, 1): linha(c, (-20+i*20, 0), (-34+i*34+math.sin(t*14+i)*6, 46 if l > 0 else 30), INK, 8)
    for dx, r in ((-58, 36), (0, 26), (50, 34)): bola(c, dx, -8, r, 0x5a2a1a, 7)
    for dx in (40, 66): bola(c, dx, -18, 10, 0xffffff, 3); c.drawCircle(dx+2, -18, 5, P(INK))
    for dx in (44, 68): quad(c, (dx, -40), (dx, -80), (dx+26, -86+math.sin(t*8+dx)*6), P(INK, stroke=6))
    c.restore()

def p_acorda(c, t, u, d):
    k = u > Q(1, 'cachorro')-.3
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        sala(c, t, False, sofa=False); cama(c, t, 300)
        guy(c, 270, 960, 1.0, t, mouth='o' if k else 'flat', eye=1.5 if k else .3, brow=.9 if k else 0, sombra=False)
        cachorro(c, 520, 1050-abs(math.sin(t*4))*20*k, 2.0, 0, t)
        if u > .8: balao(c, 470, 760, 'CADÊ MINHA COMIDA?', u-.8, 34)
    if not k: tit(c, u+.15, 'QUEM ESTÁ', 'RECLAMANDO?')
    else: tit(c, u-Q(1, 'cachorro')+.3, 'O CACHORRO?!', ca=VERMELHO)

def p_todos(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        campo(c, t)
        guy(c, 360, 1085, 1.0, t, mouth='o', eye=1.4, hl=(-110, -330), hr=(110, -330))
        passaro(c, 120, 640, .9, t); gato(c, 600, 1060, .6, t); abelha(c, 590, 620, .9, t)
        for i, (x, y, txt) in enumerate(((180, 540, 'OI!'), (560, 500, 'BZZ, OI'), (570, 780, 'ME DÁ!'), (140, 850, 'EI, ZÉ'))):
            balao(c, x, y, txt, u-.4-i*.5, 40)
    tit(c, u-.1, 'ELES NÃO', 'PARAM!')

def p_nariz(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        rua(c, t)
        cachorro(c, 360, 960, 3.2, 0, t)
        for i, cor in enumerate((0x9fd04a, 0xff9ab8, 0xffd83d)):
            for j in range(6):
                k = (t*.6+j/6) % 1; x = mix(80+i*280, 320, k); y = 560+i % 2*90+math.sin(k*9+i)*30+k*300
                c.drawCircle(x, y, 14*(1-k*.5), P(cor, .85))
        balao(c, 360, 560, 'PIZZA! GATO! XIXI!', u-Q(3, 'cheirou'), 38)
    tit(c, u-.1, 'SUPER NARIZ')

def p_canto(c, t, u, d):
    meu = u > Q(4, 'avisando')-.2
    with cam(c, 1.0+.14*ease(u/d), 360, 750):
        ceu_dia(c, t)
        linha(c, (-60, 850), (780, 800), 0x8a5a3c, 46)
        for x, y in ((80, 820), (180, 880), (640, 780), (560, 850)): elipse(c, x, y, 46, 24, 0x52c95a, 5)
        passaro(c, 380, 740, 2.0, t)
        for i in range(4):
            k = (t*.7+i*.25) % 1; nx, ny = 480+k*200, 660-k*180+math.sin(k*9)*20
            elipse(c, nx, ny, 20, 15, AMARELO, 5); linha(c, (nx+18, ny), (nx+18, ny-58), INK, 9); linha(c, (nx+18, ny-58), (nx+42, ny-40), INK, 9)
        if meu: balao(c, 300, 520, 'ESSE GALHO É MEU!', u-Q(4, 'avisando')+.2, 42)
    tit(c, u-.1, 'NÃO É SÓ', 'ALEGRIA')

def p_danca(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        campo(c, t)
        for x, cor in ((560, 0xff6fb5), (650, 0xc08bff)):
            linha(c, (x, 1070), (x, 960), 0x3f9e4a, 12)
            for i in range(6): bola(c, x+math.cos(i)*26, 940+math.sin(i)*26, 20, cor, 4)
            bola(c, x, 940, 16, 0xffd83d, 4)
        for i in range(40):
            a = i/40*TAU; c.drawCircle(300+math.sin(a)*170, 680+math.sin(a*2)*80, 6, P(0xffffff, .8))
        a = u*2.6
        abelha(c, 300+math.sin(a)*170, 680+math.sin(a*2)*80, 1.3, t)
        abelha(c, 120, 860, .9, t+1); abelha(c, 430, 900, .9, t+2)
        if u > Q(5, 'direção'):
            linha(c, (360, 520), (600, 860), AMARELO, 16); forma(c, [(600, 860), (556, 838), (594, 806)], AMARELO, 5)
    tit(c, u-.1, 'A DANÇA', 'DA ABELHA')

def p_golfinho(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        vgrad(c, -60, H+60, [0x2aa7e0, 0x062a4f], -60, W+120)
        golfinho(c, 220+math.sin(t)*30, 650+math.sin(t*2)*30, 1.0, t, 1, -8)
        golfinho(c, 500-math.sin(t)*30, 920-math.sin(t*2)*30, 1.0, t+1, -1, 8)
        balao(c, 480, 540, 'EU SOU A BIA!', u-.6, 40); balao(c, 250, 820, 'E EU, O LÉO!', u-1.4, 40)
    tit(c, u-.1, 'CADA UM TEM', 'SEU NOME')

def p_gato(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 850):
        sala(c, t)
        gato(c, 470, 1080, 1.25, t, True)
        guy(c, 180, 1085, .95, t, mouth='happy', look=(1, 0))
        balao(c, 430, 560, 'MIAU! É COM VOCÊ', u-.8, 40)
    tit(c, u-.1, 'O MIAU É', 'PRA VOCÊ')

def p_louca(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        cozinha(c, t)
        for i in range(6): elipse(c, 250+math.sin(i)*14, 760-i*24, 110, 24, (0xffffff, 0xbfefff)[i % 2], 7)
        formiga_(c, 260, 640+math.sin(t*3)*5, 1.0, t)
        guy(c, 560, 1085, 1.0, t, mouth='grit', eye=.5, brow=-.6, hl=(-60, -340), hr=(60, -340))
        balao(c, 300, 500, 'QUE BAGUNÇA, HEIN?', u-Q(8, 'formiga')+.2, 38)
    tit(c, u-.1, 'SILÊNCIO,', 'POR FAVOR!')

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        sala(c, t)
        cachorro(c, 520, 1040, 1.9, 0, t); gato(c, 230, 1070, .75, t)
        balao(c, 520, 800, 'ELE RONCA...', u-.8, 40); balao(c, 230, 650, 'E DEMORA!', u-1.6, 40)
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)

def ex(c, t, u): cachorro(c, 570, 1060, 1.6, 0, t)

PLANOS = [(0.0, p_acorda), (A(2), p_todos), (A(3), p_nariz), (A(4), p_canto), (A(5), p_danca), (A(6), p_golfinho),
          (A(7), p_gato), (A(8), p_louca), (A(9), p_japensou), (A(9, 'Me'), fim(sala, 'QUAL ANIMAL', 'VOCÊ OUVIRIA?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    sala(c, .5, False, sofa=False)
    cachorro(c, 520, 1050, 2.6, 0, .4); guy(c, 220, 1150, 1.1, .4, mouth='o', eye=1.5, brow=1.0)
    balao(c, 440, 620, 'CADÊ A COMIDA?', 1.0, 46)
    tit(c, 1.0, 'OS ANIMAIS', 'FALAM!', y=190)

def SONS(): return sons(PLANOS)
