#!/usr/bin/env python3
"""ICARUS P1 spike - engine-agnostic reference simulation.

Mede a LOGICA de rede (previsao/reconciliacao, descarte de duplicatas, lag comp
com estado dinamico, filtragem de visibilidade com fumaca). NAO mede nenhuma
engine. Todos os parametros sao valores de TESTE, nao decisoes de design.
Tempos de CPU em Python NAO sao representativos de servidor real.
"""
import argparse, heapq, json, math, random, statistics, time
from collections import deque

P = dict(tick_hz=60, speed=5.0, arena=40.0, players=10, interp_ticks=6,
         max_rewind_ticks=12, hit_radius=0.4, origin_tol=0.5, grace_ticks=9,
         queue_cap=5, smoke=(20.0, 20.0, 3.0), fire_every=90)
DT = 1.0 / P["tick_hz"]
PROFILES = {  # rtt_ms, jitter_ms (desvio), loss
    "ideal": (0, 0, 0.0), "bom_50ms": (50, 5, 0.0),
    "medio_100ms": (100, 20, 0.01), "ruim_150ms": (150, 30, 0.03)}

def clamp(v, lo, hi): return max(lo, min(hi, v))
def step(pos, mv):
    return (clamp(pos[0] + mv[0] * P["speed"] * DT, 0, P["arena"]),
            clamp(pos[1] + mv[1] * P["speed"] * DT, 0, P["arena"]))
def sanitize(mv):  # servidor nunca confia na magnitude enviada
    m = math.hypot(*mv)
    return mv if m <= 1.0 else (mv[0] / m, mv[1] / m)
def dist(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])
def pct(xs, q):
    if not xs: return 0.0
    xs = sorted(xs); return xs[min(len(xs) - 1, int(q * len(xs)))]

def seg_hits_circle(a, b, c, r):
    dx, dy = b[0] - a[0], b[1] - a[1]
    l2 = dx * dx + dy * dy
    t = 0 if l2 == 0 else clamp(((c[0] - a[0]) * dx + (c[1] - a[1]) * dy) / l2, 0, 1)
    return math.hypot(a[0] + t * dx - c[0], a[1] + t * dy - c[1]) <= r

class Link:
    def __init__(s, rng, rtt, jit, loss):
        s.rng, s.rtt, s.jit, s.loss, s.q, s.n = rng, rtt, jit, loss, [], 0
    def send(s, now, payload):
        if s.rng.random() < s.loss: return
        d = max(0.0, (s.rtt / 2 + s.rng.gauss(0, s.jit)) / 1000 / DT)
        heapq.heappush(s.q, (now + round(d), s.n, payload)); s.n += 1
    def recv(s, now):
        out = []
        while s.q and s.q[0][0] <= now: out.append(heapq.heappop(s.q)[2])
        return out

class SrvClient:
    def __init__(s, pos):
        s.pos, s.queue, s.last_applied, s.last_move = pos, {}, 0, (0.0, 0.0)
        s.hist = deque(maxlen=600); s.pos_by_seq = {}
        s.dups = s.late = s.starved = s.dropped = 0; s.fires = []
    def ingest(s, payload):
        for seq, mv in payload:
            if seq <= s.last_applied or seq in s.queue:
                s.dups += 1; continue
            s.queue[seq] = mv
        while len(s.queue) > P["queue_cap"]:
            s.queue.pop(min(s.queue)); s.dropped += 1
    def advance(s):
        if s.queue:
            seq = min(s.queue); s.last_move = sanitize(s.queue.pop(seq))
            s.last_applied = seq
        else: s.starved += 1
        s.pos = step(s.pos, s.last_move)
        s.pos_by_seq[s.last_applied] = s.pos
        for k in [k for k in s.pos_by_seq if k < s.last_applied - 120]: del s.pos_by_seq[k]

