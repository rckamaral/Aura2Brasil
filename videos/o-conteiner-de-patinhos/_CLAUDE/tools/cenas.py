carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py'); carrega(AQUI/'kit3.py')
SAIDA = 'o-conteiner-de-patinhos_v01.mp4'
AM, VERM, AZ, VD = 0xffd83d, 0xe2493f, 0x3d8bff, 0x52c95a

def caminho(pts, fecha=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]:
        if len(q) == 2: p.lineTo(*q)
        elif len(q) == 4: p.quadTo(*q)
        else: p.cubicTo(*q)
    if fecha: p.close()
    return p
def redondo(cx, cy, rx, ry=None):
    p = skia.Path(); ry = ry or rx; p.addOval(skia.Rect.MakeXYWH(cx-rx, cy-ry, 2*rx, 2*ry)); return p
def volume(c, partes, claro, base, escuro, cx, cy, r, borda=13):
    # contorno unico em volta das partes, preenchidas com luz de cima
    for p in partes: c.drawPath(p, P(INK, stroke=borda))
    sh = skia.GradientShader.MakeRadial((cx-r*.35, cy-r*.5), r*1.5, [0xff000000 | claro, 0xff000000 | base, 0xff000000 | escuro], [0, .55, 1])
    for p in partes: c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))
def olho(c, x, y, r):
    c.drawPath(redondo(x, y, r, r*1.15), P(INK)); c.drawPath(redondo(x+r*.3, y-r*.4, r*.38), P(0xffffff))
    c.drawPath(redondo(x-r*.35, y+r*.45, r*.18), P(0xffffff))
def bochecha(c, x, y): c.drawPath(redondo(x, y, 13, 9), P(0xff6a6a, .55))
def boiar(c, x, y, s, t, fase, d=1):
    c.save(); c.translate(x, y+math.sin(t*3+fase)*8); c.rotate(math.sin(t*2.4+fase)*5); c.scale(s*d, s)

def pato(c, x, y, s, t, fase=0, cor=AM, d=1):
    claro, escuro = (0xfff59a, 0xf2a81d) if cor == AM else (0xffffff, 0xbdbdb2)
    boiar(c, x, y, s*.82, t, fase, d)
    corpo = caminho([(-100, -36), (-74, -14, -34, -30), (24, -46, 100, -30, 98, 18), (96, 62, 48, 72, -2, 72), (-66, 72, -106, 34, -100, -36)])
    volume(c, [corpo, redondo(36, -54, 50)], claro, cor, escuro, 0, -10, 120)
    asa = caminho([(-58, 4), (-20, -24, 40, -6, 40, 14), (30, 44, -30, 48, -58, 4)])
    c.drawPath(asa, P(escuro, .45)); c.drawPath(asa, P(INK, stroke=6))
    bico = caminho([(74, -60), (100, -74, 128, -52), (122, -40, 100, -38), (86, -36, 72, -42)])
    c.drawPath(bico, P(0xff8a1f)); c.drawPath(bico, P(INK, stroke=6)); quad(c, (78, -49), (100, -46), (120, -50), P(INK, stroke=4))
    olho(c, 52, -68, 9); bochecha(c, 44, -42)
    quad(c, (6, -86), (20, -96), (36, -94), P(0xffffff, .8, stroke=8))
    c.restore()
def castor(c, x, y, s, t, fase=0):
    boiar(c, x, y, s*.82, t, fase)
    rabo = caminho([(-40, 30), (-90, -6, -136, 20, -128, 52), (-118, 86, -66, 74, -38, 56)])
    c.drawPath(rabo, P(0x8a3f28)); c.drawPath(rabo, P(INK, stroke=7))
    for k in (-100, -76): linha(c, (k, 22), (k+26, 66), 0x6a2c1c, 5)
    volume(c, [redondo(0, 24, 68, 56), redondo(14, -48, 54, 50), redondo(-26, -88, 17), redondo(54, -88, 17)], 0xff8a6a, 0xd9503a, 0x9c2f22, 0, -20, 120)
    c.drawPath(redondo(8, 34, 36, 34), P(0xffc2a8))
    c.drawPath(redondo(22, -28, 32, 23), P(0xffd9c4))
    c.drawPath(redondo(22, -42, 13, 9), P(INK))
    caixa(c, 9, -22, 13, 20, 0xffffff, 3, 4); caixa(c, 23, -22, 13, 20, 0xffffff, 3, 4)
    olho(c, -4, -62, 9); olho(c, 42, -62, 9); bochecha(c, -20, -36); bochecha(c, 60, -36)
    c.restore()
