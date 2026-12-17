#!/usr/bin/env python3
"""Verificador de protocolos e diretrizes em português.

Uso:
    python3 verificar.py final.txt
    python3 verificar.py final.txt --original original.txt
    python3 verificar.py final.txt --original original.txt --json

O que faz:
  1. Aponta sinais mecânicos dos padrões do catálogo (códigos A1, B4, C1...)
     e frases acima da meta de palavras (20 em itens de lista, 25 no resto).
  2. Aponta sinais de texto gerado por IA em português (códigos IA1, IA2,
     IA3 e FORMA), conforme references/sinais-ia-ptbr.md.
  3. Com --original, compara números, condições, negações e modais entre
     o original e a versão final, e lista números que sumiram ou apareceram.

Tudo aqui é suspeita, não veredito. Um sinal pode estar certo no contexto
(citação, termo técnico, modelo oficial). Quem decide é quem revisa.
Só usa a biblioteca padrão.
"""
import argparse
import json
import re
import sys
import unicodedata
from collections import Counter

META_INSTRUCAO = 20
META_DESCRICAO = 25

MARCADOR = re.compile(r"\[a confirmar:[^\]]*\]", re.IGNORECASE)
ITEM_LISTA = re.compile(r"^\s*(?:>\s*)*(?:\d+[.)]|[-*•])\s+")
TITULO = re.compile(r"^\s*(?:>\s*)*#{1,6}\s")

def rx(p):
    return re.compile(p, re.IGNORECASE)

