# Ajudas do terceiro lote. Uso: carrega(AQUI/'kit.py'); carrega(AQUI/'kit2.py'); carrega(AQUI/'kit3.py')
def fundo(c, t, c0, c1, cx=360, cy=750): raios(c, t, c0, c1, cx, cy)

def nuvemx(c, x, y, s, cor=0xffffff, chuva=False, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if chuva:
        for i in range(9):
            k = (t*1.6+i*.37) % 1
            linha(c, (-90+i*23, 30+k*170), (-102+i*23, 62+k*170), 0x52c4ff, 8)
    for dx, dy, r in ((-70, 10, 48), (0, -18, 68), (72, 8, 52), (10, 24, 56)): bola(c, dx, dy, r, cor, 8)
    for dx, dy, r in ((-70, 10, 42), (0, -18, 62), (72, 8, 46), (10, 24, 50)): bola(c, dx, dy, r, cor, 0)
    c.restore()

def solx(c, x, y, r, t):
    for i in range(12):
        a = i*TAU/12+t*.6
        linha(c, (x+math.cos(a)*r*1.3, y+math.sin(a)*r*1.3), (x+math.cos(a)*r*1.7, y+math.sin(a)*r*1.7), 0xffd83d, 14)
    bola(c, x, y, r, 0xffd83d)

def gota(c, x, y, s, cor=0x52c4ff):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, -80); p.cubicTo(30, -30, 55, 0, 55, 30); p.cubicTo(55, 100, -55, 100, -55, 30); p.cubicTo(-55, 0, -30, -30, 0, -80); p.close()
    c.drawPath(p, P(cor)); c.drawPath(p, P(INK, stroke=8)); c.drawCircle(-20, 30, 11, P(0xffffff, .8)); c.restore()

def relampago(c, x, y0, y1, esp=22, a=1.0):
    n = 6; pts = [(x+(0 if i in (0, n) else (46 if i % 2 else -46)), mix(y0, y1, i/n)) for i in range(n+1)]
    for cor, w in ((INK, esp+16), (0xffe14d, esp), (0xffffff, esp*.35)):
        for i in range(n): c.drawLine(*pts[i], *pts[i+1], P(cor, a, stroke=w))

def estrelas(c, t, n=110):
    r = random.Random(11)
    for i in range(n):
        x, y = r.uniform(0, 720), r.uniform(0, 1280)
        c.drawCircle(x, y, r.uniform(1.5, 3.5), P(0xffffff, .35+.6*abs(math.sin(t*2+i))))

def ceu_estrelado(c, t):
    vgrad(c, -60, H+60, [0x050a26, 0x141a52, 0x2b1f5c], -60, W+120); estrelas(c, t)