def tartaruga(c, x, y, s, t, fase=0):
    boiar(c, x, y, s*.85, t, fase)
    for cx in (-58, 30): volume(c, [redondo(cx, 40, 28, 19)], 0xc6ecff, 0x6fc0ff, 0x3a86d0, cx, 40, 30, 11)
    volume(c, [redondo(84, -12, 38, 34), redondo(62, 10, 22)], 0xd6f3ff, 0x74c4ff, 0x3a86d0, 80, -10, 45)
    casco = caminho([(-96, 28), (-92, -92, 70, -96, 72, 28), (20, 46, -50, 46, -96, 28)])
    volume(c, [casco], 0x7ab8ff, 0x2f78e0, 0x1a4aa0, -14, -20, 100)
    for hx, hy, r in ((-14, -30, 24), (-56, -6, 17), (32, -6, 17)):
        c.drawPath(redondo(hx, hy, r, r*.85), P(0x9fd0ff, .65)); c.drawPath(redondo(hx, hy, r, r*.85), P(INK, stroke=5))
    olho(c, 94, -20, 9); quad(c, (82, 2), (96, 12), (112, 0), P(INK, stroke=5)); bochecha(c, 76, 0)
    c.restore()
def sapo(c, x, y, s, t, fase=0):
    boiar(c, x, y, s*.85, t, fase)
    for cx in (-66, 66): volume(c, [redondo(cx, 38, 30, 20)], 0xbff5a0, 0x4cc255, 0x238a36, cx, 38, 30, 11)
    volume(c, [redondo(0, 10, 78, 54), redondo(-36, -44, 30), redondo(36, -44, 30)], 0xbdf78f, 0x52c95a, 0x238a36, 0, -10, 100)
    c.drawPath(redondo(0, 38, 46, 24), P(0xe2ffb8))
    for cx in (-36, 36): c.drawPath(redondo(cx, -48, 19), P(0xffffff)); c.drawPath(redondo(cx, -48, 19), P(INK, stroke=5)); olho(c, cx+2, -46, 10)
    quad(c, (-38, -2), (0, 30), (38, -2), P(INK, stroke=7)); bochecha(c, -52, 2); bochecha(c, 52, 2)
    c.restore()
BICHOS = (pato, castor, tartaruga, sapo)

def mar(c, t, y=700, tempo='dia'):
    if tempo == 'tempestade':
        vgrad(c, -60, H+60, [0x222a48, 0x56648c], -60, W+120)
        for x, s in ((110, 1.2), (380, 1.5), (630, 1.2)): nuvemx(c, x+math.sin(t+x)*10, 450, s, 0x7a84a0, True, t+x)
        agua(c, t*2.4, y, 0x14558a, 46)
    else:
        vgrad(c, -60, H+60, [0x6fbdea, 0xe8f8ff], -60, W+120); solx(c, 600, 500, 56, t)
        for i, (x, yy) in enumerate(((140, 520), (470, 570))): nuvemx(c, (x+t*12+200*i) % 900-90, yy, .55, 0xffffff)
        agua(c, t, y)
        for i in range(14):
            xx = (i*137+t*30) % 800-40; yy = y+70+(i*83) % 420
            quad(c, (xx, yy), (xx+24, yy-12), (xx+48, yy), P(0xffffff, .35, stroke=6))
