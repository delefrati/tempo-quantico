# Fundamentos 02 — A direção do tempo na física estatística

Versão em linguagem simples. A versão técnica, com fórmulas, métodos e fontes, está em fundamentos_02_tecnico.md.

3 de dezembro de 2026. Segundo estudo da série Fundamentos. Ainda não revisado pelo ChatGPT.

## Antes de começar: as palavras deste estudo

- **Microestado:** a descrição completa de um sistema: onde está e com que velocidade anda cada molécula.
- **Macroestado:** o que se vê de longe: quanto gás há de cada lado de uma caixa, a temperatura, a pressão. Muitos microestados diferentes têm a mesma aparência de longe, isto é, o mesmo macroestado.
- **Entropia (no sentido de Boltzmann):** uma medida de quantos microestados têm a mesma aparência. Entropia alta quer dizer que há muitíssimas maneiras de arrumar as peças que dão aquele mesmo aspecto. "Desordem" é o apelido comum; aqui, o sentido é sempre "número de maneiras".
- **Lei reversível:** uma lei é reversível quando o filme passado de trás para a frente também obedece a ela. Um choque entre duas bolas de bilhar, filmado e passado ao contrário, continua parecendo um choque possível.
- **Segunda lei da termodinâmica:** num sistema isolado, a entropia não diminui. O café esfria, o creme se mistura, e o contrário não se vê.
- **Granulação grossa:** olhar através de uma grade de quadradinhos, como uma lupa de resolução limitada. O que é menor que um quadradinho não aparece.
- **Mistura:** no sentido técnico, a propriedade de um movimento que acaba espalhando qualquer mancha por todo o espaço disponível. A imagem clássica, de Gibbs, é a de uma dose de uísque mexida num copo d'água.
- **Condição de contorno:** uma informação que se acrescenta às leis, sobre o começo ou o fim. A principal deste estudo é "no passado distante, a entropia era muito baixa", chamada **Hipótese do Passado**.
- **Recorrência:** a volta, depois de muito tempo, a um estado igual ou muito parecido com o inicial.

## 1. A pergunta

O documento "onde estamos" (seção 3.6) diz que as leis básicas da física funcionam quase igual para frente e para trás, e que a diferença entre passado e futuro é atribuída ao começo muito ordenado do universo. O ChatGPT propôs, como segundo estudo da série Fundamentos, entender a física por trás disso: reversibilidade, entropia, granulação grossa, mistura e condições de contorno. A pergunta deste estudo:

> O que a física estatística estabelece sobre a direção do tempo, nos termos da própria teoria?

As regras do Fundamentos 01 continuam valendo. A teoria é estudada nos termos dela, sem procurar ligação com a sua hipótese. O Estudo Futuro 01 não foi aberto. A única ligação com o projeto é a seção 10, que confere o que documentos anteriores diziam sobre o assunto.

O estudo trata da física estatística clássica, a de Boltzmann e Gibbs. A versão quântica fica fora.

## 2. Resposta curta

- **O que a teoria estabelece:**
  - as leis do movimento das moléculas usadas aqui funcionam igual para frente e para trás;
  - a entropia de Boltzmann conta maneiras, e aumentar a entropia é passar para um aspecto que tem mais maneiras de acontecer;
  - a segunda lei é **estatística**: o aumento da entropia é esmagadoramente provável, não obrigatório. Em sistemas muito pequenos e por pouco tempo, diminuições foram medidas em laboratório, e a média continua obedecendo à lei;
  - um sistema fechado e limitado acaba voltando perto de onde começou, mas, para coisas do nosso tamanho, a espera é imensamente maior que a idade do universo.
- **O ponto central.** As leis e a contagem, sozinhas, não dão a direção do tempo:
  - elas preveem bem o futuro: a entropia vai aumentar;
  - mas, aplicadas ao passado, dizem que o passado tinha **mais** desordem que o presente, o que contradiz os registros e as lembranças;
  - a explicação padrão acrescenta uma condição: o universo começou com entropia muito baixa (a Hipótese do Passado).
