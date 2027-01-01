carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py'); carrega(AQUI/'kit3.py')
SAIDA = 'como-nasce-um-raio_v01.mp4'

def tempestade(c, t, y=540, chuva=True):
    vgrad(c, -60, H+60, [0x2a3252, 0x6a7598], -60, W+120)
    for x, s, dy in ((110, 1.3, 0), (380, 1.6, -30), (640, 1.25, 10)): nuvemx(c, x+math.sin(t+x)*10, y+dy, s, 0x8a93ad, chuva, t+x)
def flash(c, u, quando):
    k = u-quando
    if 0 <= k < .25: rect(c, -60, -60, W+120, H+120, P(0xffffff, .85*(1-k/.25)))
def p_abre(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        q = Q(1, 'clarão')
        tempestade(c, t); campo_b = chao(c, 960, 0x3f7a4a)
        if u > q: relampago(c, 540, 600, 960, 26, max(0, 1-(u-q)*.8))
        guy(c, 250, 1100, .95, t, mouth='o' if u > q else 'flat', eye=1.6 if u > q else .9, look=(1, -1), hl=(-150, -320), hr=(60, -360))
    tit(c, u, 'O CÉU', 'ESCURECEU', y=190); flash(c, u, q)
def p_pergunta(c, t, u, d):
    with cam(c, 1.0+.2*ease(u/d), 360, 750):
        tempestade(c, t, 620); relampago(c, 360, 690, 1090, 34, .6+.4*abs(math.sin(t*9)))
    letreiro(c, 'DE ONDE VEM', 360, 220, u, 100, BRANCO); letreiro(c, 'UM RAIO?', 360, 340, u-.3, 130)
def nuvem_grande(c, t, cargas):
    fundo(c, t, 0x1c2450, 0x3d4a80)
    nuvemx(c, 360, 760, 3.2, 0xaab4cc)
    for i in range(16):
        x = 190+(i*71) % 340+math.sin(t*5+i*2)*26; y = 660+(i*53) % 230+math.cos(t*6+i)*22
        if cargas <= 0: forma(c, [(x, y-20), (x+18, y), (x, y+20), (x-18, y)], 0xe8f8ff, 5)
        else:
            cima = i % 2 == 0; yy = mix(y, (610 if cima else 880)+(i % 3)*20, cargas)
            bola(c, x, yy, 30, 0xff5a3d if cima else 0x3d8bff, 6); text(c, '+' if cima else '-', x, yy+15, 46, BRANCO, INK, 6)
def p_gelo(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 760): nuvem_grande(c, t, 0)
    tit(c, u, 'PEDACINHOS', 'DE GELO SE BATEM', y=200)
def p_cargas(c, t, u, d):
    with cam(c, 1.0+.06*ease(u/d), 360, 760): nuvem_grande(c, t, ease((u-.1)/1.2))
    tit(c, u, 'AS CARGAS', 'SE SEPARAM', y=200)
def p_salto(c, t, u, d):
    q = Q(3, 'salto')
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        tempestade(c, t, 480, False); chao(c, 1020, 0x3f7a4a); casa(c, 130, 1060, 1.0, t); arvore(c, 620, 1060, 2.0)
        if u > q: relampago(c, 360, 560, 1020, 40)
        else:
            for i in range(6): bola(c, 240+i*48, 620+math.sin(t*20+i)*14, 9, 0xffe14d, 0)
    tit(c, u, 'O SALTO', 'É O RAIO', y=190); flash(c, u, q)
def p_quente(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        fundo(c, t, 0xb8341d, 0xffb52e); relampago(c, 520, 420, 1080, 40)
        solx(c, 170, 640, 90, t); termometro(c, 320, 1050, ease(u/1.5), 1.4)
    tit(c, u, 'MAIS QUENTE', 'QUE O SOL', y=190)
    selo(c, '(A SUPERFÍCIE DELE)', 360, 440, u-Q(4, 'superfície')+.3, tam=40)
def p_trovao(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        tempestade(c, t, 500, False); relampago(c, 360, 570, 900, 30)
        for i in range(4):
            k = (u*.8+i/4) % 1; c.drawCircle(360, 730, 60+k*380, P(0xffffff, 1-k, stroke=14))
    letreiro(c, 'TROVÃO!', 360+math.sin(t*50)*7, 230, u-Q(5, 'trovão')+.3, 150, AMARELO)
def p_luz(c, t, u, d):
    with cam(c, 1.0+.06*ease(u/d), 360, 850):
        tempestade(c, t, 560, False); chao(c, 960, 0x3f7a4a); relampago(c, 610, 620, 960, 22)
        guy(c, 110, 1100, .75, t, mouth='flat', eye=1.2, look=(1, -.5), hr=(130, -330))
        linha(c, (590, 760), (mix(590, 190, ease(u/.5)), 760), 0xffe14d, 20); text(c, 'LUZ', 400, 720, 56, AMARELO, INK, 10)
        k = ease((u-.6)/(d-.8))
        for i in range(3): c.drawArc(skia.Rect.MakeXYWH(mix(590, 200, k)+i*34-60, 850, 120, 140), 110, 140, False, P(0xbfefff, 1, stroke=13))
        text(c, 'SOM', mix(590, 200, k)+60, 1030, 50, AZUL_C, INK, 10)
    tit(c, u, 'A LUZ CHEGA', 'ANTES DO SOM', y=190)
def p_conta(c, t, u, d):
    with cam(c, 1.0+.06*ease(u/d), 360, 800):
        fundo(c, t, 0x101a4f, 0x2b4ab0)
        n = min(6, 1+int(max(0, u-.3)/.55))
        text(c, str(n), 360, 760, 260, BRANCO, INK, 20)
        text(c, 'SEGUNDOS', 360, 850, 64, AZUL_C, INK, 10)
        selo(c, '÷ 3 =', 240, 1000, u-Q(6, 'por')+.3, tam=70)
        selo(c, '2 KM', 500, 1000, u-Q(6, 'quilômetros')+.3, 0x1d9e5a, BRANCO, 70)
    tit(c, u, 'QUE DISTÂNCIA?', y=200)
def p_brasil(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        tempestade(c, t, 460, False); chao(c, 960, 0x2f8f4a)
        for i in range(5):
            if (t*2.3+i*.9) % 2 < .35: relampago(c, 90+i*135, 520, 900+(i % 2)*60, 18)
        elipse(c, 360, 880, 170, 110, 0x2fbf5a); forma(c, [(360, 800), (500, 880), (360, 960), (220, 880)], 0xffd83d, 7); bola(c, 360, 880, 48, 0x2f5fd0)
    tit(c, u, 'BRASIL:', 'MUITOS RAIOS', y=190)
    selo(c, 'MILHÕES POR ANO', 360, 430, u-Q(7, 'milhões')+.3, tam=50)
def p_perigo(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 850):
        tempestade(c, t, 470); chao(c, 960, 0x3f7a4a); agua(c, t, 1060, 0x1d8fd6)
        arvore(c, 130, 1000, 2.4)
        for x, y in ((130, 780), (580, 1040)):
            bola(c, x, y, 80, 0xe2493f, 8); linha(c, (x-44, y-44), (x+44, y+44), BRANCO, 22); linha(c, (x+44, y-44), (x-44, y+44), BRANCO, 22)
        guy(c, 400, 990, .75, t, walk=True, mouth='o', eye=1.4, brow=1, hl=(-130, -300), hr=(130, -300))
    tit(c, u, 'OUVIU TROVÃO?', 'SAIA DAÍ', y=190)
def p_abrigo(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        tempestade(c, t, 460); chao(c, 960, 0x6b6f82)
        casa(c, 210, 1010, 1.9, t); carro(c, 540, 1060, 1.3, 0x3d8bff)
        guy(c, mix(420, 230, ease(u/2.0)), 1110, .65, t, walk=u < 2.0, mouth='happy')
    tit(c, u, 'CASA OU', 'CARRO FECHADO', y=190)
def p_japensou(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 850):
        sala(c, t, noite=True)
        if (t % 1.6) < .18: relampago(c, 515, 450, 690, 10)
        guy(c, 360, 1100, 1.0, t, mouth='o', eye=1.5, brow=1, hl=(-60, -290), hr=(60, -290), lean=math.sin(t*30)*3)
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
def fundo_fim(c, t): tempestade(c, t, 620, False); chao(c, 960, 0x3f7a4a)
PLANOS = [(0.0, p_abre), (A(1, 'Mas'), p_pergunta), (A(2), p_gelo), (A(2, 'isso'), p_cargas), (A(3), p_salto),
    (A(4), p_quente), (A(5), p_trovao), (A(6), p_luz), (A(6, 'Conte'), p_conta), (A(7), p_brasil),
    (A(8), p_perigo), (A(8, 'Entre'), p_abrigo), (A(9), p_japensou),
    (A(9, 'Me'), fim(fundo_fim, 'TEM MEDO', 'DE TROVÃO?'))]
def CAPA(c):
    tempestade(c, .4, 520, False); chao(c, 960, 0x3f7a4a); relampago(c, 520, 580, 960, 44)
    guy(c, 240, 1110, 1.05, .4, mouth='o', eye=1.6, brow=1, hl=(-150, -330), hr=(130, -330))
    tit(c, 2, 'COMO NASCE', 'UM RAIO?', y=190)

SCENES = montar(PLANOS)
def SONS(): return sons(PLANOS)
