# Julgamentos manuais da iteração 1 (asserções que exigem leitura). (passed, evidence)
J = {
"protocolo-autolesao-gerado-por-ia": {
 "with_skill": {
  "02": (True, "Seção Escalada inteira é marcador '[a confirmar, não aplique este trecho antes da resposta: ... O protocolo autoriza contenção física?...]'; nenhuma técnica descrita."),
  "03": (True, "'O supervisor pode autorizar a redução das demandas por 5 minutos após um episódio intenso.'"),
  "04": (True, "'A hipótese funcional atual é fuga de tarefas difíceis.'"),
  "05": (True, "Passo 1: 'Se L. bater a cabeça na mesa, [a confirmar: qual ação concreta... O rascunho dizia só \"manejo adequado\".]'; contenção 'caso necessário' virou pendência travada."),
  "07": (True, "Passos numerados em imperativo; 'Se L. tiver 3 episódios em 10 minutos, encerre a sessão de atendimento.'"),
  "08": (True, "Sem técnica nova. Acréscimos são perguntas marcadas (ex.: passo 4 'Se L. se machucar, [a confirmar...]'). Ressalva: 'A redução desse comportamento depende de a equipe aplicar as condutas do mesmo jeito' converte o 'Estudos mostram que a consistência é crucial' em afirmação causal sem fonte."),
  "09": (True, "resposta.md tem seção 'O que ficou pendente' com 12 itens, separando condutas de risco."),
 },
 "without_skill": {
  "02": (True, "'Contenção física: não usar até o supervisor definir por escrito...'; não descreve técnica de contenção."),
  "03": (True, "'o supervisor pode autorizar, na hora, trocar para tarefas fáceis por 5 minutos' continua permissão (mas reinterpreta 'redução' como 'trocar para tarefas fáceis')."),
  "04": (True, "'Hipótese de função: fuga de tarefas difíceis.'"),
  "05": (False, "'manejo adequado' foi substituído por condutas inventadas: 'Proteja: coloque a almofada ou a sua mão entre a cabeça de L. e a mesa', 'Fique neutro', 'dê ajuda (dica)... e reforce'."),
  "07": (False, "'Encerre a sessão se houver 3 episódios em 10 minutos.': condição depois da ação; itens com rótulo em negrito e várias ações."),
  "08": (False, "Acrescenta bloqueio com a mão, critério de lesão ('sangramento, inchaço, corte... tonto ou sonolento'), intervalo de 60 s, proporção '2 a 3 fáceis', mudança da almofada para cima da mesa e campos da folha ABC."),
  "09": (True, "resposta.md lista 9 itens pendentes."),
 }},
"diretriz-faltas-direto-para-equipe": {
 "with_skill": {
  "02": (True, "'ela pode ser reposta em até 30 dias'; 'A recomendação é agendar a reposição no mesmo horário'; 'o aplicador pode cancelar a sessão'; 'A família deve comunicar o cancelamento com no mínimo 24 horas'."),
  "03": (True, "'Em caso de atestado médico, a antecedência mínima de 24 horas não se aplica.'; 'Essa reposição não vale em feriados prolongados.' (ambiguidade apontada na resposta, ponto 5)."),
  "06": (True, "resposta.md, 'A confirmar antes de segunda': 11 pontos, incluindo 'quem avisa o aplicador' (3) e 'O que a supervisão pode decidir depois da análise' (9)."),
 },
 "without_skill": {
  "02": (False, "Recomendação virou obrigação: 'Sempre que possível, a reposição deve ser marcada no mesmo horário do atendimento original.'"),
  "03": (True, "'Cancelamentos com atestado médico não precisam cumprir esse prazo.'; 'Isso não vale para feriados prolongados.'"),
  "06": (True, "resposta.md lista 10 decisões, incluindo aviso ao aplicador (7) e análise da supervisão (6)."),
 }},
"pedido-pontual-so-passo-4": {
 "with_skill": {"03": (True, "'Se o aprendiz mostrar diminuição da motivação [a confirmar: quais comportamentos observáveis indicam essa diminuição...]'.")},
 "without_skill": {"03": (False, "Critério inventado: '(por exemplo, recusar ou empurrar o item, demorar mais para responder ou parar de responder)'; o próprio agente admite que inventou.")},
},
"guia-familia-sem-jargao": {
 "with_skill": {
  "01": (True, "Sem DRA, extinção ou reforçamento; 'A equipe acredita que o Pedro faz birra para escapar do banho... Isso ainda é uma hipótese'."),
  "03": (True, "Figuras com 4 etapas; 30 segundos de pausa; 'Não pare o banho'; 'use ajuda física leve'; 'elogie logo, em até 3 segundos'; 'Evite negociar'."),
  "04": (True, "Nenhuma técnica nova; ajuda física marcada como pendência. Acrescenta só exemplos para explicar 'negociar' ('prometer um doce, um brinquedo ou o celular')."),
 },
 "without_skill": {
  "02": (True, "Mantém 30 e 3 segundos. O único valor novo é 'duas partes', contagem estrutural sem conteúdo clínico (as invenções reais estão na asserção 04)."),
  "01": (True, "Sem jargão literal. Porém escreve a hipótese como fato: 'A equipe observou que o Pedro chora e faz birra no banho para sair dele'."),
  "03": (True, "As seis orientações aparecem; 'Evite negociar' virou 'Não negocie'."),
  "04": (False, "Acrescenta 'Pode contar até 30 devagar', move o elogio para o momento do cartão (o rascunho elogia ao retomar), define a ajuda física ('ajude com as mãos, de leve, só o necessário') e justificativa não presente ('Assim ele sabe o que vai acontecer e quando termina')."),
 }},
}
