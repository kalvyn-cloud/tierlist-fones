import json, pathlib, re, sys
it = pathlib.Path(sys.argv[1]); ev = pathlib.Path(__file__).resolve().parent.parent / "humanizer-protocolos" / "evals"
for c in sorted(p for p in ev.iterdir() if p.is_dir()):
    prompt = c.joinpath("prompt.md").read_text().split("---", 2)[2].strip()
    asserts = [re.split(r"^---\s*$", g.read_text(), maxsplit=2, flags=re.M)[2].strip() for g in sorted(c.glob("graders/*.md"))]
    (it / c.name).mkdir(parents=True, exist_ok=True)
    (it / c.name / "eval_metadata.json").write_text(json.dumps({"eval_name": c.name, "prompt": prompt, "assertions": asserts}, ensure_ascii=False, indent=1))
    print(c.name, len(asserts))
