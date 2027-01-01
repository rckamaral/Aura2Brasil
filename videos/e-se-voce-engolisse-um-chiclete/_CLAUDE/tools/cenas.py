carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-voce-engolisse-um-chiclete_v01.mp4'

def goma(c, x, y, s, t, cara='feliz'):
    c.save(); c.translate(x, y); c.scale(s*(1+.05*math.sin(t*7)), s*(1-.05*math.sin(t*7)))
    p = skia.Path(); p.moveTo(-70, 0); p.cubicTo(-90, -80, -10, -60, 6, -74); p.cubicTo(70, -90, 96, -20, 66, 24); p.cubicTo(40, 76, -20, 50, -40, 60); p.cubicTo(-80, 66, -64, 20, -70, 0); p.close()
    c.drawPath(p, P(0xff6fb5)); c.drawPath(p, P(INK, stroke=8))
    for dx in (-22, 24): bola(c, dx, -18, 15, 0xffffff, 4); c.drawCircle(dx, -16, 7, P(INK))
    quad(c, (-22, 16), (2, 40 if cara == 'feliz' else 4), (26, 16), P(INK, stroke=7))
    c.restore()

def tubo(c, pts, largura, cor=0xe2809a):
    p = skia.Path(); p.moveTo(*pts[0])
    for i in range(1, len(pts)-1, 2): p.quadTo(*pts[i], *pts[i+1])
    c.drawPath(p, P(INK, stroke=largura+18)); c.drawPath(p, P(cor, stroke=largura))

def ponto(pts, k):
    seg = (len(pts)-1)//2; k = clamp(k, 0, .999)*seg; i = int(k); f = k-i
    a, b, d = pts[2*i], pts[2*i+1], pts[2*i+2]
    return tuple((1-f)**2*a[j]+2*(1-f)*f*b[j]+f*f*d[j] for j in (0, 1))

def fundo(c, t): raios(c, t, 0x6a2a4a, 0xb8587a, 360, 780)

def p_engole(c, t, u, d):
    q = Q(1, 'engoliu')
    with cam(c, 1.0+.16*ease(u/d), 360, 800, math.sin(t*44)*5*(u > q)):
        sala(c, t)
        guy(c, 360, 1085, 1.2, t, mouth='happy' if u < q else 'o', eye=1.0 if u < q else 1.6, brow=0 if u < q else 1.0, hr=(20, -240) if u > q else None, hl=(-20, -240) if u > q else None)
        if u < q: goma(c, 360, 1085-1.2*285, .35+.15*abs(math.sin(u*4)), t)
        if u > Q(1, 'sete')-.2: text(c, '7 ANOS?!', 360, 560, 110, VERMELHO, INK, 13)
    if u < q: tit(c, u+.15, 'OPS...')
    else: tit(c, u-q, 'ENGOLIU O', 'CHICLETE!')

