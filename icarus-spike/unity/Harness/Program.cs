using System;
using System.IO;
using System.Runtime.InteropServices;
using Icarus.Spike;

static class Program
{
    static int Main(string[] args)
    {
        int seconds = 60, seeds = 3; string outPath = "results/harness_dotnet.json";
        for (int i = 0; i < args.Length; i++)
        {
            if (args[i] == "--seconds") seconds = int.Parse(args[++i]);
            else if (args[i] == "--seeds") seeds = int.Parse(args[++i]);
            else if (args[i] == "--out") outPath = args[++i];
            else { Console.Error.WriteLine("uso: --seconds N --seeds N --out arquivo.json"); return 2; }
        }
        string cpu = null;
        try { foreach (string l in File.ReadLines("/proc/cpuinfo")) if (l.StartsWith("model name")) { cpu = l.Substring(l.IndexOf(':') + 1).Trim(); break; } } catch { }
        EnvInfo env = new EnvInfo
        {
            Engine = "harness_dotnet8_NAO_E_UNITY",
            So = RuntimeInformation.OSDescription,
            Cpu = (cpu ?? "desconhecido") + " (" + Environment.ProcessorCount + " nucleos logicos)",
            VersaoEngine = ".NET " + Environment.Version,
            CamadaDeRede = "nenhuma (simulador em processo)",
            Observacoes = "Execucao no harness .NET 8, NAO no Unity: mede apenas a logica do nucleo, nao a engine."
        };
        FullResult r = Scenario.RunAll(seconds, seeds, p => Console.Error.WriteLine(p));
        string json = Scenario.ToJson(r, env);
        Directory.CreateDirectory(Path.GetDirectoryName(Path.GetFullPath(outPath)));
        File.WriteAllText(outPath, json);
        Console.WriteLine(json);
        bool ok = r.Security.ForgedMagnitudeClamped && r.Security.DuplicateDiscarded && r.Security.OutOfOrderBySeq && r.Security.LateOldDiscarded;
        return ok ? 0 : 1;
    }
}
