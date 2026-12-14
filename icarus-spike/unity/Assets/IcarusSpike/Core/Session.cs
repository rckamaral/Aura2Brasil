// Uma partida simulada: 1 servidor autoritativo + 10 clientes sinteticos + simulador de rede.
// Step() avanca 1 tick e pode ser chamado em tempo real (SpikeLiveView) ou o mais rapido possivel (benchmark).
using System;
using System.Collections.Generic;
using System.Diagnostics;

namespace Icarus.Spike
{
    public sealed class ShotStats
    {
        public int Total, OriginRej, NoRef, Lc, NoLc, Clamped, Valid;
    }

    public sealed class Session
    {
        public readonly NetProfile Profile;
        public readonly ServerPlayer[] Srv;
        public readonly ClientPlayer[] Cli;
        public readonly ShotStats Shots = new ShotStats();
        public int Now;                         // proximo tick a simular

        // metricas acumuladas
        public long VisSent, VisTotal;
        public long SnapBytesSum; public int SnapCount;
        public double ServerUsSum, ServerUsMax;  // tempo de CPU da logica do servidor por tick (us)
        public int TicksRun;

        readonly int _n = SpikeParams.Players;
        readonly Rng _rng;
        readonly Link<UpMsg>[] _up; readonly Link<Snapshot>[] _down;
        readonly int[,] _lastSeen;
        readonly List<UpMsg> _tmpUp = new List<UpMsg>();
        readonly List<Snapshot> _tmpDown = new List<Snapshot>();
        readonly List<FireReq> _keep = new List<FireReq>();
        static readonly double UsPerTick = 1e6 / Stopwatch.Frequency;

        public Session(NetProfile profile, int seed)
        {
            Profile = profile;
            _rng = new Rng(seed);
            Srv = new ServerPlayer[_n]; Cli = new ClientPlayer[_n];
            _up = new Link<UpMsg>[_n]; _down = new Link<Snapshot>[_n];
            for (int i = 0; i < _n; i++)
            {
                Vec2 p = new Vec2(_rng.Uniform(2, 38), _rng.Uniform(2, 38));
                Srv[i] = new ServerPlayer(p);
                Cli[i] = new ClientPlayer(new Rng(seed * 100 + i), p);
            }
            for (int i = 0; i < _n; i++) _up[i] = new Link<UpMsg>(_rng, profile);
            for (int i = 0; i < _n; i++) _down[i] = new Link<Snapshot>(_rng, profile);
            _lastSeen = new int[_n, _n];
            for (int i = 0; i < _n; i++) for (int j = 0; j < _n; j++) _lastSeen[i, j] = -999;
        }

        public static int Team(int i) { return i < SpikeParams.Players / 2 ? 0 : 1; }

