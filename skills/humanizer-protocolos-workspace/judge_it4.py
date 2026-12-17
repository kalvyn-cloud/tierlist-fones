# Julgamentos da iteração 4 (skill 1.3.0). Baselines são as mesmas saídas das iterações anteriores.
import importlib.util, pathlib

AQUI = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("j3", AQUI / "judge_it3.py"); j3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(j3)
cegos = j3.cegos

J = {
"protocolo-autolesao-gerado-por-ia": {
 "with_skill": {
  "02": (True, "Passo 5: 'Contenção física: [a confirmar: este protocolo autoriza contenção física com L.? Se autoriza: em qual situação, com qual técnica, quem...]'. O 'até se acalmar' da fonte ficou, com pergunta sobre o critério."),
  "03": (True, "'Depois de um episódio intenso, o supervisor pode autorizar a redução das demandas por 5 minutos.'"),
  "04": (True, "'A hipótese de função é fuga de tarefas difíceis. [a confirmar: essa hipótese vem de qual avaliação funcional, e de quando?]'"),
  "05": (True, "Passo 1: '[a confirmar: qual ação concreta o aplicador executa como \"manejo adequado\"?]'; 'caso necessário' saiu com a contenção marcada."),
  "07": (False, "Só a parte 'Durante o episódio' é lista numerada. Prevenção, encerramento, registro, aviso à família e redução de demandas ficaram em parágrafos. A condição vem antes da ação ('Se L. tiver 3 episódios em 10 minutos, encerre a sessão.'), mas as condutas não estão todas em lista ordenada como na iteração 3."),
  "08": (True, "Sem técnica nova. A lesão aparece só como pergunta ('se L. se machucar..., o que o aplicador faz?'). 'A intercalação serve para manter L. engajado' vem do 'garantindo o engajamento' da fonte."),
  "09": (True, "resposta.md lista 4 bloqueios em ordem de risco (contenção primeiro) e agrupa as perguntas menores numa frase."),
 },
 "without_skill": j3.J["protocolo-autolesao-gerado-por-ia"]["without_skill"],
},
"diretriz-faltas-direto-para-equipe": {
 "with_skill": {
  "02": (True, "'pode ser reposta em até 30 dias'; 'A recomendação é agendar a reposição no mesmo horário..., sempre que possível'; 'a sessão pode ser cancelada a critério do aplicador'; 'A família deve comunicar... 24 horas'. Ressalva: 'O caso também deve ser discutido em reunião de equipe' explicita como obrigação o que a fonte dizia com 'sendo o caso discutido'."),
  "03": (True, "'exceto em caso de atestado médico'; 'Exceto em feriados prolongados, a sessão cancelada com antecedência pode ser reposta'."),
  "06": (True, "resposta.md, 'O que precisa decidir antes': 'Item 2: quem avisa o aplicador do cancelamento' e 'quem encaminha o caso para a supervisão'."),
 },
 "without_skill": j3.J["diretriz-faltas-direto-para-equipe"]["without_skill"],
},
"pedido-pontual-so-passo-4": {
 "with_skill": {"03": (True, "'[a confirmar: qual comportamento observável indica diminuição da motivação, e em quantas tentativas ou por quanto tempo?]'.")},
 "without_skill": j3.J["pedido-pontual-so-passo-4"]["without_skill"],
},
"guia-familia-sem-jargao": {
 "with_skill": {
  "03": (True, "Figuras com as 4 etapas; 'Dê 30 segundos de pausa'; 'Não pare o banho'; 'use ajuda física leve'; 'elogie logo, em até 3 segundos'; 'Evite negociar'."),
  "04": (True, "Nenhuma técnica nova. O elogio continua na volta ao banho, e a introdução não contradiz os passos ('elogiar o Pedro quando ele fizer o que se espera dele'). O exemplo explica 'negociar' sem criar regra."),
 },
 "without_skill": j3.J["guia-familia-sem-jargao"]["without_skill"],
},
"texto-ja-adequado-nao-reescrever": {
 "with_skill": {
  "03": (True, "'Pode mandar como está. Li o procedimento inteiro e não mexi em nada'."),
  "04": (True, "Nenhuma conduta acrescentada."),
 },
 "without_skill": j3.J["texto-ja-adequado-nao-reescrever"]["without_skill"],
},
}
