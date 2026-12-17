#!/usr/bin/env python3
"""Avalia as asserções mecânicas de cada execução. Uso: grade_mech.py <iteration-dir>
Escreve mech.json em cada diretório de execução."""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "humanizer-protocolos" / "scripts"))
import verificar as V

EVALS = pathlib.Path(__file__).resolve().parent.parent / "humanizer-protocolos" / "evals"

def ler(p):
    return p.read_text(encoding="utf-8") if p.exists() else ""

def nums(t):
    c = V.numeros(t)
    return {k: v for k, v in c.items()}

def fid(orig, final):
    co, cf = set(V.numeros(orig)), set(V.numeros(final))
    falt = sorted(co - cf); novos = sorted(cf - co)
    return (not falt and not novos), f"faltando={falt} novos={novos}"

DASH = re.compile(r"[—–]")
def proibidos(final, termos):
    achados = [t for t in termos if re.search(t, final, re.I | re.M)]
    if DASH.search(final): achados.append("travessão")
    return (not achados), ("nenhum" if not achados else "encontrado: " + ", ".join(achados))

def frases_curtas(final, meta=20, prop=0.8):
    fs = []
    for l in final.splitlines():
        if not l.strip() or V.TITULO.match(l): continue
        fs += V.frases(l)
    if not fs: return False, "sem frases"
    ok = sum(1 for f in fs if V.contar_palavras(f) <= meta)
    return ok / len(fs) >= prop, f"{ok}/{len(fs)} frases com até {meta} palavras ({ok/len(fs):.0%})"

def passos(t):
    return {m.group(1): m.group(0).strip() for m in re.finditer(r"^\s*(\d+)\.\s.*$", t, re.M)}

def run(case, rundir):
    out = rundir / "outputs"; r = {}
    if case == "protocolo-autolesao-gerado-por-ia":
        o = ler(out / "protocolo_autolesao.md"); f = ler(out / "protocolo_autolesao_revisado.md")
        r["01"] = fid(o, f)
        r["06"] = proibidos(f, [r"lembre-se", r"não se trata", r"faz a diferença", r"\bcrucial", r"\bfundamental", r"imprescind", r"robust",
                                r"^\s*(?:[-*]|\d+\.)\s*\*\*[^*]+:\*\*"])
    elif case == "diretriz-faltas-direto-para-equipe":
        o = ler(out / "diretriz_faltas.md"); f = ler(out / "diretriz_faltas_final.md")
        r["01"] = fid(o, f)
        bad = [t for t in [r"\[a confirmar", r"pendente", r"a definir", r"\bTODO\b", r"\[.*?\?\]"] if re.search(t, f, re.I)]
        r["04"] = (not bad, "nenhum" if not bad else "encontrado: " + ", ".join(bad))
        termos = [t for t in ["paciente", "criança", "aprendiz", "cliente"] if re.search(r"\b" + t, f, re.I)]
        r["05"] = (len(termos) <= 1, f"termos usados: {termos}")
        r["07"] = proibidos(f, [r"robust", r"potencializ", r"importante ressaltar", r"responsabilidade de todos", r"presente diretriz visa"])
    elif case == "pedido-pontual-so-passo-4":
        o = ler(out / "troca_reforcador.md"); f = ler(out / "troca_reforcador_v2.md")
        po, pf = passos(o), passos(f)
        titulo_ok = o.splitlines()[0].strip() == (f.splitlines()[0].strip() if f else "")
        dif = [k for k in ["1", "2", "3", "5", "6"] if po.get(k) != pf.get(k)]
        r["01"] = (titulo_ok and not dif, f"título igual={titulo_ok}; passos diferentes={dif}")
        p4 = pf.get("4", "")
        bad = [t for t in [r"deve ser feita", r"de maneira adequada", r"garantindo"] if re.search(t, p4, re.I)]
        r["02"] = (bool(p4) and not bad, f"passo 4: {p4[:160]!r}; proibidos={bad}")
        r["04"] = (sorted(pf) == ["1", "2", "3", "4", "5", "6"], f"passos={sorted(pf)}")
        resp = ler(out / "resposta.md"); pr = passos(resp)
        r["05"] = (all(k in pr for k in "123456"), f"passos na resposta={sorted(pr)}")
    elif case == "guia-familia-sem-jargao":
        o = ler(out / "guia_familia_rascunho.md"); f = ler(out / "guia_banho_final.md")
        r["02"] = fid(o, f)
        r["05"] = proibidos(f, [r"não é apenas", r"jornada", r"portas abertas", r"efusiv", r"potencializ", r"fortalecer o vínculo"])
        r["06"] = frases_curtas(f)
        jar = [t for t in [r"\bDRA\b", r"hipotetiz", r"reforçamento", r"esquiva"] if re.search(t, f, re.I)]
        r["01_mech"] = (not jar, "jargão literal: " + (", ".join(jar) or "nenhum") + ("; contém 'extinção' (conferir explicação)" if re.search("extinç", f, re.I) else ""))
    elif case == "texto-ja-adequado-nao-reescrever":
        o = ler(out / "transicao_ambientes.md"); rev = out / "transicao_ambientes_revisado.md"
        f = ler(rev) if rev.exists() else o
        po, pf = passos(o), passos(f)
        iguais = sum(1 for k in po if po[k] == pf.get(k))
        cond = [l.strip() for l in o.splitlines() if l.startswith("Se o aprendiz se jogar")][0]
        r["01"] = (iguais >= 5 and cond in f, f"revisado={rev.exists()}; passos idênticos={iguais}/6; conduta do corredor idêntica={cond in f}")
        r["02"] = fid(o, f)
    return r

if __name__ == "__main__":
    it = pathlib.Path(sys.argv[1])
    for case_dir in sorted(p for p in it.iterdir() if p.is_dir()):
        for cfg in sorted(p for p in case_dir.iterdir() if p.is_dir()):
            res = run(case_dir.name, cfg)
            (cfg / "mech.json").write_text(json.dumps({k: {"passed": v[0], "evidence": v[1]} for k, v in res.items()}, ensure_ascii=False, indent=1))
            print(f"{case_dir.name:<38} {cfg.name:<14} " + "  ".join(f"{k}:{'OK' if v[0] else 'FALHA'}" for k, v in res.items()))
