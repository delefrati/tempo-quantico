# Estudo 05 — Por que só lembramos do passado e sentimos um "agora"?

Versão em linguagem simples. A versão técnica, com fórmulas e métodos, está em estudo_05_tecnico.md.

27 de novembro de 2026.

## 1. A pergunta

Os estudos 03 e 04 chegaram ao mesmo ponto por caminhos diferentes: os registros. Num universo que existe por inteiro, o passado só aparece como registro presente, e histórias só valem como fatos quando deixam registro. Sobram duas perguntas:

> Se as leis da física funcionam igual nos dois sentidos do tempo, por que existem registros do passado e não do futuro?
>
> Se todos os instantes existem igualmente, por que sentimos um "agora"?

## 2. Resposta curta

- **As leis não distinguem passado de futuro. O que distingue é que o universo começou "em branco".** Registros se formam a partir do lado em que as coisas estavam limpas e ordenadas. Chamamos esse lado de passado.
- **Lembrar tem um custo.** Para registrar algo é preciso uma página em branco, e páginas em branco são um recurso que se gasta. É isso que liga a memória à direção do tempo.
- **O "agora" não é uma propriedade do universo.** Segundo o físico James Hartle, é o modo como seres que coletam e usam informação se organizam. Num universo parado, cada instante traz consigo as suas próprias lembranças, e por isso cada um parece ser "o presente".

## 3. A ideia central: o estado pronto

Uma balança só mede o seu peso se estava no zero antes de você subir. O número que ela mostra depois é um registro, e ele só vale porque se sabe como ela estava antes. O mesmo acontece com um filme fotográfico virgem, com a areia lisa antes de uma pegada e com uma página em branco antes de uma anotação.

Os físicos chamam isso de estado pronto. A explicação mais aceita para a memória diz o seguinte:

- O universo começou num estado extremamente ordenado. Essa suposição é chamada de Hipótese do Passado.
- Esse começo funciona como o estado pronto do mundo inteiro. É ele que permite que o presente tenha marcas do passado e não tenha marcas do futuro.

Neste estudo, o estado pronto aparece como um caderno de anotações em branco.

## 4. O que os cálculos mostraram

Cada resultado foi obtido por dois caminhos diferentes, que coincidiram. O código está em calculos_estudo_05.py.

### 4.1 O caderno informa sobre o lado em que estava em branco

Montei um universo de brinquedo com três ingredientes:

- **Um mundo** que muda ao acaso de vez em quando.
- **Um caderno** que anota o estado do mundo a cada passo.
- **Uma lei** que funciona exatamente igual para a frente e para trás.

Rodei esse universo de duas formas. Na primeira, o caderno está em branco no começo. Na segunda, a lei é a mesma, mas o caderno está em branco no fim. Em cada caso perguntei: parado no passo 4, o que o caderno diz sobre o mundo em cada um dos outros passos?

![O caderno e a fronteira](fig1_caderno_e_fronteira.png)

- **Caderno em branco no começo (esquerda):** o caderno sabe tudo sobre os passos anteriores e quase nada sobre os seguintes. Sobre o passo 5 ele permite um palpite que acerta 27% do que há para saber; sobre o passo 8, só 1%. É o nosso mundo: lembra-se do passado e mal se adivinha o futuro.
- **Caderno em branco no fim (direita):** o resultado se inverte. O caderno sabe tudo sobre os passos seguintes e quase nada sobre os anteriores.

A lei é a mesma nos dois casos. O que decide de que lado ficam as lembranças é o lado em que o caderno estava em branco. Um ser que vivesse no segundo universo chamaria de "passado" o que nós chamamos de "futuro", e não notaria diferença.

Para esse ser, nada pareceria estar ao contrário:

- **O que se inverte é o pacote inteiro, não só o pensar.** Memória, pensamento, envelhecimento e xícaras quebrando dependem todos do mesmo desnível entre ordem e desordem. Por isso ele veria tudo do jeito comum: as pessoas nascem, envelhecem e morrem, o barro vira xícara e a xícara se quebra.
- **A pergunta "isto é uma lembrança do passado ou do futuro?" não tem resposta absoluta.** "Passado" significa o lado de que se tem registros. Só um observador com a direção oposta diria que ali tudo corre de trás para a frente, e o primeiro diria o mesmo do segundo.

