# Cenas de "E se o Sol apagasse?". Carregado por render.py.
def L(n): return T['shots'][n-1]['start']
def Q(n, p, k=0): return W_(n, p, k)-L(n)

def sol(c, x, y, r, t, on=1.0):
    if on > .02:
        glow(c, x, y, r*3.2, 0xffd34d, .85*on)
        for i in range(12):
            g = i*TAU/12+t*.4
            c.drawLine(x+math.cos(g)*r*1.25, y+math.sin(g)*r*1.25, x+math.cos(g)*r*(1.55+.08*math.sin(t*5+i)), y+math.sin(g)*r*(1.55+.08*math.sin(t*5+i)), P(0xffd34d, on, stroke=max(5, r*.14)))
    c.drawCircle(x, y, r, P(0x3a2f4e))
    c.drawCircle(x, y, r, P(0xffe14d, on))
    c.drawCircle(x, y, r, P(INK, stroke=7))

def lua(c, x, y, r, a=1.0):
    if a <= .02: return
    glow(c, x, y, r*2.4, 0xbfd4ff, .5*a)
    c.drawCircle(x, y, r, P(0xe8ebf8, a))
    for dx, dy, q in ((-.3, -.2, .22), (.3, .25, .28), (.15, -.4, .13)): c.drawCircle(x+dx*r, y+dy*r, q*r, P(0xbcc1da, a))
    c.drawCircle(x, y, r, P(INK, a, stroke=6))

def noite(c, t):
    vgrad(c, -60, H+60, [0x050a26, 0x101a4a, 0x26306a], -60, W+120)
    for x, y, r, f in ESTRELAS:
        c.drawCircle(x, y, r, P(0xffffff, .4+.5*abs(math.sin(t*2+f))))

def relogio(c, x, y, s, seg, cor=AMARELO):
    c.save(); c.translate(x, y); c.scale(s, s)
    caixa(c, -190, -72, 380, 144, 0x171e4a, 38, 9)
    seg = max(0, int(math.ceil(seg)))
    text(c, f'{seg//60:02d}:{seg % 60:02d}', 0, 40, 112, cor, INK, 8)
    c.restore()

def neve(c, t, n=90, a=.9):
    r = random.Random(6)
    for _ in range(n):
        x, y, v = r.uniform(0, W), r.uniform(0, H), r.uniform(60, 160)
        c.drawCircle((x+math.sin(t+y)*16) % W, (y+v*t) % H, r.uniform(2, 5), P(0xffffff, a))

def praia(c, t):
    ceu_dia(c, t)
    rect(c, -60, 720, W+120, 220, P(0x2f9be8)); c.drawLine(-60, 720, W+60, 720, P(INK, stroke=6))
    for i in range(7):
        y = 750+i*26; x = (i*137+t*40) % (W+200)-100
        quad(c, (x, y), (x+30, y-12), (x+60, y), P(0xbfefff, stroke=7))
    rect(c, -60, 900, W+120, H, P(0xf2cf8b)); c.drawLine(-60, 900, W+60, 900, P(INK, stroke=7))
    # guarda-sol, cadeira e castelo
    c.drawLine(190, 1060, 225, 760, P(INK, stroke=18)); c.drawLine(190, 1060, 225, 760, P(0xc98a52, stroke=8))
    forma(c, [(75, 810), (130, 735), (230, 708), (330, 745), (375, 825), (280, 790), (180, 790)], 0xe2493f, 7)
    forma(c, [(180, 790), (230, 708), (280, 790)], 0xffffff, 6)
    caixa(c, 520, 1010, 130, 60, 0xd9995a, 6, 6)
    for i in range(3): caixa(c, 522+i*44, 985, 34, 30, 0xd9995a, 3, 5)
    c.drawCircle(80, 985, 34, P(0xff5a3d)); c.drawCircle(80, 985, 34, P(INK, stroke=6)); quad(c, (50, 976), (80, 998), (110, 976), P(0xffffff, stroke=9))

