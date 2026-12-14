import json, os, sys, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from rules_ref.core import P, Phase, Round, Match, Economy, Ult, CommandLog, order_events
from schemas.validate import validate
SITES = {"A": (74, 10, 86, 20), "B": (74, 52, 86, 62)}
ATT, DEF = ["a1", "a2", "a3", "a4", "a5"], ["d1", "d2", "d3", "d4", "d5"]
def live():
    r = Round(ATT, DEF, SITES)
    while r.phase == Phase.PREP: r.advance(0.5)
    return r
def run(r, secs, dt=0.05):
    for _ in range(int(round(secs / dt))):
        r.advance(dt)
        if r.phase == Phase.ROUND_END: break
def planted():
    r = live(); assert r.cmd_plant("p1", "a1", (80, 15)) == "started"; run(r, 4.1); assert r.phase == Phase.POST_PLANT; return r

class RoundRules(unittest.TestCase):
    def test_RR01_plant_at_last_second_freezes_clock(self):      # ROUND_RULES 11.1
        r = live(); run(r, 99.0); self.assertEqual(r.phase, Phase.LIVE)
        r.cmd_plant("p", "a1", (80, 15)); run(r, 4.1)
        self.assertEqual(r.phase, Phase.POST_PLANT); self.assertIsNone(r.winner)
    def test_RR02_carrier_dies_during_plant(self):               # 11.2
        r = live(); r.cmd_plant("p", "a1", (80, 15)); r.advance(1.0); r.kill("a1"); r.advance(0.05)
        self.assertEqual(r.phase, Phase.LIVE); self.assertIn("DeviceDropped", [e for e, _ in r.events])
    def test_RR03_all_attackers_dead_after_plant_round_continues(self):   # 11.3
        r = planted()
        for a in ATT: r.kill(a)
        r.advance(0.05); self.assertEqual(r.phase, Phase.POST_PLANT); run(r, 41); self.assertEqual((r.winner, r.reason), ("attack", "detonation"))
    def test_RR04_last_defender_dies_after_plant_attack_wins(self):   # 11.4
        r = planted()
        for d in DEF: r.kill(d)
        r.advance(0.05); self.assertEqual(r.winner, "attack")
    def test_RR05_simultaneous_elimination_pre_plant_defense_wins(self):  # 11.5
        r = live()
        for p in ATT + DEF: r.kill(p)
        r.advance(0.05); self.assertEqual((r.winner, r.reason), ("defense", "simultaneous_elimination_pre_plant"))
    def test_RR06_defuser_disconnect_resets_progress(self):      # 11.6
        r = planted(); r.cmd_defuse("d", "d1"); run(r, 3.0); r.disconnect("d1")
        self.assertEqual(r.phase, Phase.POST_PLANT); self.assertTrue(r.dfn["d1"])
        r.cmd_defuse("d2", "d2"); run(r, 6.5); self.assertEqual(r.phase, Phase.DEFUSING); run(r, 1.0); self.assertEqual(r.winner, "defense")
    def test_RR07_duplicate_plant_command_ignored(self):         # 11.7
        r = live(); r.cmd_plant("same", "a1", (80, 15)); r.cmd_plant("same", "a1", (80, 15)); self.assertEqual([e for e, _ in r.events].count("PlantStarted"), 1)
    def test_RR08_time_expires_without_plant_defense_wins(self):
        r = live(); run(r, 101); self.assertEqual((r.winner, r.reason), ("defense", "time"))
    def test_RR09_defenders_eliminated_pre_plant_attack_wins(self):
        r = live()
        for d in DEF: r.kill(d)
        r.advance(0.05); self.assertEqual(r.winner, "attack")
    def test_RR10_defuse_completes_defense_wins(self):
        r = planted(); r.cmd_defuse("d", "d1"); run(r, 7.2); self.assertEqual((r.winner, r.reason), ("defense", "defuse"))
    def test_RR11_defuse_in_progress_when_clock_ends_detonates(self):    # ASSUNCAO (PROPOSTA nova; ver IMPLEMENTATION_SPEC)
        r = planted(); run(r, 34.0); r.cmd_defuse("d", "d1"); run(r, 7.0); self.assertEqual(r.winner, "attack")
    def test_RR12_end_of_round_cleans_state_and_cancels_ults_without_refund(self):   # 11.9 e 11.10
        r = planted(); u = Ult(); u.request("u1"); r.ults["a1"] = u
        run(r, 41); self.assertEqual(r.devices, []); self.assertEqual((u.state, u.charge), ("INTERRUPTED", 0))
    def test_RR13_plant_outside_site_rejected(self):
        r = live(); self.assertEqual(r.cmd_plant("p", "a1", (10, 10)), "invalid_position"); self.assertEqual(r.phase, Phase.LIVE)
    def test_RR15_dropped_device_can_be_picked_up_by_any_attacker_not_defender(self):   # ROUND_RULES 4
        r = live(); r.kill("a1"); r.advance(0.05); self.assertIsNone(r.carrier)
        self.assertEqual(r.cmd_pickup("k1", "d1"), "rejected"); self.assertEqual(r.cmd_pickup("k2", "a3"), "ok")
        self.assertEqual(r.cmd_plant("p", "a3", (80, 15)), "started")
    def test_RR14_only_carrier_may_plant(self):
        r = live(); self.assertEqual(r.cmd_plant("p", "a2", (80, 15)), "rejected")