def nave(c, x, y, s, t, quem=True, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    f = 60+math.sin(t*22)*18
    forma(c, [(-170, -36), (-170-f*1.6, 0), (-170, 36)], 0xff9d3d, 7)
    forma(c, [(-100, -60), (-160, -140), (-40, -84)], 0xe2493f); forma(c, [(-100, 60), (-160, 140), (-40, 84)], 0xe2493f)
    elipse(c, 0, 0, 180, 100, 0xd9e4f5, 9)
    bola(c, 50, -6, 66, 0x9fdcff)
    if quem:
        c.save(); p = skia.Path(); p.addCircle(50, -6, 62); c.clipPath(p, True)
        c.translate(50, 176); guy(c, 0, 0, .55, t, mouth='o', eye=1.5, sombra=False); c.restore()
        c.drawCircle(50, -6, 66, P(INK, stroke=9))
    c.restore()

def buraco_negro(c, x, y, r, t):
    glow(c, x, y, r*2.6, 0xff8a3d, .55)
    for i, cor in enumerate((0xff5a3d, 0xff9d3d, 0xffd83d)):
        c.save(); c.translate(x, y); c.rotate(-14)
        oval(c, 0, 0, r*(2.1-i*.25), r*(.72-i*.1), P(cor, 1, stroke=r*.17)); c.restore()
    bola(c, x, y, r, 0x000000, 0); c.drawCircle(x, y, r+4, P(0xffd83d, .9, stroke=7))
    for i in range(14):
        a = t*(1.6+i % 3*.4)+i*.9; d = r*(1.25+(i % 5)*.22)
        c.drawCircle(x+math.cos(a)*d*1.25, y+math.sin(a)*d*.5, 5, P(0xffffff, .9))

def terra_aneis(c, x, y, R, t, k=1.0, incl=-16):
    def meio(frente):
        c.save(); c.translate(x, y); c.rotate(incl)
        c.clipRect(skia.Rect.MakeXYWH(-R*3, 0 if frente else -R*3, R*6, R*3))
        for i, cor in enumerate((0xc8a15a, 0xfff0c8, 0x9c8266)):
            f = 1.55+i*.2
            oval(c, 0, 0, R*f*k, R*f*.28*k, P(cor, 1, stroke=R*.13))
        c.restore()
    meio(False); planeta(c, x, y, R, .3+t*.1, t, True); meio(True)

def arco_ceu(c, cx, cy, R, k=1.0, cores=(0xfff0c8, 0xc8a15a, 0x9c8266), esp=26):
    for i, cor in enumerate(cores):
        r = R-i*esp
        c.drawArc(skia.Rect.MakeXYWH(cx-r, cy-r, 2*r, 2*r), 180, 180*k, False, P(cor, 1, stroke=esp+2))

ARCO = (0xe2493f, 0xff9d3d, 0xffd83d, 0x52c95a, 0x3d8bff, 0x5a4fd6, 0x9b6fd6)
def arco_iris(c, cx, cy, R, k=1.0, esp=30, volta=180):
    for i, cor in enumerate(ARCO):
        r = R-i*esp
        c.drawArc(skia.Rect.MakeXYWH(cx-r, cy-r, 2*r, 2*r), 180, volta*k, False, P(cor, 1, stroke=esp+2))

def vulcao(c, x, base, s, t, forca=0.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    if forca > 0:
        for i in range(16):
            k = (t*.55+i/16) % 1
            bola(c, math.sin(i*2.3)*k*260, -300-k*460*forca, 30+k*90*forca, (0x6b6f82, 0x8a8f9f, 0x4c505f)[i % 3], 6)
        for i in range(9):
            k = (t*1.2+i/9) % 1
            bola(c, (i-4)*80*k, -300-math.sin(k*math.pi)*280*forca, 17, 0xff6a2a, 6)
    forma(c, [(-330, 0), (-90, -300), (90, -300), (330, 0)], 0x8a5a3c, 10)
    elipse(c, 0, -300, 90, 26, 0xff6a2a if forca > 0 else 0x3a2a20, 8)
    if forca > 0:
        forma(c, [(-50, -292), (-18, -200), (-60, -90), (-10, -140), (20, -292)], 0xff6a2a, 6)
    c.restore()

def bocejo(c, x, y, s, t, k=1.0, quem=guy, **kw):
    kw.setdefault('hr', (46, -300)); kw.setdefault('hl', (-150, -400))
    quem(c, x, y, s, t, mouth='o', eye=max(.12, 1-k), brow=.5*k, **kw)

def copo(c, x, y, s, nivel=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    forma(c, [(-80, -220), (80, -220), (60, 0), (-60, 0)], 0xe8f6ff, 9)
    if nivel > .03:
        h = 190*nivel
        forma(c, [(-61-h*.08, -h), (61+h*.08, -h), (56, -6), (-56, -6)], 0x52c4ff, 0)
    linha(c, (-80, -220), (-60, 0), INK, 9); linha(c, (80, -220), (60, 0), INK, 9)
    c.restore()

def garrafa(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    caixa(c, -40, -170, 80, 170, 0x52c4ff, 22, 8); caixa(c, -20, -208, 40, 40, 0xe2493f, 8, 8); caixa(c, -40, -110, 80, 50, 0xffffff, 4, 5)
    c.restore()

def agua(c, t, y, cor=0x1d8fd6, amp=14, a=1.0):
    p = skia.Path(); p.moveTo(-60, y)
    for i in range(10): p.quadTo(-20+i*90+(t*40) % 90-45, y-amp+math.sin(t*3+i)*8, 30+i*90, y)
    p.lineTo(W+60, H+60); p.lineTo(-60, H+60); p.close()
    c.drawPath(p, P(cor, a)); c.drawPath(p, P(0xffffff, a*.8, stroke=7))

def termometro(c, x, y, k, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    caixa(c, -28, -260, 56, 260, 0xffffff, 28, 9); bola(c, 0, 18, 52, 0xe2493f, 9)
    rect(c, -13, -20-210*k, 26, 40+210*k, P(0xe2493f))
    for i in range(5): linha(c, (30, -220+i*42), (52, -220+i*42), INK, 7)
    c.restore()
