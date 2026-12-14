// Visualizacao ao vivo (vista de cima, IMGUI: funciona em qualquer render pipeline e nos dois sistemas de input).
// Basta dar Play em uma cena vazia: o componente se cria sozinho (veja Boot). Nenhum asset e necessario.
// Tambem executa o benchmark em modo headless quando o executavel recebe -icarus-spike (build de servidor dedicado).
using System;
using System.Threading;
using System.Threading.Tasks;
using UnityEngine;

namespace Icarus.Spike
{
    public sealed class SpikeLiveView : MonoBehaviour
    {
        const float Px = 14f;                         // pixels por metro (arena 40 m -> 560 px)
        Session _s; int _profileIdx = 2; int _seed = 1; double _acc; bool _paused;
        Texture2D _circle; volatile bool _benchRunning; volatile string _benchMsg = "";
        int _benchSeconds = 60, _benchSeeds = 3;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
        static void Boot()
        {
            string[] a = Environment.GetCommandLineArgs();
            for (int i = 0; i < a.Length; i++)
                if (a[i] == "-icarus-spike") { new GameObject("IcarusSpikeHeadless").AddComponent<SpikeHeadless>(); return; }
            if (FindAnyObjectByType<SpikeLiveView>() == null)
                new GameObject("IcarusSpikeLiveView").AddComponent<SpikeLiveView>();
        }

        void Awake() { Restart(); _circle = MakeCircle(64); }
        void Restart() { _s = new Session(SpikeParams.Profiles[_profileIdx], _seed); _acc = 0; }

        void Update()
        {
            if (_paused || _s == null) return;
            _acc += Math.Min(Time.unscaledDeltaTime, 0.1f);
            int guard = 0;
            while (_acc >= SpikeParams.Dt && guard++ < 8) { _s.Step(); _acc -= SpikeParams.Dt; }
        }

        static Texture2D MakeCircle(int n)
        {
            Texture2D t = new Texture2D(n, n, TextureFormat.RGBA32, false);
            float r = n / 2f;
            for (int y = 0; y < n; y++)
                for (int x = 0; x < n; x++)
                {
                    float dx = x + 0.5f - r, dy = y + 0.5f - r;
                    t.SetPixel(x, y, dx * dx + dy * dy <= r * r ? Color.white : new Color(1, 1, 1, 0));
                }
            t.Apply(); return t;
        }

        // coordenadas do mundo (m) -> tela; y do mundo cresce para cima
        Vector2 W2S(Vec2 p, Rect area) { return new Vector2(area.x + (float)p.X * Px, area.y + area.height - (float)p.Y * Px); }

        void Dot(Vec2 p, Rect area, float size, Color c, bool outline = false)
        {
            Vector2 s = W2S(p, area);
            Rect r = new Rect(s.x - size / 2, s.y - size / 2, size, size);
            GUI.color = c;
            if (outline)
            {
                GUI.DrawTexture(new Rect(r.x, r.y, size, 2), Texture2D.whiteTexture);
                GUI.DrawTexture(new Rect(r.x, r.yMax - 2, size, 2), Texture2D.whiteTexture);
                GUI.DrawTexture(new Rect(r.x, r.y, 2, size), Texture2D.whiteTexture);
                GUI.DrawTexture(new Rect(r.xMax - 2, r.y, 2, size), Texture2D.whiteTexture);
            }
            else GUI.DrawTexture(r, Texture2D.whiteTexture);
        }

