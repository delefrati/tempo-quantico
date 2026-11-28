# Estudo 03 — Como o tempo pode surgir num universo parado?

Versão em linguagem simples. A versão técnica, com fórmulas e métodos, está em estudo_03_tecnico.md.

27 de novembro de 2026.

## 1. A pergunta

O Estudo 01 terminou com um ajuste na sua pergunta original: a partícula não tem uma "posição no tempo", mas um relógio é um objeto físico, e a leitura de um relógio pode ser quântica. Isso leva à pergunta deste estudo:

> Se o tempo que vivemos é o que os relógios marcam, e os relógios fazem parte do universo, o universo precisa de um tempo "de fora" para as coisas acontecerem?

## 2. Resposta curta

**Não precisa.** Existe um modelo matemático, proposto por Don Page e William Wootters em 1983, em que o universo inteiro não muda nunca, e mesmo assim quem está dentro dele vê tudo acontecer normalmente.

Refiz o modelo em computador, e ele dá exatamente os mesmos resultados da física comum. Isso tem duas consequências:

- O modelo é uma forma legítima de enxergar o mundo.
- Ele não é uma teoria nova que possa ser testada contra a física atual, porque as duas preveem as mesmas coisas.

O modelo também deixa perguntas importantes sem resposta, como a direção do tempo. Elas estão na seção 6.

A crítica mais séria ao modelo, feita por Karel Kuchař em 1992, foi lida no original e reproduzida no computador. Ela está na seção 4.4, junto com uma correção que funciona no nosso modelo.

## 3. A ideia, com uma analogia

Imagine um álbum com milhares de fotos de uma mesma sala, sem numeração nas páginas. Em cada foto aparece um relógio de parede.

- Você consegue pôr as fotos em ordem olhando só o relógio que aparece em cada uma. Não precisa de numeração.
- O álbum em si não muda. Ele está todo ali, de uma vez.
- Perguntar "que horas são?" não é uma pergunta sobre o álbum visto de fora. É uma pergunta sobre qual foto você está olhando.

No modelo de Page e Wootters, o universo é o álbum, e o relógio é uma parte do universo. O "passar do tempo" é a relação entre o que o relógio marca e o estado de todo o resto.

A versão quântica difere do álbum num ponto:

- As fotos não ficam lado a lado em páginas. Elas estão todas sobrepostas num único estado.
- O que liga cada hora do relógio à imagem certa do resto do mundo é o **emaranhamento**: uma ligação quântica entre duas partes, em que saber o estado de uma informa o estado da outra.

Isso toca a sua pergunta original. Nesse modelo, o relógio está em todas as suas horas ao mesmo tempo, com peso igual para cada uma. É o sentido preciso em que esse universo fica "espalhado no tempo".

## 4. O que os cálculos mostraram

Montei um universo em miniatura com duas partes:

- **Um relógio** de 32 tiques.
- **Uma seta quântica**, que pode apontar para cima, para baixo ou combinações das duas. É o sistema mais simples da física quântica.

Cada resultado abaixo foi calculado por dois caminhos diferentes, e os dois coincidiram. O código está em calculos_estudo_03.py.

### 4.1 De fora, nada acontece. De dentro, a seta gira

![Visto de fora e visto de dentro](fig1_fora_e_dentro.png)

- **Esquerda, linha azul:** o universo do modelo, acompanhado por um tempo "de fora" imaginário. Ele continua 100% idêntico a si mesmo, sempre.
- **Esquerda, linha cinza:** para comparar, um universo comum, que começa com o relógio no zero e a seta para cima. Ele muda logo no primeiro tique.
- **Direita, pontos azuis:** o mesmo universo parado, agora perguntando "quando o relógio marca tal tique, para onde aponta a seta?". A seta gira.
- **Direita, linha cinza:** o que a física comum prevê para a mesma seta, usando a equação usual de evolução no tempo.

