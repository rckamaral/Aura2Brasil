carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py')
SAIDA = 'e-se-a-terra-tivesse-duas-luas_v01.mp4'

def lua(c, x, y, r, cor=0xf4f0d8, cara=None, t=0):
    glow(c, x, y, r*1.9, 0xfff3c0, .4); bola(c, x, y, r, cor, 8)
    for dx, dy, k in ((-.4, -.3, .18), (.35, .25, .24), (.1, -.5, .1)): c.drawCircle(x+dx*r, y+dy*r, r*k, P(0x000000, .12))
    if cara:
        for dx in (-.3, .3): c.drawCircle(x+dx*r, y, r*.1, P(INK))
        quad(c, (x-r*.3, y+r*.3), (x, y+r*(.55 if cara == 'feliz' else .15)), (x+r*.3, y+r*.3), P(INK, stroke=max(5, r*.07)))

def noite(c, t, claro=False):
    vgrad(c, -60, H+60, [0x1a2a6a, 0x3a4a9a, 0x6a6ac0] if claro else [0x070c2e, 0x1a2260, 0x3a2f6e], -60, W+120)
    for x, y, r, f in ESTRELAS[:80]: c.drawCircle(x, y, r, P(0xffffff, .3+.5*abs(math.sin(t*2+f))))
    chao(c, 960, 0x3a7a5a if claro else 0x1f4a3a)

def duas(c, t): lua(c, 200, 540, 90, 0xf4f0d8); lua(c, 530, 440, 62, 0xffc8a0)

def praia(c, t, nivel, claro=True):
    noite(c, t, claro)
    forma(c, [(-60, 900), (300, 960), (780, 1120), (780, 1340), (-60, 1340)], 0xf2cf8b, 8)
    y = 1100-nivel*230
    p = skia.Path(); p.moveTo(800, y)
    for i in range(10): p.quadTo(760-i*80, y-22+math.sin(t*4+i)*12, 720-i*80, y)
    p.lineTo(-80 if nivel > .8 else 200-nivel*260, y+40); p.lineTo(120, H+60); p.lineTo(800, H+60); p.close()
    c.drawPath(p, P(0x2a7ac0, .88)); c.drawPath(p, P(0xffffff, stroke=7))

def tarta(c, x, y, s, t, d=1):
    c.save(); c.translate(x, y); c.scale(s*d, s)
    for dx in (-44, 30):
        for dy in (-30, 30): elipse(c, dx+math.sin(t*9+dx+dy)*10, dy, 22, 13, 0x7ac06a, 5)
    bola(c, 62, 0, 24, 0x7ac06a, 5); c.drawCircle(72, -6, 5, P(INK))
    elipse(c, 0, 0, 52, 38, 0x3f8a5a, 7); linha(c, (-30, 0), (30, 0), INK, 4)
    c.restore()

def p_olha(c, t, u, d):
    k = back(clamp((u-Q(1, 'havia')+.3)/.4))
    with cam(c, 1.0+.14*ease(u/d), 360, 750):
        noite(c, t)
        lua(c, 200, 550, 90)
        if k > 0: lua(c, 530, 500, 70*k, 0xffc8a0)
        guy(c, 360, 1085, 1.0, t, mouth='o' if u > Q(1, 'duas') else 'happy', eye=1.5 if u > Q(1, 'duas') else 1.0, look=(0, -1), hr=(40, -330))
    if u < Q(1, 'duas'): tit(c, u+.15, 'OLHA O CÉU')
    else: tit(c, u-Q(1, 'duas'), 'DUAS LUAS?!', ca=VERMELHO)