- **O que continua em aberto:**
  - o que é essa condição: uma lei da natureza, um fato que poderia ter sido diferente, algo que pede explicação, ou, segundo um crítico, uma ideia que nem está bem definida;
  - se todas as direções do tempo (lembrar o passado e não o futuro, as causas virem antes dos efeitos) vêm dela;
  - como justificar a escolha da "lupa" usada para medir a entropia.
- **Uma correção no projeto:** o documento "onde estamos" e a página inicial do projeto diziam que o começo de baixa entropia era a origem da "direção do tempo". O que a física estabelece é mais restrito: ele explica a direção **termodinâmica** do tempo, na explicação mais aceita. As frases foram ajustadas (seção 10).
- **Nada novo foi descoberto.** As contas refazem resultados publicados. A única dedução feita aqui (o período da seção 5) é curta e provavelmente já conhecida. Numa conta, o resultado discordou de uma estimativa publicada, numa diferença que não muda o argumento (seção 3).

## 3. Entropia é contagem de maneiras

![Figura 1](fig1_contagem.png)

**A caixa com uma parede.** Imagine uma caixa com uma parede no meio e um gás todo do lado esquerdo. Tira-se a parede. Cada molécula, que antes só podia estar à esquerda, agora pode estar em qualquer das duas metades. Para cada molécula, o número de lugares possíveis dobra. Com duas moléculas, as maneiras se multiplicam por 4; com três, por 8; com N moléculas, por 2 multiplicado por si mesmo N vezes.

Boltzmann definiu a entropia a partir dessa contagem (mais precisamente, do logaritmo dela, que transforma multiplicação em soma). O estudo fez a conta de dois jeitos para um mol de gás (cerca de 6 × 10²³ moléculas):
- contando as maneiras;
- pelo caminho do laboratório, de Clausius, que mede a entropia pelo calor trocado numa expansão lenta.

Os dois deram 5,76 joules por kelvin, iguais até o limite de precisão do computador.

**A volta espontânea é possível, mas improvável.** As leis permitem que todas as moléculas voltem sozinhas para a metade esquerda. A chance é que é pequena:
- com 100 moléculas, 1 em 10³⁰ (um 1 seguido de 30 zeros);
- com um mol, escrita como 0,000…1, a chance tem cerca de 180 sextilhões (1,8 × 10²³) de zeros depois da vírgula, cerca de um terço do número de moléculas.

O físico Joel Lebowitz escreveu que, para um mol, o número de maneiras cresce por um fator de "10 elevado a 10²⁰", isto é, um 1 seguido de 10²⁰ zeros. A conta deste estudo dá um 1 seguido de 1,8 × 10²³ zeros. A diferença não muda nada no argumento: em qualquer dos dois casos, a volta nunca seria vista.

**Quase todos os arranjos são meio a meio** (figura 1). O gráfico da esquerda mostra, para três tamanhos de gás, quantos arranjos põem cada fração das moléculas na metade esquerda. Quanto mais moléculas, mais estreito o pico em torno da metade. O gráfico da direita mostra a fração dos arranjos que se afasta mais de 1% da metade exata:
- 76% com 100 moléculas;
- 4% com 10 mil;
- 5 em 10⁸⁹ com um milhão.

É por isso que o gás se espalha: quase todas as maneiras de arrumar as moléculas são "espalhadas", e o movimento, que não escolhe, quase certamente cai numa delas.

## 4. O anel de Kac: leis reversíveis que parecem irreversíveis

![Figura 2](fig2_anel_de_kac.png)

Em 1872, Boltzmann deduziu uma equação para gases que dava, sempre, aumento de entropia. Vieram duas objeções:
- **Loschmidt (1876):** se as leis valem igual nos dois sentidos, para cada filme em que a entropia sobe existe o filme ao contrário, em que ela desce. Uma conta feita só com essas leis não pode dar uma direção.
- **Zermelo (1896):** um matemático, Poincaré, tinha mostrado que um sistema fechado e limitado acaba voltando perto do estado inicial. Então a entropia teria de voltar a cair um dia.

