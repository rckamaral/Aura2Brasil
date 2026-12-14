#!/usr/bin/env python3
"""Analisa o blockout do mapa: caminhos, tempos, sightlines, larguras de gargalo, equilibrio de lados.
Modelo grosseiro (grade de 1 m, sem alturas, sem raio do jogador, velocidade fixa). NAO substitui playtest."""
import heapq, json, math, os, sys
B = os.path.join(os.path.dirname(__file__), "data"); M = json.load(open(os.path.join(B, "map01.json")))
W, H = M["size"]; V = M["speed_run_mps"]
zid = [[None] * W for _ in range(H)]; open_ = [[False] * W for _ in range(H)]
for z in M["zones"]:
    x1, y1, x2, y2 = z["rect"]
    for y in range(y1, y2):
        for x in range(x1, x2): open_[y][x] = True; zid[y][x] = z["id"]
for s in M["solids"]:
    x1, y1, x2, y2 = s["rect"]
    for y in range(y1, y2):
        for x in range(x1, x2): open_[y][x] = False
ZN = {z["id"]: z for z in M["zones"]}
def center(rect): return ((rect[0] + rect[2]) // 2, (rect[1] + rect[3]) // 2)
def dijkstra(src):
    d = {src: 0.0}; pq = [(0.0, src)]
    while pq:
        c, (x, y) = heapq.heappop(pq)
        if c > d.get((x, y), 1e9): continue
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            nx, ny = x + dx, y + dy
            if not (0 <= nx < W and 0 <= ny < H and open_[ny][nx]): continue
            if dx and dy and not (open_[y][nx] and open_[ny][x]): continue
            nc = c + (1.414 if dx and dy else 1.0)
            if nc < d.get((nx, ny), 1e9): d[(nx, ny)] = nc; heapq.heappush(pq, (nc, (nx, ny)))
    return d
def snap(p):
    if open_[p[1]][p[0]]: return p
    for r in range(1, 6):
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                x, y = p[0] + dx, p[1] + dy
                if 0 <= x < W and 0 <= y < H and open_[y][x]: return (x, y)
AS = snap(center(ZN["spawn_ataque"]["rect"])); DS = snap(center(ZN["spawn_defesa"]["rect"]))
dA, dD = dijkstra(AS), dijkstra(DS)
pts = {k: snap(center(ZN[k]["rect"])) for k in ("entrada_a_longa", "entrada_a_curta", "site_a", "entrada_b", "site_b", "atrio", "cruzamento", "praca_a", "praca_b")}
t = lambda d, p: d[p] / V
rep = []; P = rep.append; flags = []
P("## Tempos de deslocamento (corrida de EXEMPLO, 5 m/s, sem raio do jogador)\n")
P("| Ponto | Ataque: distância (m) / tempo (s) | Defesa: distância (m) / tempo (s) |\n|---|---|---|")
for k, p in pts.items(): P(f"| {ZN[k]['name']} | {dA[p]:.0f} / {t(dA,p):.1f} | {dD[p]:.0f} / {t(dD,p):.1f} |")
tg = M["targets"]
def chk(label, v, lo, hi):
    ok = lo <= v <= hi; P(f"- {'OK' if ok else 'FORA'}: {label} = {v:.1f} (alvo EXEMPLO {lo}–{hi})")
    if not ok: flags.append(label)
P("\n## Verificações contra as metas de EXEMPLO\n")
for k in ("entrada_a_longa", "entrada_a_curta", "entrada_b"): chk(f"Ataque chega a {ZN[k]['name']} (s)", t(dA, pts[k]), *tg["ataque_chega_entrada_s"])
for k in ("site_a", "site_b"): chk(f"Defesa chega a {ZN[k]['name']} (s)", t(dD, pts[k]), *tg["defesa_chega_sitio_s"])
dS = dijkstra(pts["site_a"]); rot = dS[pts["site_b"]] / V
chk("Rotação da defesa entre sítios, menor caminho (s)", rot, *tg["rotacao_defesa_entre_sitios_s"])
for k in ("entrada_a_longa", "entrada_b"):
    pct = 100 * t(dA, pts[k]) / 100
    P(f"- {'OK' if pct <= tg['ataque_chega_entrada_vs_100s_max_pct'] else 'FORA'}: {ZN[k]['name']} consome {pct:.0f}% dos 100 s (máx. EXEMPLO {tg['ataque_chega_entrada_vs_100s_max_pct']}%)")
# equilibrio de area
a_first = d_first = 0
for (x, y), da in dA.items():
    dd = dD.get((x, y))
    if dd is None: continue
    if da < dd - 0.5: a_first += 1
    elif dd < da - 0.5: d_first += 1
tot = a_first + d_first
P(f"\n## Controle de área (células mais próximas de cada spawn)\n\nAtaque chega primeiro a {100*a_first/tot:.0f}% da área aberta; defesa a {100*d_first/tot:.0f}% (modelo sem posicionamento real; só um indicador).\n")
# sightlines
runs = []
for y in range(H):
    x = 0
    while x < W:
        if open_[y][x]:
            s = x
            while x < W and open_[y][x]: x += 1
            runs.append((x - s, "horizontal", s, y, x, y))
        else: x += 1
for x in range(W):
    y = 0
    while y < H:
        if open_[y][x]:
            s = y
            while y < H and open_[y][x]: y += 1
            runs.append((y - s, "vertical", x, s, x, y))
        else: y += 1
longest = sorted(runs, reverse=True)[:6]
P("## Linhas retas abertas mais longas (m, na grade)\n\n| Comprimento (m) | Direção | Início | Fim | Zona aproximada |\n|---|---|---|---|---|")
for l, dr, x1, y1, x2, y2 in longest:
    P(f"| {l} | {dr} | ({x1},{y1}) | ({x2},{y2}) | {ZN[zid[y1][x1]]['name']} |")
mx = longest[0][0]
if mx > 45: flags.append("sightline > 45 m"); P(f"\nFORA: linha de visão de {mx} m excede 45 m (EXEMPLO); considerar quebrar com cobertura.")
else: P(f"\nOK: maior linha reta aberta {mx} m (limite de EXEMPLO 45 m).")
# gargalos x fumaça
P("\n## Larguras das entradas e fumaça\n")
sm = 2 * M["targets"]["fumaca_raio_m"]
P(f"Diâmetro de fumaça de EXEMPLO: {sm:.0f} m.\n\n| Entrada | Largura (m) | Uma fumaça fecha? |\n|---|---|---|")
for z in M["zones"]:
    if z["kind"] in ("entry",) or z["id"] in ("dobra_a", "dobra_b", "rampa_norte", "rampa_sul", "gal_a", "gal_b"):
        x1, y1, x2, y2 = z["rect"]; w = min(x2 - x1, y2 - y1)
        P(f"| {z['name']} | {w} | {'sim' if w <= sm else 'não (precisa de 2 ou da Cortina)'} |")
# areas de sitio
for s in ("A", "B"):
    x1, y1, x2, y2 = M["plant_zones"][s]; P(f"\n- Volume de instalação do sítio {s}: {(x2-x1)}×{(y2-y1)} = {(x2-x1)*(y2-y1)} m² (blocos de cobertura excluídos do cálculo)")
# rotas distintas por sitio (contagem simples por entradas e dobras)
P("\n## Rotas por sítio (por desenho)\n\n- Sítio A: Corredor Solar (longa), Entrada A Curta (via Rampa Norte), Dobra A (defesa), Galeria Leste A (defesa).\n- Sítio B: Corredor da Estufa, Rampa Sul, Dobra B (defesa), Galeria Leste B (defesa).\n")
open(os.path.join(os.path.dirname(__file__), "results", "map01_report.md"), "w").write("\n".join(rep))
print("\n".join(rep)); print("\nFLAGS:", flags)
# SVG
sc = 10
col = {"spawn": "#9fd3ff", "route": "#e8e8e8", "hub": "#f3e6bf", "entry": "#ffd4a8", "site": "#c9f0c9"}
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*sc}" height="{H*sc}" viewBox="0 0 {W*sc} {H*sc}"><rect width="100%" height="100%" fill="#1b1f2a"/>']
for z in M["zones"]:
    x1, y1, x2, y2 = z["rect"]; svg.append(f'<rect x="{x1*sc}" y="{y1*sc}" width="{(x2-x1)*sc}" height="{(y2-y1)*sc}" fill="{col[z["kind"]]}" stroke="#666" stroke-width="1"/>')
