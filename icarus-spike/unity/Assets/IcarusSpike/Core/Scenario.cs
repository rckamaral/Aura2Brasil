// Execucao do cenario completo (4 perfis x N sementes), teste da barreira, testes de seguranca
// e escrita do JSON no formato de icarus-spike/results_template.json.
using System;
using System.Collections.Generic;
using System.Globalization;
using System.Text;

namespace Icarus.Spike
{
    public sealed class EnvInfo
    {
        // Preenchido pelo hospedeiro (harness .NET ou Unity). null = nao medido.
        public string Engine = "desconhecido";
        public string So, Cpu, Gpu, VersaoEngine, CamadaDeRede, LicencaVerificadaEm, LicencaResumo;
        public double? RamGb;
        public string Observacoes = "";
    }

    public sealed class RunResult
    {
        public string Profile; public int Seed;
        public double CorrMean, CorrP95, CorrMax, CorrOver10Pct;
        public double Dups, Starved, Dropped, WithheldPct, SnapBytesMean, Kbps;
        public double ShotsTotal, ShotsValid, OriginRej, NoRef, Clamped, HitLcPct, HitNoLcPct;
        public double TickUsMean, TickUsMax, MemMb;
    }

    public sealed class BarrierResult { public int Cases, DisNo, DisYes; }

    public sealed class SecurityResult
    {
        public bool ForgedMagnitudeClamped, DuplicateDiscarded, OutOfOrderBySeq, LateOldDiscarded;
    }

    public sealed class FullResult
    {
        public int Seconds, Seeds;
        public List<RunResult> Profiles = new List<RunResult>();   // medias por perfil
        public BarrierResult Barrier; public SecurityResult Security;
        public double TotalWallSeconds;
    }

    public static class Scenario
    {
        public static RunResult RunOne(NetProfile prof, int seed, int seconds)
        {
            long mem0 = GC.GetTotalMemory(true);
            Session s = new Session(prof, seed);
            int ticks = seconds * SpikeParams.TickHz;
            for (int t = 0; t < ticks; t++) s.Step();
            long mem1 = GC.GetTotalMemory(false);

            List<double> all = new List<double>();
            for (int i = 0; i < s.Cli.Length; i++)
            {
                List<double> c = s.Cli[i].Corr;
                for (int k = 60; k < c.Count; k++) all.Add(c[k]);       // ignora os 60 primeiros snapshots
            }
            double[] sorted = all.ToArray(); Array.Sort(sorted);
            double sum = 0, mx = 0; int over = 0;
            for (int i = 0; i < sorted.Length; i++) { sum += sorted[i]; if (sorted[i] > mx) mx = sorted[i]; if (sorted[i] > 0.10) over++; }
            int dups = 0, starved = 0, dropped = 0;
            for (int i = 0; i < s.Srv.Length; i++) { dups += s.Srv[i].Dups; starved += s.Srv[i].Starved; dropped += s.Srv[i].Dropped; }
            double valid = Math.Max(1, s.Shots.Valid);
            double snapMean = s.SnapCount > 0 ? (double)s.SnapBytesSum / s.SnapCount : 0;

            return new RunResult
            {
                Profile = prof.Name, Seed = seed,
                CorrMean = sorted.Length > 0 ? sum / sorted.Length : 0, CorrP95 = Sim.Percentile(sorted, 0.95), CorrMax = mx,
                CorrOver10Pct = sorted.Length > 0 ? 100.0 * over / sorted.Length : 0,
                Dups = dups, Starved = starved, Dropped = dropped,
                WithheldPct = s.VisTotal > 0 ? 100.0 * (1 - (double)s.VisSent / s.VisTotal) : 0,
                SnapBytesMean = snapMean, Kbps = snapMean * SpikeParams.TickHz * 8 / 1000.0,
                ShotsTotal = s.Shots.Total, ShotsValid = s.Shots.Valid, OriginRej = s.Shots.OriginRej,
                NoRef = s.Shots.NoRef, Clamped = s.Shots.Clamped,
                HitLcPct = 100.0 * s.Shots.Lc / valid, HitNoLcPct = 100.0 * s.Shots.NoLc / valid,
                TickUsMean = s.TicksRun > 0 ? s.ServerUsSum / s.TicksRun : 0, TickUsMax = s.ServerUsMax,
                MemMb = Math.Max(0, mem1 - mem0) / (1024.0 * 1024.0)
            };
        }

