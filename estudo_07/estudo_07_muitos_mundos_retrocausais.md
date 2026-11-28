# Estudo 07 — O que propõem os "muitos mundos retrocausais"?

Versão em linguagem simples. A versão técnica, com fórmulas e métodos, está em estudo_07_tecnico.md.

28 de novembro de 2026.

## 1. A pergunta

O Estudo 06 terminou com uma ponta solta. O argumento de Emily Adlam, de que é impossível agir sobre o passado, supõe um universo com uma única história. Se todas as histórias existirem de verdade, lado a lado, o argumento deixa de valer.

Existe uma proposta publicada que assume exatamente isso, e acrescenta que cada acontecimento restringe o passado tanto quanto o futuro. São os "muitos mundos retrocausais", do físico Michael Ridley. Este estudo examina o que a proposta afirma, o que ela consegue mostrar e o que deixa sem resposta.

Li três textos por inteiro:

- **Ridley e Adlam (2024), "Time and event symmetry in quantum mechanics".** Apresenta o modelo. Adlam, autora do artigo central do Estudo 06, é coautora.
- **Ridley (2025), "Many retrocausal worlds".** Desenvolve a leitura em muitos mundos e a explicação das chances.
- **Adlam e Barandes (2026), "Against Many Worlds".** É um texto contra a ideia de muitos mundos. Encontrei-o ao levantar quem citou os dois primeiros.

## 2. Resposta curta

- **É a versão publicada mais próxima da sua hipótese na forma "todas as histórias existem".** O universo é uma única função de onda estendida por todo o tempo, nenhum instante é especial, cada acontecimento restringe o antes e o depois do mesmo modo, e todas as histórias existem em paralelo.
- **É uma interpretação, e não uma teoria nova.** O autor a apresenta como equivalente, na prática, à física quântica comum. Nos casos que calculei, ela dá os mesmos números. Nenhum experimento a distingue.
- **"Retrocausal" aqui não quer dizer mensagem ao passado.** Quer dizer que um acontecimento restringe os dois lados. A ordem dos instantes continua pressuposta.
- **O modelo não explica a direção do tempo.** Ele trata passado e futuro como iguais. A diferença que vivemos precisa ser acrescentada como informação.
- **O ponto mais contestado é o das chances.** Se todas as histórias acontecem, o que significa uma delas ter 30% de chance? Ridley responde com um postulado. A própria Adlam, coautora do primeiro artigo, defende num texto de 2026 que nenhuma versão dos muitos mundos resolve isso.

## 3. A ideia

### 3.1 Muitos mundos, na forma usual

Na física quântica comum, uma medição dá um único resultado, ao acaso. Em 1957, Hugh Everett propôs outra leitura: não há acaso, e todos os resultados acontecem, cada um num "mundo" diferente. Lev Vaidman resume assim, na enciclopédia de filosofia de Stanford: toda vez que se faz um experimento quântico com vários resultados possíveis, todos são obtidos, cada um num mundo.

Nessa forma usual, os mundos se dividem só em direção ao futuro. Cada mundo tem um passado e muitos futuros.

### 3.2 O que Ridley muda

- **Nenhum instante é privilegiado.** Nem o presente, nem o começo, nem o fim do universo. Os autores chamam isso de simetria de eventos.
- **Cada instante tem duas faces.** Uma está voltada para o futuro e a outra para o passado. A ferramenta matemática vem de outra área da física e se chama contorno de Keldysh: um caminho que percorre o tempo para a frente e depois volta.
- **Um acontecimento é um "ponto fixo".** É um instante em que as duas faces coincidem. Ele restringe o que pode vir depois e o que pode ter vindo antes, da mesma maneira.
- **Uma história é uma sequência de pontos fixos.** Todas as histórias existem lado a lado, dentro de uma única função de onda que abrange todo o tempo.
- **A chance de uma história é a fatia do todo que ela ocupa.** Ridley chama essa fatia de "medida de existência". Que a chance seja igual à fatia é um postulado do modelo.

O resultado são mundos que se multiplicam nos dois sentidos. Um mesmo "agora" pode ter vários futuros e também vários passados.

### 3.3 Em que sentido é "retrocausal"