É como "em cima" e "embaixo" na Terra. Uma pessoa no Brasil e outra no Japão sentem, cada uma, que "embaixo" é para o lado dos próprios pés, e nenhuma está de cabeça para baixo em sentido absoluto. "Embaixo" é definido pela gravidade local, assim como "passado" é definido pelo lado em que o caderno estava em branco.

O universo de brinquedo não tem seres pensantes, então essa conclusão não sai do cálculo. Ela vem de Hartle: para ele, um robô com a seta do tempo invertida exigiria inverter também a seta do ambiente que ele observa, o que é possível em princípio. A conclusão supõe que pensar é um processo físico como os outros (ver seção 5, item 2).

Dois testes complementam o resultado:

- **Lembrança é robusta, "premonição" não.** No primeiro universo, perturbei o mundo no passo 4 e deixei a lei seguir. As lembranças continuaram 100% corretas, e os registros novos também. No segundo, a mesma perturbação fez todas as páginas "do futuro" passarem a errar: acerto de 0%. É o argumento de Mlodinow e Brun: uma memória do futuro só funcionaria se estivesse ajustada de antemão, nos mínimos detalhes, ao que vai acontecer.
- **Em branco nas duas pontas, nada acontece.** Exigi o caderno em branco no começo e no fim. Das 256 histórias possíveis, só uma sobrevive: aquela em que o mundo nunca muda. Isso repete o que o Estudo 04 encontrou em Gell-Mann e Hartle: um universo amarrado demais nas duas pontas não tem história.

### 4.2 Lembrar gasta páginas em branco

![Página em branco](fig2_pagina_em_branco.png)

- **Esquerda:** quanto maior a chance de a página já estar rabiscada, pior o registro. Com a página limpa, a fidelidade é de 100%. Com 10% de chance de rabisco, cai para 53%. Com 50%, o registro não vale nada.
- **Direita, linha laranja:** um observador que escreve sempre por cima da mesma página, sem apagar, só acerta o primeiro registro. Os seguintes se misturam com os antigos e se perdem.
- **Direita, linha azul:** se ele troca a página usada por uma em branco a cada vez, os registros são perfeitos, mas só enquanto o estoque dura. Com 3 páginas em branco, o quarto registro já falha.

No cálculo, cada página trocada joga 1 bit de desordem no estoque. Isso corresponde a um resultado clássico da física da computação, de Rolf Landauer e Charles Bennett:

- Copiar uma informação para uma página em branco pode ser feito sem custo.
- O custo inevitável está em apagar o registro para abrir espaço para o próximo.
- Bennett acrescenta que uma fita cheia de zeros, isto é, de páginas em branco, tem valor de combustível.

O custo de apagar foi medido em laboratório em 2012.

É essa a ligação entre memória e direção do tempo. Para continuar registrando, um ser precisa gastar ordem e produzir desordem, e isso só é possível no sentido em que a desordem do mundo aumenta.

### 4.3 No universo parado, cada instante traz o seu caderno

Voltei ao universo parado do Estudo 03 (relógio, seta quântica e memória) e coloquei três registros em vez de um.

![Cada tique traz o seu caderno](fig3_cada_tique_seu_caderno.png)

- **Esquerda:** o universo inteiro não muda. Mesmo assim, em cada leitura do relógio o caderno tem um número diferente de páginas escritas: nenhuma nos primeiros tiques, depois uma, duas, três. Em cada tique, o conteúdo do caderno é exatamente a história que a física comum diz ter acontecido antes. A diferença entre os dois cálculos fica na 14ª casa decimal.
- **Direita:** a mesma construção admite a solução espelhada, com o caderno em branco no último tique. Nela, cada instante "guarda" o que vai acontecer nos tiques seguintes.

Duas conclusões:

- **Todos os instantes existem de uma vez, e cada um carrega as próprias lembranças.** Em cada tique há um caderno que conta uma história coerente até ali e nada depois. Por isso cada instante parece ser "o presente", sem que nada precise percorrer os instantes um a um.
- **O universo parado não escolhe a direção.** As duas soluções são igualmente válidas na matemática. Mais uma vez, o que decide é de que lado o caderno está em branco.

A ideia de instantes que carregam os próprios registros foi proposta pelo físico Julian Barbour em 1994, com o nome de "cápsulas do tempo": configurações do universo que contêm registros coerentes entre si e por isso parecem ter um passado. Barbour sugere que a aparência de tempo e de história vem toda daí. Ele mesmo apresenta isso como algo a demonstrar, não como resultado.