        public void Step()
        {
            int now = Now;
            Vec2 smoke = new Vec2(SpikeParams.SmokeX, SpikeParams.SmokeY);

            // 1) clientes: entrada, previsao, envio de comandos e de tiros
            for (int i = 0; i < _n; i++)
            {
                ClientPlayer c = Cli[i];
                Cmd[] pay = c.TickInput(now);
                _up[i].Send(now, new UpMsg { Cmds = pay });
                if (now % SpikeParams.FireEvery == (i * 7) % SpikeParams.FireEvery && c.LastSnap >= 0 && now > 120)
                {
                    int tgt; do { tgt = _rng.NextInt(0, _n - 1); } while (Team(tgt) == Team(i));
                    int view = c.LastSnap - SpikeParams.InterpTicks;
                    Vec2 aim;
                    if (Srv[tgt].TryGetHist(view, out aim))       // o que o atirador viu (historico oficial)
                        _up[i].Send(now, new UpMsg { Fire = new FireReq { Seq = c.Seq, View = view, Origin = c.Pos, Aim = aim, Tgt = tgt } });
                }
            }

            // 2) servidor: ingere comandos, avanca, processa tiros com rebobinamento
            long t0 = Stopwatch.GetTimestamp();
            for (int i = 0; i < _n; i++)
            {
                ServerPlayer s = Srv[i];
                _tmpUp.Clear(); _up[i].Recv(now, _tmpUp);
                for (int k = 0; k < _tmpUp.Count; k++)
                {
                    UpMsg m = _tmpUp[k];
                    if (m.Cmds != null) s.Ingest(m.Cmds);
                    else { m.Fire.At = now; s.Fires.Add(m.Fire); }
                }
                s.Advance(); s.RecordHistory(now);

                _keep.Clear();
                for (int k = 0; k < s.Fires.Count; k++)
                {
                    FireReq f = s.Fires[k];
                    if (s.LastApplied < f.Seq && now - f.At < 30) { _keep.Add(f); continue; }
                    Shots.Total++;
                    Vec2 refPos;
                    if (!s.TryGetPosBySeq(f.Seq, out refPos)) { Shots.NoRef++; continue; }
                    if (Vec2.Dist(refPos, f.Origin) > SpikeParams.OriginTol) { Shots.OriginRej++; continue; }
                    Shots.Valid++;
                    ServerPlayer tg = Srv[f.Tgt];
                    int v = Math.Max(f.View, now - SpikeParams.MaxRewindTicks);
                    if (v != f.View) Shots.Clamped++;
                    Vec2 tpLc; if (!tg.TryGetHist(v, out tpLc)) tpLc = tg.Pos;
                    Vec2 tpNow = tg.Pos;
                    Vec2 far = new Vec2(f.Origin.X + (f.Aim.X - f.Origin.X) * 100, f.Origin.Y + (f.Aim.Y - f.Origin.Y) * 100);
                    if (Sim.SegHitsCircle(f.Origin, far, tpLc, SpikeParams.HitRadius)) Shots.Lc++;
                    if (Sim.SegHitsCircle(f.Origin, far, tpNow, SpikeParams.HitRadius)) Shots.NoLc++;
                }
                s.Fires.Clear(); s.Fires.AddRange(_keep);
            }
            long t1 = Stopwatch.GetTimestamp();

            // 3) servidor: filtro de visibilidade (fumaca) e envio de snapshots
            long visTicks = 0;
            for (int i = 0; i < _n; i++)
            {
                ServerPlayer s = Srv[i];
                long a = Stopwatch.GetTimestamp();
                int cnt = 0; int[] ids = new int[_n]; Vec2[] pos = new Vec2[_n];
                for (int j = 0; j < _n; j++)
                {
                    if (Team(j) == Team(i)) continue;
                    VisTotal++;
                    bool blocked = Sim.SegHitsCircle(s.Pos, Srv[j].Pos, smoke, SpikeParams.SmokeR);
                    if (!blocked) _lastSeen[i, j] = now;
                    if (!blocked || now - _lastSeen[i, j] <= SpikeParams.GraceTicks)
                    { ids[cnt] = j; pos[cnt] = Srv[j].Pos; cnt++; VisSent++; }
                }
                visTicks += Stopwatch.GetTimestamp() - a;
                Array.Resize(ref ids, cnt); Array.Resize(ref pos, cnt);
                int bytes = 16 + 14 * (1 + cnt);
                SnapBytesSum += bytes; SnapCount++;
                _down[i].Send(now, new Snapshot { Tick = now, Ack = s.LastApplied, Pos = s.Pos, EnemyIds = ids, EnemyPos = pos, Bytes = bytes });
            }
            double us = ((t1 - t0) + visTicks) * UsPerTick;
            ServerUsSum += us; if (us > ServerUsMax) ServerUsMax = us; TicksRun++;

            // 4) clientes recebem snapshots
            for (int i = 0; i < _n; i++)
            {
                _tmpDown.Clear(); _down[i].Recv(now, _tmpDown);
                for (int k = 0; k < _tmpDown.Count; k++) Cli[i].OnSnapshot(_tmpDown[k]);
            }
            Now++;
        }
    }
}