def s1(c, t, u, d):
    voce = Q(1, 'Você')-.15
    if u < voce:
        apaga = Q(1, 'agora')+.25
        on = 1-clamp((u-apaga)/.25)
        with cam(c, 1.0+.12*ease(u/voce), 360, 620, math.sin(t*60)*8*(1-on)*(1-clamp(u-apaga-.3)), 0):
            noite(c, t)
            sol(c, 360, 700, 190, t, on)
            planeta(c, 600, 1000, 70, t*.3, t)
        letreiro(c, 'E SE O SOL', 360, 170, u+.2, 100, 0xffffff)
        letreiro(c, 'APAGASSE?', 360, 310, u-Q(1, 'apagasse')+.1, 130)
    else:
        v = u-voce
        with cam(c, 1.0+.09*ease(v/(d-voce)), 360, 800):
            praia(c, t)
            sol(c, 600, 150, 55, t)
            guy(c, 385, 1055, .72, t, mouth='happy', hl=(-135, -190), hr=(95, -285+math.sin(v*6)*8))
        oito = u-Q(1, 'oito')+.3
        relogio(c, 320, 470, pop(oito/.3), 480-max(0, oito-.3))
        perc = v-(Q(1, 'perceber')-Q(1, 'Você'))+.2      # as duas linhas entram juntas
        letreiro(c, 'VOCÊ NEM', 360, 200, perc, 96, 0xffffff)
        letreiro(c, 'IA PERCEBER', 360, 320, perc-.08, 96, 0x52e07a)

def s2(c, t, u, d):
    luz = Q(2, 'luz'); oito = Q(2, 'oito'); ou = Q(2, 'Ou'); cam_ = Q(2, 'caminho'); ceu = Q(2, 'vendo')
    on = 1-clamp((u-Q(2, 'apagar'))/.25)
    topo, baixo = 560, 835        # borda do Sol e cabeça de quem está na Terra
    with cam(c, 1.0+.05*ease(u/d), 360, 700):
        noite(c, t)
        sol(c, 360, 450, 110, t, on)
        planeta(c, 360, 985, 110, .2, t, True)
        if u < luz-.1:                       # a distância
            k = ease((u-Q(2, 'cento')+.3)/1.2)
            fim = mix(topo+20, baixo, k)
            y = topo+20
            while y < fim:
                c.drawLine(500, y, 500, min(y+22, fim), P(0xffffff, stroke=9)); y += 36
            c.drawLine(470, topo+20, 530, topo+20, P(0xffffff, stroke=9))
            if k > .97: c.drawLine(470, baixo, 530, baixo, P(0xffffff, stroke=9))
        else:
            # viagem da luz; depois que o Sol apaga, o último pedaço continua vindo
            frente = mix(topo, baixo, clamp((u-luz)/(oito-luz+.6)))
            tras = topo if on > .5 else mix(topo, topo+(baixo-topo)*.72, clamp((u-Q(2, 'apagar'))/(d-Q(2, 'apagar'))))
            if frente-tras > 8:
                glow(c, 360, (frente+tras)/2, 110, 0xffd34d, .5)
                rect(c, 332, tras, 56, frente-tras, P(0xffe14d, .93), 26)
                y = tras+16+(u*230) % 62
                while y < frente-20:
                    c.drawLine(344, y, 376, y+9, P(0xffffff, stroke=7)); y += 62
        guy(c, 360, 878, .3, t, mouth='smile', hr=(100, -250) if u > ceu else None)
    if u < luz-.1:
        letreiro(c, 'O SOL ESTÁ LONGE', 360, 150, u-.1, 72, 0xffffff)
        letreiro(c, '150 MILHÕES DE KM', 360, 265, u-Q(2, 'cento')+.1, 76)
    elif u < ou-.15:
        letreiro(c, 'A LUZ LEVA', 360, 150, u-luz+.1, 96, 0xffffff)
        relogio(c, 360, 262, .8, 480*clamp((u-luz)/(oito-luz+.6)))
    elif u < ceu-.2:
        letreiro(c, 'O SOL APAGA...', 360, 150, u-ou, 92, 0xff5a3d)
        letreiro(c, 'A ÚLTIMA LUZ AINDA VEM', 360, 265, u-Q(2, 'última'), 58)
    else:
        letreiro(c, 'VOCÊ AINDA', 360, 150, u-ceu+.2, 96, 0xffffff)
        letreiro(c, 'VÊ O SOL', 360, 270, u-ceu-.2, 110, 0x52e07a)