        static RunResult Mean(string name, List<RunResult> r)
        {
            RunResult m = new RunResult { Profile = name, Seed = 0 };
            double n = r.Count;
            foreach (RunResult x in r)
            {
                m.CorrMean += x.CorrMean / n; m.CorrP95 += x.CorrP95 / n; m.CorrOver10Pct += x.CorrOver10Pct / n;
                if (x.CorrMax > m.CorrMax) m.CorrMax = x.CorrMax;      // maximo = maior das sementes
                m.Dups += x.Dups / n; m.Starved += x.Starved / n; m.Dropped += x.Dropped / n;
                m.WithheldPct += x.WithheldPct / n; m.SnapBytesMean += x.SnapBytesMean / n; m.Kbps += x.Kbps / n;
                m.ShotsTotal += x.ShotsTotal / n; m.ShotsValid += x.ShotsValid / n; m.OriginRej += x.OriginRej / n;
                m.NoRef += x.NoRef / n; m.Clamped += x.Clamped / n; m.HitLcPct += x.HitLcPct / n; m.HitNoLcPct += x.HitNoLcPct / n;
                m.TickUsMean += x.TickUsMean / n; if (x.TickUsMax > m.TickUsMax) m.TickUsMax = x.TickUsMax;
                if (x.MemMb > m.MemMb) m.MemMb = x.MemMb;
            }
            return m;
        }

        // Objeto dinamico (barreira destrutivel): o atirador viu a barreira viva ou destruida em "view".
        public static BarrierResult BarrierTest(int seed = 7, int n = 2000)
        {
            Rng rng = new Rng(seed); const int T = 500; int no = 0, yes = 0;
            for (int i = 0; i < n; i++)
            {
                int now = T + rng.NextInt(-3, 20); int view = now - rng.NextInt(1, 20);
                bool expected = view < T;
                bool current = now < T;
                bool rewound = Math.Max(view, now - SpikeParams.MaxRewindTicks) < T;
                if (expected != current) no++;
                if (expected != rewound) yes++;
            }
            return new BarrierResult { Cases = n, DisNo = no, DisYes = yes };
        }

        public static SecurityResult SecurityTests()
        {
            SecurityResult r = new SecurityResult();
            ServerPlayer c = new ServerPlayer(new Vec2(10, 10));
            c.Ingest(new[] { new Cmd(1, new Vec2(10, 0)) }); c.Advance();
            r.ForgedMagnitudeClamped = Math.Abs(c.Pos.X - 10.0) <= SpikeParams.Speed * SpikeParams.Dt + 1e-9;
            c = new ServerPlayer(new Vec2(10, 10));
            c.Ingest(new[] { new Cmd(1, new Vec2(1, 0)) }); c.Ingest(new[] { new Cmd(1, new Vec2(1, 0)) }); c.Advance(); c.Advance();
            r.DuplicateDiscarded = c.Dups == 1;
            c = new ServerPlayer(new Vec2(10, 10));
            c.Ingest(new[] { new Cmd(3, new Vec2(0, 1)), new Cmd(2, new Vec2(1, 0)) }); c.Advance();
            r.OutOfOrderBySeq = c.LastApplied == 2;
            c = new ServerPlayer(new Vec2(10, 10));
            c.Ingest(new[] { new Cmd(5, new Vec2(1, 0)) }); c.Advance(); c.Ingest(new[] { new Cmd(4, new Vec2(1, 0)) });
            r.LateOldDiscarded = c.Dups == 1;
            return r;
        }

        public static FullResult RunAll(int seconds, int seeds, Action<string> progress = null, bool warmup = true)
        {
            System.Diagnostics.Stopwatch wall = System.Diagnostics.Stopwatch.StartNew();
            if (warmup) RunOne(SpikeParams.Profiles[2], 999, 3);       // aquece o JIT (nao entra nos resultados)
            FullResult fr = new FullResult { Seconds = seconds, Seeds = seeds };
            foreach (NetProfile p in SpikeParams.Profiles)
            {
                List<RunResult> runs = new List<RunResult>();
                for (int sd = 1; sd <= seeds; sd++)
                {
                    if (progress != null) progress(p.Name + " semente " + sd + "/" + seeds);
                    runs.Add(RunOne(p, sd, seconds));
                }
                fr.Profiles.Add(Mean(p.Name, runs));
            }
            fr.Barrier = BarrierTest(); fr.Security = SecurityTests();
            fr.TotalWallSeconds = wall.Elapsed.TotalSeconds;
            return fr;
        }

        // ---------- JSON (formato de results_template.json) ----------
        static string N(double v) { return double.IsNaN(v) || double.IsInfinity(v) ? "null" : v.ToString("R", CultureInfo.InvariantCulture); }
        static string S(string v)
        {
            if (v == null) return "null";
            StringBuilder b = new StringBuilder("\"");
            foreach (char ch in v)
            {
                switch (ch)
                {
                    case '"': b.Append("\\\""); break;
                    case '\\': b.Append("\\\\"); break;
                    case '\n': b.Append("\\n"); break;
                    case '\r': b.Append("\\r"); break;
                    case '\t': b.Append("\\t"); break;
                    default: if (ch < 0x20) b.Append("\\u").Append(((int)ch).ToString("x4")); else b.Append(ch); break;
                }
            }
            return b.Append('"').ToString();
        }
        static string Nn(double? v) { return v.HasValue ? N(v.Value) : "null"; }

