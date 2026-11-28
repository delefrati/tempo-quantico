# Estudo 06 — Causa e efeito podem não ser fundamentais?

Versão em linguagem simples. A versão técnica, com fórmulas e métodos, está em estudo_06_tecnico.md.

28 de novembro de 2026.

## 1. A pergunta

Esta é a versão forte da sua hipótese: a de que causa e efeito não fazem parte do alicerce do universo e surgem de algo mais profundo.

Antes de responder, é preciso separar duas coisas que a expressão "causa e efeito" mistura:

- **A direção:** por que a causa vem antes do efeito, e não o contrário.
- **A ordem:** qual acontecimento vem antes de qual, e portanto quem pode influenciar quem.

A física trata as duas de modo muito diferente.

## 2. Resposta curta

- **A direção tem uma explicação candidata que não exige nada novo.** Ela viria da mesma "ponta em branco" que explica a memória (Estudo 05). Uma segunda explicação diz que isso não basta, e que a direção vem da exigência de nunca haver contradições (seção 4.5).
- **A ordem pode, na matemática da física quântica, ficar indefinida, sem gerar contradições.** Um caso desses, o interruptor quântico, já foi montado em laboratório, mas os físicos discutem o que ele de fato demonstra. Os casos que dariam uma prova incontestável ninguém sabe se existem na natureza.
- **Ninguém mostrou a ordem causal surgindo do nada.** O que existe são indícios de que a ordem definida apareça quando há registros, e também teorias em que a ordem causal é, ao contrário, o ingrediente mais básico de todos.

## 3. A ideia: uma ordem em superposição

Imagine duas operações, A e B, a aplicar num objeto. Uma moeda decide a ordem: cara, primeiro A e depois B; coroa, primeiro B e depois A. Até aqui a ordem é desconhecida, mas é uma ou outra.

Agora troque a moeda por um objeto quântico, que pode estar em superposição de cara e coroa. A ordem das operações fica também em superposição: não é "A depois B" nem "B depois A", e também não é um sorteio entre as duas. Esse arranjo se chama **interruptor quântico** e foi proposto por Giulio Chiribella e colegas.

## 4. O que os cálculos mostraram

Cada resultado foi obtido por dois caminhos diferentes, que coincidiram. O código está em calculos_estudo_06.py.

### 4.1 As duas ordens interferem entre si

Simulei o interruptor quântico e, no fim, medi o objeto que controla a ordem.

![Interruptor quântico](fig1_interruptor_quantico.png)

- **Pontos azuis, ordem em superposição:** o resultado da medição depende de como as duas operações se relacionam. Se elas comutam (dá no mesmo aplicar numa ordem ou na outra), o resultado é sempre "+". Se anticomutam (trocar a ordem inverte o sinal do resultado), nunca é "+".
- **Linha laranja, ordem sorteada:** com a mesma medição, mas com a ordem apenas sorteada, o resultado é 50% em todos os casos. Não há sinal nenhum.

A diferença entre as duas curvas é a interferência entre as duas ordens. Ela só existe se as duas ordens estiverem presentes ao mesmo tempo.

Isso serve para uma tarefa: descobrir se duas operações comutam ou anticomutam, usando cada uma só uma vez. Na simulação, o interruptor acertou 2.000 de 2.000 pares sorteados. O que diz a literatura:

- Com as operações numa ordem fixa, não se consegue acertar sempre. No experimento de 2015 descrito abaixo, os autores calculam um teto de 92,9% para qualquer arranjo de ordem fixa.
- Lorenzo Procopio e colegas montaram o interruptor com fótons em 2015 e chegaram a 97,6% de acerto, acima desse teto.
- Dois experimentos posteriores, de 2017 e de 2018, usaram outro tipo de teste e concluíram que o arranjo não tem ordem definida, com margem estatística grande.

### 4.2 Um jogo que a ordem definida não vence, e sem contradições