Os pontos caem exatamente sobre a linha. A diferença entre os dois cálculos aparece só na 15ª casa decimal, que é o limite de precisão do computador. O universo parado contém o filme inteiro, e é o mesmo filme que a física comum calcula quadro a quadro.

Um detalhe do cálculo: todas as leituras do relógio têm a mesma probabilidade, 1 em 32. Nenhum instante é privilegiado, e o modelo não tem um "agora" especial.

### 4.2 Sem emaranhamento, nada muda

![Emaranhamento e mudança](fig2_emaranhamento_e_mudanca.png)

O gráfico mostra o quanto a seta chega a mudar ao longo dos tiques, conforme o grau de emaranhamento entre ela e o relógio:

- **Sem emaranhamento:** a seta fica parada. Nada acontece para quem está dentro.
- **Emaranhamento máximo:** a seta chega a inverter completamente.
- **No meio:** quanto mais emaranhamento, mais mudança.

Nesse modelo, portanto, o tempo é feito de emaranhamento. Um universo cujas partes não estivessem emaranhadas com nenhum relógio seria um universo onde nada acontece.

### 4.3 Um relógio impreciso borra o que é rápido

O modelo acima supõe um relógio perfeito. Calculei também o que acontece quando a leitura do relógio tem uma imprecisão: um relógio de 240 tiques, lido com erro de mais ou menos 8.

![Relógio impreciso](fig3_relogio_impreciso.png)

- **Processo lento** (um ciclo a cada 120 tiques): quase nada se perde. A seta ainda é vista girando com 92% da nitidez.
- **Processo rápido** (um ciclo a cada 20 tiques): o movimento quase desaparece. Sobram 4%.
- **Regra geral (gráfico da direita):** quando a imprecisão do relógio chega a um terço da duração do ciclo, resta cerca de 11% do movimento.

É o mesmo efeito de uma foto de longa exposição: o que está parado ou se move devagar sai nítido, e o que se move rápido vira um borrão.

Nesse modelo, o tempo que alguém observa depende da qualidade do relógio que usa. Relógios reais nunca são perfeitos, e é nesse ponto que o modelo poderia vir a diferir da física comum (ver seção 6, item 4).

### 4.4 Perguntas sobre dois instantes: a crítica de Kuchař

Tudo o que vimos até aqui responde a perguntas sobre um instante só: "quando o relógio marca tal tique, como está a seta?". Em 1992, o físico Karel Kuchař mostrou que o modelo falha numa pergunta mais básica, que envolve dois instantes:

> Se a seta estava para cima no tique 4, qual a chance de estar para baixo num tique depois?

Li o texto original dele. O argumento é este:

- Para responder "dado que a seta estava para cima no tique 4", a receita do modelo seleciona, dentro do estado do universo, a parte em que o relógio marca 4 e a seta aponta para cima.
- Essa seleção destrói a ligação entre o relógio e o resto, e era essa ligação que guardava o filme. O que sobra é um único quadro solto.
- Um quadro solto não contém outros instantes. Perguntar a ele "e no tique 10?" dá sempre zero.

Nas palavras de Kuchař, a receita "proíbe o tempo de fluir". Ele trata esse resultado como uma redução ao absurdo do modelo.

Reproduzi a conta no nosso mini-universo, e ele tem razão:

![Perguntas sobre dois instantes](fig4_dois_instantes.png)

- **Linha laranja:** a receita original, aplicada duas vezes. A chance de a seta ter virado dá zero em todos os tiques.
- **Linha cinza:** o que a física comum prevê quando se mede, espera e mede de novo. A seta vira e desvira.
- **Pontos azuis:** uma saída proposta em 2015 por Giovannetti, Lloyd e Maccone, que testei no nosso modelo.

A saída funciona assim. A primeira medição deixa de ser uma seleção feita "de fora" e passa a ser um acontecimento dentro do universo, que deixa um registro numa memória. Pense num caderno de anotações que também faz parte do universo. A pergunta sobre dois instantes vira uma pergunta sobre um instante só: "no tique 10, o caderno diz 'estava para cima' e a seta está para baixo?".

