# Regras do ASD-STE100 adaptadas ao português de protocolos

Leia este arquivo quando precisar justificar uma regra, decidir um caso de fronteira ou explicar a alguém de onde vem uma exigência.

## Status das fontes

- **ASD-STE100, Issue 9** (janeiro de 2025, 53 regras de escrita e dicionário de cerca de 900 palavras aprovadas, segundo a Wikipedia). O PDF oficial (asd-ste100.org) não pôde ser lido durante a criação desta skill. Os resumos abaixo vêm da tabela de regras da TechScribe (simplified-english.co.uk/rules-ste9.html), da Wikipedia e do Português Técnico Controlado. A numeração segue a TechScribe. Para conformidade formal em inglês, consulte a edição oficial.
- **Português Técnico Controlado (PTC)**, Kayque Rotondo, versão 1.3.0, licença MIT. Adaptação escrita para o português, não tradução. Regras PTC-1 a PTC-9.
- **Lei 15.263/2025**, art. 5º: técnicas de linguagem simples obrigatórias para a administração pública na comunicação com o cidadão. Aqui servem como referência de boa prática, não como obrigação legal para serviços privados.

O padrão foi feito para manutenção aeronáutica em inglês. Metade das regras depende do dicionário controlado e de particularidades do inglês; a outra metade descreve como escrever uma instrução que qualquer pessoa executa do mesmo jeito. Esta skill usa a segunda metade.

## Mapa de regras

| STE (Issue 9) | O que diz | Adaptação para protocolos em português |
|---|---|---|
| 1.1 a 1.4 | Use só palavras do dicionário aprovado, na classe e no sentido aprovados | **Não transfere literalmente.** Não há dicionário aprovado em português. O princípio vira: use a palavra mais comum que preserva o sentido técnico (Lei 15.263, art. 5º, IV) e mantenha um sentido por palavra no documento. |
| 1.5 a 1.10 | Nomes técnicos: use os da área, curtos, sem gíria regional | Use os termos do glossário do serviço e da área (ex.: reforçamento, sondagem, PIC). Para a família, explique na primeira ocorrência (Lei, art. 5º, V). |
| 1.11 | Não use nomes técnicos diferentes para a mesma coisa | **Regra central (R7).** Um termo por conceito, repetido. Ver padrão A7. |
| 1.12, 1.13 | Verbos técnicos; não use verbo como substantivo | Prefira o verbo à nominalização (C1). |
| 1.14 | Ortografia americana | Português brasileiro, Acordo Ortográfico de 1990, Volp (PTC-8; Lei, art. 5º, XI). |
| 2.1, 2.2 | Grupos nominais com no máximo três substantivos | Equivalente em português: cadeias de "de". No máximo duas preposições "de" encadeadas, contando termos lexicalizados como uma unidade (PTC-5; padrão C4). |
| 3.2 | Só infinitivo, imperativo, presente, passado e futuro simples, particípio como adjetivo | Em instruções, imperativo na forma "você" (Registre, Confira). Em descrições, presente do indicativo. Evite futuro do subjuntivo encadeado e locuções longas ("deverá estar sendo realizado"). |
| 3.4 | Sem construções verbais complexas com auxiliares | Evite "deve ser realizado", "vai estar fazendo", "poderá vir a". |
| 3.5 | Forma "-ing" só em nome técnico | Equivalente: gerúndio. Proibido como conector de ações ("..., garantindo"); aceito em perífrase durativa com sujeito ("O aprendiz está realizando a tarefa") (PTC-2; padrão B6). |
| 3.6 | Voz ativa; passiva só em descrição sem agente conhecido | **Regra central (R4).** Inclui o "-se" apassivador: "deve-se", "registra-se" em instrução viram imperativo ou papel nomeado. Não invente o agente (PTC-1; padrões A2 e C2). |
| 3.7 | Use verbo para descrever ação, não substantivo | **Regra central (R5).** Verbo-suporte + nominalização (C1). Lei, art. 5º, XIV. |
| 4.1 | Frases curtas e claras | Ver 5.1. Lei, art. 5º, II. |
| 4.2 | Não omita palavras para encurtar | Não corte artigo, preposição ou qualificador para atingir meta de palavras. |
| 4.3 | Lista vertical para texto complexo | Sequência de três ou mais ações ou critérios vira lista; numerada quando a ordem importa (Lei, art. 5º, IX). |
| 4.4 | Conectivos para ligar frases relacionadas | Use conectivos que expressam relação real (porque, por isso, depois, se). Corte conectivos de enchimento (além disso, ademais, vale destacar). |
| 4.5 | Artigo ou demonstrativo antes do substantivo | Mantenha os artigos do português; telegrafismo ("Verificar ficha, registrar dado") é defeito. |
| 5.1 | Frases curtas (máximo de 20 palavras em procedimentos; 25 em descrição, segundo fontes secundárias) | **Meta, não limite duro** em português. O PTC usa 25 e 30 porque o português gasta mais palavras. Esta skill mantém 20 e 25 como meta, alinhada à DTC, e permite exceder quando dividir separaria condição e ação ou repetiria um sujeito longo. |
| 5.2 | Uma instrução por frase, salvo ações simultâneas | **Regra central (R1).** Padrão A3. |
| 5.3 | Instrução no imperativo | **Regra central (R2).** Com vários responsáveis, use o papel como sujeito no presente: "O supervisor aprova". Não misture imperativo e infinitivo numa lista (C3). |
| 5.4 | Afirmação descritiva antes do comando, separada por vírgula | **Regra central (R3).** Condição primeiro: "Se X, faça Y." Padrão A4. |
| 5.5 | Notas só informam, não instruem | **Regra central (R10).** Padrão A8. |
| 6 (descritiva) | Um tópico por parágrafo; parágrafos curtos (até seis frases, segundo a Wikipedia) | Uma ideia por parágrafo (Lei, art. 5º, III). Fundamentação em prosa, não em comandos. |
| 7.1 | Palavra que indica o nível de risco (ex.: ADVERTÊNCIA, CUIDADO) | Use o rótulo do serviço, se houver. Não invente escala de risco. |
| 7.2 | Comece a instrução de segurança com comando ou condição clara | **Regra central (R11).** "Se o aprendiz bater a cabeça, interrompa a atividade." |
| 7.3 | Explique o risco ou o resultado possível | Diga o risco quando a fonte o dá. Não acrescente risco que a fonte não mencionou. |
| 8.1 | Pontuação padrão, sem ponto e vírgula | Em português, ponto e vírgula é aceito em listas de itens longos. Dentro de uma frase de instrução, prefira dividir em duas frases. |
| 8.2 a 8.7 | Hífen, parênteses e contagem de palavras | Parênteses curtos são aceitos. Contagem: palavras separadas por espaço; números e siglas contam como uma. |
| 9.1 | Mude a construção quando trocar palavra por palavra não basta | Reescreva a frase em torno da ação principal em vez de remendar termo a termo. |
| 9.4 | Estilo consistente na terminologia e na redação | Mesmo formato para datas (14h30; 12/12/2026 ou ISO, conforme o serviço), números (vírgula decimal) e unidades (10 min). |