Em 2012, Ognyan Oreshkov, Fabio Costa e Časlav Brukner fizeram uma pergunta mais geral: quais são todas as maneiras de ligar dois laboratórios sem supor uma ordem entre eles, exigindo apenas que dentro de cada laboratório a física quântica funcione normalmente?

Eles inventaram um jogo para dois participantes, Alice e Bob. Em cada rodada, um sorteio decide se Alice deve adivinhar um bit de Bob ou se Bob deve adivinhar um bit de Alice.

![Jogo causal](fig2_jogo_causal.png)

- **Com ordem definida, o teto é 75%.** Se Alice age antes, ela não tem como saber o bit de Bob, e vice-versa. Conferi contando todas as 8.192 estratégias possíveis de um tipo simples: nenhuma passa de 75%. Os autores provam o mesmo teto em geral.
- **Um processo sem ordem definida chega a 85,4%.** É um objeto matemático que os autores construíram. Refiz a conta e obtive o mesmo número.

O ponto que mais interessa à sua hipótese é o que torna esses processos aceitáveis: eles nunca geram contradição.

- No processo dos autores, a soma das probabilidades de todos os resultados dá exatamente 100%, quaisquer que sejam as ações de Alice e Bob. Testei com 500 pares de ações sorteadas.
- Num laço causal fechado, em que a saída de Alice vai para Bob e a de Bob volta para Alice, a conta não fecha. Quando um deles inverte o bit, a soma dá 0%: nenhuma história é possível. É o paradoxo do avô. Em outros casos dá mais de 100%.

Os processos válidos são, por definição, todas as maneiras de ligar os laboratórios que nunca caem nesse problema. A falta de ordem definida é permitida, e a contradição não. É a sua ideia de "consistência", escrita em forma matemática.

### 4.3 Com registro, a ordem volta a ser definida

Acrescentei ao interruptor um ambiente que "anota" qual das duas ordens ocorreu.

![Registro da ordem](fig3_registro_da_ordem.png)

Quanto mais o ambiente registra a ordem, menor a vantagem do interruptor. Sem registro, ele acerta 100% das vezes. Com registro perfeito, cai para 50%, o mesmo que se a ordem tivesse sido sorteada.

É a terceira vez que os registros aparecem como aquilo que torna as coisas definidas: primeiro as histórias (Estudo 04), depois o passado (Estudos 03 e 05), agora a ordem dos acontecimentos.

Oreshkov, Costa e Brukner chegam a algo parecido por outro caminho. Eles mostram que, no limite em que tudo se comporta de modo clássico, a ordem definida sempre aparece. E sugerem que a ordem causal que observamos talvez não seja fundamental, e sim surja de algo mais profundo na passagem do quântico para o clássico.

### 4.4 A direção de causa e efeito acompanha a ponta em branco

Voltei ao universo de brinquedo do Estudo 05 (um mundo que muda ao acaso, um caderno e uma lei igual nos dois sentidos) e fiz uma intervenção: no passo 4, inverti o estado do mundo à força.

![Direção da influência](fig4_direcao_da_influencia.png)

- **Caderno em branco no começo:** a intervenção muda tudo o que vem depois e nada do que veio antes.
- **Caderno em branco no fim:** muda tudo o que veio antes e nada do que vem depois.

Nos dois casos, os efeitos ficam do lado oposto ao da ponta em branco, que é também o lado de que não há lembranças. Para quem vive em qualquer dos dois universos, a regra é a mesma: as ações afetam o futuro e nunca o passado.

Jenann Ismael defende essa explicação: a direção de causa e efeito vem do desnível entre ordem e desordem. Ela nota que isso só aparece quando se olha o mundo em escala grande. Emily Adlam discorda de que seja só isso, e a posição dela está na seção seguinte.

### 4.5 O argumento de Adlam: nunca se influencia o lado de onde vêm as lembranças

Li o artigo de Emily Adlam inteiro, na versão publicada. O argumento dela é este:

