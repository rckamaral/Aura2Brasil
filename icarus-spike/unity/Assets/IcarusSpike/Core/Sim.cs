// ICARUS P1 spike - nucleo de simulacao em C# (sem dependencia de UnityEngine).
// ESTADO: PROPOSTA / DESCARTAVEL. Todos os parametros sao valores de TESTE (RUNBOOK.md secao 1),
// iguais aos de icarus-spike/netcode_reference_sim.py. Nao sao decisoes de design.
// Estilo: C# 8 / netstandard2.1, para compilar tanto no .NET 8 (harness) quanto no Unity.
using System;

namespace Icarus.Spike
{
    public struct Vec2
    {
        public double X, Y;
        public Vec2(double x, double y) { X = x; Y = y; }
        public static double Dist(Vec2 a, Vec2 b)
        {
            double dx = a.X - b.X, dy = a.Y - b.Y;
            return Math.Sqrt(dx * dx + dy * dy);
        }
    }

    public sealed class NetProfile
    {
        public readonly string Name;      // chave usada no JSON de resultados
        public readonly double RttMs, JitterMs, Loss, DupProb;
        public NetProfile(string name, double rttMs, double jitterMs, double loss, double dupProb = 0.0)
        { Name = name; RttMs = rttMs; JitterMs = jitterMs; Loss = loss; DupProb = dupProb; }
    }

    public static class SpikeParams
    {
        public const int TickHz = 60;
        public const double Dt = 1.0 / TickHz;
        public const double Speed = 5.0;          // m/s
        public const double Arena = 40.0;         // m (40 x 40)
        public const int Players = 10;
        public const int InterpTicks = 6;
        public const int MaxRewindTicks = 12;
        public const double HitRadius = 0.4;
        public const double OriginTol = 0.5;
        public const int GraceTicks = 9;
        public const int QueueCap = 5;
        public const double SmokeX = 20.0, SmokeY = 20.0, SmokeR = 3.0;
        public const int FireEvery = 90;
        public const int Redundancy = 3;          // comandos por pacote
        public const int HistLen = 600;
        public const int SeqRing = 256;

        // Perfis do RUNBOOK (RTT / jitter / perda). DupProb = 0 para manter comparabilidade com a referencia.
        public static readonly NetProfile[] Profiles =
        {
            new NetProfile("ideal", 0, 0, 0.0),
            new NetProfile("bom_50ms", 50, 5, 0.0),
            new NetProfile("medio_100ms", 100, 20, 0.01),
            new NetProfile("ruim_150ms", 150, 30, 0.03),
        };
    }

    public static class Sim
    {
        public static double Clamp(double v, double lo, double hi) { return v < lo ? lo : (v > hi ? hi : v); }

        public static Vec2 Step(Vec2 pos, Vec2 mv)
        {
            return new Vec2(
                Clamp(pos.X + mv.X * SpikeParams.Speed * SpikeParams.Dt, 0, SpikeParams.Arena),
                Clamp(pos.Y + mv.Y * SpikeParams.Speed * SpikeParams.Dt, 0, SpikeParams.Arena));
        }

        // O servidor nunca confia na magnitude enviada pelo cliente.
        // DIFERENCA em relacao a referencia Python: NaN/Infinito viram (0,0) (a referencia nao trata).
        public static Vec2 Sanitize(Vec2 mv)
        {
            if (double.IsNaN(mv.X) || double.IsNaN(mv.Y) || double.IsInfinity(mv.X) || double.IsInfinity(mv.Y))
                return new Vec2(0, 0);
            double m = Math.Sqrt(mv.X * mv.X + mv.Y * mv.Y);
            return m <= 1.0 ? mv : new Vec2(mv.X / m, mv.Y / m);
        }

        public static bool SegHitsCircle(Vec2 a, Vec2 b, Vec2 c, double r)
        {
            double dx = b.X - a.X, dy = b.Y - a.Y;
            double l2 = dx * dx + dy * dy;
            double t = l2 == 0 ? 0 : Clamp(((c.X - a.X) * dx + (c.Y - a.Y) * dy) / l2, 0, 1);
            double px = a.X + t * dx - c.X, py = a.Y + t * dy - c.Y;
            return Math.Sqrt(px * px + py * py) <= r;
        }

        public static double Percentile(double[] sorted, double q)
        {
            if (sorted.Length == 0) return 0.0;
            int i = (int)(q * sorted.Length);
            return sorted[Math.Min(sorted.Length - 1, i)];
        }
    }

    // Gerador determinista proprio (SplitMix64): mesmas sementes dao a mesma sequencia
    // no .NET e no Unity (System.Random varia entre runtimes).
    public sealed class Rng
    {
        ulong _s;
        bool _haveSpare; double _spare;

        public Rng(int seed)
        {
            unchecked { _s = (ulong)(uint)seed * 0x9E3779B97F4A7C15UL + 0x1234567UL; }
            NextU64();
        }

        public ulong NextU64()
        {
            unchecked
            {
                _s += 0x9E3779B97F4A7C15UL;
                ulong z = _s;
                z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9UL;
                z = (z ^ (z >> 27)) * 0x94D049BB133111EBUL;
                return z ^ (z >> 31);
            }
        }

        public double NextDouble() { return (NextU64() >> 11) * (1.0 / 9007199254740992.0); }
        public double Uniform(double a, double b) { return a + (b - a) * NextDouble(); }
        public int NextInt(int minIncl, int maxIncl) { return minIncl + (int)(NextDouble() * (maxIncl - minIncl + 1)); }

        public double Gauss(double mu, double sigma)
        {
            if (sigma == 0) return mu;
            if (_haveSpare) { _haveSpare = false; return mu + sigma * _spare; }
            double u1 = NextDouble(); if (u1 < 1e-300) u1 = 1e-300;
            double u2 = NextDouble();
            double r = Math.Sqrt(-2.0 * Math.Log(u1));
            _spare = r * Math.Sin(2 * Math.PI * u2); _haveSpare = true;
            return mu + sigma * r * Math.Cos(2 * Math.PI * u2);
        }
    }
}