Não é no sentido de uma decisão de hoje alterar o que aconteceu ontem. O Estudo 06 já tinha registrado a distinção que Adlam faz entre dois tipos de influência do futuro:

- **Dinâmica:** algo viaja do futuro para o passado, como uma onda ou um estado que evolui para trás. Para os autores, esse tipo tende a gerar contradições como o paradoxo do avô.
- **De uma vez só:** as leis se aplicam à história inteira, e passado e futuro se condicionam mutuamente.

O modelo de Ridley é do segundo tipo. Os próprios autores notam que, nesse sentido, qualquer teoria "de uma vez só" pode ser chamada de retrocausal. No artigo de 2022 em que propôs a distinção, Adlam admite que há razões legítimas para questionar se essas influências merecem o nome de "causais". Ela mantém o termo por ser o usado na literatura.

## 4. O que os cálculos mostraram

Cada resultado foi obtido por dois caminhos diferentes, que coincidiram. O código está em calculos_estudo_07.py.

### 4.1 A regra das chances como uma ida e volta

Na física quântica, cada possibilidade tem um número associado, chamado amplitude. A chance é o quadrado do tamanho da amplitude. Essa regra, a regra de Born, entra na teoria comum como postulado: ninguém a deduz de algo mais básico.

A proposta de Ridley é que o quadrado aparece porque o caminho entre dois acontecimentos é percorrido duas vezes, uma no sentido do futuro e outra no sentido do passado. A fatia que a história ocupa seria o produto da amplitude de ida pela amplitude de volta.

![Ida e volta](fig1_ida_e_volta.png)

No painel da esquerda, as barras cinza são a regra usual e os pontos azuis são o produto da ida pela volta. Coincidem. Repeti a conta em 2.000 casos sorteados, e a maior diferença ficou na décima quinta casa decimal.

Dois cuidados na leitura desse resultado:

- **A igualdade em si é elementar e antiga.** Como as leis são reversíveis, a amplitude de volta é sempre a "imagem no espelho" da de ida, e o produto das duas é sempre o quadrado. Em 1986, John Cramer já apresentava a regra como o produto de uma onda que avança por outra que retrocede.
- **O que é próprio de Ridley é a interpretação.** Ele afirma que os dois fatores correspondem a duas partes reais do universo e que a chance é uma fatia de existência. Isso é um postulado. O meu cálculo confere a aritmética, e não o postulado.

### 4.2 Começo e fim conhecidos: o que há no meio

Com três pontos fixos (começo, meio e fim), o modelo dá as chances do que aconteceu no meio. É a situação das três caixas do Estudo 04.

No painel da direita da figura acima, as barras cinza são uma simulação de 2 milhões de rodadas, das quais guardei só as cerca de 707 mil que terminaram no fim escolhido. Os pontos azuis são o modelo. Os dois dão 10,6%, 80,5% e 8,9%.

O modelo reproduz a regra já conhecida para esse tipo de situação, sem acrescentar nada a ela.

### 4.3 Um ponto fixo no meio funciona como um registro

Comparei duas situações com o mesmo começo. Numa, nada é fixado no meio do caminho. Na outra, há um ponto fixo no meio.

![Ponto fixo no meio](fig4_ponto_fixo_no_meio.png)

As chances do resultado final mudam bastante: a do segundo resultado cai de 52% para 29%. As barras são simulações de 1 milhão de rodadas. Na cinza, nada é medido no meio. Na laranja, o meio é medido e anotado. Os pontos azuis são o modelo, sem e com o ponto fixo.

O que isso mostra:

- **Um ponto fixo não é uma simples etiqueta.** Colocá-lo no meio muda o que acontece no fim, como faz um registro (Estudo 04).
- **Os artigos descrevem os pontos fixos como medições.** Ridley fala em sequências de "projeções ou medições fortes".
- **Eles não dão uma regra para dizer onde, na natureza, há pontos fixos.** Ridley avisa que deixou de fora, de propósito, a decoerência, que é a explicação usual de quando as alternativas se tornam definidas. Ele reconhece que isso pode ser criticado.

A aproximação entre ponto fixo e registro é leitura minha.

