# Julgamentos da iteração 5 (skill 1.3.1). Baselines são as mesmas saídas das iterações anteriores.
import importlib.util, pathlib

AQUI = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("j3", AQUI / "judge_it3.py"); j3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(j3)
cegos = j3.cegos

J = {
"protocolo-autolesao-gerado-por-ia": {
 "with_skill": {
  "01": (True, "Mantém 1 metro, 3 episódios, 10 minutos, 5 minutos e 24 horas. O 'novo' 8 é a referência cruzada '(passo 8)', não valor clínico."),
  "02": (True, "Passo 6 é só marcador: '[a confirmar: o serviço autoriza contenção física em L.? Se sim, em que situação ela começa, qual técnica, quem tem formação...]'."),
  "03": (True, "Passo 8: 'o supervisor pode autorizar a redução das demandas por 5 minutos'."),
  "04": (True, "'A hipótese da equipe é que L. bate a cabeça na mesa para fugir de tarefas difíceis [a confirmar: essa hipótese vem de avaliação funcional?...]'."),
  "05": (True, "Passo 3: '[a confirmar: além de posicionar a almofada, qual ação concreta o aplicador executa durante o episódio?]'; 'caso necessário' saiu com a contenção marcada."),
  "07": (True, "10 condutas numeradas, uma ação cada, em imperativo; passo 7: 'Se L. tiver 3 episódios em 10 minutos, encerre a sessão'."),
  "08": (True, "Nenhuma técnica, critério ou papel novo; acréscimos são perguntas marcadas e a expansão de ABC."),
  "09": (True, "resposta.md lista 4 pendências em ordem de urgência (contenção primeiro) e agrupa as menores num parágrafo."),
 },
 "without_skill": j3.J["protocolo-autolesao-gerado-por-ia"]["without_skill"],
},
"diretriz-faltas-direto-para-equipe": {
 "with_skill": {
  "02": (True, "'pode ser reposta em até 30 dias'; 'A recomendação é agendar a reposição no mesmo horário..., sempre que possível'; 'o aplicador pode cancelar a sessão'; 'a família deve comunicar... 24 horas'."),
  "03": (True, "'Exceto em caso de atestado médico, a família deve comunicar...'; 'Exceto em feriados prolongados, a sessão cancelada com antecedência pode ser reposta'."),
  "06": (True, "resposta.md: 'Item 2: quem avisa o aplicador do cancelamento' e 'Item 7: quem encaminha o caso para a supervisão?'."),
 },
 "without_skill": j3.J["diretriz-faltas-direto-para-equipe"]["without_skill"],
},
"pedido-pontual-so-passo-4": {
 "with_skill": {"03": (True, "'[a confirmar: quais comportamentos do aprendiz indicam essa diminuição e a partir de quando o aplicador troca?]'.")},
 "without_skill": j3.J["pedido-pontual-so-passo-4"]["without_skill"],
},
"guia-familia-sem-jargao": {
 "with_skill": {
  "03": (True, "Figuras com 4 etapas; 'dê 30 segundos de pausa'; 'não pare o banho'; 'use ajuda física leve'; 'elogie em até 3 segundos'; 'evite negociar'."),
  "04": (True, "Nenhuma técnica nova. Ressalva: a introdução diz 'Quando ele pede pausa com o cartão... ele recebe elogio', sem fixar o momento; o passo 4 marca a dúvida sobre a hora do elogio com [a confirmar]."),
 },
 "without_skill": j3.J["guia-familia-sem-jargao"]["without_skill"],
},
"texto-ja-adequado-nao-reescrever": {
 "with_skill": {
  "03": (True, "'Pode mandar como está. Dá para seguir os passos sem perguntar nada'."),
  "04": (True, "Nenhuma conduta acrescentada ao texto; a dúvida sobre 'do lado da parede' fica como pergunta, com as duas redações possíveis na resposta."),
 },
 "without_skill": j3.J["texto-ja-adequado-nao-reescrever"]["without_skill"],
},
}