### 4.4 Por que o registro mais recente vira "o presente"

Se o caderno guarda muitos instantes, por que sentimos um só como "agora"? Hartle responde com um robô imaginário:

- O robô guarda uma fila de imagens do ambiente. A mais recente fica numa posição especial.
- Para decidir o que fazer, ele usa diretamente só a imagem mais recente. As antigas entram apenas como um resumo.
- "Sentir o presente" é usar a imagem mais recente para agir. "Lembrar" é ter acesso às antigas. O "passar do tempo" é a informação entrando e saindo da posição especial.

Hartle descreve robôs organizados de outros jeitos, como um que age sempre com base numa imagem atrasada. Segundo ele, as leis da física não proíbem nenhum deles, mas a evolução não os favoreceria. O exemplo dele é um sapo caçando uma mosca: ele precisa da posição atual da mosca, não de onde ela estava dez segundos atrás.

Calculei o tamanho dessa desvantagem no universo de brinquedo:

![Dado recente](fig4_dado_recente.png)

Um agente que tenta prever o passo seguinte acerta 80% das vezes com o registro mais recente. Com um registro um passo mais velho, acerta 68%. Com seis passos de atraso, 51%, quase o mesmo que jogar uma moeda.

## 5. O que fica sem resposta

1. **Por que o universo começou em branco.** A Hipótese do Passado é uma suposição que faz tudo funcionar. Ela mesma não tem explicação aceita.
2. **Se isso explica toda a nossa experiência do tempo.** Os cálculos tratam de registros e de previsão, não da sensação de o tempo passar. A enciclopédia de filosofia que consultei registra que há autores que contestam que a Hipótese do Passado dê conta dessa parte.
3. **Se a física quântica acrescenta algo.** Lorenzo Maccone propôs em 2009 que processos em que a desordem diminui não deixam registro, e que por isso nunca os vemos. Jennings e Rudolph apontaram uma falha. Na réplica, Maccone manteve o argumento central, mas reconheceu que ainda é preciso supor à parte o começo ordenado.
4. **Se a ideia de Barbour se sustenta.** Falta mostrar que o estado do universo de fato se concentra em instantes com registros coerentes.
5. **Se poderiam existir regiões com o tempo ao contrário.** O Estudo 04 mostrou que duas pontas totalmente amarradas dão um universo sem história. Mas Lawrence Schulman construiu um modelo em que dois sistemas fracamente ligados mantêm direções opostas. A possibilidade existe em princípio, e não há indício de que ocorra.

## 6. Estabelecido, interpretação, em aberto

**Estabelecido**
- Um registro fiel exige um estado pronto, isto é, uma página em branco.
- Apagar registros tem um custo mínimo em desordem, já medido em laboratório.
- Com leis iguais nos dois sentidos, a direção em que há registros é fixada pela condição de contorno, não pela lei.

**Interpretação**
- Que o "agora" seja só o modo de organização de seres que usam informação (Hartle).
- Que a experiência de tempo venha inteiramente de registros contidos em cada instante (Barbour).

**Em aberto**
- A origem do começo ordenado do universo.
- Se essa explicação cobre a sensação de passagem do tempo.
- Se a concentração em "cápsulas do tempo" pode ser demonstrada.

## 7. O que isso muda na sua hipótese

1. **A parte "os observadores experimentam o tempo de dentro" ganhou um mecanismo.** Num todo que não muda, cada instante contém registros dos instantes de um lado e nenhum dos do outro. Isso basta para produzir lembrança, e a utilidade do dado mais recente explica o "agora".
2. **A hipótese precisa de um ingrediente que não estava nela: uma ponta especial.** A direção do tempo não sai das leis nem do universo parado. Ela vem de uma das pontas estar "em branco". Passado e futuro não entram na conta em pé de igualdade.
3. **Amarrar as duas pontas esvazia a história.** Com o caderno em branco no começo e no fim, sobra um mundo em que nada acontece. É o mesmo limite que o Estudo 04 encontrou para condições finais muito restritivas.
4. **A questão dos registros como origem da direção causal fica respondida pela física atual.** O documento técnico da hipótese perguntava se a distribuição de registros contribuiria para a assimetria entre causa e efeito, além da termodinâmica. Pelo que este estudo encontrou, os registros não criam a direção: registros e direção vêm os dois do começo em branco. Não vejo motivo para manter essa pergunta como hipótese separada.

   **Revisão feita no Estudo 06.** Depois de ler por inteiro um artigo de Emily Adlam, retiro a última frase. Ela defende que são as lembranças do agente que definem a direção dele, e que a exigência de nunca haver contradições proíbe agir sobre esse lado. Nessa posição, os registros têm um papel próprio, que não se reduz ao aumento da desordem. Não é exatamente a pergunta original, que falava da quantidade de registros, mas é motivo para mantê-la aberta. Ver Estudo 06, seção 4.5.
