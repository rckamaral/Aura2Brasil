// Estado do servidor e do cliente por jogador (RUNBOOK secao 2, itens 2-4).
using System;
using System.Collections.Generic;

namespace Icarus.Spike
{
    public struct Cmd { public int Seq; public Vec2 Mv; public Cmd(int s, Vec2 m) { Seq = s; Mv = m; } }

    public sealed class FireReq
    {
        public int At, Seq, View, Tgt;
        public Vec2 Origin, Aim;
    }

    public sealed class UpMsg
    {
        public Cmd[] Cmds;       // pacote de comandos (ultimos 3)
        public FireReq Fire;     // ou um pedido de tiro
    }

    public sealed class Snapshot
    {
        public int Tick, Ack;
        public Vec2 Pos;
        public int[] EnemyIds; public Vec2[] EnemyPos;
        public int Bytes;        // tamanho modelado (16 + 14 por entidade), igual a referencia
    }

    public sealed class ServerPlayer
    {
        public Vec2 Pos;
        public int LastApplied;
        public int Dups, Starved, Dropped;
        public readonly List<FireReq> Fires = new List<FireReq>();

        readonly List<Cmd> _queue = new List<Cmd>();       // ordenada por Seq
        Vec2 _lastMove;
        readonly int[] _histTick = new int[SpikeParams.HistLen];
        readonly Vec2[] _histPos = new Vec2[SpikeParams.HistLen];
        readonly int[] _pbsSeq = new int[SpikeParams.SeqRing];
        readonly Vec2[] _pbsPos = new Vec2[SpikeParams.SeqRing];

        public ServerPlayer(Vec2 pos)
        {
            Pos = pos;
            for (int i = 0; i < _histTick.Length; i++) _histTick[i] = -1;
            for (int i = 0; i < _pbsSeq.Length; i++) _pbsSeq[i] = -1;
        }

        bool InQueue(int seq) { for (int i = 0; i < _queue.Count; i++) if (_queue[i].Seq == seq) return true; return false; }

        public void Ingest(Cmd[] cmds)
        {
            for (int c = 0; c < cmds.Length; c++)
            {
                Cmd m = cmds[c];
                if (m.Seq <= LastApplied || InQueue(m.Seq)) { Dups++; continue; }
                int idx = _queue.Count;
                while (idx > 0 && _queue[idx - 1].Seq > m.Seq) idx--;
                _queue.Insert(idx, m);
            }
            while (_queue.Count > SpikeParams.QueueCap) { _queue.RemoveAt(0); Dropped++; }   // descarta o mais antigo
        }

        public void Advance()
        {
            if (_queue.Count > 0)
            {
                Cmd m = _queue[0]; _queue.RemoveAt(0);
                _lastMove = Sim.Sanitize(m.Mv);
                LastApplied = m.Seq;
            }
            else Starved++;
            Pos = Sim.Step(Pos, _lastMove);
            int r = LastApplied % SpikeParams.SeqRing;
            _pbsSeq[r] = LastApplied; _pbsPos[r] = Pos;
        }

        public void RecordHistory(int now)
        {
            int r = now % SpikeParams.HistLen;
            _histTick[r] = now; _histPos[r] = Pos;
        }

        public bool TryGetHist(int tick, out Vec2 pos)
        {
            if (tick >= 0)
            {
                int r = tick % SpikeParams.HistLen;
                if (_histTick[r] == tick) { pos = _histPos[r]; return true; }
            }
            pos = default(Vec2); return false;
        }

        // Posicao autoritativa que o servidor tinha ao aplicar o comando "seq" (ou um dos 5 anteriores).
        public bool TryGetPosBySeq(int seq, out Vec2 pos)
        {
            for (int k = seq; k > seq - 6; k--)
            {
                if (k < 0 || k < LastApplied - 120) continue;
                int r = k % SpikeParams.SeqRing;
                if (_pbsSeq[r] == k) { pos = _pbsPos[r]; return true; }
            }
            pos = default(Vec2); return false;
        }
    }

    public sealed class ClientPlayer
    {
        public Vec2 Pos;
        public int Seq, LastSnap = -1;
        public double LastCorrection;
        public readonly List<double> Corr = new List<double>();
        public int[] EnemyIds = new int[0]; public Vec2[] EnemyPos = new Vec2[0];

        readonly Rng _rng;
        readonly List<Cmd> _pending = new List<Cmd>();
        readonly Cmd[] _sent = new Cmd[SpikeParams.Redundancy]; int _sentCount;
        Vec2 _mv;

        public ClientPlayer(Rng rng, Vec2 pos) { _rng = rng; Pos = pos; }

        public Cmd[] TickInput(int now)
        {
            if (now % 30 == 0)
            {
                double a = _rng.Uniform(0, 6.283);
                _mv = _rng.NextDouble() < 0.85 ? new Vec2(Math.Cos(a), Math.Sin(a)) : new Vec2(0, 0);
            }
            Seq++;
            Cmd c = new Cmd(Seq, _mv);
            _pending.Add(c);
            Pos = Sim.Step(Pos, _mv);                       // previsao local
            if (_sentCount < _sent.Length) _sent[_sentCount++] = c;
            else { for (int i = 0; i < _sent.Length - 1; i++) _sent[i] = _sent[i + 1]; _sent[_sent.Length - 1] = c; }
            Cmd[] pay = new Cmd[_sentCount];
            Array.Copy(_sent, pay, _sentCount);
            return pay;
        }

        public void OnSnapshot(Snapshot s)
        {
            if (s.Tick <= LastSnap) return;                 // snapshot atrasado/duplicado
            LastSnap = s.Tick; EnemyIds = s.EnemyIds; EnemyPos = s.EnemyPos;
            Vec2 before = Pos;
            int keep = 0;
            for (int i = 0; i < _pending.Count; i++) if (_pending[i].Seq > s.Ack) _pending[keep++] = _pending[i];
            _pending.RemoveRange(keep, _pending.Count - keep);
            Vec2 p = s.Pos;
            for (int i = 0; i < _pending.Count; i++) p = Sim.Step(p, _pending[i].Mv);   // reconciliacao: replay
            Pos = p;
            LastCorrection = Vec2.Dist(before, p);
            Corr.Add(LastCorrection);
        }
    }
}
