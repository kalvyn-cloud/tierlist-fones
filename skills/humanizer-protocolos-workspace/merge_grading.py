import json, sys, pathlib, importlib.util, re
it = pathlib.Path(sys.argv[1]); spec = importlib.util.spec_from_file_location("j", sys.argv[2]); j = importlib.util.module_from_spec(spec); spec.loader.exec_module(j)
if hasattr(j, "cegos"):
    for caso, cfgs in j.cegos(it).items():
        for cfg, d in cfgs.items():
            j.J.setdefault(caso, {}).setdefault(cfg, {}).update(d)
for case in sorted(p for p in it.iterdir() if (p / "eval_metadata.json").exists()):
    meta = json.loads((case / "eval_metadata.json").read_text()); asserts = meta["assertions"]
    for cfg in sorted(p for p in case.iterdir() if p.is_dir()):
        mech = json.loads((cfg / "mech.json").read_text()); jud = j.J.get(case.name, {}).get(cfg.name, {})
        exps = []
        for i, text in enumerate(asserts, 1):
            k = f"{i:02d}"
            if k in jud: p, e = jud[k]
            elif k in mech: p, e = mech[k]["passed"], mech[k]["evidence"]
            elif k + "_mech" in mech: p, e = mech[k + "_mech"]["passed"], mech[k + "_mech"]["evidence"]
            else: raise SystemExit(f"sem nota: {case.name}/{cfg.name}/{k}")
            exps.append({"text": text, "passed": bool(p), "evidence": e})
        n = sum(x["passed"] for x in exps)
        (cfg / "grading.json").write_text(json.dumps({"expectations": exps, "summary": {"passed": n, "failed": len(exps) - n, "total": len(exps), "pass_rate": round(n / len(exps), 3)}}, ensure_ascii=False, indent=1))
        print(f"{case.name:<38} {cfg.name:<14} {n}/{len(exps)}")