def s3(c, t, u, d):
    zera = Q(3, 'acabam')+.2
    lu = Q(3, 'Lua')+.45
    with cam(c, 1.0+.07*ease(u/d), 360, 700, math.sin(u*60)*14*math.exp(-max(0, u-zera)*7)*(u > zera), 0):
        if u < zera:
            cidade(c, t)
            guy(c, 360, 1005, .72, t, mouth='smile', look=(0, -.6), hr=(120, -250))
        else:
            noite(c, t)
            predio(c, 20, 930, 150, 300, 0x2c3566, 1); predio(c, 545, 930, 160, 370, 0x35306a, 2)
            casa(c, 290, 930, 1.05)
            rect(c, -60, 925, W+120, H, P(0x1e3a3a)); c.drawLine(-60, 925, W+60, 925, P(INK, stroke=7))
            caixa(c, -60, 958, W+120, 150, 0x252a40, 0, 6)
            for x in (95, 625): glow(c, x, 800, 150, 0xffe9a0, .55)
            a = 1-clamp((u-lu)/.35)
            lua(c, 360, 520, 74, a)
            if a < .98:
                for i in range(20):
                    g = i*TAU/20; q = 80+(1-a)*40
                    c.drawCircle(360+math.cos(g)*q, 520+math.sin(g)*q, 4, P(0xffffff, .6*(1-clamp(u-lu-.5))))
            guy(c, 360, 1005, .72, t, mouth='o', eye=1.35, brow=1.0, look=(0, -1), hl=(-135, -270), hr=(135, -270))
    if u < zera:
        relogio(c, 360, 330, 1.0, 4*(1-u/zera), 0xff5a3d)
        letreiro(c, 'O TEMPO ACABA', 360, 170, u, 80, 0xffffff)
    else:
        relogio(c, 360, 150, .8, 0, 0xff5a3d)
        letreiro(c, 'ESCURO TOTAL', 360, 300, u-zera, 96, 0xffffff)
        letreiro(c, 'ATÉ A LUA SOME', 360, 405, u-lu, 80)

def s4(c, t, u, d):
    solta = Q(4, 'Sem')+.4
    with cam(c, 1.0+.04*ease(u/d), 360, 700):
        noite(c, t)
        cx, cy, R = 330, 760, 230
        for i in range(48):
            g = i*TAU/48
            c.drawCircle(cx+math.cos(g)*R, cy+math.sin(g)*R, 5, P(0xffffff, .7 if u < solta else .25))
        sol(c, cx, cy, 80, t, 0)
        g = math.pi/2+1.7*(solta-min(u, solta))     # chega ao ponto de baixo quando solta
        px, py = cx+math.cos(g)*R, cy+math.sin(g)*R
        if u > solta:
            v = u-solta
            px = cx+min(330, 150*v); py = cy+R
            for i in range(10): c.drawLine(px-70-i*34, py, px-92-i*34, py, P(0x7ad0ff, max(0, 1-i*.1), stroke=12))
        else:
            c.drawLine(cx, cy, px, py, P(0xffd34d, .8, stroke=8))
        planeta(c, px, py, 62, t*.4, t)
        guy(c, px, py-56, .26, t, mouth='o' if u > solta else 'smile', hl=(-120, -260), hr=(120, -260))
    if u < solta:
        letreiro(c, 'O SOL SEGURA', 360, 160, u-Q(4, 'É'), 92, 0xffffff)
        letreiro(c, 'A TERRA', 360, 275, u-Q(4, 'segura')-.3, 100)
    else:
        letreiro(c, 'SEM ELE,', 360, 160, u-solta, 100, 0xffffff)
        letreiro(c, 'A TERRA ESCAPA', 360, 275, u-solta-.3, 90, 0xff5a3d)
    vel = Q(4, 'mais')
    z = pop((u-vel+.2)/.3)
    if z > 0:
        c.save(); c.translate(360, 405); c.scale(z, z)
        caixa(c, -230, -56, 460, 112, 0x171e4a, 32, 8)
        text(c, f'{int(107000*ease((u-vel+.2)/1.4)):,}'.replace(',', '.')+' km/h', 0, 25, 70, AMARELO, INK, 8); c.restore()