Com o caderno incluído, os pontos azuis caem exatamente sobre a linha cinza. O universo continua parado e volta a dar as respostas certas.

Duas consequências:

- **Num universo parado, o passado só existe como registro presente.** Não há como "voltar ao tique 4 para conferir". O que existe em cada instante são memórias e anotações sobre instantes anteriores. Isso antecipa o Estudo 05, sobre por que só lembramos do passado.
- **A crítica vale para a receita original, e a correção funciona no nosso modelo.** Kuchař fez outras duas críticas, que este estudo não testou (seção 6, item 5).

## 5. Isso já foi feito em laboratório?

Sim, como ilustração. Em 2014, Ekaterina Moreva e colegas montaram um "universo" de dois fótons (partículas de luz) emaranhados:

- A polarização de um fóton fazia o papel do relógio. A do outro era o sistema.
- **Um observador "de dentro"**, que lê o fóton-relógio, vê o outro fóton evoluir.
- **Um observador "de fora"**, que só mede propriedades do par como um todo, consegue provar que o conjunto está parado.

Dois cuidados:

- O relógio do experimento tinha só duas leituras possíveis.
- O experimento mostra que o mecanismo funciona num sistema pequeno. Ele não mostra que o universo real é assim.

Numa segunda parte, o mesmo experimento observou uma perda de nitidez, que os autores atribuem ao uso de um relógio de baixa resolução. É o efeito da seção 4.3.

## 6. O que o modelo não explica

1. **A direção do tempo.** O álbum pode ser folheado nos dois sentidos, e nada no modelo diz qual é "para a frente".
2. **Por que sentimos um único "agora".** O modelo diz que todos os instantes existem igualmente. Escolher um deles para olhar é um passo que nós acrescentamos; o modelo não o explica. É o mesmo enigma de por que vemos um único resultado numa medição quântica.
3. **A ordem dos instantes.** A sequência das horas (1, 2, 3...) já vem embutida no funcionamento do relógio. O modelo mostra que não é preciso um tempo de fora, mas não mostra de onde vem a ordem. A ordem de causa e efeito entra como pressuposto.
4. **Relógios reais.** O resultado limpo exige um relógio perfeito, que não interage com o resto. Com relógios imperfeitos, que interagem ou que sentem a gravidade uns dos outros, aparecem desvios. Há propostas teóricas sobre isso, e nenhuma foi testada.
5. **As outras duas críticas de Kuchař.** A crítica sobre dois instantes foi reproduzida, e uma correção testada, na seção 4.4. Restam duas:
   - **Partículas relativísticas.** Para partículas descritas pela relatividade, o modelo dá uma previsão diferente da aceita. Não verifiquei se isso foi respondido depois.
   - **A receita do "dado que".** Ela vem de um procedimento (selecionar parte do estado) que tira o universo da condição de estar parado. Don Page respondeu que essa seleção é só um recurso de cálculo, não um processo físico. Kuchař não aceitou a resposta. Um trabalho de 2021 afirma que essa crítica está incorreta.

   Não tenho como julgar quem tem razão nesses dois pontos.

## 7. As três caixas

**Estabelecido**
- A construção matemática funciona: um estado que não muda pode conter uma evolução completa, com as mesmas previsões da física comum, desde que o relógio seja ideal.
- A receita original do modelo falha em perguntas sobre dois instantes (Kuchař, 1992). Incluir no universo o registro da primeira medição corrige o problema no modelo testado.
- O mecanismo foi ilustrado em laboratório com dois fótons.

**Interpretação**
- Que o universo real seja um estado desse tipo.
- Que o tempo "seja" emaranhamento.
- Que todos os instantes existam igualmente.

**Em aberto**
- O que acontece com relógios realistas. As propostas preveem pequenas perdas de nitidez, ainda não testadas.
- Se as outras duas críticas de Kuchař estão de fato resolvidas.
- A direção do tempo e o "agora" único.

