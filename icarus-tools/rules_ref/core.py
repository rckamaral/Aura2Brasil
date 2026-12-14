"""Referencia executavel das regras de ICARUS (PROPOSTA; valores EXEMPLO).

Oraculo para testes: NAO e codigo de producao nem depende de engine. Qualquer
implementacao futura deve reproduzir estes comportamentos (ou propor mudanca de regra).
Fontes: ROUND_RULES.md, WEAPONS_AND_ECONOMY.md, UTILITIES_AND_CHARACTERS.md, V2 doc 05."""
from enum import Enum

P = dict(prep_s=30.0, live_s=100.0, plant_s=4.0, post_s=40.0, defuse_s=7.0, rounds_to_win=13, half=12,
         start=1000, cap=8000, win=2200, loss_base=1300, loss_step=250, loss_max_steps=4, kill=150, plant=150, defuse=150,
         util_limit=2, ult_prep_s=3.0)

class Phase(Enum):
    PREP = "PREP"; LIVE = "LIVE"; PLANTING = "PLANTING"; POST_PLANT = "POST_PLANT"; DEFUSING = "DEFUSING"; ROUND_END = "ROUND_END"

class CommandLog:
    """Idempotencia por ID de comando (doc 11): o mesmo ID nunca e aplicado duas vezes."""
    def __init__(self): self.seen = {}
    def once(self, cid, fn):
        if cid in self.seen: return self.seen[cid], False
        self.seen[cid] = fn(); return self.seen[cid], True

class Ult:
    """Ativacao de Ultimate: carga consumida na confirmacao do servidor (D-006, doc 05 V2)."""
    def __init__(self, prep_s=P["ult_prep_s"]):
        self.charge, self.state, self.prep_s, self.t, self.log = 1, "IDLE", prep_s, 0.0, CommandLog()
    def request(self, cid, position_valid=True, suppressed=False, in_prep_or_end=False):
        def go():
            if self.state != "IDLE" or self.charge < 1 or in_prep_or_end: return "rejected"
            if suppressed: return "blocked_before_start"       # carga preservada
            if not position_valid: return "invalid_position"   # carga devolvida (nunca consumida)
            self.charge -= 1; self.state, self.t = "PREPARING", self.prep_s   # consumo na confirmacao
            return "started"
        return self.log.once(cid, go)[0]
    def interrupt(self, reason):
        if self.state == "PREPARING": self.state = "INTERRUPTED"; return True   # sem devolucao
        return False
    def advance(self, dt):
        if self.state == "PREPARING":
            self.t -= dt
            if self.t <= 1e-9: self.state = "DONE"
    def cancel_end_of_round(self):
        if self.state == "PREPARING": self.state = "INTERRUPTED"                # sem devolucao

def order_events(events):
    """Eventos do mesmo tick: ordem do servidor (seq); supressao prevalece em empate (aprovado)."""
    rank = {"suppress": 0, "activate": 1}
    return sorted(events, key=lambda e: (e["tick"], rank.get(e["type"], 2), e["seq"]))

