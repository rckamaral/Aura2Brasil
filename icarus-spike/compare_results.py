#!/usr/bin/env python3
"""Compara os resultados do spike (JSON preenchido) e lista campos nao medidos. Uso: compare_results.py a.json b.json"""
import json, sys
def flat(d, p=""):
    out = {}
    for k, v in d.items():
        if isinstance(v, dict): out.update(flat(v, f"{p}{k}."))
        else: out[f"{p}{k}"] = v
    return out
if len(sys.argv) != 3: sys.exit("uso: compare_results.py engine1.json engine2.json")
A, B = (flat(json.load(open(f))) for f in sys.argv[1:])
na, nb = A.get("engine"), B.get("engine")
keys = [k for k in A if k not in ("engine", "observacoes") and not k.startswith("ambiente.")]
print(f"| Métrica | {na} | {nb} |\n|---|---|---|"); missing = {na: [], nb: []}
for k in keys:
    va, vb = A.get(k), B.get(k)
    if va is None: missing[na].append(k)
    if vb is None: missing[nb].append(k)
    print(f"| {k} | {'—' if va is None else va} | {'—' if vb is None else vb} |")
for n, m in missing.items(): print(f"\nSem medição em {n}: {len(m)} de {len(keys)} campos" + (" (" + ", ".join(m[:8]) + (" …" if len(m) > 8 else "") + ")" if m else ""))