## 8. O que isso muda na sua hipótese

1. **A versão mínima ganhou um modelo concreto.** A ideia de um universo que existe por inteiro, sem "acontecer" instante a instante, tem uma forma matemática que funciona. Como as previsões são as mesmas da física comum, é um modo de ver, não uma teoria rival.
2. **A "nuvem no tempo" encontrou sua forma precisa.** O que fica espalhado por todos os instantes é o relógio, e não a partícula: ele está em todas as suas horas de uma vez, ligado ao resto por emaranhamento.
3. **A versão forte não ganhou apoio.** A ordem dos instantes vem pronta de dentro do relógio. O modelo dispensa o tempo de fora, mas não dispensa a ordem.
4. **Nada aqui envolve o futuro influenciando o passado.**
5. **Se houver algo novo a encontrar, é nos relógios imperfeitos.** É uma área de pesquisa ativa, e é onde "o tempo ser quântico" poderia fazer diferença no que se mede.
6. **O passado como registro.** Num universo que existe por inteiro, perguntas sobre o passado só podem ser feitas através de registros que existem no presente. Isso dá um papel central à memória e será o ponto de partida do Estudo 05.

## 9. Fontes

Conferidas em 27/11/2026 em bases bibliográficas e páginas de editoras. Em geral foi lido o resumo; onde o texto completo foi consultado, a versão técnica indica.

- Page, D. N. e Wootters, W. K. "Evolution without evolution: Dynamics described by stationary observables". Physical Review D 27, 2885 (1983). https://doi.org/10.1103/PhysRevD.27.2885
- Wootters, W. K. "'Time' replaced by quantum correlations". International Journal of Theoretical Physics 23, 701 (1984). https://doi.org/10.1007/BF02214098
- Moreva, E. e outros. "Time from quantum entanglement: An experimental illustration". Physical Review A 89, 052122 (2014). https://arxiv.org/abs/1310.4691
- Giovannetti, V., Lloyd, S. e Maccone, L. "Quantum time". Physical Review D 92, 045033 (2015). https://arxiv.org/abs/1504.04215
- Höhn, P. A., Smith, A. R. H. e Lock, M. P. E. "Trinity of relational quantum dynamics". Physical Review D 104, 066001 (2021). https://arxiv.org/abs/1912.00033
- Kuchař, K. V. "Time and interpretations of quantum gravity". International Journal of Modern Physics D 20, 3 (2011, reimpressão do original de 1992). https://doi.org/10.1142/S0218271811019347. Lido no preprint de 1992, seções 12, 13 e resumo final: https://www.phys.lsu.edu/faculty/pullin/kvk.pdf
- Gambini, R., Porto, R. A. e Pullin, J. "Realistic clocks, universal decoherence, and the black hole information paradox". Physical Review Letters 93, 240401 (2004). https://arxiv.org/abs/hep-th/0406260
- Para leitura sem matemática: Rovelli, C. *A ordem do tempo*. Objetiva, 2018.

## 10. Quanto confiar

- **Cálculos:** cada um foi feito por dois caminhos diferentes, que coincidiram. Isso pega erro de programação, mas não erro na montagem do modelo: os dois caminhos partem do mesmo modelo, e fui eu que fiz ambos. Nenhuma pessoa da área revisou.
- **O modelo é um brinquedo:** um relógio e uma seta. Ele mostra que o mecanismo funciona, não que o universo real seja assim.
- **Literatura:** os artigos existem e os resumos dizem o que relatei. Do texto de Kuchař, li no original as partes que tratam deste modelo (seções 12 e 13 e o resumo final). A descrição de segunda mão que eu tinha usado antes estava correta.
- **Seção 4.4:** a correção com a memória segue a ideia do artigo de 2015, mas a montagem do cálculo é minha. Não reproduzi a matemática do artigo.
- **Seção 6, item 5:** é a parte em que eu mais recomendaria ouvir um físico.