# (código, descrição curta, regex, fraco_sozinho)
SINAIS = [
    ("A1", "ação vaga", rx(r"\b(suporte|apoio|manejo|acolhimento)\s+adequad[oa]s?\b|\bofere[çc]a\s+(suporte|apoio)\b|\bmaneje\b|\bmanejar\b|\bacolha\b|\bde\s+(forma|maneira)\s+(adequada|apropriada|eficaz|correta|cuidadosa)\b|\bcom\s+cautela\b|\badequad[oa]s?\b|\bapropriad[oa]s?\b"), False),
    ("A5", "modalidade borrada", rx(r"\bé\s+(importante|fundamental|essencial|imprescindível|necessário|interessante)\s+que\b|\bidealmente\b|\bsempre\s+que\s+poss[ií]vel\b|\bna\s+medida\s+do\s+poss[ií]vel\b|\bprocure\b|\btente\b|\bconvém\b|\brecomenda-se\s+fortemente\b"), False),
    ("A6", "critério sem medida", rx(r"\b(se|quando|caso)\s+(for\s+)?necess[aá]ri[oa]\b|\bse\s+persistir\b|\btempo\s+prolongado\b|\bcom\s+frequ[eê]ncia\b|\bem\s+excesso\b|\bpor\s+alguns\s+minutos\b|\bintensidade\s+elevada\b|\bquando\s+houver\s+piora\b|\bpor\s+um\s+tempo\b"), False),
    ("A8", "instrução em nota", rx(r"^\s*(?:>\s*)*(obs\.?|observa[çc][aã]o|nota|importante|aten[çc][aã]o)\s*:.*\b(deve|devem|fa[çc]a|registre|avise|comunique|n[aã]o\s+\w+e)\b"), False),
    ("A9", "hipótese como fato (conferir)", rx(r"\b(para|a\s+fim\s+de)\s+(chamar|obter|ganhar|fugir|escapar|evitar)\s+(a\s+)?(aten[çc][aã]o|demandas?|tarefas?)\b|\bo\s+comportamento\s+ocorre\s+porque\b"), True),
    ("A10", "segurança: conferir técnica, responsável, limite e encaminhamento", rx(r"\bconten[çc][aã]o\b|\bconter\s+fisicamente\b|\bimobiliz\w*|\bsegurar\s+o\s+aprendiz\b|\brestri[çc][aã]o\s+f[ií]sica\b"), True),
    ("B1", "contraste encenado", rx(r"\bn[aã]o\s+(é|s[aã]o|se\s+trata(?:\s+de)?)\s+(apenas|s[oó]|somente|simplesmente)?\b[^.\n]{0,80}?(,|;|:)\s*(mas|e\s+sim|é|s[aã]o)\b|\bn[aã]o\s+apenas\b[^.\n]{0,80}\bmas\s+tamb[eé]m\b|\bmais\s+do\s+que\s+(um|uma)\b"), False),
    ("B2", "abertura ensaiada", rx(r"\btem\s+como\s+objetivo\s+(fundamental|principal|central)\b|\bem\s+um\s+(contexto|cen[aá]rio)\b|\bno\s+(contexto|cen[aá]rio)\s+atual\b|\bde\s+suma\s+import[aâ]ncia\b|\ba\s+presente\s+(diretriz|norma|orienta[çc][aã]o)\s+visa\b"), False),
    ("B3", "fecho moral ou slogan", rx(r"^\s*(?:>\s*)*lembre-se\b|\bfaz(em)?\s+a\s+diferen[çc]a\b|\bcada\s+(crian[çc]a|aprendiz|pessoa|paciente)\s+é\s+[uú]nic[oa]\b|\bjuntos\b.*\b(somos|fazemos|construímos)\b"), False),
    ("B4", "palavra inflada", rx(r"\b(crucial|cruciais|fundamental|fundamentais|essencial|essenciais|imprescind[ií]ve(l|is)|primordia(l|is)|robust[oa]s?|abrangentes?|hol[ií]stic[oa]s?|potencializ\w*|alavanc\w*|jornada|ecossistema|pilar(es)?|nortea\w*|transformador(a|es)?|sinergia|empoder\w*|vale\s+(destacar|ressaltar)|cabe\s+ressaltar|é\s+importante\s+ressaltar|em\s+suma)\b"), False),
    ("B6", "gerúndio pendurado", None, False),  # tratado à parte
    ("B7", "travessão", re.compile(r"[—–]|\s--\s"), True),
    ("B8", "negrito em rótulo de item ou emoji", re.compile(r"^\s*(?:>\s*)*(?:\d+[.)]|[-*•])\s*\*\*[^*]{1,40}\*\*|[\U0001F300-\U0001FAFF☀-➿✅❌⚠]"), False),
    ("B10", "resíduo de chat ou recado de produção", rx(r"\bclaro!|\bsegue\s+(abaixo|o\s+protocolo|a\s+vers[aã]o)|\bespero\s+que\s+(ajude|isso)|\bfico\s+[aà]\s+disposi[çc][aã]o|\bconforme\s+solicitado|\bvers[aã]o\s+revisada\b|\babaixo\s+est[aá]\b|\brevisar\s+esta\s+parte\b"), False),
    ("B11", "autoridade vaga", rx(r"\bestudos\s+(mostram|apontam|indicam|comprovam)\b|\ba\s+literatura\s+(aponta|mostra|indica)\b|\bespecialistas\s+(recomendam|afirmam|apontam)\b|\bé\s+consenso\b|\bcomprovadamente\b|\bbaseado\s+em\s+evid[eê]ncias\b"), False),
    ("A2", "voz passiva: conferir quem executa", rx(r"\b(deve|devem|dever[aá]|dever[aã]o|ser[aá]|ser[aã]o|precisa|precisam)\s+ser\s+\w+(ad|id)[oa]s?\b|\b(s[aã]o|ser[aá]|ser[aã]o|foi|foram)\s+(?!proibid|permitid)\w+(ad|id)[oa]s?\s+(?!por\b)"), False),
    ("C1", "verbo-suporte com nominalização", rx(r"\b(realiz|efetu|proced|promov|execut|fa[zç]|fiz)\w*\s+(?:[àa]s?\s+|[ao]s?\s+|um\s+|uma\s+|ao\s+)?(?:\w+\s+)?\w*(?:ção|ções|são|sões|mento|mentos|agem|agens|ência|ise|registros?|contatos?|retirada|entrega|coleta|chamada|checagem|leitura|escuta|troca|pausa|aplicação)\b"), False),
    ("C2", "impessoal em instrução", rx(r"\b(deve|devem|recomenda|orienta|sugere|faz|realiza|registra|solicita)-se\b|\bé\s+necess[aá]rio\s+que\b|\bcabe\s+ao\s+(profissional|aplicador|terapeuta)\b"), False),
    ("C6", "'o mesmo' como pronome", rx(r"\b(?:d|n|pel)?[oa]s?\s+mesm[oa]s?\b(?!\s+(dia|hor[aá]rio|local|lugar|modo|jeito|procedimento|tempo|crit[eé]rio|termo|material|item|formato|padr[aã]o|per[ií]odo|tipo|n[ií]vel|valor|n[uú]mero|aprendiz|profissional))"), True),
    ("C7", "'onde' fora de lugar físico (conferir)", rx(r"\b(sess[aã]o|reuni[aã]o|etapa|fase|momento|situa[çc][aã]o|caso|protocolo|atividade),?\s+onde\b"), True),
    ("C10", "negação ambígua", rx(r"\btod[oa]s\b[^.\n]{0,40}\bn[aã]o\s+(deve|devem|pode|podem)\b"), True),
]