class Round:
    def __init__(self, attackers, defenders, site_volumes, params=P):
        self.p, self.sites = params, site_volumes
        self.att, self.dfn = {a: True for a in attackers}, {d: True for d in defenders}
        self.carrier = attackers[0]; self.phase = Phase.PREP
        self.t_prep, self.t_live, self.t_plant, self.t_post, self.t_defuse = params["prep_s"], params["live_s"], 0.0, 0.0, 0.0
        self.planter = self.defuser = None; self.winner = self.reason = None; self.events = []; self.pending = []
        self.log = CommandLog(); self.planted = False; self.devices = []; self.ults = {}; self.device_dropped_at = None
    def emit(self, name, **kw): self.events.append((name, kw))
    def alive(self, team): return [p for p, a in team.items() if a]
    def end(self, winner, reason):
        if self.phase == Phase.ROUND_END: return
        self.phase, self.winner, self.reason = Phase.ROUND_END, winner, reason
        self.devices.clear()                                   # limpeza de fim de rodada
        for u in self.ults.values(): u.cancel_end_of_round()   # sem devolucao
        self.emit("RoundEnded", winner=winner, reason=reason)
    # --- comandos (idempotentes)
    def cmd_plant(self, cid, player, pos):
        def go():
            if self.phase != Phase.LIVE or player != self.carrier or not self.att.get(player): return "rejected"
            if not any(x1 <= pos[0] <= x2 and y1 <= pos[1] <= y2 for x1, y1, x2, y2 in self.sites.values()): return "invalid_position"
            self.phase, self.planter, self.t_plant = Phase.PLANTING, player, self.p["plant_s"]; self.emit("PlantStarted", player=player); return "started"
        return self.log.once(cid, go)[0]
    def cmd_pickup(self, cid, player):
        def go():
            if self.phase not in (Phase.LIVE, Phase.PLANTING) or self.carrier is not None or not self.att.get(player) or self.planted: return "rejected"
            self.carrier = player; self.device_dropped_at = None; self.emit("DevicePickedUp", player=player); return "ok"
        return self.log.once(cid, go)[0]
    def cmd_defuse(self, cid, player):
        def go():
            if self.phase != Phase.POST_PLANT or not self.dfn.get(player): return "rejected"
            self.phase, self.defuser, self.t_defuse = Phase.DEFUSING, player, self.p["defuse_s"]; self.emit("DefuseStarted", player=player); return "started"
        return self.log.once(cid, go)[0]
    def interrupt_channel(self, reason="move"):
        if self.phase == Phase.PLANTING: self.phase, self.planter = Phase.LIVE, None; self.emit("PlantInterrupted", reason=reason)
        elif self.phase == Phase.DEFUSING: self.phase, self.defuser = Phase.POST_PLANT, None; self.emit("DefuseInterrupted", reason=reason)  # progresso zera
    def kill(self, player): self.pending.append(player)
    def disconnect(self, player):
        if self.phase == Phase.DEFUSING and player == self.defuser: self.interrupt_channel("disconnect")  # permanece vivo no mundo
    # --- avanco de tempo
    def advance(self, dt):
        if self.phase == Phase.ROUND_END: return
        for pl in self.pending:                                 # mortes do mesmo passo = simultaneas
            (self.att if pl in self.att else self.dfn)[pl] = False
        dead = set(self.pending); self.pending = []
        if self.phase == Phase.PLANTING and self.planter in dead: self.interrupt_channel("planter_died")
        if self.phase == Phase.DEFUSING and self.defuser in dead: self.interrupt_channel("defuser_died")
        if self.carrier in dead and not self.planted: self.device_dropped_at = "carrier_position"; self.carrier = None; self.emit("DeviceDropped")
        a, d = self.alive(self.att), self.alive(self.dfn)
        if dead and self.phase in (Phase.LIVE, Phase.PLANTING):
            if not a and not d: return self.end("defense", "simultaneous_elimination_pre_plant")
            if not d: return self.end("attack", "defenders_eliminated")
            if not a: return self.end("defense", "attackers_eliminated_pre_plant")
        if dead and self.phase in (Phase.POST_PLANT, Phase.DEFUSING) and not d: return self.end("attack", "defenders_eliminated_post_plant")
        if self.phase == Phase.PREP:
            self.t_prep -= dt
            if self.t_prep <= 1e-9: self.phase = Phase.LIVE; self.emit("RoundStarted")
        elif self.phase == Phase.LIVE:
            self.t_live -= dt
            if self.t_live <= 1e-9: self.end("defense", "time")
        elif self.phase == Phase.PLANTING:                      # relogio de 100 s congelado durante a canalizacao
            self.t_plant -= dt
            if self.t_plant <= 1e-9:
                self.phase, self.planted, self.t_post = Phase.POST_PLANT, True, self.p["post_s"]; self.devices.append("device"); self.emit("PlantCompleted")
        elif self.phase in (Phase.POST_PLANT, Phase.DEFUSING):
            self.t_post -= dt
            if self.phase == Phase.DEFUSING: self.t_defuse -= dt
            if self.t_post <= 1e-9: return self.end("attack", "detonation")   # detonacao prevalece se ambos zeram no mesmo passo
            if self.phase == Phase.DEFUSING and self.t_defuse <= 1e-9: self.end("defense", "defuse")