def navio(c, x, y, s, t, rot=0.0, cargas=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    linha(c, (226, -150), (226, -250), INK, 10); forma(c, [(226, -250), (178, -232), (226, -214)], VERM, 5)
    if cargas:
        for i, cor in enumerate((VERM, AZ, 0x2fae55, 0xf2b62a, 0x8b5fd0, VERM, AZ)):
            bx, by = -196+(i % 4)*94, -92-(i//4)*66
            caixa(c, bx, by, 90, 62, cor, 6, 7)
            for k in range(1, 5): linha(c, (bx+k*18, by+9), (bx+k*18, by+53), INK, 3)
    volume(c, [caminho([(184, -30), (184, -178), (190, -192, 206, -192), (250, -192), (262, -190, 262, -178), (262, -30)])], 0xffffff, 0xeef2fa, 0xb8c2d8, 220, -110, 100, 12)
    for wy in (-170, -126): caixa(c, 198, wy, 50, 28, 0x9fdcff, 7, 5)
    casco = caminho([(-268, -34), (300, -34), (282, 30, 226, 72), (-196, 72), (-244, 40, -268, -34)])
    volume(c, [casco], 0x6a78aa, 0x343e66, 0x1e2444, 0, 10, 280, 14)
    c.save(); c.clipPath(casco, True); rect(c, -300, 32, 620, 60, P(0xc8382e)); linha(c, (-300, 32), (320, 32), 0xffffff, 8); c.restore()
    for wx in range(-180, 200, 76): c.drawPath(redondo(wx, -2, 13), P(0x9fdcff)); c.drawPath(redondo(wx, -2, 13), P(INK, stroke=5))
    c.drawPath(casco, P(INK, stroke=8))
    c.restore()
def conteiner(c, x, y, s, rot=0.0, aberto=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    topo = caminho([(-130, -75), (-100, -104), (156, -104), (130, -75)]); lado = caminho([(130, -75), (156, -104), (156, 46), (130, 75)])
    for p, cor in ((topo, 0xf0655a), (lado, 0x9c2a24)): c.drawPath(p, P(cor)); c.drawPath(p, P(INK, stroke=8))
    volume(c, [caminho([(-130, -75), (130, -75), (130, 75), (-130, 75)])], 0xf2685c, 0xd8443a, 0xa82e28, 0, 0, 170, 12)
    for i in range(-104, 120, 34):
        linha(c, (i, -62), (i, 62), 0x9c2a24, 10); linha(c, (i+9, -62), (i+9, 62), 0xf58a7c, 4)
    for dx in (-130, 118):
        for dy in (-75, 61): caixa(c, dx, dy, 12, 14, 0x3a3f52, 2, 4)
    if aberto > 0:
        rect(c, 118, -68, 12, 136, P(0x2a1210))
        porta = caminho([(130, -75), (130+92*aberto, -75-66*aberto), (130+92*aberto, 9-66*aberto), (130, 12)])
        c.drawPath(porta, P(0xc83a30)); c.drawPath(porta, P(INK, stroke=8))
        linha(c, (130+46*aberto, -66-30*aberto), (130+46*aberto, 4-30*aberto), 0x8a8f9e, 7)
    c.restore()
def praia(c, t, frio=False):
    vgrad(c, -60, H+60, [0x9fc8e8, 0xe8f4ff] if frio else [0x7cc8ee, 0xfff0c8], -60, W+120)
    if frio:
        for x, h in ((80, 260), (320, 340), (600, 240)):
            forma(c, [(x-200, 800), (x, 800-h), (x+200, 800)], 0x7a8ab0, 8)
            forma(c, [(x-55, 800-h*.72), (x, 800-h), (x+55, 800-h*.72)], 0xffffff, 6)
    else: solx(c, 600, 500, 56, t)
    agua(c, t, 800)
    p = skia.Path(); p.moveTo(-60, 960); p.quadTo(240, 900, 780, 990); p.lineTo(780, H+60); p.lineTo(-60, H+60); p.close()
    c.drawPath(p, P(0xf0d090)); c.drawPath(p, P(INK, stroke=8))

def p_abre(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        mar(c, t, 800, 'tempestade'); navio(c, 360, 800+math.sin(t*3)*26, 1.0, t, math.sin(t*2.2)*9)
        agua(c, t*2.4+3, 900, 0x1d6aa8, 40)
    tit(c, u, 'TEMPESTADE', 'NO PACÍFICO', y=200)
def p_cai(c, t, u, d):
    k = ease((u-.1)/1.1)
    with cam(c, 1.0+.12*ease(u/d), 360, 820):
        mar(c, t, 820, 'tempestade'); navio(c, 190, 800+math.sin(t*3)*22, .75, t, -10)
        conteiner(c, mix(300, 530, k), mix(660, 940, k*k), .95, k*70)
        agua(c, t*2.4+3, 930, 0x1d6aa8, 40)
        if k > .8:
            for i in range(9):
                a = math.pi*(1+i/8); r = 80+140*ease((u-1.0)/.4)
                gota(c, 530+math.cos(a)*r, 930+math.sin(a)*r*.8, .25)
    letreiro(c, 'SPLASH!', 360, 240, u-Q(1, 'caiu')-.4, 140, AZUL_C)
def p_dentro(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 820):
        fundo(c, t, 0x0d3f7a, 0x3fa9ff); conteiner(c, 330, 850, 1.9, 0, ease(u/.6))
        for i, (x, y, q) in enumerate(((130, 680, .75), (330, 660, .65), (560, 665, .7), (150, 1050, .85), (370, 1075, .65), (585, 1045, .8), (650, 830, .55))):
            k = pop((u-.4-i*.12)/.3)
            if k > 0: BICHOS[(0, 0, 0, 1, 0, 3, 2)[i]](c, x, y, q*k, t, i)
    tit(c, u, 'QUASE 29 MIL', 'BRINQUEDOS', y=200)
def p_ano(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        mar(c, t, 880); navio(c, mix(-200, 420, ease(u/d)), 880, .85, t)
        agua(c, t, 950, a=.95)
    letreiro(c, '1992', 360, 240, u, 180, BRANCO)
    selo(c, 'VINDO DA CHINA', 360, 400, u-Q(2, 'China')+.5, tam=52)
def p_boia(c, t, u, d):
    with cam(c, 1.15-.15*ease(u/d), 360, 850):
        mar(c, t, 640); conteiner(c, 200, 680+math.sin(t*2)*10, 1.0, 14, 1)
        r = random.Random(7)
        for i in range(12):
            x = 110+(i % 3)*250+r.uniform(-35, 35)+(i//3 % 2)*40; y = 790+(i//3)*125+r.uniform(-20, 20)
            k = ease((u-i*.08)/1.0)
            BICHOS[(0, 1, 0, 2, 0, 3, 0, 0, 1, 2, 0, 3)[i]](c, mix(220, x, k), mix(690, y, k), .6*max(.2, k), t, i)
    tit(c, u, 'O CONTÊINER', 'SE ABRIU', y=200)
def p_bichos(c, t, u, d):
    with cam(c, 1.0+.05*ease(u/d), 360, 800):
        mar(c, t, 560)
        for quem, q, x, y, nome, cor in ((pato, 'patinhos', 200, 690, 'PATOS', AM), (castor, 'castores', 520, 710, 'CASTORES', 0xff8a6a),
                                   (tartaruga, 'tartarugas', 200, 930, 'TARTARUGAS', AZUL_C), (sapo, 'sapos', 520, 930, 'SAPOS', VERDE_T)):
            k = pop((u-Q(3, q)+.15)/.3)
            if k > 0:
                quem(c, x, y, 1.15*k, t, x); text(c, nome, x, y+108, 42, cor, INK, 10)
    tit(c, u, 'NÃO ERAM SÓ', 'PATINHOS', y=200)
def p_furo(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        mar(c, t, 880); pato(c, 360, 890, 1.55, t); agua(c, t, 945, a=.75)
        k = ease((u-Q(4, 'água')+.4)/.5)
        for i in range(3):
            y = 560+i*30+math.sin(t*6+i)*10
            if k > 0: gota(c, 110+i*45+k*40, y, .35)
    tit(c, u, 'SEM FURINHO', None, y=200)
    selo(c, 'A ÁGUA NÃO ENTRA', 360, 320, u-Q(4, 'entrava')+.5, tam=46)
    selo(c, 'CONTINUA BOIANDO', 360, 440, u-Q(4, 'flutuando')+.5, 0x1d9e5a, BRANCO, 44)
def p_alasca(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 900):
        praia(c, t, True); neve(c, t, 60)
        for i, (x, y) in enumerate(((120, 990), (300, 1030), (500, 985), (640, 1035))):
            k = ease((u-.2-i*.25)/1.0); BICHOS[i](c, mix(x-260, x, k), mix(860, y, k), .65, t*(1-k), i)
    tit(c, u, '10 MESES', 'DEPOIS', y=200)
    selo(c, 'ALASCA', 360, 430, u-Q(5, 'Alasca')+.3, tam=68)
def p_distancia(c, t, u, d):
    k = ease(u/(d*.8))
    with cam(c, 1.0+.06*ease(u/d), 360, 800):
        fundo(c, t, 0x0d3f7a, 0x3fa9ff)
        conteiner(c, 120, 1000, .55, 12)
        forma(c, [(440, 520), (720, 480), (720, 700), (560, 720), (470, 640)], 0xe8f4ff, 9); text(c, 'ALASCA', 590, 610, 44, INK, 0xffffff, 3)
        prev = (150, 940)
        for i in range(1, int(30*k)+1):
            q = i/30; p = (mix(150, 530, q)-math.sin(q*math.pi)*90, mix(940, 690, q))
            if i % 2: linha(c, prev, p, AM, 14)
            prev = p
        pato(c, prev[0], prev[1], .65, t)
    tit(c, u, 'MAIS DE', '3.000 KM', y=200)
def p_cientista(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 850):
        praia(c, t)
        amigo(c, 280, 1110, 1.0, t, mouth='happy' if u > Q(6, 'ideia') else 'o', eye=1.2, hr=(110, -260), hl=(-130, -190))
        pato(c, 410, 820, .8, t*.3)
        k = pop((u-Q(6, 'ideia')+.2)/.3)
        if k > 0:
            bola(c, 280, 590, 70*k, AM)
            for i in range(8):
                a = i*TAU/8+t; linha(c, (280+math.cos(a)*92, 590+math.sin(a)*92), (280+math.cos(a)*126, 590+math.sin(a)*126), AM, 12*k)
            text(c, '!', 280, 625, 100*k, INK, 0xffffff, 4)
    letreiro(c, 'CURTIS', 360, 200, u-Q(6, 'Curtis')+.3, 116, BRANCO)
    letreiro(c, 'EBBESMEYER', 360, 320, u-Q(6, 'Ebbesmeyer')+.3, 100)
def corrente(c, t, cx, cy, rx, ry):
    oval(c, cx, cy, rx, ry, P(0xbfefff, .8, stroke=20))
    for i in range(6):
        a = t*.9+i*TAU/6; x, y = cx+math.cos(a)*rx, cy+math.sin(a)*ry
        dx, dy = -math.sin(a)*rx, math.cos(a)*ry; n = math.hypot(dx, dy); dx, dy = dx/n, dy/n
        forma(c, [(x+dx*30, y+dy*30), (x-dy*26, y+dx*26), (x+dy*26, y-dx*26)], 0xffffff, 6)
def p_mostra(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 820):
        fundo(c, t, 0x101a4f, 0x2b4ab0); corrente(c, t, 360, 820, 260, 220)
        for i in range(4):
            a = t*.9+i*TAU/4+.5; BICHOS[i](c, 360+math.cos(a)*260, 820+math.sin(a)*220, .6, t, i)
    tit(c, u, 'PARA ONDE O', 'MAR LEVA', y=200)
def mapa_mesa(c, t, n):
    caixa(c, 70, 480, 580, 430, 0x9fdcff, 20, 12)
    forma(c, [(80, 500), (200, 520), (240, 640), (150, 760), (80, 740)], VD, 6)
    forma(c, [(640, 500), (480, 500), (500, 600), (580, 700), (560, 840), (640, 880)], VD, 6)
    for i, (x, y) in enumerate(((470, 540), (520, 640), (420, 520), (560, 720), (330, 560), (250, 660))[:n]):
        bola(c, x, y, 22, VERM, 6); bola(c, x, y, 7, 0xffffff, 0)
def p_anota(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        praia(c, t); mapa_mesa(c, t, min(6, int(u*2.2)))
        maria(c, 110, 1120, .65, t, mouth='happy', hr=(140, -300)); guy(c, 600, 1120, .65, t, mouth='happy', hl=(-140, -300))
        pato(c, 220, 1090, .45, t); tartaruga(c, 480, 1110, .45, t, 2)
    tit(c, u, 'ONDE E QUANDO', None, y=200)
    selo(c, 'COM AJUDA DAS PESSOAS', 360, 330, u-Q(7, 'pessoas')+.4, tam=42)
def p_computa(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 800):
        fundo(c, t, 0x2a1a5f, 0x5a3fb0)
        caixa(c, 80, 520, 560, 400, 0x232a52, 30, 12); caixa(c, 110, 550, 500, 320, 0x0d2a4a, 14, 8)
        for i in range(4):
            prev = None
            for j in range(0, 21):
                x = 130+j*23; y = 600+i*70+math.sin(j*.5-t*3+i)*26
                if prev and j <= ease(u/1.5)*20: linha(c, prev, (x, y), (AM, VERDE_T, AZUL_C, 0xff8a6a)[i], 9)
                prev = (x, y)
        caixa(c, 300, 920, 120, 60, 0x8a93b8, 8, 7); caixa(c, 210, 970, 300, 34, 0x8a93b8, 10, 7)
        pato(c, 120, 1060, .6, t)
    tit(c, u, 'PROGRAMA DE', 'COMPUTADOR', y=200)
def p_preve(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        praia(c, t)
        caixa(c, 190, 500, 340, 250, 0xfff6d0, 22, 10); caixa(c, 190, 500, 340, 76, VERM, 22, 9)
        text(c, 'PREVISTO', 360, 554, 44, BRANCO, INK, 8); text(c, 'WASHINGTON', 360, 670, 46, INK, 0xffffff, 3)
        k = pop((u-Q(8, 'chegar')+.1)/.3)
        if k > 0: bola(c, 520, 730, 55*k, 0x1d9e5a); linha(c, (495, 730), (515, 752), BRANCO, 14*k); linha(c, (515, 752), (550, 706), BRANCO, 14*k)
        q = ease((u-Q(8, 'chegar')+.5)/1.2)
        pato(c, mix(-80, 340, q), mix(880, 1060, q), .9, t*(1-q))
        guy(c, 600, 1120, .7, t, mouth='o' if q < 1 else 'happy', eye=1.4, hr=(100, -330), hl=(-150, -250))
    tit(c, u, 'ACERTARAM', 'ANTES!', y=200)
def p_plastico(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 900):
        vgrad(c, -60, H+60, [0x56658f, 0xaab8d8], -60, W+120); agua(c, t, 620, 0x2a6a8a)
        r = random.Random(2)
        for i in range(16):
            x = (r.uniform(0, 900)+t*26) % 900-90; y = r.uniform(700, 1180)
            if i % 3 == 0: garrafa(c, x, y+math.sin(t*2+i)*10, .55)
            elif i % 3 == 1: pato(c, x, y, .5, t, i, 0xe8e8e0)
            else:
                c.save(); c.translate(x, y); c.rotate(i*37+math.sin(t+i)*20); forma(c, [(-40, -26), (30, -34), (44, 20), (-24, 30)], 0xd8d8ff, 6); c.restore()
        tartaruga(c, 360, 880, 1.0, t)
    tit(c, u, 'PLÁSTICO NO MAR', 'FICA ANOS', y=200)
def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        mar(c, t, 760); pato(c, mix(190, 500, ease(u/d)), 900, 1.05, t); castor(c, mix(-60, 160, ease(u/d)), 1010, .6, t, 2); agua(c, t, 1060, a=.5)
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
def fundo_fim(c, t): praia(c, t); pato(c, 590, 1090, .7, t); sapo(c, 90, 1100, .6, t, 2)

PLANOS = [(0.0, p_abre), (A(1, 'um', 1), p_cai), (A(1, 'Dentro'), p_dentro), (A(2), p_ano), (A(2, 'O'), p_boia),
    (A(3), p_bichos), (A(4), p_furo), (A(5), p_alasca), (A(5, 'mais'), p_distancia), (A(6), p_cientista), (A(6, 'Cada'), p_mostra),
    (A(7), p_anota), (A(7, 'comparava'), p_computa), (A(8), p_preve), (A(9), p_plastico), (A(10), p_japensou),
    (A(10, 'Me'), fim(fundo_fim, 'JÁ ACHOU ALGO', 'CURIOSO NA PRAIA?', n=10))]
SCENES = montar(PLANOS)
def CAPA(c):
    mar(c, .4, 720); conteiner(c, 500, 760, .9, 14, 1)
    for i, (x, y, s) in enumerate(((140, 900, .8), (560, 960, .7), (360, 1010, 1.7), (150, 1140, .6), (600, 1150, .65))): BICHOS[0](c, x, y, s, .4, i)
    tit(c, 2, '29 MIL PATINHOS', 'NO MAR?', y=190)
def SONS(): return sons(PLANOS)