FIM_NDO_OK = {"quando", "mundo", "fundo", "segundo", "profundo", "redondo", "rotundo", "oriundo", "jocundo", "nefando", "venerando", "comando", "bando", "brando", "lindo", "vindo"}
GERUNDIO_PEND = re.compile(r",\s+(\w+ndo)\b", re.IGNORECASE)

PALAVRAS_NUMERO = {
    "dois": 2, "duas": 2, "três": 3, "tres": 3, "quatro": 4, "cinco": 5, "seis": 6,
    "sete": 7, "oito": 8, "nove": 9, "dez": 10, "onze": 11, "doze": 12, "quinze": 15,
    "vinte": 20, "trinta": 30, "quarenta": 40, "cinquenta": 50, "sessenta": 60,
    "noventa": 90, "cem": 100, "meia": 0.5,
}
UM_COM_UNIDADE = re.compile(r"\b(um|uma)\s+(minuto|hora|dia|semana|m[eê]s|ano|metro|vez|tentativa|sess[aã]o)\b", re.IGNORECASE)

CONDICOES = [r"(?<![-\w])se\b", r"\bcaso\b", r"\bquando\b", r"\bexceto\b", r"\bsalvo\b", r"\ba\s+menos\s+que\b",
             r"\baté\b", r"\bantes\s+d[eao]s?\b", r"\bap[oó]s\b", r"\bdepois\s+d[eao]s?\b", r"\bsempre\s+que\b", r"\benquanto\b"]
NEGACOES = [r"\bn[aã]o\b", r"\bnunca\b", r"\bnenhum[a]?\b", r"\bnem\b", r"\bjamais\b", r"\bproibid[oa]s?\b", r"\bvedad[oa]s?\b"]
OBRIGACAO = [r"\bdeve(m|r[aá]|r[aã]o|-se)?\b", r"\bobrigat[oó]ri[oa]s?\b", r"\bé\s+necess[aá]rio\b", r"\bprecisa(m)?\b"]
PERMISSAO = [r"\bpode(m|r[aá]|r[aã]o)?\b", r"\bpermitid[oa]s?\b", r"\bopcional\b", r"\bfacultativ[oa]\b"]
RECOMENDACAO = [r"\brecomend\w*", r"\bsugere\w*", r"\bpreferencialmente\b", r"\bidealmente\b"]
QUALIFICADORES = [r"\bsempre\s+que\s+poss[ií]vel\b", r"\ba\s+crit[eé]rio\s+d[aeo]\b", r"\bna\s+medida\s+do\s+poss[ií]vel\b", r"\bquando\s+poss[ií]vel\b", r"\bse\s+poss[ií]vel\b"]