class Match:
    """Placar, troca de lados e prorrogacao (ROUND_RULES secoes 3 e 7)."""
    def __init__(self, params=P): self.p, self.score, self.rounds, self.winner = params, [0, 0], 0, None
    def reg_rounds(self): return 2 * self.p["half"]
    def attack_team(self):
        n, h = self.rounds, self.p["half"]
        if n < h: return 0
        if n < 2 * h: return 1
        return 0 if (n - 2 * h) % 2 == 0 else 1          # prorrogacao: lados trocam a cada rodada
    def record(self, winner_team):
        self.score[winner_team] += 1; self.rounds += 1
        if self.rounds <= self.reg_rounds():
            if self.score[winner_team] >= self.p["rounds_to_win"]: self.winner = winner_team
        elif (self.rounds - self.reg_rounds()) % 2 == 0 and abs(self.score[0] - self.score[1]) >= 2:
            self.winner = 0 if self.score[0] > self.score[1] else 1   # vence com +2 apos cada ciclo de 2 rodadas
        return self.winner
    def in_overtime(self): return self.rounds >= self.reg_rounds() and self.winner is None

class Economy:
    def __init__(self, players, params=P):
        self.p, self.credits, self.gear, self.util = params, {x: params["start"] for x in players}, {x: 0 for x in players}, {x: 0 for x in players}
        self.streak, self.requests, self.log = {0: 0, 1: 0}, {}, CommandLog()
    def reset(self):
        for x in self.credits: self.credits[x], self.gear[x], self.util[x] = self.p["start"], 0, 0
        self.streak = {0: 0, 1: 0}
    def buy(self, cid, phase, player, price, kind="weapon"):
        def go():
            if phase != Phase.PREP: return "rejected_phase"
            if kind == "utility" and self.util[player] >= self.p["util_limit"]: return "rejected_limit"
            if self.credits[player] < price: return "rejected_credits"
            self.credits[player] -= price; self.util[player] += kind == "utility"; self.gear[player] += 0 if kind == "utility" else price; return "ok"
        return self.log.once(cid, go)[0]
    def request_weapon(self, cid, phase, requester, donor, price):
        def go():
            if phase != Phase.PREP: return "rejected_phase"
            if requester in self.requests: return "rejected_active_request"
            if self.credits[donor] < price: return "rejected_credits"
            self.requests[requester] = donor; self.credits[donor] -= price; self.gear[requester] += price   # doador paga; requisitante nao paga
            return "delivered"
        return self.log.once(cid, go)[0]
    def end_round(self, winner_team, teams, attack_team, planted, kills, defuser=None, survivors=()):
        p = self.p; self.requests = {}
        for t, members in teams.items():
            if t == winner_team: reward, self.streak[t] = p["win"], 0
            else: reward = p["loss_base"] + p["loss_step"] * min(self.streak[t], p["loss_max_steps"]); self.streak[t] += 1
            for m in members:
                add = reward + p["kill"] * kills.get(m, 0) + (p["plant"] if planted and t == attack_team else 0) + (p["defuse"] if m == defuser else 0)
                self.credits[m] = min(p["cap"], self.credits[m] + add)
                if m not in survivors: self.gear[m] = 0                      # perde equipamento ao morrer
                self.util[m] = 0
