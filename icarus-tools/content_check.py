#!/usr/bin/env python3
"""Valida consistencia dos dados de utilitarios e personagens (PROPOSTA)."""
import json, os, sys, collections
B = os.path.join(os.path.dirname(__file__), "data")
U = json.load(open(os.path.join(B, "utilities.json"))); C = json.load(open(os.path.join(B, "characters.json")))
err, info = [], []
CATS = {"fumaça", "desorientação", "explosivos", "reconhecimento", "defesa/contenção", "interferência tecnológica"}
cats = collections.Counter(u["categoria"] for u in U["utilidades"])
if set(cats) != CATS: err.append(f"categorias de utilidade divergem das 6 aprovadas: {set(cats) ^ CATS}")
for u in U["utilidades"]:
    for k in ("preco", "limite_equipe", "uso", "forma", "efeito", "interacoes", "contrajogo", "cancelamento", "feedback", "eventos"):
        if not u.get(k) and u.get(k) != 0: err.append(f"utilidade {u['id']} sem {k}")
    if not any(v for v in u["interacoes"].values()): err.append(f"{u['id']} sem interacoes")
chars = C["personagens"]
if len(chars) != 6: err.append(f"elenco != 6 ({len(chars)})")
dist = collections.Counter(c["funcao"] for c in chars)
if dict(dist) != {"Duelista": 2, "Controlador": 1, "Iniciador": 2, "Sentinela": 1}: err.append(f"distribuicao de funcoes inesperada: {dict(dist)}")
for c in chars:
    slots = [h["slot"] for h in c["habilidades"]]
    if slots != ["Q", "E", "C", "X"]: err.append(f"{c['id']}: slots {slots}")
    for h in c["habilidades"]:
        if h["slot"] == "X":
            if h["aquisicao"] != "carga": err.append(f"{c['id']} X nao e por carga")
            if "prep_s" not in h: err.append(f"{c['id']} X sem preparacao (D-006)")
            elif h["prep_s"] > 5: err.append(f"{c['id']} X preparacao > 5 s")
        if h["aquisicao"] == "compra" and c["id"] in ("I1", "I2", "S1") and h.get("faixa") not in U["faixas"]: err.append(f"{c['id']} {h['slot']} compra sem faixa")
        if c["id"] in ("I1", "I2", "S1"):
            for k in ("entrada", "estados", "forma", "duracao", "efeitos", "interacoes", "destruicao", "cancelamento", "feedback", "servidor", "contrajogo"):
                if k not in h: err.append(f"{c['id']} {h['slot']} sem {k}")
c1 = next(c for c in chars if c["id"] == "C1")
e = next(h for h in c1["habilidades"] if h["slot"] == "E")
if not (e["aquisicao"] == "gratuita" and e.get("cargas") == 2): err.append("C1 E deve ser gratuita com 2 cargas (D-004)")
d1 = next(c for c in chars if c["id"] == "D1")
if any(h["aquisicao"] == "compra" for h in d1["habilidades"] if h["slot"] != "X") is False: err.append("D1: normais devem ser compradas (D-004)")
# matriz de sobreposicao por tag
tag = collections.defaultdict(list)
for c in chars:
    for h in c["habilidades"]:
        for t in h["tags"]: tag[t].append(f"{c['id']}.{h['slot']}")
for u in U["utilidades"]:
    for t in u["tags"]: tag[t].append(f"UTIL.{u['id']}")
print("## Matriz de sobreposição por família\n\n| Família | Habilidades e utilitários |\n|---|---|")
for t, v in sorted(tag.items()): print(f"| {t} | {', '.join(v)} |")
free = [(c['id'], h['slot']) for c in chars for h in c['habilidades'] if h['aquisicao'] == 'gratuita']
print(f"\nHabilidades gratuitas: {free}")
print("\n## Resultado\n" + ("\n".join("- ERRO " + x for x in err) if err else "- Todas as verificações passaram."))
sys.exit(1 if err else 0)