O problema estava numa suposição da dedução, que Boltzmann mais tarde chamou de Stoßzahlansatz ("hipótese do número de colisões"): as moléculas que vão colidir não guardam memória umas das outras. A suposição é aplicada antes das colisões, e não depois, e por isso já tem uma direção do tempo embutida; segundo o filósofo e historiador da física Jos Uffink, isso só foi notado em 1895.

O matemático Mark Kac criou, em 1956, um modelo de brinquedo que mostra tudo isso numa folha de papel:
- um anel de posições, cada uma com uma bola preta ou branca;
- alguns trechos do anel têm uma marca;
- a cada passo, todas as bolas andam uma posição no sentido do relógio, e a bola que passa por uma marca troca de cor.

A regra não tem nada de sorte, e é reversível: andando no sentido contrário e trocando a cor nas mesmas marcas, tudo volta.

**O que acontece** (figura 2):
- **Esquerda.** Começando com todas as bolas pretas, a diferença entre pretas e brancas cai para perto de zero, como o creme se misturando no café. As linhas cinzentas são 60 anéis individuais. A linha laranja é a média de 20 mil anéis de 500 bolas, que segue a fórmula de Kac (linha azul tracejada).
- **Centro: a recorrência.** Num anel de 20 mil bolas, depois de uma volta completa, cada bola passou por todas as marcas. Como o número de marcas é ímpar, todas as bolas estão brancas. Depois de duas voltas, tudo volta ao início, exatamente.
- **Direita: a inversão.** Depois de 3 000 passos, inverte-se a regra. A entropia, que tinha chegado perto do máximo, volta a zero: a configuração inicial reaparece, bola por bola.

O anel tem as duas objeções em miniatura. A mistura aparente vem da contagem de maneiras e de uma suposição de "sem memória", a mesma de Boltzmann. A fórmula que ignora a memória não prevê nem a volta nem a inversão. A resposta final de Boltzmann foi esta: ele não diz que **todos** os começos levam ao aumento da entropia, só que quase todos. Cada anel, sozinho, flutua em torno da média: num anel de 20 mil bolas, os desvios são de cerca de 5% do total.

**Derivações rigorosas.** Deduzir a equação de Boltzmann diretamente das leis de Newton é difícil:
- Lanford conseguiu em 1975, mas só por um tempo muito curto, cerca de dois quintos do tempo médio entre duas colisões de uma molécula;
- em 2024 e 2025, Deng, Hani e Ma anunciaram uma dedução para tempos longos. Quando os consultei, o arXiv não indicava publicação em revista, e li só os resumos.

Pela minha leitura, mesmo essas deduções partem de uma condição no começo e seguem para o futuro; não tiram a direção do tempo só das leis.

## 5. A lupa: entropia fina, entropia grossa e mistura

![Figura 3](fig3_mistura.png)

**Gibbs e a nuvem de possibilidades.** Gibbs descreveu um gás não por um microestado, mas por uma nuvem de microestados possíveis. Um teorema de Liouville diz que, sob as leis do movimento, essa nuvem pode mudar de forma, mas não de tamanho. Por isso, a entropia de Gibbs calculada com visão perfeita, a **entropia fina**, nunca muda. Não sobe nem desce.

Com uma lupa de quadradinhos, conta-se só em quais quadradinhos a nuvem está. Essa **entropia grossa** pode subir: quando a nuvem se estica em fios mais finos que um quadradinho, ela parece ocupar todos.

**Três movimentos num quadrado que dá a volta** (como numa tela de videogame antigo, em que quem sai por um lado volta pelo outro). Começa-se com um quadradinho de pontos (linha tracejada) e uma lupa de 20 × 20 quadradinhos. Na figura 3, em cima:
- **Rotação:** o quadradinho só se desloca. Com o tempo, ele passa por todo lugar, mas nunca se espalha: a entropia grossa fica baixa (no máximo, 9 quadradinhos ocupados).
- **Cisalhamento:** o quadradinho é esticado em faixas, mas cada ponto mantém a altura. A entropia sobe até o máximo possível dentro de uma faixa (40 quadradinhos).
- **Mapa do gato de Arnold** (nome tradicional, do matemático Vladimir Arnold): o quadradinho é esticado e dobrado. Em cerca de 8 passos, está espalhado pelos 400 quadradinhos. Isso é mistura.