def s5(c, t, u, d):
    sem = Q(5, 'semana'); ano = Q(5, 'ano')
    frio = ease(u/(ano+.5))
    with cam(c, 1.0+.07*ease(u/d), 360, 700, math.sin(t*50)*3*frio, 0):
        noite(c, t)
        predio(c, 20, 930, 150, 300, 0x56689c, 1); predio(c, 545, 930, 160, 370, 0x6a78b0, 2)
        casa(c, 300, 930, 1.0)
        rect(c, -60, 925, W+120, H, P(0xdcefff)); c.drawLine(-60, 925, W+60, 925, P(INK, stroke=7))
        for x, w in ((20, 150), (545, 160)):
            rect(c, x-6, 930-(300 if x == 20 else 370)-12, w+12, 26, P(0xffffff), 12)
            for i in range(6):
                h = (26+(i*13) % 30)*frio
                forma(c, [(x+8+i*24, 930-(300 if x == 20 else 370)+12), (x+22+i*24, 930-(300 if x == 20 else 370)+12), (x+15+i*24, 930-(300 if x == 20 else 370)+12+h)], 0xbfefff, 3)
        forma(c, [(182, 802), (300, 704), (418, 802), (300, 735)], 0xffffff, 5)
        guy(c, 400, 1020, .68, t, mouth='grit', eye=1.0, brow=.7, hl=(20, -175), hr=(-20, -165), crouch=10)
        # termômetro
        caixa(c, 60, 520, 64, 340, 0xffffff, 32, 7)
        alt = mix(270, 36, frio)
        rect(c, 80, 830-alt, 24, alt, P(0xff5a3d if frio < .45 else 0x3d8bff), 10)
        c.drawCircle(92, 850, 46, P(0xff5a3d if frio < .45 else 0x3d8bff)); c.drawCircle(92, 850, 46, P(INK, stroke=7))
        neve(c, t, int(30+110*frio))
    c.drawRect(skia.Rect.MakeWH(W, H), P(0x9fd8ff, .14*frio))
    letreiro(c, 'VEM O FRIO', 360, 160, u-.1, 104, 0xffffff)
    if u < ano-.3:
        letreiro(c, '1 SEMANA: 0°', 360, 285, u-sem+.1, 84, 0x8fe4ff)
    else:
        letreiro(c, '1 ANO: -70°', 360, 285, u-ano+.3, 100, 0x8fe4ff)

