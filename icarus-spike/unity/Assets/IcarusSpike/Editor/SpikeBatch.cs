// Pontos de entrada no Editor: menu ICARUS/Spike e metodo para -executeMethod (modo batch).
//   Unity -batchmode -nographics -quit -projectPath <proj> -executeMethod Icarus.Spike.Editor.SpikeBatch.Run
//         -spikeOut results/unity.json -spikeSeconds 60 -spikeSeeds 3
using System;
using UnityEditor;
using UnityEngine;

namespace Icarus.Spike.Editor
{
    public static class SpikeBatch
    {
        [MenuItem("ICARUS/Spike/Rodar benchmark (salva results/unity_editor.json)")]
        public static void RunFromMenu()
        {
            try
            {
                EditorUtility.DisplayProgressBar("ICARUS spike", "rodando...", 0.5f);
                SpikeBenchmark.RunToFile("results/unity_editor.json", 60, 3, null);
                Debug.Log("[icarus-spike] salvo em results/unity_editor.json (pasta do projeto). Medicao no Editor: prefira um build.");
            }
            finally { EditorUtility.ClearProgressBar(); }
        }

        public static void Run()
        {
            string[] a = Environment.GetCommandLineArgs();
            string path = "results/unity.json"; int sec = 60, seeds = 3;
            for (int i = 0; i < a.Length - 1; i++)
            {
                if (a[i] == "-spikeOut") path = a[i + 1];
                else if (a[i] == "-spikeSeconds") sec = int.Parse(a[i + 1]);
                else if (a[i] == "-spikeSeeds") seeds = int.Parse(a[i + 1]);
            }
            int code = 0;
            try { SpikeBenchmark.RunToFile(path, sec, seeds, m => Debug.Log("[icarus-spike] " + m)); Debug.Log("[icarus-spike] salvo em " + path); }
            catch (Exception e) { Debug.LogError("[icarus-spike] " + e); code = 1; }
            EditorApplication.Exit(code);
        }
    }
}