- **A explicação pela desordem é estatística, e isso é um problema.** Se não podemos mudar o passado só porque a desordem cresce, a proibição vale "na média". Com manipulação fina o bastante, deveria dar para influenciar o passado ao menos um pouco. Nenhum experimento mostrou isso até hoje.
- **Influenciar o passado permitiria montar um laço contraditório.** Se existisse um caminho de influência para trás, bastaria ligá-lo a um caminho comum para a frente e inverter o sinal no meio. Uma mesma grandeza teria dois valores diferentes no mesmo lugar e instante.
- **Uma contradição não pode ser só improvável. Tem de ser impossível.** Logo, a proibição não pode ser estatística.
- **Um agente é um processo que recebe lembranças e produz ações.** O lado de onde vêm as lembranças é o que ele chama de passado. Para que nenhum laço se feche, as ações dele só podem alimentar processos orientados no mesmo sentido. Por isso ele só afeta o que, para ele, é futuro.
- **Vista de fora, não há direção privilegiada.** Um agente orientado ao contrário teria a assimetria ao contrário. É a conclusão do parêntese do Estudo 05 (seção 4.1), com um acréscimo: além de não perceber nada invertido, esse agente também só conseguiria agir sobre o próprio futuro.

Testei o argumento no universo de brinquedo. No passo 4, um agente lê no caderno como o mundo estava no passo 3 e segue uma regra para agir.

![O laço de Adlam](fig5_laco_de_adlam.png)

- **Agindo sobre o passo 5, depois da decisão (barras cinza):** qualquer que seja a regra, existe exatamente uma história. Nunca há problema.
- **Agindo sobre o passo 3, o próprio fato que ele leu (barras azuis):** com a regra "fazer o contrário do que li", nenhuma história é possível. Com a regra "copiar o que li", duas histórias servem, e a regra não decide entre elas.

Como o agente é livre para escolher a regra, um mundo que oferecesse esse caminho para trás admitiria contradições. A conclusão de Adlam é que caminhos assim não existem.

O que ela supõe e o que ela admite:

- **Supõe um universo-bloco** em que cada grandeza tem um único valor em cada ponto. Ela exclui expressamente mundos que se ramificam. O artigo não justifica essa exclusão: é uma premissa de partida.
- **Supõe que os agentes são livres** para combinar como quiserem os processos disponíveis.
- **Admite que a desordem crescente provavelmente explica por que existem seres com memória.** O que ela nega é que seja a desordem que os impede de agir sobre o passado.
- **Diz que a base final do argumento é empírica:** é assim que os processos conhecidos se comportam.

Ela também distingue três maneiras de um universo evitar contradições:

1. As leis simplesmente não oferecem processos capazes de fechar um laço contraditório.
2. As leis permitiriam o laço, mas o universo arranja coincidências, ou interfere nas escolhas, para que a contradição nunca se complete.
3. A contradição "acontece", mas o universo se ramifica, e os valores em conflito ficam em ramos diferentes.

Adlam defende a primeira e diz que é a que o nosso mundo parece seguir. A sua ideia original, de histórias contraditórias sendo eliminadas, parece-se mais com a segunda e com a terceira. A segunda é o que o Estudo 04 examinou como "condição final imposta por lei", e lá o preço eram desvios da física comum. Essa correspondência é leitura minha.

As seções 4.4 e 4.5 não se excluem. No universo de brinquedo, a ponta em branco decide de que lado ficam as lembranças, e a exigência de consistência proíbe agir sobre esse lado.

## 5. O que os experimentos mostram, e o que não mostram

A situação é esta:

