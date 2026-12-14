// Camada Unity: executa o benchmark do nucleo DENTRO do runtime do Unity (Mono ou IL2CPP) e grava o JSON.
// Mede o custo da LOGICA no scripting runtime do Unity. NAO avalia o netcode do Unity (ver README).
using System;
using System.IO;
using UnityEngine;

namespace Icarus.Spike
{
    public static class SpikeBenchmark
    {
        public static EnvInfo BuildEnv()
        {
            string backend =
#if ENABLE_IL2CPP
                "IL2CPP";
#else
                "Mono";
#endif
            string mode = Application.isEditor ? "Editor (mais lento; prefira um build)" : "Player";
            return new EnvInfo
            {
                Engine = "unity",
                So = SystemInfo.operatingSystem,
                Cpu = SystemInfo.processorType + " (" + SystemInfo.processorCount + " nucleos logicos)",
                RamGb = Math.Round(SystemInfo.systemMemorySize / 1024.0, 1),
                Gpu = SystemInfo.graphicsDeviceName,
                VersaoEngine = Application.unityVersion + " / " + backend,
                CamadaDeRede = "nenhuma (simulador em processo; Netcode for GameObjects/Entities, Fish-Net e Photon NAO avaliados)",
                LicencaVerificadaEm = null,      // preencher a mao no JSON apos conferir os termos
                LicencaResumo = null,
                Observacoes = "Unity " + Application.unityVersion + ", backend " + backend + ", modo " + mode +
                              ", plataforma " + Application.platform + (UnityEngine.Application.isBatchMode ? ", batchmode" : "") + "."
            };
        }

        // Bloqueia a thread chamadora. Em jogo, chame de uma Task (SpikeLiveView faz isso).
        // "env" deve ser montado na thread principal (SystemInfo/Application so funcionam la): passe BuildEnv()
        // quando chamar de uma Task; se for null, e montado aqui (so seguro na thread principal).
        public static string RunToFile(string path, int seconds, int seeds, Action<string> progress, EnvInfo env = null)
        {
            if (env == null) env = BuildEnv();
            FullResult r = Scenario.RunAll(seconds, seeds, progress);
            string json = Scenario.ToJson(r, env);
            string dir = Path.GetDirectoryName(Path.GetFullPath(path));
            if (!string.IsNullOrEmpty(dir)) Directory.CreateDirectory(dir);
            File.WriteAllText(path, json);
            return json;
        }

        public static string DefaultPath()
        {
            return Path.Combine(Application.persistentDataPath, "icarus_spike_unity.json");
        }
    }
}
