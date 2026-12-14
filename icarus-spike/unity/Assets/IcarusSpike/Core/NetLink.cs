// Simulador de rede em processo (RUNBOOK secao 2, item 6): latencia, jitter, perda, duplicacao opcional
// e reordenacao (consequencia do jitter). NAO usa sockets: mede a logica, nao a camada de rede da engine.
using System;
using System.Collections.Generic;

namespace Icarus.Spike
{
    public sealed class Link<T>
    {
        struct Item { public int Due; public T Payload; }

        readonly Rng _rng;
        readonly double _rtt, _jit, _loss, _dup;
        readonly List<Item> _q = new List<Item>();

        public Link(Rng rng, NetProfile p)
        { _rng = rng; _rtt = p.RttMs; _jit = p.JitterMs; _loss = p.Loss; _dup = p.DupProb; }

        public void Send(int now, T payload)
        {
            if (_rng.NextDouble() < _loss) return;
            Enqueue(now, payload);
            if (_dup > 0 && _rng.NextDouble() < _dup) Enqueue(now, payload);
        }

        void Enqueue(int now, T payload)
        {
            double d = Math.Max(0.0, (_rtt / 2 + _rng.Gauss(0, _jit)) / 1000.0 / SpikeParams.Dt);
            int due = now + (int)Math.Round(d);
            int idx = _q.Count;
            while (idx > 0 && _q[idx - 1].Due > due) idx--;      // estavel: mesmo "due" mantem a ordem de envio
            _q.Insert(idx, new Item { Due = due, Payload = payload });
        }

        public void Recv(int now, List<T> into)
        {
            int k = 0;
            while (k < _q.Count && _q[k].Due <= now) { into.Add(_q[k].Payload); k++; }
            if (k > 0) _q.RemoveRange(0, k);
        }
    }
}