- **O que foi feito em laboratório não vence o jogo.** O interruptor quântico não tem ordem definida segundo a matemática, mas foi demonstrado que ele não consegue passar dos 75% no jogo da seção 4.2. Um trabalho de 2021 estendeu isso a todos os arranjos conhecidos que se sabe construir.
- **O que vence o jogo não se sabe construir.** Não se conhece nenhuma realização física de um processo que passe dos 75%. Um critério proposto em 2017 para separar processos físicos de artefatos matemáticos reprova o processo de 85,4%.
- **Os testes do interruptor dependem de confiar nos aparelhos.** Eles supõem que os dispositivos fazem o que se diz que fazem. Em 2023 foi proposto um teste que dispensa essa confiança, mas ele exige um terceiro observador distante e outras suposições.
- **Há quem diga que os experimentos não mostram ordem indefinida no espaço e no tempo.** Para Paunković e Vojinović, nos experimentos atuais cada acontecimento ocorre num lugar e num instante bem definidos, e uma ordem realmente indefinida só existiria com campos gravitacionais em superposição. Oreshkov responde que há um sentido preciso em que esses processos existem dentro da física quântica conhecida. A discussão continua.
- **A fronteira é a gravidade.** Na relatividade, a ordem dos acontecimentos depende de como a matéria está distribuída. Um experimento mental de 2019 mostra que, se um corpo de grande massa estivesse em superposição de dois lugares, a ordem de dois acontecimentos ficaria indefinida. Nada disso foi testado.

## 6. A ordem causal surgindo de algo mais profundo?

A literatura que conferi tem posições opostas:

- **A ordem surgiria na passagem do quântico para o clássico.** É a sugestão de Oreshkov, Costa e Brukner, já citada. É a posição mais próxima da versão forte da sua hipótese.
- **A ordem seria o ingrediente mais fundamental de todos.** Na teoria dos conjuntos causais, proposta em 1987, o espaço e o tempo são, na menor escala, um conjunto de pontos ligados apenas por relações de "antes e depois". Aqui é o espaço-tempo que surge da ordem causal. É o contrário da sua hipótese.
- **O espaço-tempo surgiria do emaranhamento.** Mark Van Raamsdonk argumenta que regiões do espaço-tempo se mantêm ligadas por causa do emaranhamento entre elas. É uma ideia influente, apresentada por ele como ensaio.
- **Seria preciso uma estrutura nova.** Lucien Hardy propôs um arcabouço para teorias em que a estrutura causal não é fixa, como passo para unir a física quântica e a gravidade.
- **A ordem definida sobreviveria num limite.** Adlam sugere procurar uma teoria da gravidade quântica que admita todos os processos livres de contradição, com ou sem ordem definida, e depois mostrar que só os de ordem definida sobrevivem no regime que conhecemos. É a formulação mais concreta que encontrei da versão forte da sua hipótese. Ela acrescenta que, num regime assim, talvez fosse possível "acessar" o passado, isto é, fazer observações incompatíveis com uma ordem única, mas nunca "mudá-lo".

Todos os arcabouços com ordem indefinida que encontrei mantêm uma ordem dentro de cada laboratório: primeiro o sistema entra, depois sai. O que eles dispensam é a ordem global, entre laboratórios. Nenhum faz a ordem surgir do zero.

## 7. Estabelecido, interpretação, em aberto

**Estabelecido**
- A matemática da física quântica admite processos sem ordem causal definida que nunca geram contradições.
- O interruptor quântico foi realizado em laboratório e dá uma vantagem mensurável sobre arranjos de ordem fixa.
- O interruptor não vence o jogo que dispensaria confiar nos aparelhos.

**Interpretação**
- Que os experimentos com o interruptor mostrem ordem causal realmente indefinida, e não uma simulação dela.
- Que a direção de causa e efeito venha só do desnível entre ordem e desordem.

**Em aberto**
- Se existe na natureza algum processo que vença o jogo.
- Se a gravidade torna a ordem dos acontecimentos indefinida.
- Se a ordem causal surge de algo mais profundo ou é ela mesma o ingrediente básico.

## 8. O que isso muda na sua hipótese