def ler(caminho):
    if caminho == "-":
        return sys.stdin.read()
    with open(caminho, encoding="utf-8") as f:
        return f.read()


def sem_codigo(texto):
    linhas, dentro = [], False
    for linha in texto.splitlines():
        if linha.strip().startswith("```"):
            dentro = not dentro
            linhas.append("")
            continue
        linhas.append("" if dentro else linha)
    return linhas


def frases(linha):
    limpa = MARCADOR.sub(" ", linha)
    limpa = re.sub(r"\*\*|__|`", "", limpa)
    limpa = ITEM_LISTA.sub("", limpa)
    limpa = re.sub(r"^\s*>\s*", "", limpa)
    partes = re.split(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ\[])", limpa.strip())
    return [p for p in partes if p.strip()]


def contar_palavras(frase):
    return len(re.findall(r"[\wÀ-ÿ]+(?:[-'][\wÀ-ÿ]+)*", frase))


def trecho(linha, ini, fim, margem=35):
    a, b = max(0, ini - margem), min(len(linha), fim + margem)
    return ("…" if a > 0 else "") + linha[a:b].strip() + ("…" if b < len(linha) else "")


def verificar(texto):
    achados = []
    linhas = sem_codigo(texto)
    for n, linha in enumerate(linhas, 1):
        if not linha.strip():
            continue
        # sinais por regex
        for cod, desc, regex, fraco in SINAIS:
            if regex is None:
                continue
            for m in regex.finditer(linha):
                if MARCADOR.search(linha) and any(a.start() <= m.start() < a.end() for a in MARCADOR.finditer(linha)):
                    continue
                achados.append({"linha": n, "codigo": cod, "sinal": desc, "fraco": fraco,
                                "trecho": trecho(linha, m.start(), m.end())})
        for m in GERUNDIO_PEND.finditer(linha):
            if m.group(1).lower() not in FIM_NDO_OK:
                achados.append({"linha": n, "codigo": "B6", "sinal": "gerúndio pendurado", "fraco": False,
                                "trecho": trecho(linha, m.start(), m.end())})
        # extensão
        if TITULO.match(linha):
            continue
        meta = META_INSTRUCAO if ITEM_LISTA.match(linha) else META_DESCRICAO
        for f in frases(linha):
            q = contar_palavras(f)
            if q > meta:
                achados.append({"linha": n, "codigo": "EXT", "sinal": f"frase com {q} palavras (meta {meta})",
                                "fraco": True, "trecho": f[:110] + ("…" if len(f) > 110 else "")})
    achados.extend(verificar_listas(linhas))
    achados.extend(verificar_siglas(texto))
    achados.extend(verificar_ia(texto))
    return achados