        public static string ToJson(FullResult fr, EnvInfo env)
        {
            double tickBudgetUs = SpikeParams.Dt * 1e6;
            StringBuilder b = new StringBuilder();
            b.Append("{\n");
            b.Append("  \"engine\": ").Append(S(env.Engine)).Append(",\n");
            b.Append("  \"ambiente\": {\"so\": ").Append(S(env.So)).Append(", \"cpu\": ").Append(S(env.Cpu))
             .Append(", \"ram_gb\": ").Append(Nn(env.RamGb)).Append(", \"gpu\": ").Append(S(env.Gpu))
             .Append(", \"versao_engine\": ").Append(S(env.VersaoEngine)).Append(", \"camada_de_rede\": ").Append(S(env.CamadaDeRede))
             .Append(", \"licenca_verificada_em\": ").Append(S(env.LicencaVerificadaEm)).Append(", \"licenca_resumo\": ").Append(S(env.LicencaResumo)).Append("},\n");
            b.Append("  \"tick_hz_servidor\": ").Append(SpikeParams.TickHz).Append(",\n");
            b.Append("  \"perfis\": {\n");
            double dNo = 100.0 * fr.Barrier.DisNo / fr.Barrier.Cases, dYes = 100.0 * fr.Barrier.DisYes / fr.Barrier.Cases;
            for (int i = 0; i < fr.Profiles.Count; i++)
            {
                RunResult r = fr.Profiles[i];
                b.Append("    ").Append(S(r.Profile)).Append(": {")
                 .Append("\"corr_media_m\": ").Append(N(r.CorrMean))
                 .Append(", \"corr_p95_m\": ").Append(N(r.CorrP95))
                 .Append(", \"corr_max_m\": ").Append(N(r.CorrMax))
                 .Append(", \"corr_acima_10cm_pct\": ").Append(N(r.CorrOver10Pct))
                 .Append(", \"ticks_sem_comando\": ").Append(N(r.Starved))
                 .Append(", \"descartes_fila\": ").Append(N(r.Dropped))
                 .Append(", \"acerto_com_rewind_pct\": ").Append(N(r.HitLcPct))
                 .Append(", \"acerto_sem_rewind_pct\": ").Append(N(r.HitNoLcPct))
                 .Append(", \"tiros_limite_rewind\": ").Append(N(r.Clamped))
                 .Append(", \"desacordo_barreira_sem_rewind_pct\": ").Append(N(dNo))
                 .Append(", \"desacordo_barreira_com_rewind_pct\": ").Append(N(dYes))
                 .Append(", \"posicoes_retidas_pct\": ").Append(N(r.WithheldPct))
                 .Append(", \"banda_kbps_cliente\": ").Append(N(r.Kbps))
                 .Append(", \"cpu_servidor_nucleos_medio\": ").Append(N(r.TickUsMean / tickBudgetUs))
                 .Append(", \"cpu_servidor_nucleos_pico\": ").Append(N(r.TickUsMax / tickBudgetUs))
                 .Append(", \"memoria_servidor_mb\": ").Append(N(r.MemMb)).Append("}")
                 .Append(i < fr.Profiles.Count - 1 ? ",\n" : "\n");
            }
            b.Append("  },\n");
            b.Append("  \"seguranca\": {\"magnitude_forjada_limitada\": ").Append(fr.Security.ForgedMagnitudeClamped ? "true" : "false")
             .Append(", \"duplicata_descartada\": ").Append(fr.Security.DuplicateDiscarded ? "true" : "false")
             .Append(", \"fora_de_ordem_por_sequencia\": ").Append(fr.Security.OutOfOrderBySeq ? "true" : "false")
             .Append(", \"antigo_descartado\": ").Append(fr.Security.LateOldDiscarded ? "true" : "false").Append("},\n");
            b.Append("  \"esforco\": {\"horas_total\": null, \"horas_por_etapa\": {\"servidor_headless\": null, \"movimento_previsao\": null, \"hitscan_rewind\": null, \"fumaca_visibilidade\": null, \"simulador_rede\": null}, \"dificuldade_estender_para_dash\": null, \"tempo_iteracao_s\": null},\n");
            b.Append("  \"build\": {\"tamanho_servidor_mb\": null, \"tamanho_cliente_mb\": null, \"compilacao_incremental_s\": null},\n");
            string obs = (env.Observacoes ?? "") +
                " | " + fr.Seconds + " s x " + fr.Seeds + " sementes por perfil; duracao real da execucao: " + N(fr.TotalWallSeconds) + " s." +
                " | cpu_servidor_*: tempo de CPU da LOGICA do servidor (thread unica, em processo, sem sockets e sem overhead da engine) dividido pelo orcamento do tick (" + N(tickBudgetUs) + " us)." +
                " | memoria_servidor_mb: crescimento do heap gerenciado da simulacao inteira (servidor + 10 clientes), maximo entre sementes." +
                " | desacordo_barreira: teste independente de perfil (igual nos 4 perfis)." +
                " | banda: modelo de 16+14*(1+n) bytes por snapshot (nao medida em socket)." +
                " | esforco e build: nao medidos por esta ferramenta.";
            b.Append("  \"observacoes\": ").Append(S(obs)).Append("\n}\n");
            return b.ToString();
        }
    }
}
