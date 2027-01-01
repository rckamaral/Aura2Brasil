carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py'); carrega(AQUI/'kit3.py')
SAIDA = 'e-se-voce-caisse-num-buraco-negro_v01.mp4'

def esticado(c, x, y, s, t, k, a=0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s*(1-.55*k), s*(1+1.5*k))
    guy(c, 0, 200, 1.0, t, mouth='o', eye=1.6, brow=1, sombra=False, hl=(-130, -260), hr=(130, -260)); c.restore()
def p_nave(c, t, u, d):
    with cam(c, 1.0+.12*ease(u/d), 360, 750):
        ceu_estrelado(c, t); buraco_negro(c, 560, 900, 110, t)
        nave(c, mix(-100, 270, ease(u/(d*.8))), 620+math.sin(t*3)*12, 1.1, t, rot=14)
    tit(c, u, 'PERTO DEMAIS', y=200)
def p_eagora(c, t, u, d):
    with cam(c, 1.0+.2*ease(u/d), 360, 760):
        ceu_estrelado(c, t); buraco_negro(c, 360, 780, 190, t)
    letreiro(c, 'E AGORA?', 360, 240, u, 130, BRANCO)
def p_gravidade(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        ceu_estrelado(c, t); buraco_negro(c, 360, 800, 150, t)
        for i in range(8):
            a = i*TAU/8; k = 1-((t*.6+i/8) % 1); dd = 170+k*260
            bola(c, 360+math.cos(a)*dd, 800+math.sin(a)*dd*.8, 16*(.4+k), 0xbfefff, 5)
    tit(c, u, 'GRAVIDADE', 'EXTREMA', y=200)
def p_luz(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        ceu_estrelado(c, t); buraco_negro(c, 450, 800, 140, t)
        caixa(c, 30, 770, 110, 70, 0x8a93b8, 12, 8)
        for i in range(3):
            k = (u*.6+i/3) % 1; x = mix(150, 430, k)
            linha(c, (x, 805), (min(440, x+60), 805), 0xfff06a, 16)
    selo(c, 'NEM A LUZ ESCAPA', 360, 280, u-Q(2, 'luz')+.6, tam=54)
def p_pes(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 750):
        ceu_estrelado(c, t); buraco_negro(c, 360, 1120, 150, t)
        esticado(c, 360, mix(450, 600, ease(u/d)), .75, t, .12*ease(u/d))
        k = ease((u-Q(3, 'pés')+.4)/.6)
        for x in (220, 500):
            if k > 0: linha(c, (x, 760), (x, 760+140*k), 0xff5a3d, 26); forma(c, [(x-40, 760+140*k), (x+40, 760+140*k), (x, 820+140*k)], 0xff5a3d, 7)
    letreiro(c, 'PUXA OS PÉS', 360, 200, u-Q(3, 'puxa')+.3, 100, BRANCO)
    letreiro(c, 'MAIS FORTE', 360, 310, u-Q(3, 'mais')+.3, 100, VERMELHO)
def p_estica(c, t, u, d):
    with cam(c, 1.0+.06*ease(u/d), 360, 760):
        fundo(c, t, 0x1a0f3f, 0x4a2b8a); buraco_negro(c, 360, 1180, 130, t)
        esticado(c, 360, 780, .65, t, ease(u/(d*.6)))
    tit(c, u, 'COMO UMA', 'MASSINHA', y=190)
def p_nome(c, t, u, d):
    with cam(c, 1.0+.14*ease(u/d), 360, 800):
        fundo(c, t, 0x8a2b5a, 0xff8a3d)
        for i in range(5):
            p = skia.Path(); y = 560+i*90; p.moveTo(90, y)
            p.cubicTo(250, y-90+math.sin(t*4+i)*30, 470, y+90, 630, y+math.sin(t*3+i)*30)
            c.drawPath(p, P(INK, stroke=34)); c.drawPath(p, P(0xffe6a0, 1, stroke=20))
    letreiro(c, 'ESPAGUE-', 360, 210, u-Q(4, 'espaguetificação')+.3, 116, BRANCO)
    letreiro(c, 'TIFICAÇÃO', 360, 335, u-Q(4, 'espaguetificação'), 108)
    selo(c, 'NINGUÉM SOBREVIVE', 360, 1000, u-Q(4, 'ninguém')+.3, 0xb8341d, BRANCO, 52)
def p_longe(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        ceu_estrelado(c, t); buraco_negro(c, 500, 760, 130, t)
        x = mix(80, 300, 1-(1-clamp(u/d))**4); voa(c, x, 760, .42, t*.2, 60)
        amigo(c, 130, 1110, .7, t, mouth='o', hr=(150, -330))
    tit(c, u, 'DE LONGE', 'ELE PARECE PARAR', y=200)
def p_apaga(c, t, u, d):
    k = ease(u/d)
    with cam(c, 1.0+.18*ease(u/d), 360, 760):
        ceu_estrelado(c, t); buraco_negro(c, 500, 760, 130, t)
        c.saveLayerAlpha(None, int(255*(1-.85*k)))
        voa(c, 310, 760, .5, 0, 60)
        c.drawCircle(310, 760, 130, P(0xff3d2a, .45*k)); c.restore()
    letreiro(c, 'VAI SUMINDO', 360, 230, u-.2, 104, 0xff8a6a)
def p_relogio(c, t, u, d):
    with cam(c, 1.0+.1*ease(u/d), 360, 800):
        fundo(c, t, 0x101a4f, 0x2b4ab0)
        relogio(c, 200, 700, 130, t, .15); relogio(c, 520, 700, 130, t, 1.0)
        text(c, 'PERTO', 200, 900, 52, VERMELHO, INK, 10); text(c, 'LONGE', 520, 900, 52, VERDE_T, INK, 10)
        guy(c, 200, 1110, .5, t, mouth='flat'); amigo(c, 520, 1110, .5, t*3, mouth='happy', hr=(140, -300+math.sin(t*12)*30))
    tit(c, u, 'O TEMPO', 'PASSA DIFERENTE', y=200)
def p_distancia(c, t, u, d):
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        ceu_estrelado(c, t); planeta(c, 110, 820, 90, .3+t*.1, t, True); buraco_negro(c, 590, 820, 62, t)
        k = ease(u/1.6)
        for i in range(int(14*k)): linha(c, (220+i*22, 820), (232+i*22, 820), AMARELO, 12)
        guy(c, 360, 1110, .7, t, mouth='happy', hl=(-160, -320), hr=(160, -320))
    letreiro(c, 'CALMA!', 360, 220, u-.1, 124, VERDE_T)
    selo(c, '1.500 ANOS-LUZ', 360, 420, u-Q(8, 'cerca')+.3, tam=60)
def p_japensou(c, t, u, d):
    with cam(c, 1.0+.16*ease(u/d), 360, 800):
        ceu_estrelado(c, t); buraco_negro(c, 500, 620, 110, t); nave(c, 220, 900+math.sin(t*2)*16, 1.0, t, rot=-10)
    letreiro(c, 'JÁ PENSOU?', 360, 200, u+.1, 124)
PLANOS = [(0.0, p_nave), (A(1, 'E'), p_eagora), (A(2), p_gravidade), (A(2, 'nem'), p_luz),
    (A(3), p_pes), (A(4), p_estica), (A(4, 'os'), p_nome), (A(5), p_longe), (A(6), p_apaga),
    (A(7), p_relogio), (A(8), p_distancia), (A(9), p_japensou),
    (A(9, 'Me'), fim(ceu_estrelado, 'VOCÊ ENTRARIA', 'NA NAVE?'))]
def CAPA(c):
    ceu_estrelado(c, .3); buraco_negro(c, 360, 900, 170, .6); esticado(c, 360, 520, .55, .4, .5, 12)
    tit(c, 2, 'E SE VOCÊ CAÍSSE', 'NUM BURACO NEGRO?', y=170)

SCENES = montar(PLANOS)
def SONS(): return sons(PLANOS)