Embaixo, à esquerda, a entropia grossa dos três (linhas) e a entropia fina (tracejado preto no fundo), que fica parada nos três casos. Os círculos são a mesma conta feita por outro caminho.

**Voltar exige precisão total** (embaixo, no centro). Como as leis são reversíveis, aplicar o mapa do gato ao contrário desfaz a mistura. Mas, se no instante da volta cada ponto for empurrado um trilionésimo, esse erro é multiplicado por cerca de 2,6 a cada passo. Depois de cerca de 28 passos para a frente e 28 para trás, o ponto de chegada já não tem relação com o de partida. A informação sobre o começo não some; ela passa para escalas cada vez menores, onde nenhum controle real alcança.

**Até o gato recorre** (embaixo, à direita). Numa grade de 1000 × 1000 pontos, o mapa do gato é uma troca de lugares entre um número finito de pontos e, por isso, precisa repetir. O quadradinho reaparece exatamente no passo 750. Esse número vem de uma propriedade da sequência de Fibonacci (o período de Pisano), numa dedução curta feita neste estudo e conferida por computador para 398 tamanhos de grade.

**O que é debatido:**
- a lupa é uma escolha, e não há acordo sobre como justificá-la;
- a mistura só se completa num tempo infinito, enquanto gases reais chegam ao equilíbrio rapidamente;
- muitos sistemas relevantes nem chegam a passar por todo lugar e, portanto, não misturam; e provar essas propriedades para modelos realistas é muito difícil;
- passar por todo lugar com o tempo, como a rotação, não basta para explicar o equilíbrio, e nem é necessário.

## 6. A urna de Ehrenfest: quanto demora para voltar

![Figura 4](fig4_ehrenfest.png)

O casal Paul e Tatiana Ehrenfest propôs, em 1907, outro modelo:
- duas urnas e bolas numeradas;
- a cada passo, sorteia-se um número, e a bola com esse número muda de urna.

Aqui o sorteio está na própria regra, diferente do anel de Kac.

**Quanto demora para voltar** (figura 4, esquerda). Com 100 bolas, o tempo médio para voltar a um estado depende de quão raro ele é:
- meio a meio: cerca de 13 passos;
- todas numa urna: cerca de 10³⁰ passos. A um passo por segundo, isso dá 4 × 10²² anos, muitíssimo mais que a idade do universo, que se conta em bilhões de anos.

A fórmula é de Kac (1947). O estudo a conferiu de dois jeitos, com frações exatas e com sorteios, e reproduziu os dois números da página da Wikipedia sobre o modelo.

**Sem condição de contorno, o tempo é simétrico** (figura 4, centro). Numa urna de 50 bolas deixada por muito tempo, procuram-se os momentos em que a urna A tem só 15 bolas, um estado raro. Em média, quantas bolas havia antes e quantas haverá depois? A curva é simétrica: tanto antes quanto depois, mais perto de 25. O estado raro é o fundo de um vale: a desordem era maior antes e será maior depois. Os pontos laranja são o sorteio, e a linha azul é a conta exata.

## 7. O que o presente diz sobre o passado

O painel da direita da figura 4 é o centro deste estudo. Na mesma urna de 50 bolas, o "presente" é o passo 23, com 15 bolas na urna A. Duas situações:
- **(a) Nada se sabe do passado.** A melhor estimativa para o passado (azul) é que a urna A tinha mais bolas, mais perto do equilíbrio: cerca de 21 no passo 0. O passado, por essa conta, era mais desordenado que o presente.
- **(b) Sabe-se que, no passo 0, todas as bolas estavam na urna B.** O passado (laranja) sobe de 0 a 15.

O futuro (preto) é o mesmo nos dois casos. Saber do passado não muda a previsão do futuro.

No caso (a), a chance de o passo 0 ter sido o de mínima entropia é de 1 em cerca de 8 trilhões. Sem a condição no passado, o mais provável é que o presente seja o fundo de um vale.