class MatchRules(unittest.TestCase):
    def play(self, seq):
        m = Match()
        for w in seq:
            if m.record(w) is not None: break
        return m
    def test_MT01_first_to_13_wins(self):
        m = self.play([0] * 13); self.assertEqual((m.winner, m.rounds), (0, 13))
    def test_MT02_side_swap_after_12_rounds(self):
        m = Match(); sides = []
        for i in range(24): sides.append(m.attack_team()); m.record(i % 2)
        self.assertEqual(sides[:12], [0] * 12); self.assertEqual(sides[12:24], [1] * 12)
    def test_MT03_overtime_starts_at_12_12_and_alternates_sides_each_round(self):
        m = Match()
        for i in range(24): m.record(i % 2)
        self.assertEqual(m.score, [12, 12]); self.assertTrue(m.in_overtime()); self.assertIsNone(m.winner)
        self.assertEqual([m.attack_team(), (m.record(0), m.attack_team())[1]], [0, 1])
    def test_MT04_overtime_win_requires_plus_two_after_pair(self):
        m = Match()
        for i in range(24): m.record(i % 2)
        m.record(0); self.assertIsNone(m.winner); m.record(1); self.assertIsNone(m.winner)   # 13-13
        m.record(0); self.assertIsNone(m.winner); m.record(0); self.assertEqual(m.winner, 0)  # 15-13
    def test_MT05_overtime_pair_split_continues(self):
        m = Match()
        for i in range(24): m.record(i % 2)
        for w in (0, 1, 1, 0): m.record(w)
        self.assertIsNone(m.winner)

class EconomyRules(unittest.TestCase):
    def setUp(self): self.e = Economy(ATT + DEF)
    def test_EC01_buy_only_in_prep(self): self.assertEqual(self.e.buy("c1", Phase.LIVE, "a1", 100), "rejected_phase")
    def test_EC02_insufficient_credits_rejected(self): self.assertEqual(self.e.buy("c1", Phase.PREP, "a1", 5000), "rejected_credits"); self.assertEqual(self.e.credits["a1"], 1000)
    def test_EC03_cap_respected(self):
        self.e.credits["a1"] = 7900; self.e.end_round(0, {0: ATT, 1: DEF}, 0, True, {"a1": 3}); self.assertEqual(self.e.credits["a1"], 8000)
    def test_EC04_loss_streak_bonus_caps(self):
        vals = []
        for _ in range(7):
            for x in DEF: self.e.credits[x] = 0
            self.e.end_round(0, {0: ATT, 1: DEF}, 0, False, {}); vals.append(self.e.credits["d1"])
        self.assertEqual(vals, [1300, 1550, 1800, 2050, 2300, 2300, 2300])
    def test_EC05_weapon_request_donor_pays_requester_credits_unchanged(self):
        r = self.e.request_weapon("r1", Phase.PREP, "a1", "a2", 800); self.assertEqual(r, "delivered")
        self.assertEqual((self.e.credits["a1"], self.e.credits["a2"]), (1000, 200))
    def test_EC06_one_active_request_per_player(self):
        self.e.request_weapon("r1", Phase.PREP, "a1", "a2", 400); self.assertEqual(self.e.request_weapon("r2", Phase.PREP, "a1", "a3", 400), "rejected_active_request")
    def test_EC07_utility_limit_two(self):
        self.assertEqual([self.e.buy(f"u{i}", Phase.PREP, "a1", 100, "utility") for i in range(3)], ["ok", "ok", "rejected_limit"])
    def test_EC08_survivors_keep_gear(self):
        self.e.gear.update(a1=2400, a2=2400); self.e.end_round(0, {0: ATT, 1: DEF}, 0, False, {}, survivors={"a1"})
        self.assertEqual((self.e.gear["a1"], self.e.gear["a2"]), (2400, 0))
    def test_EC09_duplicate_purchase_idempotent(self):
        self.e.buy("same", Phase.PREP, "a1", 300); self.e.buy("same", Phase.PREP, "a1", 300); self.assertEqual(self.e.credits["a1"], 700)
    def test_EC10_no_credit_transfer_between_players(self):
        self.assertFalse(any(hasattr(self.e, n) for n in ("transfer", "gift", "send_credits")))
    def test_EC11_plant_and_defuse_rewards(self):
        self.e.end_round(1, {0: ATT, 1: DEF}, 0, True, {}, defuser="d1")
        self.assertEqual((self.e.credits["a1"], self.e.credits["d1"], self.e.credits["d2"]), (1000 + 1300 + 150, 1000 + 2200 + 150, 1000 + 2200))