class Client:
    def __init__(s, rng, pos):
        s.rng, s.pos, s.seq, s.pending, s.sent = rng, pos, 0, [], deque(maxlen=3)
        s.mv, s.last_snap, s.corr, s.pred_at, s.enemies = (0.0, 0.0), -1, [], {}, {}
    def tick_input(s, now):
        if now % 30 == 0:
            a = s.rng.uniform(0, 6.283); s.mv = (math.cos(a), math.sin(a)) if s.rng.random() < .85 else (0.0, 0.0)
        s.seq += 1; s.pending.append((s.seq, s.mv)); s.pos = step(s.pos, s.mv)
        s.pred_at[s.seq] = s.pos; s.sent.append((s.seq, s.mv))
        for k in [k for k in s.pred_at if k < s.seq - 120]: del s.pred_at[k]
        return list(s.sent)
    def on_snapshot(s, snap):
        tick, ack, pos, enemies = snap
        if tick <= s.last_snap: return
        s.last_snap, s.enemies = tick, enemies
        before = s.pos
        s.pending = [p for p in s.pending if p[0] > ack]
        p = pos
        for _, mv in s.pending: p = step(p, mv)
        s.pos = p; s.corr.append(dist(before, p))

def run(profile, seed, seconds):
    rtt, jit, loss = PROFILES[profile]
    rng = random.Random(seed); n = P["players"]
    start = [(rng.uniform(2, 38), rng.uniform(2, 38)) for _ in range(n)]
    srv = [SrvClient(p) for p in start]; cli = [Client(random.Random(seed * 100 + i), p) for i, p in enumerate(start)]
    up = [Link(rng, rtt, jit, loss) for _ in range(n)]; down = [Link(rng, rtt, jit, loss) for _ in range(n)]
    team = lambda i: 0 if i < n // 2 else 1
    last_seen = {}; sm = P["smoke"]
    vis_sent = vis_total = 0; snap_bytes = []; los_us = []; srv_us = []
    shots = dict(total=0, origin_rej=0, norefs=0, lc=0, nolc=0, clamped=0, valid=0)
    for now in range(int(seconds * P["tick_hz"])):
        for i, c in enumerate(cli):
            pay = c.tick_input(now); up[i].send(now, ("cmd", pay))
            if now % P["fire_every"] == (i * 7) % P["fire_every"] and c.last_snap >= 0 and now > 120:
                tgt = rng.choice([j for j in range(n) if team(j) != team(i)])
                view = c.last_snap - P["interp_ticks"]
                h = {t: p for t, p in srv[tgt].hist}  # o que o atirador viu (historico oficial)
                if view in h:
                    up[i].send(now, ("fire", c.seq, view, c.pred_at.get(c.seq, c.pos), h[view], tgt))
        t0 = time.perf_counter()
        for i, s in enumerate(srv):
            for m in up[i].recv(now):
                if m[0] == "cmd": s.ingest(m[1])
                else: s.fires.append((now,) + m[1:])
            s.advance(); s.hist.append((now, s.pos))
            keep = []
            for f in s.fires:
                at, seq, view, origin, aim, tgt = f
                if s.last_applied < seq and now - at < 30: keep.append(f); continue
                shots["total"] += 1
                ref = next((s.pos_by_seq[k] for k in range(seq, seq - 6, -1) if k in s.pos_by_seq), None)
                if ref is None: shots["norefs"] += 1; continue
                if dist(ref, origin) > P["origin_tol"]: shots["origin_rej"] += 1; continue
                shots["valid"] += 1
                hist_t = {t: p for t, p in srv[tgt].hist}
                v = max(view, now - P["max_rewind_ticks"])
                if v != view: shots["clamped"] += 1
                tp_lc = hist_t.get(v, srv[tgt].pos); tp_now = srv[tgt].pos
                far = (origin[0] + (aim[0] - origin[0]) * 100, origin[1] + (aim[1] - origin[1]) * 100)
                shots["lc"] += seg_hits_circle(origin, far, tp_lc, P["hit_radius"])
                shots["nolc"] += seg_hits_circle(origin, far, tp_now, P["hit_radius"])
            s.fires = keep
        srv_us.append((time.perf_counter() - t0) * 1e6)
        for i, s in enumerate(srv):
            t1 = time.perf_counter(); vis = {}
            for j in range(n):
                if team(j) == team(i): continue
                vis_total += 1
                blocked = seg_hits_circle(s.pos, srv[j].pos, (sm[0], sm[1]), sm[2])
                if not blocked: last_seen[(i, j)] = now
                if not blocked or now - last_seen.get((i, j), -999) <= P["grace_ticks"]:
                    vis[j] = srv[j].pos; vis_sent += 1
            los_us.append((time.perf_counter() - t1) * 1e6)
            snap_bytes.append(16 + 14 * (1 + len(vis)))
            down[i].send(now, (now, s.last_applied, s.pos, vis))
        for i, c in enumerate(cli):
            for snap in down[i].recv(now): c.on_snapshot(snap)
    corr = [x for c in cli for x in c.corr[60:]]
    v = max(1, shots["valid"])
    return dict(profile=profile, seed=seed,
        corr_mean_m=statistics.mean(corr), corr_p95_m=pct(corr, .95), corr_max_m=max(corr),
        corr_over_10cm_pct=100 * sum(x > .10 for x in corr) / len(corr),
        server_dups=sum(s.dups for s in srv), server_starved_ticks=sum(s.starved for s in srv),
        server_dropped=sum(s.dropped for s in srv),
        enemy_pos_withheld_pct=100 * (1 - vis_sent / vis_total),
        snapshot_bytes_mean=statistics.mean(snap_bytes),
        kbps_per_client_at_tick_rate=statistics.mean(snap_bytes) * P["tick_hz"] * 8 / 1000,
        shots_total=shots["total"], shots_valid=shots["valid"], shots_origin_rejected=shots["origin_rej"],
        shots_no_ref=shots["norefs"], shots_rewind_clamped=shots["clamped"],
        hit_rate_with_lagcomp_pct=100 * shots["lc"] / v, hit_rate_without_lagcomp_pct=100 * shots["nolc"] / v,
        py_server_tick_us_mean=statistics.mean(srv_us), py_visibility_us_per_client_tick=statistics.mean(los_us))

