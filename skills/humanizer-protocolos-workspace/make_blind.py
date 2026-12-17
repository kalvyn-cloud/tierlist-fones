"""Monta o pacote cego para o avaliador de cheiro de IA.

Uso: python3 make_blind.py iteration-3
Cria iteration-3/blind/ com um arquivo por amostra (texto final + resposta),
nomeado por código aleatório, e iteration-3/blind_map.json (fora da pasta cega).
"""
import json, pathlib, random, sys

it = pathlib.Path(sys.argv[1])
FINAIS = {
    "diretriz-faltas-direto-para-equipe": "diretriz_faltas_final.md",
    "guia-familia-sem-jargao": "guia_banho_final.md",
    "pedido-pontual-so-passo-4": "troca_reforcador_v2.md",
    "protocolo-autolesao-gerado-por-ia": "protocolo_autolesao_revisado.md",
    "texto-ja-adequado-nao-reescrever": "transicao_ambientes_revisado.md",
}
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 20261212)
blind = it / "blind"
blind.mkdir(exist_ok=True)
for f in blind.glob("*.md"):
    f.unlink()
amostras = []
for caso, final in FINAIS.items():
    for cfg in ("with_skill", "without_skill"):
        out = it / caso / cfg / "outputs"
        if not out.exists():
            continue
        partes = []
        if (out / final).exists():
            partes.append("## TEXTO ENTREGUE\n\n" + (out / final).read_text(encoding="utf-8"))
        else:
            partes.append("## TEXTO ENTREGUE\n\n(nenhum arquivo novo; o texto original foi mantido)")
        if (out / "resposta.md").exists():
            partes.append("## RESPOSTA AO USUÁRIO\n\n" + (out / "resposta.md").read_text(encoding="utf-8"))
        amostras.append((caso, cfg, "\n\n".join(partes)))
rng.shuffle(amostras)
mapa = {}
codigos = rng.sample(range(100, 1000), len(amostras))
for (caso, cfg, txt), cod in zip(amostras, codigos):
    nome = f"amostra-{cod}.md"
    (blind / nome).write_text(txt, encoding="utf-8")
    mapa[nome] = {"caso": caso, "config": cfg}
(it / "blind_map.json").write_text(json.dumps(mapa, ensure_ascii=False, indent=1))
print(len(mapa), "amostras")