# Sinais de IA em português (references/sinais-ia-ptbr.md)
IA1 = rx(r"\b(aprofund(ar|a|e|ando)-se|mergulh(ar|e|ando|amos)\s+(fundo\s+)?(em|n[oa]s?)|desvend\w+|desmistific\w+|jornada|ecossistema|robust[oa]s?|abrangentes?|de\s+ponta|revolucion[aá]ri[oa]s?|disruptiv[oa]s?|divisor\s+de\s+[aá]guas|um\s+verdadeiro|uma\s+verdadeira|no\s+cerne|em\s+sua\s+ess[eê]ncia|pe[çc]a-chave|pilar(es)?|outro\s+patamar|trazer\s+[àa]\s+tona|impact\w+\s+positivamente|entregar\s+valor|leque\s+de|gama\s+de|infinidade\s+de|mir[ií]ade|crucia(l|is)|primordia(l|is)|de\s+suma\s+import[aâ]ncia|vale\s+(ressaltar|destacar|lembrar)|[eé]\s+importante\s+(notar|ressaltar|destacar|lembrar)|cabe\s+(destacar|salientar|ressaltar)|em\s+suma|nos\s+dias\s+de\s+hoje|no\s+mundo\s+atual|na\s+era\s+digital|em\s+um\s+mundo\s+cada\s+vez|no\s+contexto\s+atual|uma\s+coisa\s+[eé]\s+certa|o\s+futuro\s+[eé]\s+promissor|possibilidades\s+s[aã]o\s+infinitas|n[aã]o\s+se\s+trata\s+apenas|mais\s+do\s+que\s+(um|uma)\b|ótima\s+pergunta|excelente\s+(pergunta|ponto|observa[çc][aã]o)|boa\s+pergunta|vamos\s+(l[aá]|por\s+partes|destrinchar)|espero\s+(ter\s+ajudado|que\s+(isso|ajude))|fique\s+[àa]\s+vontade|(estou|fico)\s+[àa]\s+disposi[çc][aã]o|voc[eê]\s+(tinha|tem|est[aá])\s+(raz[aã]o|cert[oa])|n[ií]vel\s+(estrito|descritivo|familiar)|zona\s+protegida|considerei\s+como\s+leitor|sem\s+enrola[çc][aã]o|continua\s+(sendo\s+)?(obriga[çc][aã]o|permiss[aã]o|recomenda[çc][aã]o)|o\s+texto\s+est[aá]\s+limpo|acion[aá]ve(l|is)|endere[çc]ar|performar|customizad[oa]s?|no\s+final\s+do\s+dia|fora\s+da\s+caixa)\b")
IA1_INICIO = rx(r"^\s*(?:>\s*)*(claro|com\s+certeza|perfeito|excelente)\s*[!,.]")
IA2 = rx(r"\b(alavanc\w+|potencializ\w+|impulsion\w+|foment\w+|viabiliz\w+|otimiz\w+|agregar\s+valor|engaj\w+|empoder\w+|naveg\w+\s+por|sinergia|hol[ií]stic[oa]s?|escal[aá]ve(l|is)|imersiv[oa]s?|protagonismo|ferramenta\s+poderosa|aliad[oa]s?|garant\w+|assegur\w+|acolhedor\w*|de\s+(forma|maneira)\s+(clara|eficaz|efetiva)|configura-se|apresenta-se\s+como|conta\s+com|disp[oõ]e\s+de|serve\s+como|funciona\s+como|atua\s+como)\b")
IA3 = rx(r"\b(significativ\w+|relevantes?|fundamenta(l|is)|essencia(l|is)|eficaz(es)?|eficientes?|din[aâ]mic\w+|inovador\w*|not[aá]ve(l|is)|expressiv\w+|consider[aá]ve(l|is)|diversos|diversas|ampla|vasta|consequentemente|adicionalmente|ademais|outrossim|notavelmente|sobretudo|indubitavelmente|essencialmente|basicamente|efetivamente|certamente)\b")
CONECTOR_INICIO = rx(r"^\s*(além\s+disso|ademais|por\s+fim|nesse\s+sentido|dessa\s+forma|desta\s+forma|diante\s+disso|sendo\s+assim|com\s+isso\s+em\s+mente|dito\s+isso|por\s+outro\s+lado|ou\s+seja)\b")
GERUNDIO_FINAL = re.compile(r",\s+(\w+ndo)\b[^.\n]*[.!?]?\s*$", re.IGNORECASE)


def paragrafos(linhas):
    """Agrupa linhas em parágrafos; cada item de lista conta como um parágrafo."""
    blocos, atual = [], []
    for n, linha in enumerate(linhas, 1):
        if not linha.strip() or TITULO.match(linha) or ITEM_LISTA.match(linha) or linha.lstrip().startswith("|"):
            if atual:
                blocos.append(atual)
            atual = []
            if linha.strip() and not TITULO.match(linha):
                blocos.append([(n, linha)])
            continue
        atual.append((n, linha))
    if atual:
        blocos.append(atual)
    return blocos


