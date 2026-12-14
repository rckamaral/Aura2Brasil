#!/usr/bin/env python3
"""Simulador de economia (modelo de brinquedo). Verifica se os numeros de EXEMPLO geram
ciclos de compra razoaveis (sem fome permanente nem bola de neve). NAO preve comportamento real:
o resultado das rodadas usa uma curva logistica assumida sobre a vantagem de equipamento."""
import json, math, random, statistics, sys
E = dict(start=1000, cap=8000, win=2200, loss_base=1300, loss_step=250, loss_max_steps=4, kill=150,
         plant=150, defuse=150, k=1.3, scale=3000.0)
FULL = dict(weapon=2400, armor=900, abil=500)          # Falcão + colete pesado + habilidades
FULL_COST = sum(FULL.values()); HALF = dict(weapon=1000, armor=400, abil=0)  # Vespa + colete leve
GEAR = lambda p: p["w"] + p["a"]
def buy(p, force_prob, rng):
    have = GEAR(p); c = p["c"]
    if c + have >= FULL_COST + 0 and have < FULL["weapon"] + FULL["armor"]:
        need = FULL["weapon"] + FULL["armor"] - have; need = max(0, need)
        spend = min(c, need + FULL["abil"]); p["c"] -= spend; p["w"], p["a"] = FULL["weapon"], FULL["armor"]; p["tier"] = "full"
    elif have >= FULL["weapon"] + FULL["armor"]:
        spend = min(c, FULL["abil"]); p["c"] -= spend; p["tier"] = "full"
    elif c >= 1400 and rng.random() < force_prob and have < 1400:
        p["c"] -= 1400; p["w"], p["a"] = 1000, 400; p["tier"] = "half"
    else: p["tier"] = "save"
def sim_match(rng, force_prob=0.5, start_override=None):
    score = [0, 0]; side = 0; rounds = []; losestreak = [0, 0]
    teams = [[dict(c=E["start"], w=0, a=0, tier="") for _ in range(5)] for _ in range(2)]
    r = 0
    while max(score) < 13 and r < 40:
        if r == 12:
            side = 1; losestreak = [0, 0]; teams = [[dict(c=E["start"], w=0, a=0, tier="") for _ in range(5)] for _ in range(2)]
        for t in teams:
            for p in t:
                if r in (0, 12): # rodada de pistola: Lume gratis + colete leve se possivel
                    if p["c"] >= 400: p["c"] -= 400; p["a"] = 400; p["tier"] = "pistol"
                    else: p["tier"] = "pistol"
                else: buy(p, force_prob, rng)
        val = [statistics.mean(GEAR(p) for p in t) for t in teams]
        pw = 1 / (1 + math.exp(-E["k"] * (val[0] - val[1]) / E["scale"]))
        w = 0 if rng.random() < pw else 1; l = 1 - w
        planted = rng.random() < 0.6
        surv = [0, 0]; surv[w] = rng.randint(1, 5); surv[l] = rng.choice([0, 0, 0, 1, 1, 2])
        for ti in (0, 1):
            alive = set(rng.sample(range(5), surv[ti]))
            kills = surv[1 - ti] if False else None
            for i, p in enumerate(teams[ti]):
                if i not in alive: p["w"] = 0; p["a"] = 0
        kills_total = [5 - surv[1], 5 - surv[0]]  # abates do time 0 e do time 1
        for ti in (0, 1):
            ks = [0] * 5
            for _ in range(kills_total[ti]): ks[rng.randrange(5)] += 1
            reward = E["win"] if ti == w else E["loss_base"] + E["loss_step"] * min(losestreak[ti], E["loss_max_steps"])
            attack = (ti == 0) == (side == 0)
            for i, p in enumerate(teams[ti]):
                p["c"] = min(E["cap"], p["c"] + reward + E["kill"] * ks[i] + (E["plant"] if attack and planted else 0))
        losestreak[w] = 0; losestreak[l] += 1
        rounds.append(dict(r=r, tiers=[[p["tier"] for p in t] for t in teams], w=w, val=val)); score[w] += 1; r += 1
    return score, rounds
def main(n=3000, force=0.5):
    rng = random.Random(11); full = []; wins_r1 = 0; r1 = 0; after_loss_full = []; lens = []; caphit = 0
    comeback = 0; lead_games = 0; fullfrac_by_round = {}
    for _ in range(n):
        score, rounds = sim_match(rng, force); lens.append(len(rounds))
        if rounds:
            if rounds[0]["w"] == 0:
                r1 += 1; wins_r1 += score[0] > score[1]
            # rodadas ate o time que perdeu a pistola ter maioria "full"
            l = 1 - rounds[0]["w"]; k = next((i for i, x in enumerate(rounds[1:12], 1) if sum(t == "full" for t in x["tiers"][l]) >= 3), None)
            if k is not None: after_loss_full.append(k)
        for x in rounds:
            for ti in (0, 1):
                fullfrac_by_round.setdefault(x["r"], []).append(sum(t == "full" for t in x["tiers"][ti]) / 5)
    print(f"partidas={n} duracao media={statistics.mean(lens):.1f} rodadas")
    print(f"vencer a pistola -> vencer partida: {100*wins_r1/r1:.1f}%")
    print(f"perdeu a pistola e chegou a >=3 'full' em ate 11 rodadas: {100*len(after_loss_full)/n:.1f}% das partidas; mediana de rodadas ate la = {statistics.median(after_loss_full) if after_loss_full else None}")
    print("fracao media de jogadores em compra completa por rodada (r1..r13): " + ", ".join(f"{statistics.mean(fullfrac_by_round[i]):.2f}" for i in range(13)))
    print(f"custo da compra completa={FULL_COST}; recompensa vitoria={E['win']}; derrota 1a={E['loss_base']}, 5a seguida={E['loss_base']+E['loss_step']*E['loss_max_steps']}")
if __name__ == "__main__":
    for a in sys.argv[1:]:
        k, v = a.split("="); E[k] = float(v) if "." in v else int(v)
    main()