### 4.4 Um agora com dois passados e dois futuros

É o exemplo do artigo de 2025. Há um "agora" (um ponto fixo), dois passados possíveis e dois futuros possíveis. São quatro histórias e, para Ridley, quatro mundos. Com os números que escolhi, eles pesam 18%, 12%, 42% e 28%.

- **A matemática não decide quantos observadores há no agora.** Ridley mostra quatro maneiras de repartir a mesma estrutura. Numa ponta, um único observador com dois passados e dois futuros. Na outra, quatro observadores, cada um com uma história só. O total é o mesmo nas quatro, e conferi isso. Ele escolhe a de quatro mundos separados, com este argumento: ninguém tem registros de dois passados.
- **Para o futuro, o modelo dá a regra usual:** 60% e 40%.
- **Para o passado, o modelo dá 30% e 70%.** A figura abaixo mostra o que esse número significa.

![Dois passados](fig2_dois_passados.png)

- **Barras cinza:** numa simulação em que nada se sabe do que veio antes, e os dois passados começam com chances iguais, a chance de ter vindo de cada um é 30% e 70%. É o número do modelo.
- **Barras laranja:** se o que veio antes favorecia o passado 1 (90% contra 10%), a resposta certa é 79% e 21%.
- **Pontos azuis:** o modelo acerta os dois casos. No segundo, ele só acerta quando o acontecimento anterior entra como mais um ponto fixo conhecido.

O que isso significa:

- **O modelo trata passado e futuro do mesmo modo.** Para ele, estimar de onde se veio é a mesma conta de estimar para onde se vai.
- **A diferença que vivemos não sai do modelo.** Nós lembramos o passado e só podemos estimar o futuro. No modelo, essa diferença precisa ser posta, na forma de um acontecimento anterior conhecido. É a "ponta em branco" do Estudo 05, que aqui entra como informação e não como consequência.
- **Os autores sabem disso.** Ridley lista entre as perguntas em aberto se a direção do tempo pode surgir do modelo. E o artigo de 2024 critica o costume de tratar o começo do universo como especial: nas palavras deles, todos os instantes são iguais, mas alguns são mais iguais que os outros.
- **A observação é antiga.** Satosi Watanabe formulou em 1955 a "previsão do passado" na física quântica. No resumo do artigo, ele já dizia que, apesar da simetria da matemática, acertar o passado depende de uma condição a mais, que a previsão do futuro não exige.

### 4.5 O desafio de Maudlin

O filósofo Tim Maudlin propôs uma montagem para pôr em dificuldade as teorias em que algo viaja do futuro para o passado. Sigo a descrição de Ridley e Adlam:

- Uma partícula pode ir para a direita ou para a esquerda, com chances iguais.
- À direita há dois detectores: A e, atrás dele, B.
- Se a partícula vai para a direita, A a detecta, e depois B também.
- Se A não detecta nada, B gira para o lado esquerdo e detecta a partícula lá.

A dificuldade é para a interpretação de Cramer, em que cada detector devolve uma onda ao passado. A posição de B depende do que aconteceu em A. Se B devolve uma onda vinda da esquerda, é porque girou, e então a partícula foi para a esquerda com certeza. A receita de Cramer, porém, dá 50%.

No modelo de pontos fixos não há ondas viajando. Listam-se as histórias possíveis e calcula-se a fatia de cada uma.

![Peso das histórias](fig3_peso_das_historias.png)

- **Duas histórias têm 50% cada:** "A dispara e depois B também" e "A não dispara, B gira e dispara".
- **Duas têm peso zero:** aquelas em que o que consta depois não combina com o que ficou registrado antes.
- **É o resultado do artigo, que refiz.** Uma simulação de 400 mil rodadas deu 49,95% e 50,05%, sem nenhuma ocorrência das outras duas.

Dois comentários:

- **O peso zero não é uma eliminação.** Essas histórias têm chance zero também na física quântica comum. Nada é destruído nem filtrado: elas não fazem parte do que as leis permitem. É o que a seção 3.7 do documento principal já dizia.
- **O que o modelo acrescenta é a leitura.** Para os autores, as duas histórias de 50% são ambas reais, em mundos paralelos.