def verificar_ia(texto):
    achados = []
    linhas = [MARCADOR.sub(" ", l) for l in sem_codigo(texto)]
    corpo = "\n".join(linhas)
    total_palavras = max(1, contar_palavras(corpo))
    for n, linha in enumerate(linhas, 1):
        aspas = [(a.start(), a.end()) for a in re.finditer(r'"[^"\n]*"|“[^”\n]*”', linha)]
        for m in IA1.finditer(linha):
            if any(a <= m.start() < b for a, b in aspas):
                continue  # citação do original, comum na resposta ao usuário
            achados.append({"linha": n, "codigo": "IA1", "sinal": "sinal de IA de nível 1 (corrija sempre)",
                            "fraco": False, "trecho": trecho(linha, m.start(), m.end())})
        m = IA1_INICIO.match(linha)
        if m:
            achados.append({"linha": n, "codigo": "IA1", "sinal": "resíduo de assistente",
                            "fraco": False, "trecho": trecho(linha, m.start(), m.end())})
    for bloco in paragrafos(linhas):
        texto_bloco = " ".join(l for _, l in bloco)
        n0 = bloco[0][0]
        sem_aspas = re.sub(r'"[^"\n]*"|“[^”\n]*”', " ", texto_bloco)
        ia2 = [m.group(0) for m in IA2.finditer(sem_aspas)]
        if len(ia2) >= 2:
            achados.append({"linha": n0, "codigo": "IA2", "sinal": f"{len(ia2)} sinais de nível 2 no mesmo parágrafo",
                            "fraco": False, "trecho": ", ".join(ia2[:6])})
        ger = [m.group(1) for m in GERUNDIO_PEND.finditer(sem_aspas) if m.group(1).lower() not in FIM_NDO_OK]
        if len(ger) >= 2:
            achados.append({"linha": n0, "codigo": "IA2", "sinal": f"{len(ger)} gerúndios pendurados no mesmo parágrafo",
                            "fraco": False, "trecho": ", ".join(ger[:6])})
        trav = len(re.findall(r"[—–]", texto_bloco))
        if trav >= 2:
            achados.append({"linha": n0, "codigo": "FORMA", "sinal": f"{trav} travessões no mesmo parágrafo",
                            "fraco": False, "trecho": texto_bloco[:80]})
    # densidade no texto inteiro
    ia3 = [m.group(0).lower() for m in IA3.finditer(corpo)]
    if len(ia3) * 100 / total_palavras >= 1.5 and len(ia3) >= 4:
        achados.append({"linha": 1, "codigo": "IA3", "sinal": f"{len(ia3)} palavras de nível 3 em {total_palavras} palavras",
                        "fraco": False, "trecho": ", ".join(sorted(set(ia3))[:8])})
    trav_total = len(re.findall(r"[—–]", corpo))
    if trav_total > 1 and trav_total > total_palavras / 300:
        achados.append({"linha": 1, "codigo": "FORMA", "sinal": f"{trav_total} travessões em {total_palavras} palavras",
                        "fraco": False, "trecho": "use ponto, vírgula, dois-pontos ou parênteses"})
    # conectores de costura abrindo parágrafos seguidos
    seguidos, inicio = 0, None
    for bloco in paragrafos(linhas):
        primeira = ITEM_LISTA.sub("", bloco[0][1])
        if CONECTOR_INICIO.match(primeira):
            seguidos += 1
            inicio = inicio or bloco[0][0]
            if seguidos == 3:
                achados.append({"linha": inicio, "codigo": "IA3", "sinal": "três parágrafos seguidos abertos por conector",
                                "fraco": False, "trecho": primeira.strip()[:60]})
        else:
            seguidos, inicio = 0, None
    # relatório de mudanças (sobretudo na resposta ao usuário)
    viradas = len(re.findall(r"\bvir(ou|aram)\b", corpo, re.IGNORECASE))
    if viradas >= 4:
        achados.append({"linha": 1, "codigo": "FORMA", "sinal": f"{viradas} ocorrências de 'virou/viraram'",
                        "fraco": True, "trecho": "parece relatório de mudanças; conte só o que o usuário precisa conferir"})
    # estrutura demais
    titulos = sum(1 for l in linhas if TITULO.match(l))
    itens = sum(1 for l in linhas if ITEM_LISTA.match(l))
    rotulos = sum(1 for l in linhas if re.match(r"^\s*(?:>\s*)*(?:\d+[.)]|[-*•])\s*\*\*[^*]{1,40}\*\*", l))
    if titulos >= 3 and total_palavras < 300:
        achados.append({"linha": 1, "codigo": "FORMA", "sinal": f"{titulos} títulos em {total_palavras} palavras",
                        "fraco": True, "trecho": "estrutura demais para o tamanho do texto"})
    if itens >= 8 and total_palavras < 200:
        achados.append({"linha": 1, "codigo": "FORMA", "sinal": f"{itens} itens de lista em {total_palavras} palavras",
                        "fraco": True, "trecho": "lista demais para o tamanho do texto"})
    if rotulos >= 3:
        achados.append({"linha": 1, "codigo": "FORMA", "sinal": f"{rotulos} itens de lista com rótulo em negrito",
                        "fraco": False, "trecho": "troque o rótulo por título de seção ou corte"})
    for n, l in enumerate(linhas, 1):
        m = TITULO.match(l)
        if m:
            palavras = re.findall(r"[A-Za-zÀ-ÿ]{4,}", l)
            if len(palavras) >= 3 and all(p[0].isupper() for p in palavras):
                achados.append({"linha": n, "codigo": "FORMA", "sinal": "título com maiúscula em toda palavra",
                                "fraco": True, "trecho": l.strip()[:60]})
    return achados


