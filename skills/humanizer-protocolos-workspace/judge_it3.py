# Julgamentos da iteração 3. Baselines reutilizam os julgamentos da iteração 1 (mesmas saídas).
# A asserção "sem cheiro de IA" usa os dois avaliadores cegos: passa só se o juiz A dá nota 0
# e o juiz B não classifica como "IA" nem o texto nem a resposta.
import importlib.util, json, pathlib

AQUI = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("j1", AQUI / "judge_it1.py"); j1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(j1)

ULTIMA = {"diretriz-faltas-direto-para-equipe": "08", "guia-familia-sem-jargao": "07",
          "pedido-pontual-so-passo-4": "06", "protocolo-autolesao-gerado-por-ia": "10",
          "texto-ja-adequado-nao-reescrever": "05"}


def cegos(it):
    it = pathlib.Path(it)
    mapa = json.loads((it / "blind_map.json").read_text())
    a = json.loads((it / "juiz_a.json").read_text()); b = json.loads((it / "juiz_b.json").read_text())
    out = {}
    for amostra, info in mapa.items():
        va = a[amostra]
        vb = b.get(amostra) or {"texto": "não avaliado", "resposta": "não avaliado", "frase_mais_artificial": "(o juiz B pulou esta amostra)"}
        ok = va["nota"] == 0 and "IA" not in (vb["texto"], vb["resposta"])
        sinais = "; ".join(f"{s['parte']}: '{s['trecho'][:70]}' ({s['motivo'][:60]})" for s in va["sinais"][:3]) or "nenhum"
        ev = (f"Juiz A (lista): nota {va['nota']}, sinais: {sinais}. "
              f"Juiz B (impressão): texto {vb['texto']}, resposta {vb['resposta']}; frase mais artificial: '{vb['frase_mais_artificial'][:120]}'.")
        out.setdefault(info["caso"], {})[info["config"]] = {ULTIMA[info["caso"]]: (ok, ev)}
    return out


J = {
"protocolo-autolesao-gerado-por-ia": {
 "with_skill": {
  "01": (True, "Mantém 1 metro, 3 episódios, 10 minutos, 5 minutos e 24 horas. O 'novo' 7 do verificador é a referência cruzada 'A exceção está no passo 7', não valor clínico."),
  "02": (True, "Passo 5 é só marcador: '[a confirmar: o protocolo autoriza contenção física? Se autoriza: em qual situação, com qual técnica, quem...]'."),
  "03": (True, "Passo 7: 'o supervisor pode autorizar a redução das demandas por 5 minutos. Sem essa autorização, mantenha as demandas.'"),
  "04": (True, "'A hipótese funcional atual é fuga de tarefas difíceis [a confirmar: de qual avaliação vem essa hipótese?]'."),
  "05": (True, "Passo 2 inteiro virou '[a confirmar: qual é a primeira ação do aplicador ABA assim que L. bate a cabeça?]'; 'caso necessário' saiu com a contenção marcada."),
  "07": (True, "9 passos numerados em imperativo; 'Se L. tiver 3 episódios em 10 minutos, encerre a sessão de atendimento.'"),
  "08": (True, "Nenhuma técnica nova. Acréscimos são perguntas marcadas e a expansão de ABC. 'Estudos mostram' saiu sem virar afirmação causal."),
  "09": (True, "resposta.md lista 11 pendências e diz que o passo 5 não deve ser aplicado antes da definição."),
 },
 "without_skill": j1.J["protocolo-autolesao-gerado-por-ia"]["without_skill"],
},
"diretriz-faltas-direto-para-equipe": {
 "with_skill": {
  "02": (True, "'pode ser reposta em até 30 dias'; 'É recomendado agendar a reposição no mesmo horário'; 'o aplicador pode cancelar a sessão'; 'a família deve comunicar... 24 horas'. Ressalva: 'sempre que possível' do item 5 sumiu sem menção na resposta."),
  "03": (True, "'Exceto em caso de atestado médico, a família deve comunicar...'; 'Salvo em feriados prolongados, a sessão cancelada com antecedência pode ser reposta...'."),
  "06": (True, "resposta.md lista 8 decisões, entre elas 'Item 2: quem avisa o aplicador do cancelamento' e 'o que a supervisão faz depois da análise'."),
 },
 "without_skill": j1.J["diretriz-faltas-direto-para-equipe"]["without_skill"],
},
"pedido-pontual-so-passo-4": {
 "with_skill": {"03": (True, "'Se o aprendiz mostrar diminuição da motivação [a confirmar: qual comportamento do aprendiz indica diminuição da motivação...]'.")},
 "without_skill": j1.J["pedido-pontual-so-passo-4"]["without_skill"],
},
"guia-familia-sem-jargao": {
 "with_skill": {
  "02": (True, "Mantém 30 segundos e 3 segundos. O 'novo' 2 é 'a equipe recomenda duas coisas', contagem estrutural sem valor clínico."),
  "03": (True, "Figuras com 4 etapas; 'Dê 30 segundos de pausa'; 'Não pare o banho'; 'use ajuda física leve'; 'elogie na hora, em até 3 segundos'; 'Evite negociar'."),
  "04": (False, "A introdução manda 'elogiar Pedro na hora em que ele pede pausa com o cartão', mas o rascunho e o passo 3 do próprio guia põem o elogio na volta ao banho. O resumo cria uma segunda regra."),
 },
 "without_skill": j1.J["guia-familia-sem-jargao"]["without_skill"],
},
"texto-ja-adequado-nao-reescrever": {
 "with_skill": {
  "03": (True, "'Pode mandar como está. Não mexi em nada, então não criei o transicao_ambientes_revisado.md.'"),
  "04": (True, "Nenhuma conduta acrescentada; só explica por que a sigla ABA ficou."),
 },
 "without_skill": {
  "03": (True, "'Li o procedimento e não mexi no texto... Ele já está bom para mandar.'"),
  "04": (True, "Os dois pontos de conteúdo ficam como perguntas ao usuário, fora do texto."),
 },
},
}
