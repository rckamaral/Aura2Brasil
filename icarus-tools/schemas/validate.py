"""Validador minimo de JSON Schema (type, required, properties, items, enum, minimum, maximum, minItems), sem dependencias."""
def validate(inst, sch, path="$"):
    errs = []; t = sch.get("type")
    tm = {"object": dict, "array": list, "string": str, "number": (int, float)}
    if t and not (isinstance(inst, tm[t]) and not (t == "number" and isinstance(inst, bool))): return [f"{path}: tipo esperado {t}"]
    if "enum" in sch and inst not in sch["enum"]: errs.append(f"{path}: {inst!r} fora de {sch['enum']}")
    if t == "number":
        if "minimum" in sch and inst < sch["minimum"]: errs.append(f"{path}: {inst} < {sch['minimum']}")
        if "maximum" in sch and inst > sch["maximum"]: errs.append(f"{path}: {inst} > {sch['maximum']}")
    if t == "array":
        if "minItems" in sch and len(inst) < sch["minItems"]: errs.append(f"{path}: menos de {sch['minItems']} itens")
        for i, x in enumerate(inst):
            if "items" in sch: errs += validate(x, sch["items"], f"{path}[{i}]")
    if t == "object":
        for k in sch.get("required", []):
            if k not in inst: errs.append(f"{path}: falta '{k}'")
        for k, s in sch.get("properties", {}).items():
            if k in inst: errs += validate(inst[k], s, f"{path}.{k}")
    return errs