**A versão para o universo.** O universo de hoje está longe do equilíbrio, com estrelas, planetas e seres vivos: sua entropia é baixa comparada com o máximo possível. Se usarmos só as leis e a contagem, a melhor estimativa é a do caso (a): o presente seria o fundo de um vale, e o passado teria tido mais desordem. Mas os registros (fósseis, livros, lembranças, a luz de galáxias distantes) dizem o contrário. A explicação padrão faz como no caso (b) e acrescenta uma condição: no começo, a entropia era muito baixa. O filósofo David Albert chamou isso de Hipótese do Passado. Richard Feynman, citado por Lebowitz e por Goldstein, escreveu (tradução minha): "é necessário acrescentar às leis físicas a hipótese de que no passado o universo era mais ordenado".

**A alternativa de Boltzmann.** Boltzmann sugeriu que o nosso mundo seria uma flutuação rara num universo eterno em equilíbrio. O problema, apontado por Feynman ("ridícula") e explicado por Goldstein: uma flutuação deveria ser só do tamanho necessário. O mais provável seria um mundo como o de agora, com um passado mais desordenado, e não um passado ainda mais ordenado, como os registros indicam. O caso (a) da urna é essa situação em miniatura.

**O que é debatido sobre a Hipótese do Passado:**
- **Se é lei ou fato.** Uns a tratam como uma lei da natureza; outros, como um fato sobre o começo, que poderia ter sido diferente.
- **Se pede explicação.** Para o filósofo Huw Price, sim: a pergunta importante não é por que a entropia aumenta, mas por que um dia ela foi baixa. Craig Callender discorda.
- **Se está bem definida.** John Earman (2006) diz que ela "nem chega a ser falsa", por não estar bem definida.
- **Se tem origem dinâmica.** O físico Robert Wald (2005) argumenta que não é plausível que essa condição tenha sido produzida por alguma dinâmica anterior.
- **Se explica todas as setas do tempo.** Lembrar o passado, as causas virem antes dos efeitos: a enciclopédia de filosofia de Stanford diz que é cedo para afirmar que a seta termodinâmica é a única que comanda todas.

## 8. Quando a entropia diminui: os teoremas de flutuação

![Figura 5](fig5_flutuacoes.png)

Se a segunda lei é estatística, em sistemas pequenos a entropia deveria às vezes diminuir. Desde os anos 1990, os **teoremas de flutuação** dizem exatamente com que frequência.

**O modelo.** Uma partícula anda num anel de 10 posições, saltando ao acaso: em média, 2 saltos para a frente e 1 para trás por unidade de tempo. É como alguém que dá passos ao acaso num corredor em descida e desce duas vezes mais do que sobe. Cada salto para a frente produz um pouco de entropia no ambiente, e cada salto para trás consome o mesmo tanto.

**O que acontece** (figura 5):
- **Esquerda.** Quanto de entropia cada trajetória produziu, para três durações. Há trajetórias com entropia negativa (à esquerda do zero).
- **Centro.** O teorema diz que produzir uma certa quantidade de entropia é mais provável que consumir a mesma quantidade, por um fator que cresce exponencialmente com essa quantidade. A conta exata confirma isso até o limite de precisão do computador, e um milhão de sorteios por duração também.
- **Direita.** A fração de trajetórias em que a entropia diminuiu é de 18% para a duração mais curta, 15% para a média e 4% para a mais longa. Para durações ainda maiores, cai depressa. Para durações muito curtas, a maioria das trajetórias ainda não saltou e não produziu nada; por isso, a fração atinge o máximo, de 19%, numa duração intermediária.

**No laboratório:**
- em 2002, o grupo de Wang e Evans prendeu uma bolinha microscópica num feixe de laser, arrastou-a dentro da água e observou consumo de entropia por tempos curtos;
- em 2005, o grupo de Collin, Ritort e Bustamante puxou moléculas de RNA com pinças ópticas e confirmou outro teorema de flutuação, o de Crooks.