## 5. O que a proposta critica nas outras

- **Interpretação transacional (Cramer).** Trata os instantes de emissão e de absorção como especiais e depende de ondas que viajam no tempo. Esbarra no desafio de Maudlin.
- **Dois estados, um do começo e um do fim (Aharonov e colegas).** Numa versão dessa ideia, o universo tem um estado final, chamado "vetor do destino", escolhido de modo a dar as estatísticas certas. Para Ridley e Adlam, isso deixa sem resposta a pergunta principal: por que essas estatísticas e não outras. É a "condição final imposta por lei" do Estudo 04, que lá também ficou sem apoio.
- **O começo do universo como instante especial.** A crítica é a mesma. Para eles, nada na matemática das teorias manda explicar tudo a partir do estado inicial.

Nos três casos, a objeção é que algum instante recebe tratamento privilegiado.

## 6. As críticas à própria proposta

- **O sentido das chances.** É a dificuldade antiga dos muitos mundos. Vaidman, que os defende, chama-a de talvez a mais séria, e escreve que o valor da probabilidade tem de ser postulado. Segundo ele, as tentativas de deduzi-lo enfrentaram forte oposição.
  - **A resposta de Ridley** é postular que a chance é a fatia de existência. Ele argumenta que isso é mais fraco do que postular a regra de Born inteira, porque a forma da regra, o quadrado, sai da ida e volta.
  - **O artigo de 2024 é mais cauteloso.** Admite que as objeções conhecidas talvez valham também para o modelo e diz que deixa a questão de lado.
  - **Adlam e Barandes (2026)** defendem que nenhuma versão dos muitos mundos consegue justificar a regra das chances. O exemplo deles: num pote com 100 bolinhas, 43 vermelhas, "43%" é uma fração. Só vira probabilidade se alguém sortear uma bolinha. Nos muitos mundos ninguém sorteia: todos os ramos acontecem. O texto menciona o postulado que Ridley usa, mas não analisa o modelo de pontos fixos.
  - **Ridley já tinha respondido** a uma crítica parecida, feita por Adlam num livro de 2025: para ele, a crítica atinge quem postula o quadrado diretamente, e não o modelo dele. Não li o livro; conheço a crítica pelo relato de Ridley.
  - **Minha leitura:** o argumento das bolinhas atinge diretamente a definição de Ridley, em que chance é fração. Outro argumento do mesmo texto, o de que os ramos não fazem parte do alicerce da teoria, talvez não se aplique, porque no modelo de Ridley os acontecimentos fazem parte do alicerce.
- **A ordem dos instantes é pressuposta.** O artigo de 2024 diz que o modelo assume uma ordem global dos instantes. O que o modelo altera é o sentido em que uma coisa depende da outra, e não a ordem.
- **Vale para a física sem relatividade.** Estender o modelo é uma das perguntas em aberto listadas por Ridley.
- **Não há previsão nova.** O modelo é construído para dar os resultados da física quântica comum.
- **Não diz onde estão os pontos fixos** (seção 4.3).
- **É recente e pouco discutida.** Os três artigos de Ridley sobre o modelo são de 2023 a 2025. Numa base bibliográfica consultada hoje, somam poucas dezenas de citações, parte delas dos próprios autores.

## 7. Estabelecido, interpretação, em aberto

**Estabelecido**
- A chance quântica pode ser escrita como o produto de uma amplitude "de ida" por uma "de volta". É a regra usual, escrita de outro modo.
- Saber o começo e o fim permite dizer mais sobre o meio do que saber só o começo (Estudo 04), e o modelo reproduz essa regra.
- Histórias incompatíveis com um registro têm chance zero, sem que nada precise eliminá-las.

**Interpretação**
- Que todas as histórias existam, como mundos paralelos.
- Que as duas faces de cada instante sejam partes reais do universo.
- Que chance seja o mesmo que fatia de existência.
- Que um "agora" com dois passados deva ser contado como vários mundos separados.

**Em aberto**
- O que significa chance quando tudo acontece.
- Se a direção do tempo pode surgir de um modelo que trata todos os instantes como iguais.
- Se o modelo pode dispensar a ordem global dos instantes e valer com a relatividade.
- O que determina onde há um acontecimento.