        void OnGUI()
        {
            if (_s == null) return;
            // Sem camera o Unity nao limpa a tela: pinta o fundo todo a cada quadro (evita texto sobreposto).
            GUI.color = Color.black; GUI.DrawTexture(new Rect(0, 0, Screen.width, Screen.height), Texture2D.whiteTexture);
            Rect area = new Rect(10, 10, (float)SpikeParams.Arena * Px, (float)SpikeParams.Arena * Px);
            GUI.color = new Color(0.1f, 0.1f, 0.12f, 1f); GUI.DrawTexture(area, Texture2D.whiteTexture);

            // fumaca (esfera opaca)
            float sr = (float)SpikeParams.SmokeR * Px;
            Vector2 sc = W2S(new Vec2(SpikeParams.SmokeX, SpikeParams.SmokeY), area);
            GUI.color = new Color(0.7f, 0.7f, 0.7f, 0.55f);
            GUI.DrawTexture(new Rect(sc.x - sr, sc.y - sr, sr * 2, sr * 2), _circle);

            // servidor (verdade) = quadrado cheio; time A vermelho, time B azul
            for (int i = 0; i < SpikeParams.Players; i++)
                Dot(_s.Srv[i].Pos, area, 12, Session.Team(i) == 0 ? new Color(0.95f, 0.35f, 0.3f) : new Color(0.3f, 0.55f, 0.95f));

            // o que o cliente 0 ve dos inimigos no ultimo snapshot (contorno cinza): some quando a fumaca esconde
            ClientPlayer c0 = _s.Cli[0];
            for (int k = 0; k < c0.EnemyPos.Length; k++) Dot(c0.EnemyPos[k], area, 18, new Color(0.85f, 0.85f, 0.85f), true);
            // posicao PREVISTA do cliente 0 = contorno verde (diverge do quadrado vermelho quando ha correcao)
            Dot(c0.Pos, area, 20, new Color(0.3f, 1f, 0.4f), true);
            GUI.color = Color.white;

            Rect panel = new Rect(area.xMax + 16, 10, 360, 560);
            GUILayout.BeginArea(panel);
            GUILayout.Label("ICARUS - spike de rede (vista ao vivo)");
            GUILayout.Label("Perfil: " + _s.Profile.Name + "  RTT " + _s.Profile.RttMs + " ms, jitter " + _s.Profile.JitterMs + " ms, perda " + (_s.Profile.Loss * 100) + "%");
            GUILayout.BeginHorizontal();
            for (int i = 0; i < SpikeParams.Profiles.Length; i++)
                if (GUILayout.Button(SpikeParams.Profiles[i].Name)) { _profileIdx = i; Restart(); }
            GUILayout.EndHorizontal();
            GUILayout.BeginHorizontal();
            if (GUILayout.Button(_paused ? "Continuar" : "Pausar")) _paused = !_paused;
            if (GUILayout.Button("Reiniciar (outra semente)")) { _seed++; Restart(); }
            GUILayout.EndHorizontal();
            GUILayout.Space(6);
            GUILayout.Label("Legenda: quadrado = posicao real no servidor (vermelho = time A, azul = time B);\ncontorno verde = posicao PREVISTA do cliente 0;\ncontorno cinza = inimigos que o cliente 0 recebeu (some atras da fumaca).");
            GUILayout.Space(6);
            GUILayout.Label("Tick " + _s.Now + "  ultima correcao do cliente 0: " + (_s.Cli[0].LastCorrection * 100).ToString("F1") + " cm");
            double valid = Math.Max(1, _s.Shots.Valid);
            GUILayout.Label("Tiros validos " + _s.Shots.Valid + " de " + _s.Shots.Total + "  (limite de rewind: " + _s.Shots.Clamped + ")");
            GUILayout.Label("Acerto COM rewind: " + (100.0 * _s.Shots.Lc / valid).ToString("F1") + "%   SEM rewind: " + (100.0 * _s.Shots.NoLc / valid).ToString("F1") + "%");
            long vt = Math.Max(1, _s.VisTotal);
            GUILayout.Label("Posicoes inimigas retidas pela fumaca: " + (100.0 * (1 - (double)_s.VisSent / vt)).ToString("F1") + "%");
            int starved = 0, dropped = 0; for (int i = 0; i < _s.Srv.Length; i++) { starved += _s.Srv[i].Starved; dropped += _s.Srv[i].Dropped; }
            GUILayout.Label("Ticks sem comando: " + starved + "   descartes de fila: " + dropped);
            GUILayout.Label("CPU da logica do servidor (media): " + (_s.TicksRun > 0 ? _s.ServerUsSum / _s.TicksRun : 0).ToString("F1") + " us/tick");
            GUILayout.Space(10);
            GUILayout.Label("Benchmark completo (" + _benchSeconds + " s x " + _benchSeeds + " sementes x 4 perfis, mais rapido que tempo real):");
            GUI.enabled = !_benchRunning;
            if (GUILayout.Button("Rodar benchmark e salvar JSON")) StartBench();
            GUI.enabled = true;
            if (_benchMsg.Length > 0) GUILayout.Label(_benchMsg);
            GUILayout.Label("Saida: " + SpikeBenchmark.DefaultPath());
            GUILayout.EndArea();
        }

        void StartBench()
        {
            _benchRunning = true; _benchMsg = "rodando...";
            string path = SpikeBenchmark.DefaultPath(); int sec = _benchSeconds, seeds = _benchSeeds;
            EnvInfo env = SpikeBenchmark.BuildEnv();       // na thread principal
            Task.Run(() =>
            {
                try { SpikeBenchmark.RunToFile(path, sec, seeds, m => _benchMsg = m, env); _benchMsg = "pronto: " + path; }
                catch (Exception e) { _benchMsg = "erro: " + e.Message; }
                finally { _benchRunning = false; }
            });
        }
    }

    // Modo headless: executavel iniciado com "-icarus-spike [-spike-out caminho] [-spike-seconds N] [-spike-seeds N]".
    public sealed class SpikeHeadless : MonoBehaviour
    {
        void Start()
        {
            string[] a = Environment.GetCommandLineArgs();
            string path = SpikeBenchmark.DefaultPath(); int sec = 60, seeds = 3;
            for (int i = 0; i < a.Length - 1; i++)
            {
                if (a[i] == "-spike-out") path = a[i + 1];
                else if (a[i] == "-spike-seconds") sec = int.Parse(a[i + 1]);
                else if (a[i] == "-spike-seeds") seeds = int.Parse(a[i + 1]);
            }
            int code = 0;
            try { SpikeBenchmark.RunToFile(path, sec, seeds, m => Debug.Log("[icarus-spike] " + m)); Debug.Log("[icarus-spike] salvo em " + path); }
            catch (Exception e) { Debug.LogError("[icarus-spike] " + e); code = 1; }
            Application.Quit(code);
        }
    }
}