**O que isso não é:**
- **Não é violação da segunda lei.** Em média, a entropia continua aumentando. Alguns chamaram esses eventos de "violações"; outros, como Nieuwenhuizen e Allahverdyan, dizem que são "uma confirmação da segunda lei". O físico Udo Seifert resume: entendida como afirmação sobre a média, a segunda lei é confirmada por essas relações.
- **Não é prova da segunda lei.** Seifert avisa que esses modelos já têm o acaso, e com ele a irreversibilidade, na própria regra. Por isso, o teorema não deve ser tomado como uma prova fundamental da segunda lei a partir de leis reversíveis.

## 9. O que é estabelecido e o que é interpretação

**Estabelecido:**
- leis do movimento reversíveis (com uma exceção conhecida nas interações fracas, que não foi estudada aqui);
- a entropia fina não muda;
- a entropia de Boltzmann conta maneiras e coincide com a medida em laboratório;
- a segunda lei é estatística, e diminuições pequenas foram medidas;
- recorrências existem, com tempos astronômicos;
- sem condição no passado, leis e contagem retrodizem um passado mais desordenado.

**Explicação padrão:** a direção termodinâmica do tempo vem das leis, da contagem, da lupa e de uma condição de entropia muito baixa no começo.

**Em aberto:**
- o estatuto dessa condição;
- se todas as setas do tempo vêm dela;
- a justificação da lupa;
- a dedução rigorosa da equação de Boltzmann por tempos longos, que foi anunciada mas está em trabalhos que li só pelo resumo.

**Hipótese considerada insatisfatória nas fontes lidas:** o começo ordenado como flutuação de um universo em equilíbrio.

## 10. Uma correção em documentos anteriores

O documento "onde estamos" (seção 5) dizia que a "ponta em branco", o começo de baixa entropia, é a origem da "direção do tempo". O estabelecido é mais restrito: na explicação mais aceita, ela explica a direção **termodinâmica** do tempo, e se as outras direções vêm dela continua em aberto. A frase foi ajustada, com nota. A página inicial do projeto (README) tinha a mesma frase e foi ajustada do mesmo modo.

Os outros documentos conferem com este estudo:
- **"Onde estamos", seção 3.6:** confere; ganhou um parágrafo curto com o que este estudo mostrou.
- **Consolidação, item 12:** confere, e não foi alterado.
- **Documento-base:** confere, e não foi alterado. Ele diz que a seta termodinâmica "tem explicação padrão na Hipótese do Passado, cujo estatuto é debatido".

## 11. O que continua em aberto

1. **O que é a Hipótese do Passado:** lei, fato, algo que pede explicação, ou ideia mal definida.
2. **Se todas as setas do tempo** (memória, causa e efeito) se reduzem à termodinâmica.
3. **Como justificar a lupa** e a suposição de que os sistemas reais misturam.
4. **A dedução rigorosa da equação de Boltzmann por tempos longos:** anunciada em 2024–2025; quando consultei, o arXiv não indicava publicação em revista.

## 12. Perguntas para levar a uma pessoa da área

1. Está certo dizer que a condição de baixa entropia no passado é necessária sobretudo para entender o passado, e não para prever o futuro (seção 7)? Ou há quem defenda que ela também é necessária para prever?
2. A estimativa de Lebowitz para um mol (um 1 seguido de 10²⁰ zeros) é deliberadamente grosseira, ou há um motivo físico para ela ser menor que a conta direta (um 1 seguido de 1,8 × 10²³ zeros)?
3. A urna de Ehrenfest e a partícula no anel já têm o acaso na regra. Usá-las para ilustrar a direção do tempo pode induzir a algum erro conceitual?
4. A dedução de Deng, Hani e Ma é aceita pela comunidade? Já foi publicada?
5. A frase ajustada no "onde estamos" ("a direção termodinâmica do tempo, na explicação mais aceita") está correta?

## 13. Quanto confiar