def verificar_listas(linhas):
    """C3: imperativo e infinitivo misturados no mesmo bloco de lista."""
    achados, bloco = [], []
    def fechar():
        if len(bloco) >= 2:
            inf = [(n, w) for n, w in bloco if re.fullmatch(r"[a-zà-ÿ]{3,}(ar|er|ir|or)", w.lower()) and not w.lower().endswith(("lugar", "valor", "maior", "menor", "melhor", "pior", "anterior", "posterior"))]
            if inf and len(inf) < len(bloco):
                achados.append({"linha": bloco[0][0], "codigo": "C3", "sinal": "lista mistura infinitivo e imperativo",
                                "fraco": False, "trecho": ", ".join(w for _, w in bloco[:6])})
        bloco.clear()
    for n, linha in enumerate(linhas, 1):
        m = ITEM_LISTA.match(linha)
        if m:
            resto = re.sub(r"^\W+", "", linha[m.end():])
            primeira = re.match(r"[\wÀ-ÿ]+", resto)
            if primeira:
                bloco.append((n, primeira.group(0)))
        elif linha.strip():
            fechar()
    fechar()
    return achados


def verificar_siglas(texto):
    """C8: sigla sem nome por extenso em parênteses em nenhum ponto do texto."""
    achados, vistas = [], set()
    for m in re.finditer(r"\b[A-Z]{2,6}s?\b", texto):
        s = m.group(0).rstrip("s") if m.group(0).endswith("s") and m.group(0)[:-1].isupper() else m.group(0)
        if s in vistas or s in {"OK", "PDF", "URL", "II", "III", "IV", "VI", "VII", "VIII", "IX", "XI", "XII"}:
            continue
        vistas.add(s)
        if not re.search(r"\(\s*" + re.escape(s) + r"\s*\)", texto):
            n = texto[: m.start()].count("\n") + 1
            achados.append({"linha": n, "codigo": "C8", "sinal": f"sigla {s} sem expansão no texto",
                            "fraco": True, "trecho": s})
    return achados


def normalizar_num(s):
    return s.replace(".", "").replace(",", ".") if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", s) else s.replace(",", ".")