def barrier_rewind_test(seed=7, n=2000):
    """Objeto dinamico (barreira destrutivel): cliente viu a barreira viva ou destruida em view_tick."""
    rng = random.Random(seed); T = 500; dis_no = dis_yes = 0
    for _ in range(n):
        now = T + rng.randint(-3, 20); view = now - rng.randint(1, 20)
        expected_blocked = view < T          # o que o atirador viu
        server_current_blocked = now < T
        server_rewound_blocked = max(view, now - P["max_rewind_ticks"]) < T
        dis_no += expected_blocked != server_current_blocked
        dis_yes += expected_blocked != server_rewound_blocked
    return dict(cases=n, disagree_without_object_rewind=dis_no, disagree_with_object_rewind_clamped=dis_yes)

def security_tests():
    out = {}
    c = SrvClient((10.0, 10.0)); c.ingest([(1, (10.0, 0.0))]); c.advance()
    out["forged_magnitude_clamped"] = abs(c.pos[0] - 10.0) <= P["speed"] * DT + 1e-9
    c = SrvClient((10.0, 10.0)); c.ingest([(1, (1.0, 0.0))]); c.ingest([(1, (1.0, 0.0))]); c.advance(); c.advance()
    out["duplicate_discarded"] = c.dups == 1
    c = SrvClient((10.0, 10.0)); c.ingest([(3, (0.0, 1.0)), (2, (1.0, 0.0))]); c.advance()
    out["out_of_order_applied_by_seq"] = c.last_applied == 2
    c = SrvClient((10.0, 10.0)); c.ingest([(5, (1.0, 0.0))]); c.advance(); c.ingest([(4, (1.0, 0.0))])
    out["late_old_seq_discarded"] = c.dups == 1
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--seconds", type=int, default=60)
    ap.add_argument("--seeds", type=int, default=3); ap.add_argument("--out", default="results/reference_sim.json")
    a = ap.parse_args(); res = []
    for prof in PROFILES:
        runs = [run(prof, s, a.seconds) for s in range(1, a.seeds + 1)]
        avg = {k: (statistics.mean(r[k] for r in runs) if k not in ("profile", "seed") else (prof if k == "profile" else "mean")) for k in runs[0]}
        res.append(avg)
    out = dict(params={k: v for k, v in P.items()}, seconds=a.seconds, seeds=a.seeds, profiles=res,
               barrier_rewind=barrier_rewind_test(), security=security_tests())
    json.dump(out, open(a.out, "w"), indent=1); print(json.dumps(out, indent=1))