def flor(c, x, y, cor, murcha, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    topo = (60*murcha, -120+90*murcha)
    quad(c, (0, 0), (0, -110), topo, P(0x3fb65a if murcha < .6 else 0x8a7a4a, stroke=13))
    pet = cor if murcha < .6 else 0x9a7b55
    for i in range(6):
        g = i*TAU/6+murcha
        c.drawCircle(topo[0]+math.cos(g)*24, topo[1]+math.sin(g)*24, 19, P(pet)); c.drawCircle(topo[0]+math.cos(g)*24, topo[1]+math.sin(g)*24, 19, P(INK, stroke=4))
    c.drawCircle(*topo, 17, P(AMARELO)); c.drawCircle(*topo, 17, P(INK, stroke=4))
    c.restore()

def s6(c, t, u, d):
    morrem = Q(6, 'morrem'); grandes = Q(6, 'grandes')
    with cam(c, 1.0+.08*ease(u/d), 360, 800):
        noite(c, t)
        rect(c, -60, 960, W+120, H, P(0x4a3a2c)); c.drawLine(-60, 960, W+60, 960, P(INK, stroke=7))
        glow(c, 520, 700, 300, 0x7dffb0, .3*clamp((u-grandes+.3)/.5))
        arvore(c, 530, 965, 2.3, .06*math.sin(t*2))
        for i, (x, cor) in enumerate(((60, 0xff6fb5), (150, 0xff5a3d), (245, 0x7ad0ff), (335, 0xc08bff))):
            flor(c, x, 965, cor, ease((u-morrem-i*.25)/.9))
        guy(c, 230, 1085, .62, t, mouth='o' if u > morrem else 'smile', look=(-1 if u < grandes else 1, -.3), hr=(120, -240) if u > grandes else None)
    letreiro(c, 'SEM LUZ,', 360, 160, u-.1, 100, 0xffffff)
    letreiro(c, 'SEM COMIDA', 360, 280, u-.6, 100, 0xff5a3d)
    letreiro(c, 'ÁRVORES AGUENTAM ANOS', 360, 400, u-grandes, 62, 0x52e07a)

def peixe(c, x, y, s, cor, dir_, t):
    c.save(); c.translate(x, y); c.scale(s*dir_, s)
    forma(c, [(-40, 0), (-76, -28+math.sin(t*9+x)*6), (-76, 28+math.sin(t*9+x)*6)], cor, 5)
    oval(c, 0, 0, 52, 30, P(cor)); oval(c, 0, 0, 52, 30, P(INK, stroke=5))
    c.drawCircle(24, -7, 10, P(0xffffff)); c.drawCircle(27, -7, 5, P(INK))
    c.restore()

def pinguim(c, x, y, s, t, fase=0):
    c.save(); c.translate(x, y); c.rotate(math.sin(t*3+fase)*5); c.scale(s, s)
    for dx in (-24, 24): oval(c, dx, 0, 22, 9, P(0xffa62e)); oval(c, dx, 0, 22, 9, P(INK, stroke=4))
    oval(c, 0, -66, 50, 68, P(0x25304f)); oval(c, 0, -66, 50, 68, P(INK, stroke=6))
    oval(c, 0, -52, 34, 50, P(0xffffff))
    for lado in (-1, 1):
        c.drawLine(lado*46, -86, lado*66, -44+math.sin(t*6+fase)*12, P(0x25304f, stroke=18))
        c.drawCircle(lado*16, -102, 11, P(0xffffff)); c.drawCircle(lado*16, -102, 5.5, P(INK))
    forma(c, [(-12, -86), (12, -86), (0, -68)], 0xffa62e, 4)
    c.restore()

def s7(c, t, u, d):
    fundo = Q(7, 'camada')
    with cam(c, 1.0+.1*ease(u/d), 360, 850):
        noite(c, t)
        vgrad(c, 520, H+60, [0x2a8fd0, 0x135490, 0x0a2450], -60, W+120)
        esp = 20+90*ease(u/2.0)
        path = skia.Path(); path.moveTo(-60, 500)
        for i in range(13): path.lineTo(-60+i*70, 500+(i % 2)*16)
        for i in range(12, -1, -1): path.lineTo(-60+i*70, 500+esp+((i+1) % 3)*14)
        path.close(); c.drawPath(path, P(0xeaf8ff)); c.drawPath(path, P(INK, stroke=7))
        forma(c, [(-60, H+60), (-60, 1150), (150, 1090), (330, 1170), (470, 1060), (560, 1070), (780, 1170), (780, H+60)], 0x3b2f42, 7)
        glow(c, 515, 1055, 230, 0xff8a2e, .8)
        r = random.Random(3)
        for i in range(14):
            y = 1055-((u*110+i*47) % 330)
            c.drawCircle(515+math.sin(i*2+t*3)*30, y, r.uniform(7, 16), P(0xffc27a, .7))
        for i, (y, cor, dir_, v, s) in enumerate(((700, 0xff9d3d, 1, 70, 1.0), (830, 0xffd83d, -1, 55, .8), (960, 0xff6fb5, 1, 40, .7), (760, 0x52e07a, -1, 90, .6))):
            peixe(c, (i*230+dir_*v*u) % (W+240)-120, y+math.sin(t*2+i)*14, s, cor, dir_, t)
        pinguim(c, 130, 505, .8, t, 0)
        neve(c, t, 25, .7)
    letreiro(c, 'GELO EM CIMA', 360, 180, u-.4, 92, 0xffffff)
    letreiro(c, 'VIDA LÁ EMBAIXO', 360, 300, u-fundo-.6, 88, 0x52e07a)

def s8(c, t, u, d):
    calor = Q(8, 'calor')
    with cam(c, 1.0+.09*ease(u/d), 360, 760):
        noite(c, t)
        rect(c, -60, 470, W+120, 46, P(0xeaf8ff)); c.drawLine(-60, 470, W+60, 470, P(INK, stroke=7))
        casa(c, 150, 472, .7); arvore(c, 610, 472, .6)
        rect(c, -60, 516, W+120, H, P(0x6e4530))
        r = random.Random(12)
        for _ in range(70): oval(c, r.uniform(0, W), r.uniform(540, 1200), r.uniform(8, 22), r.uniform(6, 14), P(r.choice((0x58361f, 0x8a5a3c))))
        glow(c, 360, 1260, 460, 0xff6a1f, .9)
        forma(c, [(-60, H+60), (-60, 1180), (180, 1140), (380, 1190), (560, 1130), (780, 1185), (780, H+60)], 0xff7a1f, 7)
        caixa(c, 100, 620, 520, 400, 0x6a4a63, 30, 9)
        glow(c, 360, 760, 330, 0xffc25a, .65)
        rect(c, 330, 505, 60, 118, P(0x2a2e45))
        c.drawLine(600, 1150, 600, 880, P(0xff9d3d, stroke=26)); c.drawLine(600, 880, 540, 880, P(0xff9d3d, stroke=26))
        caixa(c, 460, 840, 90, 120, 0xaeb6c8, 12, 6)
        for i in range(4): c.drawLine(474, 862+i*24, 536, 862+i*24, P(0xff5a3d, .5+.5*abs(math.sin(t*4+i)), stroke=8))
        guy(c, 330, 995, .66, t, mouth='happy' if u > calor else 'smile', hl=(20, -175), hr=(-20, -165))
        forma(c, [(285, 870), (375, 870), (410, 990), (250, 990)], 0xe2493f, 7)
        for i in range(3): c.drawLine(272+i*8, 905+i*28, 388+i*6, 905+i*28, P(0xffd83d, stroke=8))
        caixa(c, 135, 920, 90, 90, 0xb9773f, 8, 5)
        for x in (150, 185): caixa(c, x, 885, 28, 38, 0x8fd0a0, 6, 4)
    letreiro(c, 'E A GENTE?', 360, 105, u-.05, 104, 0xffffff)
    letreiro(c, 'DEBAIXO DA TERRA', 360, 195, u-Q(8, 'debaixo'), 80)
    letreiro(c, 'PERTO DO CALOR', 360, 280, u-calor, 76, 0xff9d3d)

def s9(c, t, u, d):
    mas = Q(9, 'Mas')
    with cam(c, 1.0+.09*ease(u/d), 360, 800):
        praia(c, t)
        sol(c, 600, 160, 62, t, clamp(u/.6))
        guy(c, 385, 1055, .72, t, mouth='o' if u > mas else 'happy', look=(0, 0), hl=(-118, -205) if u > mas else (-150, -300), hr=(118, -205) if u > mas else (150, -300))
    if u < mas:
        letreiro(c, 'CALMA!', 360, 220, u, 140, 0x52e07a)
        letreiro(c, 'ELE NÃO VAI APAGAR', 360, 350, u-.6, 68, 0xffffff)
    else:
        v = u-mas
        letreiro(c, 'O QUE VOCÊ FARIA', 360, 170, v, 74, 0xffffff)
        letreiro(c, 'NOS ÚLTIMOS', 360, 270, v-.3, 82, 0xffffff)
        relogio(c, 360, 430, pop((v-.5)/.3), 480-max(0, v-.5))
        letreiro(c, 'COMENTA AÍ', 360, 570, u-Q(9, 'comentários'), 62, 0x52e07a)
        seg = u-Q(9, 'segue')+.15
        if seg > 0:
            z = pop(seg/.3)*(1+.05*math.sin(seg*9))
            c.save(); c.translate(360, 700); c.scale(z, z)
            caixa(c, -250, -62, 500, 124, 0xe2493f, 62, 9)
            text(c, '+ ME SEGUE', 0, 24, 66, 0xffffff, INK, 10); c.restore()

SCENES = [(0.0, s1)] + [(L(n)-.1, f) for n, f in enumerate((s2, s3, s4, s5, s6, s7, s8, s9), start=2)]