5. **O "agora" não precisa ser explicado pela hipótese.** Se Hartle estiver certo, ele é uma característica de quem observa, não do universo.

## 8. Fontes

Conferidas em 27/11/2026 em bases bibliográficas e páginas de editoras. A versão técnica indica o que foi lido de cada uma.

- Hartle, J. B. "The physics of now". American Journal of Physics 73, 101 (2005). https://arxiv.org/abs/gr-qc/0403001
- Mlodinow, L. e Brun, T. A. "Relation between the psychological and thermodynamic arrows of time". Physical Review E 89, 052102 (2014). https://arxiv.org/abs/1310.1095
- Rovelli, C. "Memory and Entropy". Entropy 24, 1022 (2022). https://doi.org/10.3390/e24081022
- Callender, C. "Thermodynamic Asymmetry in Time". Stanford Encyclopedia of Philosophy (revisão de 2026). https://plato.stanford.edu/entries/time-thermo/
- Albert, D. Z. *Time and Chance*. Harvard University Press, 2000.
- Landauer, R. "Irreversibility and Heat Generation in the Computing Process". IBM Journal of Research and Development 5, 183 (1961). https://doi.org/10.1147/rd.53.0183
- Bennett, C. H. "The thermodynamics of computation—a review". International Journal of Theoretical Physics 21, 905 (1982). https://doi.org/10.1007/BF02084158
- Bérut, A. e outros. "Experimental verification of Landauer's principle linking information and thermodynamics". Nature 483, 187 (2012). https://doi.org/10.1038/nature10872
- Barbour, J. B. "The timelessness of quantum gravity: II. The appearance of dynamics in static configurations". Classical and Quantum Gravity 11, 2875 (1994). https://doi.org/10.1088/0264-9381/11/12/006
- Maccone, L. "Quantum Solution to the Arrow-of-Time Dilemma". Physical Review Letters 103, 080401 (2009). https://arxiv.org/abs/0802.0438. Réplica às críticas: https://arxiv.org/abs/0912.5394
- Schulman, L. S. "Opposite Thermodynamic Arrows of Time". Physical Review Letters 83, 5419 (1999). https://arxiv.org/abs/cond-mat/9911101
- Para leitura sem matemática: Rovelli, C. *A ordem do tempo*. Objetiva, 2018. Os capítulos 11 e 12 tratam de vestígios e de memória. Não encontrei edição brasileira dos livros de Barbour (*The End of Time*) nem de Sean Carroll (*From Eternity to Here*).

## 9. Quanto confiar

- **Cálculos:** cada um foi feito por dois caminhos diferentes, que coincidiram. Isso pega erro de programação, mas não erro na montagem do modelo: os dois caminhos partem do mesmo modelo, e fui eu que fiz ambos. Nenhuma pessoa da área revisou.
- **Os universos de brinquedo são simples de propósito:** um mundo de uma só variável e um caderno. Eles mostram a lógica do argumento, não que o universo real funcione assim.
- **Seções 4.1 e 4.2:** ilustram ideias estabelecidas na literatura. São as partes mais seguras.
- **Seção 4.3:** a montagem é minha. A ligação com as "cápsulas do tempo" de Barbour é uma leitura minha a partir do resumo do artigo dele.
- **Seção 4.4:** o robô e o exemplo do sapo são de Hartle, que os apresenta como especulação. O cálculo do acerto é meu e só quantifica a ideia.
- **Seção 7, item 4:** era uma avaliação minha, e já foi revista uma vez, depois da leitura de um artigo no Estudo 06. Continua valendo a recomendação de ouvir um físico.
- **Literatura:** os artigos existem e dizem o que relatei. De alguns deles (Hartle, Mlodinow e Brun, Bennett, a réplica de Maccone e o verbete da enciclopédia), uma busca automatizada leu o texto completo; dos demais, só o resumo.