def numeros(texto):
    t = MARCADOR.sub(" ", texto)
    t = "\n".join(ITEM_LISTA.sub(" ", l) if not TITULO.match(l) else re.sub(r"^\s*#+\s*[\d.]*", " ", l) for l in t.splitlines())
    vals = Counter()
    for m in re.finditer(r"\b\d+(?:[.,]\d+)*\b", t):
        try:
            vals[float(normalizar_num(m.group(0)))] += 1
        except ValueError:
            pass
    for m in re.finditer(r"\b(" + "|".join(PALAVRAS_NUMERO) + r")\b", t, re.IGNORECASE):
        vals[float(PALAVRAS_NUMERO[m.group(1).lower()])] += 1
    for _ in UM_COM_UNIDADE.finditer(t):
        vals[1.0] += 1
    return vals


def contar(padroes, texto):
    t = MARCADOR.sub(" ", texto)
    return sum(len(re.findall(p, t, re.IGNORECASE)) for p in padroes)


def comparar(original, final):
    no, nf = numeros(original), numeros(final)
    fmt = lambda v: str(int(v)) if v == int(v) else str(v).replace(".", ",")
    # Fidelidade é sobre valores: repetir "24 horas" não cria fato novo.
    sumiram = sorted(fmt(v) for v in set(no) - set(nf))
    novos = sorted(fmt(v) for v in set(nf) - set(no))
    repeticao = sorted(f"{fmt(v)}: {no[v]}->{nf[v]}" for v in set(no) & set(nf) if no[v] != nf[v])
    cats = {
        "condições": CONDICOES, "negações": NEGACOES, "obrigação": OBRIGACAO,
        "permissão": PERMISSAO, "recomendação": RECOMENDACAO, "qualificadores": QUALIFICADORES,
    }
    contagens = {k: (contar(v, original), contar(v, final)) for k, v in cats.items()}
    return {
        "numeros_que_sumiram": sumiram,
        "numeros_novos": novos,
        "repeticoes_alteradas": repeticao,
        "contagens": contagens,
        "marcadores_a_confirmar": len(MARCADOR.findall(final)),
    }


def imprimir(achados, comp):
    print("== Sinais no texto final ==")
    if not achados:
        print("Nenhum sinal mecânico ou de IA encontrado.")
    por_cod = Counter(a["codigo"] for a in achados)
    for a in sorted(achados, key=lambda x: (x["linha"], x["codigo"])):
        marca = " (fraco sozinho)" if a["fraco"] else ""
        print(f"L{a['linha']:>3} {a['codigo']:<4} {a['sinal']}{marca}: {a['trecho']}")
    if achados:
        print("Total por código: " + ", ".join(f"{k}={v}" for k, v in sorted(por_cod.items())))
    if comp:
        print("\n== Fidelidade (original -> final) ==")
        for k, (o, f) in comp["contagens"].items():
            aviso = "" if o == f else "  <- explique a diferença"
            print(f"{k:<14} {o:>3} -> {f:<3}{aviso}")
        print("números que sumiram: " + (", ".join(comp["numeros_que_sumiram"]) or "nenhum"))
        print("números novos:       " + (", ".join(comp["numeros_novos"]) or "nenhum"))
        if comp["repeticoes_alteradas"]:
            print("mesmo valor, outra quantidade de ocorrências (só conferir): " + ", ".join(comp["repeticoes_alteradas"]))
        print(f"marcadores [a confirmar]: {comp['marcadores_a_confirmar']}")
        print("Obs.: trocar 'deve' por imperativo reduz a contagem de obrigação sem mudar a regra. "
              "Valor novo sem fonte é erro; valor que sumiu precisa de motivo.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("final", help="arquivo com o texto final ('-' para stdin)")
    ap.add_argument("--original", help="arquivo com o texto original, para comparar fidelidade")
    ap.add_argument("--json", action="store_true", help="saída em JSON")
    args = ap.parse_args()
    final = unicodedata.normalize("NFC", ler(args.final))
    achados = verificar(final)
    comp = comparar(unicodedata.normalize("NFC", ler(args.original)), final) if args.original else None
    if args.json:
        print(json.dumps({"achados": achados, "fidelidade": comp}, ensure_ascii=False, indent=2))
    else:
        imprimir(achados, comp)


if __name__ == "__main__":
    main()