for s in M["solids"]:
    x1, y1, x2, y2 = s["rect"]; svg.append(f'<rect x="{x1*sc}" y="{y1*sc}" width="{(x2-x1)*sc}" height="{(y2-y1)*sc}" fill="#4a4f5e"/>')
for k, (x1, y1, x2, y2) in M["plant_zones"].items():
    svg.append(f'<rect x="{x1*sc}" y="{y1*sc}" width="{(x2-x1)*sc}" height="{(y2-y1)*sc}" fill="none" stroke="#2a9d2a" stroke-width="2" stroke-dasharray="6 4"/>')
    svg.append(f'<text x="{(x1+x2)/2*sc}" y="{(y1+y2)/2*sc}" font-size="34" fill="#1b5e1b" text-anchor="middle" font-family="sans-serif">{k}</text>')
for z in M["zones"]:
    x1, y1, x2, y2 = z["rect"]
    if z["kind"] in ("spawn", "hub", "site"): svg.append(f'<text x="{(x1+x2)/2*sc}" y="{y1*sc+16}" font-size="12" fill="#222" text-anchor="middle" font-family="sans-serif">{z["name"]}</text>')
svg.append("</svg>"); open(os.path.join(os.path.dirname(__file__), "results", "map01.svg"), "w").write("".join(svg))
sys.exit(0)