## Regras desta skill sem equivalente direto no STE

- **Modalidade exata** (PTC-3): deve = obrigação; pode = permissão; recomendação marcada como tal. O STE controla isso pelo dicionário; em português precisa ser regra explícita porque "deve" também expressa probabilidade ("deve chover").
- **Ação observável e critério mensurável**: vem da análise do comportamento (dimensão tecnológica de Baer, Wolf e Risley, 1968) e da Lei 15.263, art. 5º, XVI (evitar palavras imprecisas).
- **Fato, hipótese e recomendação separados**: requisito clínico. Hipótese funcional não é causa demonstrada.
- **Lacuna marcada em vez de preenchida** (PTC, marcador `[a confirmar: ...]`): uma reescrita que preenche lacunas cria regra clínica sem autor.
- **Retórica de IA** (humanizer; PTC-9): padrões do grupo B do catálogo.

## Lei 15.263/2025, art. 5º, e onde cada técnica aparece

| Inciso | Técnica | Nesta skill |
|---|---|---|
| I, II | Ordem direta; frases curtas | R3, meta de palavras |
| III | Uma ideia por parágrafo | Nível descritivo |
| IV, V | Palavras comuns; explicar termo técnico | Leitor (Passo 0), nível familiar |
| VI | Evitar estrangeirismo que não é de uso corrente | Prefira o termo em português do glossário; mantenha termo consagrado na área |
| VII | Não usar termo pejorativo | Descreva o comportamento, não a pessoa ("o aprendiz bateu", não "o aprendiz agressivo") |
| VIII | Nome completo antes da sigla | C8 |
| IX | Listas, tabelas e recursos gráficos quando couber | R1, lista vertical |
| X | Informação mais importante primeiro | Finalidade curta, depois passos; condição antes da ação |
| XII | Voz ativa | R4 |
| XIII | Evitar frases intercaladas | C5 |
| XIV | Verbo no lugar de substantivo | R5, C1 |
| XV | Evitar redundância | C9, B4 |
| XVI | Evitar palavras imprecisas | A1, A6 |
| XVIII | Testar com o público-alvo | Passo 6 (leitura como destinatário). O teste real com a equipe continua recomendado. |