1. **A versão forte é uma pergunta de pesquisa legítima.** O artigo de 2012 abre perguntando de onde vem a ordem causal e se ela é uma propriedade necessária da natureza. É a sua pergunta.
2. **O que a literatura dispensa é a ordem global, não toda a ordem.** Dentro de cada laboratório, a ordem continua pressuposta. A versão forte, tal como você a formulou, vai além do que existe.
3. **A sua "consistência" tem um correspondente exato.** Os processos válidos são precisamente as ligações sem ordem definida que nunca geram contradição.
4. **O artigo de Adlam é o texto mais próximo da sua hipótese que encontrei.** Lido por inteiro, ele defende três coisas que estão na hipótese: um universo que existe por inteiro e fora do tempo, feito de processos ligados entre si; a ausência de contradições como princípio básico; e a direção de causa e efeito como algo que depende de como o observador está orientado. As diferenças são estas:
   - **Ramificação.** Ela exclui mundos que se ramificam. É uma premissa que o artigo não justifica, e o argumento depende dela: se os valores em conflito puderem ficar em ramos diferentes, não há contradição a evitar. O artigo não mostra que a ramificação está errada. Mostra o que se segue quando há uma única história. A razão que ela dá em outros textos para recusar os muitos mundos está no Estudo 07 (seção 8, item 9). O alcance disso para a sua hipótese depende do sentido de "múltiplas histórias":
     - **Histórias como possibilidades na conta, das quais uma é a real.** A premissa dela vale, e o argumento se aplica. É o caso da versão mínima, que não afirma que toda história exista de verdade.
     - **Histórias que existem todas de verdade, como ramos.** O argumento não se aplica, e a impossibilidade de agir sobre o passado precisaria de outra explicação. É o tema do Estudo 07.
   - **Como a consistência atua.** Para ela, a consistência não elimina histórias. As leis é que nunca oferecem o que geraria a contradição.
   - **A ordem.** Nos regimes que conhecemos, a ordem dos acontecimentos não surge do nada: ela é a forma que a consistência assume. Só na gravidade quântica ela admite que a ordem possa ficar indefinida.
5. **A "influência do futuro" tem duas versões, e só uma sobrevive.** Adlam separa a versão "dinâmica", com um estado que evolui do futuro para o passado, da versão "de uma vez só", em que as leis se aplicam à história inteira e passado e futuro se condicionam mutuamente. Para ela, a primeira leva a paradoxos e a segunda não. A sua hipótese é do segundo tipo.
6. **Os registros voltaram a aparecer, duas vezes.** A ordem fica definida quando deixa registro (seção 4.3). E, para Adlam, são as lembranças do agente que definem a direção dele. Isso me fez rever uma avaliação do Estudo 05, que tinha dado por encerrada a pergunta sobre o papel dos registros na direção causal.
7. **Não há evidência de ordem indefinida na natureza, fora de arranjos de laboratório cuja interpretação se discute.** O teste decisivo depende da gravidade em regime quântico, que está fora de alcance.
8. **A direção tem duas explicações candidatas, que podem ser complementares.** A ponta em branco (Estudo 05) explicaria por que existem seres com memória e de que lado ficam as lembranças. A exigência de consistência explicaria por que agir sobre esse lado é impossível, e não só improvável.

## 9. Fontes

Conferidas em 27 e 28/11/2026 em bases bibliográficas e páginas de editoras. A versão técnica indica o que foi lido de cada uma.