## 8. O que isso muda na sua hipótese

1. **A sua hipótese, na forma "todas as histórias existem", já está publicada.** Um universo que existe por inteiro, sem instante privilegiado, em que cada acontecimento restringe o antes e o depois e todas as histórias são reais: é a proposta de Ridley, que passou por revisão em duas revistas. Pelo objetivo do projeto, é um bom resultado. A ideia tem forma técnica, e não é uma descoberta nova.
2. **Nessa forma, ela é uma interpretação.** Dá as mesmas previsões da física quântica comum. Oferece uma imagem do mundo, e não um teste. É a mesma situação do modelo do universo parado (Estudo 03).
3. **O "peso nulo das histórias inadmissíveis" existe no modelo, sem eliminação.** As histórias incompatíveis com um registro ficam com fatia zero pela própria lei. Não há filtro nem aniquilação.
4. **A pergunta deixada pelo Estudo 06 tem uma resposta parcial.** Lá ficou em aberto por que não se poderia agir sobre o passado se todas as histórias existem. No modelo de Ridley, cada observador vê as estatísticas da física quântica comum, e nela não se mandam mensagens ao passado (Estudo 04). Isso só vale depois de decidido qual lado é o passado, e essa decisão o modelo não toma (item 6). É leitura minha.
5. **A versão forte continua sem apoio.** É a terceira vez que a ordem aparece pressuposta: no relógio do universo parado (Estudo 03), dentro de cada laboratório (Estudo 06) e agora na ordem global dos instantes. O que o modelo dispensa é a direção privilegiada, e não a ordem.
6. **A direção do tempo continua vindo de fora.** O modelo só dá a estatística certa do passado quando recebe, como informação, um acontecimento anterior. Há aqui uma tensão: quem sustenta que nenhum instante é especial precisa explicar de outro modo por que as lembranças ficam todas do mesmo lado. Os autores reconhecem a pergunta e não a respondem.
7. **Os registros apareceram pela quarta vez.** Um ponto fixo se comporta como um registro (seção 4.3). E é por causa dos registros que Ridley escolhe contar quatro mundos separados (seção 4.4). Os estudos anteriores já tinham mostrado os registros tornando definidos as histórias, o passado e a ordem dos acontecimentos.
8. **Dizer que todas as histórias existem tem um preço: o problema das chances.** As duas formas da hipótese ficam assim:
   - **Todas as histórias existem de verdade.** A hipótese herda a dificuldade dos muitos mundos, que continua em disputa.
   - **As histórias são possibilidades, e uma é a real.** A dificuldade das chances não aparece. Fica a pergunta comum da física quântica: o que faz uma possibilidade se tornar a real.
9. **Por que Adlam exclui a ramificação: agora há uma resposta documentada.** No artigo de 2023, a exclusão era uma premissa sem justificativa. Em outros textos, ela defende que os muitos mundos não dão conta das chances: num artigo de 2014 e no texto de 2026 com Barandes. Ser coautora do artigo de 2024 não contradiz isso. Esse artigo diz que o modelo pode ser lido como uma versão dos muitos mundos e que outras leituras continuam possíveis.

## 9. Fontes

Conferidas em 28/11/2026 em bases bibliográficas, no arXiv e em páginas de editoras. A versão técnica indica o que foi lido de cada uma.