def p_calma(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        fundo(c, t)
        c.drawRoundRect(skia.Rect.MakeXYWH(150, 480, 420, 620), 150, 150, P(0xf6e7cf)); c.drawRoundRect(skia.Rect.MakeXYWH(150, 480, 420, 620), 150, 150, P(INK, stroke=11))
        pts = [(360, 520), (360, 640), (360, 760), (460, 820), (380, 880), (250, 940), (340, 990)]
        tubo(c, pts, 46)
        goma(c, *ponto(pts, u/d*.45), .55, t)
    tit(c, u-.1, 'CALMA!', 'VAMOS SEGUIR', ca=VERDE_T)

def p_esofago(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        fundo(c, t)
        y = mix(470, 1010, ease(u/d*1.05))
        p = skia.Path(); p.moveTo(250, 330)
        for yy in range(330, 1200, 40): p.lineTo(250+50*math.exp(-((yy-(y-110))/70)**2), yy)
        for yy in range(1160, 320, -40): p.lineTo(470-50*math.exp(-((yy-(y-110))/70)**2), yy)
        p.close(); c.drawPath(p, P(0xe2809a)); c.drawPath(p, P(INK, stroke=12))
        goma(c, 360, y, 1.1, t)
    tit(c, u-.1, 'ESÔFAGO')
    selo(c, 'EMPURRA IGUAL MINHOCA', 360, 320, u-Q(3, 'minhoca')+.4, tam=42)

def estomago(c, t):
    p = skia.Path(); p.moveTo(280, 420); p.lineTo(400, 420); p.cubicTo(380, 560, 700, 540, 660, 860); p.cubicTo(620, 1110, 250, 1120, 110, 990)
    p.cubicTo(70, 940, 120, 880, 180, 920); p.cubicTo(250, 970, 300, 920, 250, 790); p.cubicTo(190, 650, 290, 600, 280, 420); p.close()
    c.drawPath(p, P(0xe2809a)); c.save(); c.clipPath(p)
    for i in range(1):
        a = skia.Path(); a.moveTo(0, 850)
        for k in range(9): a.quadTo(40+k*90, 830+math.sin(t*4+k)*24, 80+k*90, 850)
        a.lineTo(720, 1200); a.lineTo(0, 1200); a.close(); c.drawPath(a, P(0xb8e04a, .9))
    for i in range(14): k = (t*.5+i/14) % 1; c.drawCircle(160+(i*97) % 420, 1060-k*220, 8+i % 3*5, P(0xffffff, .6, stroke=4))
    c.restore(); c.drawPath(p, P(INK, stroke=12))

def p_estomago(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800, math.sin(t*26)*6):
        fundo(c, t); estomago(c, t)
        goma(c, 420+math.sin(t*2)*40, 850+math.sin(t*3)*22, 1.1, t)
    tit(c, u-.1, 'NO', 'ESTÔMAGO')
    selo(c, 'A BORRACHA FICA', 360, 440, u-Q(4, 'borracha')+.3, tam=42)

def p_goma(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        fundo(c, t)
        goma(c, 230, 760, 2.0, t)
        elipse(c, 520, 900, 90, 66, 0xc99a52)
        for i in range(5): linha(c, (460+i*30, 860), (470+i*30, 940), 0x8a5a2a, 5)
        for dx in (-30, 30): c.drawCircle(520+dx, 890, 9, P(INK))
        selo(c, 'CASCA DE SEMENTE', 470, 1020, u-Q(5, 'casca'), tam=34)
    tit(c, u-.1, 'NÃO DIGERE', 'MESMO')

def p_mascar(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 850):
        cozinha(c, t)
        guy(c, 360, 1085, 1.25, t, mouth='happy' if int(t*4) % 2 else 'o')
        goma(c, 360, 1085-1.25*288, .3+.45*ease((u-1.0)/1.5)*abs(math.sin(u*1.8)), t)
        relogio(c, 590, 620, 80, t, 2.5)
    tit(c, u-.1, 'HORAS', 'MASCANDO')

def p_viagem(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        fundo(c, t)
        pts = [(100, 520), (640, 470), (600, 620), (560, 740), (200, 690), (80, 720), (130, 850), (200, 960), (550, 880), (690, 940), (580, 1040), (450, 1110), (360, 1150)]
        tubo(c, pts, 74)
        goma(c, *ponto(pts, ease(u/d*1.05)), .75, t)
    tit(c, u-.1, 'SEGUE VIAGEM')
    selo(c, 'NÃO FICA GRUDADO', 360, 320, u-Q(6, 'preso')+.3, tam=44)

def p_sai(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        banheiro(c, t)
        elipse(c, 500, 900, 130, 50, 0xffffff); caixa(c, 440, 920, 120, 150, 0xffffff, 40, 9); caixa(c, 570, 720, 90, 200, 0xffffff, 20, 9)
        goma(c, mix(470, 500, u/d), 830-abs(math.sin(u*4))*60, .8, t)
        guy(c, 200, 1085, 1.0, t, mouth='happy', hr=(130, -300))
    tit(c, u-.1, 'TCHAU!')
    selo(c, 'EM POUCOS DIAS, NÃO 7 ANOS', 360, 320, u-Q(7, 'sete')+.4, tam=38)

def p_cuidado(c, t, u, d):
    k = ease((u-.6)/max(1, d-1.8))
    with cam(c, 1.0+.1*ease(u/d), 360, 800, math.sin(t*30)*5*(k > .9)):
        fundo(c, t)
        tubo(c, [(-60, 700), (360, 620), (360, 800), (360, 980), (780, 900)], 190)
        for i in range(7):
            x = mix(-80-i*130, 360+(i % 3-1)*48, k); y = mix(700, 790+(i//3-1)*40, k)
            goma(c, x, y, .65, t+i, 'ruim')
    tit(c, u-.1, 'SEM ABUSAR!', ca=VERMELHO)
    selo(c, 'MUITOS PODEM ENTUPIR', 360, 320, u-Q(8, 'entupir')+.5, tam=42)

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        sala(c, t)
        maria(c, 480, 1085, 1.0, t, mouth='o', eye=1.4, brow=.9, hl=(-40, -250))
        amigo(c, 620, 1085, .85, t, mouth='happy')
        guy(c, 180, 1085, 1.05, t, mouth='happy', hr=(120, -300))
        goma(c, 310, 700+math.sin(t*3)*20, .7, t)
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)

def ex(c, t, u): goma(c, 590, 960+math.sin(t*4)*20, 1.1, t)

PLANOS = [(0.0, p_engole), (A(2), p_calma), (A(3), p_esofago), (A(4), p_estomago), (A(4, 'mesma'), p_mascar), (A(5), p_goma), (A(6), p_viagem),
          (A(7), p_sai), (A(8), p_cuidado), (A(9), p_japensou), (A(9, 'Me'), fim(sala, 'VOCÊ', 'ACREDITAVA?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    fundo(c, .5)
    guy(c, 250, 1150, 1.3, .4, mouth='o', eye=1.6, brow=1.0, hl=(-20, -240), hr=(20, -240))
    goma(c, 520, 760, 2.0, .4)
    tit(c, 1.0, 'ENGOLI UM', 'CHICLETE!', y=190)

def SONS(): return sons(PLANOS)