def p_claro(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        noite(c, t, True); duas(c, t)
        for x, s in ((60, 1.6), (660, 1.9)): arvore(c, x, 1010, s)
        x = mix(160, 520, u/d)
        guy(c, x, 1085, .95, t, mouth='happy', walk=True)
        cachorro(c, x-150, 1050, 1.4, 0, t)
    tit(c, u-.1, 'NOITE CLARA')
    selo(c, 'SEM LANTERNA', 360, 320, u-Q(2, 'lanterna')+.4, tam=46)

def p_mare(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        n = .35+.3*math.sin(u*2.2)
        praia(c, t, n)
        lua(c, 360, 560, 100)
        for i in range(3):
            k = (u*.9+i/3) % 1; y = 880-k*200; forma(c, [(330, y), (360, y-44), (390, y)], 0xbfefff, 5)
        guy(c, 130, 960, .65, t, mouth='happy', look=(1, 0))
    tit(c, u-.1, 'A LUA PUXA', 'O MAR')

def p_soma(c, t, u, d):
    k = ease((u-.5)/max(1, d-1.8))
    with cam(c, 1.0+.08*ease(u/d), 360, 900, math.sin(t*34)*6*k):
        praia(c, t, k*1.1)
        lua(c, 330, 560, 90, 0xf4f0d8, 'feliz'); lua(c, 500, 500, 64, 0xffc8a0, 'feliz')
        casa(c, 120, 930, 1.2, t)
        guy(c, 180, 1085-k*60, .7, t, mouth='o', eye=1.5, hl=(-130, -320), hr=(130, -320))
    tit(c, u-.1, 'PUXÃO DUPLO', 'MAR ALTO!', ca=VERMELHO)

def p_parada(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        raios(c, t, 0x101a4f, 0x2b4ab0, 360, 880)
        planeta(c, 360, 880, 160, .2+t*.05, t)
        linha(c, (360, 700), (360, 640), AMARELO, 18); forma(c, [(360, 610), (330, 656), (390, 656)], AMARELO, 7)
        linha(c, (540, 880), (580, 880), AMARELO, 18); forma(c, [(612, 880), (566, 850), (566, 910)], AMARELO, 7)
        linha(c, (430, 810), (430, 750), BRANCO, 9); linha(c, (430, 810), (490, 810), BRANCO, 9)
        lua(c, 360, 530, 68, 0xf4f0d8, 'brava'); lua(c, 650, 880, 48, 0xffc8a0, 'brava')
        guy(c, 100, 1130, .55, t, mouth='flat', look=(1, -1))
    tit(c, u-.1, 'ÂNGULO', 'RETO')
    selo(c, 'MARÉ MAIS FRACA', 360, 420, u-Q(5, 'fraca')+.4, tam=42)

def p_tarta(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 900):
        praia(c, t, .2, False); duas(c, t)
        for i in range(6):
            k = (u*.18+i*.17) % 1; a = -1.4+i*.55
            x = 260+math.sin(a)*k*330; y = 940+math.cos(a)*k*120
            tarta(c, x, y, .8, t+i, 1 if a > 0 else -1)
        text(c, '?', 260, 850, 120, AMARELO, INK, 12)
    tit(c, u-.1, 'QUAL É O', 'CAMINHO?')

def p_calendario(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        sala(c, t, False, sofa=False, deco=False, parede=[0xd8b48a, 0xf0d8b0])
        caixa(c, 120, 480, 480, 460, 0xffffff, 20, 12); caixa(c, 120, 480, 480, 90, 0xe2493f, 20, 12)
        for i in range(16):
            x = 180+(i % 4)*120; y = 640+(i//4)*85; bola(c, x, y, 30, 0x2a2f4a, 5)
            f = ((i+int(t*3)) % 8)/8
            c.drawCircle(x+(f-.5)*30, y, 27*abs(math.sin(f*math.pi)), P(0xf4f0d8))
    tit(c, u-.1, 'E O CALENDÁRIO?')

def p_colide(c, t, u, d):
    k = ease((u-Q(7, 'colidindo')+1.2)/1.2)
    bate = u > Q(7, 'colidindo')
    with cam(c, 1.0+.1*ease(u/d), 360, 700, math.sin(u*60)*22*math.exp(-max(0, u-Q(7, 'colidindo'))*4)*bate):
        espaco(c, t)
        planeta(c, 360, 1010, 190, .2+t*.05, t)
        lua(c, mix(160, 310, k), 680, 90, 0xf4f0d8, 'brava'); lua(c, mix(580, 430, k), 680, 66, 0xffc8a0, 'brava')
        if bate:
            for i in range(12):
                a = i*TAU/12; r = 90+(u-Q(7, 'colidindo'))*260; bola(c, 370+math.cos(a)*r, 680+math.sin(a)*r, 18, 0xffd83d, 5)
            text(c, 'BUM!', 370, 720, 150, VERMELHO, INK, 16)
    tit(c, u-.1, 'PERIGO DE', 'BATIDA', ca=VERMELHO)

def p_antes(c, t, u, d):
    k = ease((u-Q(8, 'juntado')+.4)/1.4)
    with cam(c, 1.0+.14*ease(u/d), 360, 750):
        espaco(c, t)
        planeta(c, 360, 940, 200, .2+t*.04, t)
        if k < 1: lua(c, mix(580, 290, k), mix(520, 570, k), 58*(1-k*.3), 0xffc8a0)
        lua(c, 250, 570, 100+12*k)
        selo(c, 'UMA SUSPEITA, NÃO CERTEZA', 360, 390, u-1.0, tam=38)
    tit(c, u-.1, 'JÁ TEVE DUAS?')

def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        noite(c, t, True)
        lua(c, 200, 540, 100, 0xf4f0d8, 'feliz'); lua(c, 530, 500, 74, 0xffc8a0, 'feliz')
        guy(c, 360, 1085, 1.1, t, mouth='happy', look=(0, -1), hl=(-30, -220), hr=(30, -220))
        for i in range(4):
            k = (t*.6+i/4) % 1; text(c, '*', 290+i*50, 760-k*260, 70, AMARELO, INK, 8, 1-k)
    tit(c, u+.1, 'JÁ PENSOU?', ca=AMARELO)

def ex(c, t, u): lua(c, 610, 620, 60, 0xffc8a0, 'feliz')

PLANOS = [(0.0, p_olha), (A(2), p_claro), (A(3), p_mare), (A(4), p_soma), (A(5), p_parada), (A(6), p_calendario),
          (A(6, 'bichos'), p_tarta), (A(7), p_colide), (A(8), p_antes), (A(9), p_japensou), (A(9, 'Me'), fim(noite, 'QUE NOME', 'VOCÊ DARIA?', 9, ex))]
SCENES = montar(PLANOS)

def CAPA(c):
    noite(c, .5, True)
    lua(c, 220, 620, 150, 0xf4f0d8, 'feliz'); lua(c, 550, 500, 100, 0xffc8a0, 'feliz')
    guy(c, 360, 1150, 1.15, .4, mouth='o', eye=1.5, look=(0, -1), hl=(-140, -300), hr=(140, -300))
    tit(c, 1.0, 'DUAS LUAS', 'NO CÉU', y=190)

def SONS(): return sons(PLANOS)