- Oreshkov, O., Costa, F. e Brukner, Č. "Quantum correlations with no causal order". Nature Communications 3, 1092 (2012). https://arxiv.org/abs/1105.4464
- Chiribella, G. e outros. "Quantum computations without definite causal structure". Physical Review A 88, 022318 (2013). https://arxiv.org/abs/0912.0195
- Procopio, L. M. e outros. "Experimental superposition of orders of quantum gates". Nature Communications 6, 7913 (2015). https://arxiv.org/abs/1412.4006
- Rubino, G. e outros. "Experimental verification of an indefinite causal order". Science Advances 3, e1602589 (2017). https://arxiv.org/abs/1608.01683
- Goswami, K. e outros. "Indefinite Causal Order in a Quantum Switch". Physical Review Letters 121, 090503 (2018). https://arxiv.org/abs/1803.04302
- Araújo, M. e outros. "Witnessing causal nonseparability". New Journal of Physics 17, 102001 (2015). https://arxiv.org/abs/1506.03776
- Araújo, M. e outros. "A purification postulate for quantum mechanics with indefinite causal order". Quantum 1, 10 (2017). https://arxiv.org/abs/1611.08535
- Wechs, J. e outros. "Quantum Circuits with Classical Versus Quantum Control of Causal Order". PRX Quantum 2, 030335 (2021). https://arxiv.org/abs/2101.08796
- van der Lugt, T., Barrett, J. e Chiribella, G. "Device-independent certification of indefinite causal order in the quantum switch". Nature Communications 14, 5811 (2023). https://arxiv.org/abs/2208.00719
- Oreshkov, O. "Time-delocalized quantum subsystems and operations". Quantum 3, 206 (2019). https://arxiv.org/abs/1801.07594
- Paunković, N. e Vojinović, M. "Causal orders, quantum circuits and spacetime". Quantum 4, 275 (2020). https://arxiv.org/abs/1905.09682
- Zych, M. e outros. "Bell's theorem for temporal order". Nature Communications 10, 3772 (2019). https://arxiv.org/abs/1708.00248
- Bombelli, L. e outros. "Space-time as a causal set". Physical Review Letters 59, 521 (1987). https://doi.org/10.1103/PhysRevLett.59.521
- Van Raamsdonk, M. "Building up spacetime with quantum entanglement". General Relativity and Gravitation 42, 2323 (2010). https://arxiv.org/abs/1005.3035
- Hardy, L. "Towards quantum gravity: a framework for probabilistic theories with non-fixed causal structure". Journal of Physics A 40, 3081 (2007). https://arxiv.org/abs/gr-qc/0608043
- Ismael, J. "Reflections on the asymmetry of causation". Interface Focus 13, 20220081 (2023). https://doi.org/10.1098/rsfs.2022.0081
- Adlam, E. "The Temporal Asymmetry of Influence Is Not Statistical". Philosophy of Science 90, 855 (2023). https://doi.org/10.1017/psa.2023.55. Acesso aberto. Lido na íntegra.
- Para leitura sem matemática, em inglês: Wolchover, N. "Quantum Mischief Rewrites the Laws of Cause and Effect". Quanta Magazine, 11 de março de 2021. https://www.quantamagazine.org/quantum-mischief-rewrites-the-laws-of-cause-and-effect-20210311/. Não encontrei tradução para o português.

## 10. Quanto confiar

- **Cálculos:** cada um foi feito por dois caminhos diferentes, que coincidiram. Isso pega erro de programação, mas não erro na montagem do modelo: os dois caminhos partem do mesmo modelo, e fui eu que fiz ambos. Nenhuma pessoa da área revisou.
- **Seções 4.1 e 4.2:** reproduzem resultados publicados. São as partes mais seguras. O teto de 92,9% para ordem fixa é dos autores do experimento e vale para o conjunto de operações que eles usaram; não o recalculei.
- **Seção 4.3:** a montagem com o ambiente é minha. A ligação com a sugestão dos autores de 2012 é uma leitura minha.
- **Seção 4.4:** o universo de brinquedo ilustra uma das duas posições do debate e não o resolve.
- **Seção 4.5:** li o artigo de Adlam inteiro. É um artigo de filosofia da física: apresenta um argumento, não uma demonstração, e a própria autora diz que a base final é empírica. O teste no universo de brinquedo é meu e só ilustra o argumento.
- **Seções 5 e 6:** resumem a literatura a partir dos resumos e, em oito artigos, do texto completo consultado por busca automatizada. O de Adlam eu li diretamente. É um campo ativo e com discordâncias. São as partes em que mais vale ouvir um físico.
- **Seção 8, itens 4 e 5:** a comparação entre o artigo de Adlam e a sua hipótese é leitura minha, assim como a correspondência entre as três maneiras de evitar contradições e as suas ideias.
