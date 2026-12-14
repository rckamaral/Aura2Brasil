#!/usr/bin/env python3
"""Calcula tiros e tempo para eliminar (TTK) por arma, distancia e armadura.
Modelo analitico simples: todos os tiros acertam a regiao indicada; sem recuo/espalhamento.
NAO substitui playtest. Valores = EXEMPLO."""
import json, sys, os
D = json.load(open(os.path.join(os.path.dirname(__file__), "data", "weapons.json")))
PELLET_HIT = [(8, 0.9), (14, 0.65), (22, 0.35), (999, 0.15)]  # fracao esperada de pellets que acertam
def fall(w, r):
    for lim, m in w["falloff"]:
        if r <= lim: return m
def pel(w, r):
    if w["pellets"] == 1: return 1.0
    for lim, f in PELLET_HIT:
        if r <= lim: return f * w["pellets"]
def dmg(w, region, r): return w[region] * pel(w, r) * fall(w, r)
def shots_to_kill(w, regions, r, armor):
    a = D["armor"][armor]; hp, dur, n = 100.0, float(a["durability"]), 0
    while hp > 1e-9 and n < 100:
        reg = regions[min(n, len(regions) - 1)]
        d = dmg(w, reg, r); ab = a["absorb_head"] if reg == "head" else a["absorb"]
        taken = min(dur, d * ab); dur -= taken; hp -= d - taken; n += 1
    return n if hp <= 1e-9 else None
def ttk(w, n): return None if n is None else (n - 1) * 60.0 / w["rpm"]
def run():
    rows = []; ranges = [8, 20, 40]
    for w in D["weapons"]:
        for armor in ("none", "light", "heavy"):
            for r in ranges:
                nb = shots_to_kill(w, ["body"], r, armor); nh = shots_to_kill(w, ["head"], r, armor)
                rows.append((w["name"], w["cls"], w["price"], armor, r, nb, ttk(w, nb), nh, ttk(w, nh)))
    return rows
def checks():
    out = []; W = {w["id"]: w for w in D["weapons"]}
    for w in D["weapons"]:
        for r in (8, 20, 40):
            n = shots_to_kill(w, ["body"], r, "none")
            if n == 1 and w["id"] != "sentenca": out.append(f"FALHA {w['name']}: mata com 1 tiro no torso a {r} m sem colete")
    for r in (8, 20, 40):
        if shots_to_kill(W["sentenca"], ["body"], r, "heavy") == 1: out.append("FALHA Sentença mata com 1 tiro no torso contra colete pesado")
        if shots_to_kill(W["sentenca"], ["head"], r, "heavy") != 1: out.append(f"AVISO Sentença nao mata com 1 tiro na cabeca contra colete pesado a {r} m")
    for wid in ("falcao", "tempestade", "carcara"):
        n = shots_to_kill(W[wid], ["head"], 20, "none")
        if n == 1: out.append(f"AVISO {W[wid]['name']} mata na cabeca com 1 tiro sem colete a 20 m")
    a = ttk(W["falcao"], shots_to_kill(W["falcao"], ["body"], 20, "none"))
    out.append(f"INFO TTK de torso do Falcão a 20 m sem colete: {a:.2f} s")
    # custo-beneficio: a arma mais cara nao pode ter TTK pior que a mais barata da mesma classe a 20 m
    for cls in {w["cls"] for w in D["weapons"]}:
        ws = sorted([w for w in D["weapons"] if w["cls"] == cls], key=lambda w: w["price"])
        for lo, hi in zip(ws, ws[1:]):
            tl = ttk(lo, shots_to_kill(lo, ["body"], 20, "light")); th = ttk(hi, shots_to_kill(hi, ["body"], 20, "light"))
            if tl is not None and th is not None and th > tl + 1e-9:
                out.append(f"REVISAR {hi['name']} (mais cara) tem TTK de torso pior que {lo['name']} a 20 m com colete leve ({th:.2f} s vs {tl:.2f} s); justificar por outro atributo (alcance, penetracao, precisao) ou ajustar")
    return out
if __name__ == "__main__":
    rows = run(); fmt = lambda x: "-" if x is None else (f"{x:.2f}" if isinstance(x, float) else str(x))
    print("| Arma | Classe | Preço | Colete | Dist. (m) | Tiros torso | TTK torso (s) | Tiros cabeça | TTK cabeça (s) |\n|---|---|---|---|---|---|---|---|---|")
    for r in rows: print("| " + " | ".join(fmt(x) for x in r) + " |")
    print("\n## Verificações\n"); [print("- " + c) for c in checks()]