class AbilityRules(unittest.TestCase):
    def test_AB01_invalid_position_does_not_consume_charge(self):
        u = Ult(); self.assertEqual(u.request("c", position_valid=False), "invalid_position"); self.assertEqual((u.charge, u.state), (1, "IDLE"))
    def test_AB02_charge_consumed_at_server_confirmation(self):
        u = Ult(); self.assertEqual(u.request("c"), "started"); self.assertEqual((u.charge, u.state), (0, "PREPARING"))
    def test_AB03_interruption_after_consumption_no_refund(self):
        u = Ult(); u.request("c"); u.advance(1.0); self.assertTrue(u.interrupt("move")); self.assertEqual((u.charge, u.state), (0, "INTERRUPTED"))
    def test_AB04_blocked_before_start_preserves_charge(self):
        u = Ult(); self.assertEqual(u.request("c", suppressed=True), "blocked_before_start"); self.assertEqual(u.charge, 1)
    def test_AB05_simultaneous_suppression_wins(self):
        ev = order_events([{"tick": 10, "seq": 1, "type": "activate"}, {"tick": 10, "seq": 2, "type": "suppress"}])
        self.assertEqual([e["type"] for e in ev], ["suppress", "activate"])
    def test_AB06_duplicate_command_discarded(self):
        u = Ult(); u.request("same"); u.request("same"); self.assertEqual(u.charge, 0)
    def test_AB07_ultimate_completes_after_preparation(self):
        u = Ult(prep_s=3.0); u.request("c"); [u.advance(0.5) for _ in range(7)]; self.assertEqual(u.state, "DONE")
    def test_AB08_ultimate_not_startable_in_prep_or_round_end(self):
        u = Ult(); self.assertEqual(u.request("c", in_prep_or_end=True), "rejected"); self.assertEqual(u.charge, 1)

class DataContracts(unittest.TestCase):
    def load(self, n): return json.load(open(os.path.join(ROOT, "data", n)))
    def sch(self, n): return json.load(open(os.path.join(ROOT, "schemas", n)))
    def test_DT01_weapons_valid_and_count(self):
        w = self.load("weapons.json")["weapons"]; self.assertTrue(12 <= len(w) <= 15)
        for x in w: self.assertEqual(validate(x, self.sch("weapon.schema.json")), [], x["id"])
        self.assertEqual(len({x["id"] for x in w}), len(w))
    def test_DT02_utilities_and_abilities_valid(self):
        for u in self.load("utilities.json")["utilidades"]: self.assertEqual(validate(u, self.sch("utility.schema.json")), [], u["id"])
        for c in self.load("characters.json")["personagens"]:
            for h in c["habilidades"]: self.assertEqual(validate(h, self.sch("ability.schema.json")), [], f"{c['id']}.{h['slot']}")
    def test_DT03_map_valid_and_plant_zones_inside_sites(self):
        m = self.load("map01.json"); self.assertEqual(validate(m, self.sch("map.schema.json")), [])
        W, H = m["size"]
        for z in m["zones"]:
            x1, y1, x2, y2 = z["rect"]; self.assertTrue(0 <= x1 < x2 <= W and 0 <= y1 < y2 <= H, z["id"])
        sites = {z["site"]: z["rect"] for z in m["zones"] if z["kind"] == "site"}
        for k, (x1, y1, x2, y2) in m["plant_zones"].items():
            sx1, sy1, sx2, sy2 = sites[k]; self.assertTrue(sx1 <= x1 and x2 <= sx2 and sy1 <= y1 and y2 <= sy2, k)
    def test_DT04_plant_zones_match_reference_sites(self):
        m = self.load("map01.json"); self.assertEqual({k: tuple(v) for k, v in m["plant_zones"].items()}, SITES)
    def test_DT05_content_check_passes(self):
        import subprocess; r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "content_check.py")], capture_output=True, text=True); self.assertEqual(r.returncode, 0, r.stdout[-300:])
    def test_DT06_economy_params_match_sim_defaults(self):
        import re; s = open(os.path.join(ROOT, "economy_sim.py")).read()
        for k in ("start", "cap", "win", "loss_base", "loss_step", "kill"): self.assertIn(f"{k}={P[k]}", s.replace(" ", ""), k)
if __name__ == "__main__": unittest.main(verbosity=2)