- **Cálculos:**
  - Cada resultado foi obtido por dois caminhos, que concordaram. Isso pega erro de programação, mas não erro na montagem, e fui eu que fiz todos os caminhos.
  - Os 50 critérios de sucesso foram escritos antes da primeira execução e todos são cumpridos na versão final.
  - Nas primeiras execuções, apareceram dois erros de montagem, apontados pelo próprio script. Na urna, saindo de "todas em B", em 22 passos só se chega a números pares de bolas, e o "presente" com 15 bolas era impossível: passou-se a 23 passos. No mapa do gato, o computador voltava quase exatamente sem nenhum empurrão, por causa do jeito como guarda os números: acrescentou-se o empurrão de um trilionésimo. Nos dois casos, o critério de sucesso não mudou.
- **Conteúdo:**
  - É física estabelecida: Boltzmann e Gibbs, no século 19 e começo do 20; os modelos dos Ehrenfest (1907) e de Kac (1956); os teoremas de flutuação, dos anos 1990 e 2000, confirmados em laboratório.
  - O risco maior está na seção 7, que entra na filosofia da Hipótese do Passado.
- **Leitura:**
  - Lebowitz, Goldstein, Gottwald e Oliver, e Seifert foram lidos em parte, no texto completo dos artigos.
  - Quatro verbetes da enciclopédia de filosofia de Stanford foram lidos por uma ferramenta que devolve trechos curtos; um deles (Frigg e Werndl), na íntegra.
  - Deng, Hani e Ma, Earman, Wald e os dois experimentos foram lidos só pelo resumo.
  - Boltzmann, Loschmidt, Zermelo, Kac, Albert, Feynman e Penrose foram citados por meio de outros autores, sem leitura dos originais.
  - Alguns números e propriedades vieram da Wikipedia.
- **Sem revisão.** Nenhuma pessoa da área revisou o estudo.

## 14. Fontes

As referências completas, com o que foi lido de cada uma, estão na seção 10 da versão técnica. As principais:

- Gottwald, G. A. e Oliver, M. "Boltzmann's Dilemma: An Introduction to Statistical Mechanics via the Kac Ring". SIAM Review 51, 613 (2009). https://doi.org/10.1137/070705799
- Lebowitz, J. L. "Statistical mechanics: a selective review of two central issues". Reviews of Modern Physics 71, S346 (1999). https://arxiv.org/abs/math-ph/0010018
- Goldstein, S. "Boltzmann's approach to statistical mechanics" (2001). https://arxiv.org/abs/cond-mat/0105242
- Frigg, R. e Werndl, C. "Philosophy of Statistical Mechanics". Stanford Encyclopedia of Philosophy (2023). https://plato.stanford.edu/entries/statphys-statmech/
- "Thermodynamic Asymmetry in Time". Stanford Encyclopedia of Philosophy (revisão de 2026). https://plato.stanford.edu/entries/time-thermo/
- "The Ergodic Hierarchy". Stanford Encyclopedia of Philosophy (revisão de 2025). https://plato.stanford.edu/entries/ergodic-hierarchy/
- Seifert, U. "Stochastic thermodynamics, fluctuation theorems, and molecular machines". Reports on Progress in Physics 75, 126001 (2012). https://arxiv.org/abs/1205.4176
- Bellman, R. e Harris, T. E. "Recurrence times for the Ehrenfest model". Pacific Journal of Mathematics 1, 179 (1951). https://msp.org/pjm/1951/1-2/pjm-v1-n2-p03-s.pdf
- Wang, G. M. et al. "Experimental demonstration of violations of the second law of thermodynamics for small systems and short time scales". Physical Review Letters 89, 050601 (2002).
- Collin, D. et al. "Verification of the Crooks fluctuation theorem and recovery of RNA folding free energies". Nature 437, 231 (2005). https://doi.org/10.1038/nature04061
- Deng, Y., Hani, Z. e Ma, X. "Long time derivation of the Boltzmann equation from hard sphere dynamics" (2024). https://arxiv.org/abs/2408.07818
- Earman, J. "The 'Past Hypothesis': Not even false". Studies in History and Philosophy of Modern Physics 37, 399 (2006). https://doi.org/10.1016/j.shpsb.2006.03.002
- Wald, R. M. "The arrow of time and the initial conditions of the universe" (2005). https://arxiv.org/abs/gr-qc/0507094
