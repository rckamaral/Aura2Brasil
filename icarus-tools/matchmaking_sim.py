#!/usr/bin/env python3
"""Simulador de matchmaking e rating (modelo de brinquedo, valores EXEMPLO).
Experimento 1: convergencia do rating (Elo com incerteza) com times de 5.
Experimento 2: fila com janela de busca expansivel vs populacao simultanea.
NAO preve comportamento real: usa habilidade verdadeira conhecida, partida decidida por curva logistica."""
import math, random, statistics, sys
P = dict(w0=75, grow_per_10s=25, cap=400, match_len_s=2100, dt=5, hours=4, k_base=24.0, k_mult=4.0, d0=350.0, d_min=60.0, d_shrink=0.97, scale=400.0)
def p_win(a, b): return 1 / (1 + 10 ** (-(a - b) / P["scale"]))
def exp1(n_players=2000, games=30, seed=1):
    rng = random.Random(seed); skill = [rng.gauss(1500, 250) for _ in range(n_players)]
    r = [1500.0] * n_players; d = [P["d0"]] * n_players; played = [0] * n_players; out = {}
    def corr():
        mx, my = statistics.mean(skill), statistics.mean(r)
        den = math.sqrt(sum((a - mx) ** 2 for a in skill) * sum((b - my) ** 2 for b in r))
        return 0.0 if den == 0 else sum((a - mx) * (b - my) for a, b in zip(skill, r)) / den
    checkpoints = {0, 5, 10, 20, 30, 50}
    out[0] = (corr(), statistics.mean(abs(a - b) for a, b in zip(skill, r)))
    for g in range(1, max(checkpoints) + 1):
        order = sorted(range(n_players), key=lambda i: r[i] + rng.gauss(0, 60))  # fila ordenada por rating com ruido (aproxima matchmaking)
        for s in range(0, n_players - 9, 10):
            grp = order[s:s + 10]; rng.shuffle(grp)
            # times balanceados por rating (greedy)
            grp.sort(key=lambda i: -r[i]); A, Bt = [], []
            for i in grp: (A if sum(r[j] for j in A) <= sum(r[j] for j in Bt) and len(A) < 5 or len(Bt) >= 5 else Bt).append(i)
            sa = statistics.mean(skill[i] for i in A); sb = statistics.mean(skill[i] for i in Bt)
            win_a = rng.random() < p_win(sa, sb)
            ra, rb = statistics.mean(r[i] for i in A), statistics.mean(r[i] for i in Bt); ea = p_win(ra, rb)
            for team, won, e in ((A, win_a, ea), (Bt, not win_a, 1 - ea)):
                for i in team:
                    k = P["k_base"] * d[i] / P["d0"] * P["k_mult"]
                    r[i] += k * ((1.0 if won else 0.0) - e); d[i] = max(P["d_min"], d[i] * P["d_shrink"]); played[i] += 1
        if g in checkpoints: out[g] = (corr(), statistics.mean(abs(a - b) for a, b in zip(skill, r)))
    return out
def exp2(pop, seed=3):
    rng = random.Random(seed); lam = pop / (P["match_len_s"] + 60)   # chegadas/s em regime
    queue = []; waits = []; spreads = []; diffs = []; t = 0.0; T = P["hours"] * 3600; unmatched_cap = 0
    while t < T:
        L, k, pp = math.exp(-lam * P["dt"]), 0, 1.0
        while True:
            pp *= rng.random()
            if pp <= L: break
            k += 1
        arrivals = k
        for _ in range(arrivals): queue.append([rng.gauss(1500, 250), t])
        queue.sort(key=lambda q: q[0]); i = 0; used = set()
        while i + 10 <= len(queue):
            grp = queue[i:i + 10]; w = lambda q: min(P["cap"], P["w0"] + P["grow_per_10s"] * (t - q[1]) / 10)
            if grp[-1][0] - grp[0][0] <= 2 * min(w(q) for q in grp):
                waits += [t - q[1] for q in grp]; spreads.append(grp[-1][0] - grp[0][0])
                gs = sorted(grp, key=lambda q: -q[0]); A, B = [], []
                for q in gs: (A if sum(x[0] for x in A) <= sum(x[0] for x in B) and len(A) < 5 or len(B) >= 5 else B).append(q)
                diffs.append(abs(statistics.mean(x[0] for x in A) - statistics.mean(x[0] for x in B)))
                used.update(range(i, i + 10)); i += 10
            else: i += 1
        queue = [q for j, q in enumerate(queue) if j not in used]; t += P["dt"]
    if not waits: return None
    waits.sort(); pa = lambda xs, p: xs[min(len(xs) - 1, int(p * len(xs)))]
    ab = [abs(p_win(1500 + x / 2, 1500 - x / 2) - 0.5) * 100 for x in diffs]
    return dict(pop=pop, partidas=len(spreads), espera_mediana_s=pa(waits, .5), espera_p90_s=pa(waits, .9),
                dispersao_media=statistics.mean(spreads), dif_times_media=statistics.mean(diffs), vantagem_media_pct=statistics.mean(ab), ainda_na_fila=len(queue))
if __name__ == "__main__":
    print("## Experimento 1: convergência do rating (2.000 jogadores; habilidade verdadeira ~ N(1500, 250))\n\n| Partidas por jogador | Correlação rating × habilidade | Erro absoluto médio (pontos) |\n|---|---|---|")
    for g, (c, e) in sorted(exp1().items()): print(f"| {g} | {c:.2f} | {e:.0f} |")
    print("\nSensibilidade ao fator K (correlação após 10 / 30 partidas):\n")
    for km in (2.2, 4.0, 6.0, 9.0):
        P["k_mult"] = km; r = exp1(); print(f"- K×{km}: {r[10][0]:.2f} / {r[30][0]:.2f}")
    P["k_mult"] = 4.0
    print("\n## Experimento 2: fila vs população simultânea (janela inicial ±75, +25 a cada 10 s, teto ±400)\n\n| Jogadores simultâneos | Partidas formadas | Espera mediana (s) | Espera p90 (s) | Dispersão média dos 10 (pontos) | Diferença média entre times (pontos) | Vantagem média do favorito (p.p.) | Ainda na fila |\n|---|---|---|---|---|---|---|---|")
    for pop in (100, 300, 1000, 3000, 10000):
        r = exp2(pop)
        print(f"| {pop} | " + (f"{r['partidas']} | {r['espera_mediana_s']:.0f} | {r['espera_p90_s']:.0f} | {r['dispersao_media']:.0f} | {r['dif_times_media']:.0f} | {r['vantagem_media_pct']:.1f} | {r['ainda_na_fila']} |" if r else "nenhuma partida formada | - | - | - | - | - | - |"))