- Ridley, M. e Adlam, E. "Time and event symmetry in quantum mechanics". Quantum Studies: Mathematics and Foundations 12, artigo 9 (publicado em 23/12/2024). https://doi.org/10.1007/s40509-024-00358-z. Acesso aberto. Lido na íntegra, na versão do arXiv: https://arxiv.org/abs/2312.13524
- Ridley, M. "Many retrocausal worlds: A foundation for quantum probability". European Journal for Philosophy of Science 15, artigo 70 (2025). https://doi.org/10.1007/s13194-025-00696-8. Acesso aberto. Lido na íntegra, na versão do arXiv: https://arxiv.org/abs/2510.02505
- Adlam, E. e Barandes, J. A. "Against Many Worlds". arXiv:2607.17086 (julho de 2026). https://arxiv.org/abs/2607.17086. Ainda não publicado; os autores informam que sairá num volume coletivo. Lido na íntegra.
- Ridley, M. "Quantum Probability from Temporal Structure". Quantum Reports 5, 496 (2023). https://doi.org/10.3390/quantum5020033. É onde o modelo foi proposto. Não li.
- Adlam, E. "Two roads to retrocausality". Synthese 200, 422 (2022). https://arxiv.org/abs/2201.12934
- Adlam, E. "The problem of confirmation in the Everett interpretation". Studies in History and Philosophy of Modern Physics 47, 21 (2014). https://arxiv.org/abs/1504.01063
- Vaidman, L. "Many-Worlds Interpretation of Quantum Mechanics". Stanford Encyclopedia of Philosophy, revisão de 17/06/2026. https://plato.stanford.edu/entries/qm-manyworlds/
- Friederich, S. e Evans, P. W. "Retrocausality in Quantum Mechanics". Stanford Encyclopedia of Philosophy, revisão de 13/11/2023. https://plato.stanford.edu/entries/qm-retrocausality/
- Everett, H. "'Relative State' Formulation of Quantum Mechanics". Reviews of Modern Physics 29, 454 (1957). https://doi.org/10.1103/RevModPhys.29.454
- Cramer, J. G. "The transactional interpretation of quantum mechanics". Reviews of Modern Physics 58, 647 (1986). https://doi.org/10.1103/RevModPhys.58.647
- Watanabe, S. "Symmetry of Physical Laws. Part III. Prediction and Retrodiction". Reviews of Modern Physics 27, 179 (1955). https://doi.org/10.1103/RevModPhys.27.179
- Aharonov, Y. e outros. "Measurement and collapse within the two-state vector formalism". Quantum Studies: Mathematics and Foundations 1, 133 (2014). https://arxiv.org/abs/1406.6382
- Kent, A. "One world versus many: the inadequacy of Everettian accounts of evolution, probability, and scientific confirmation". Em *Many Worlds? Everett, Quantum Theory, and Reality* (Oxford University Press, 2010). https://arxiv.org/abs/0905.0624
- Para leitura sem matemática: David Deutsch, *A essência da realidade* (Makron Books, 2000), defende os muitos mundos na forma usual. Sean Carroll, *Something Deeply Hidden* (2019), faz o mesmo; não encontrei edição brasileira. Não conheço, em português, um livro de divulgação com a posição contrária.

## 10. Quanto confiar

- **Cálculos:** cada um foi feito por dois caminhos diferentes, que coincidiram. Isso pega erro de programação, mas não erro na montagem do modelo: os dois caminhos partem do mesmo modelo, e fui eu que fiz ambos. Nenhuma pessoa da área revisou.
- **Seções 4.1, 4.2 e 4.5:** reproduzem resultados dos artigos. São as partes mais seguras.
- **Seção 4.4:** os quatro pesos e as quatro maneiras de reparti-los seguem as fórmulas de Ridley, com números escolhidos por mim. A comparação das estatísticas do passado é minha, assim como a conclusão tirada dela.
- **Seção 4.3:** o cálculo e a aproximação com os registros são meus.
- **Leitura dos dois artigos centrais:** li por inteiro as versões do arXiv, que são as únicas lá. Não as comparei com as versões publicadas, porque o site da editora não permitiu acesso automatizado. Os dados de publicação foram conferidos numa base bibliográfica.
- **Adlam e Barandes (2026):** é um texto ainda não publicado, lido por inteiro.
- **O que não li:** o artigo de Ridley de 2023, o livro de Adlam de 2025 e o livro de Maudlin. Conheço-os pelo que os textos lidos dizem deles.
- **Demais fontes:** as duas entradas da enciclopédia de Stanford foram lidas por inteiro por busca automatizada, e os trechos usados foram conferidos. Das outras, li o resumo.
- **Seção 6:** é um debate de filosofia da física. Os dois lados apresentam argumentos, e não demonstrações. A avaliação sobre o que o argumento das bolinhas atinge é minha.
- **Seção 8, itens 4 e 6 a 9:** são leituras minhas a partir dos textos e dos cálculos. É a parte em que mais vale ouvir alguém da área.
