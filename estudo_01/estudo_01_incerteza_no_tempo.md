# Estudo 01 — O que significa incerteza no tempo?

Versão em linguagem simples. A versão técnica, com fórmulas e métodos, está em estudo_01_tecnico.md.

27 de novembro de 2026. Primeiro estudo do projeto, em linguagem simples.

## 1. A pergunta

> Uma partícula quântica fica "espalhada" no espaço até ser medida. Ela pode ficar espalhada também no tempo?

## 2. Resposta curta

**Sim, existe incerteza quântica ligada ao tempo, e ela já foi vista em laboratório. Mas ela não é um segundo tipo de "nuvem", independente da nuvem no espaço. E a comparação "posição ↔ tempo" esconde uma confusão que vale desfazer.**

## 3. O que a física diz

### 3.1 A fenda dupla, agora no tempo

Na experiência clássica da fenda dupla, uma partícula encontra duas aberturas lado a lado. Se não há como saber por qual ela passou, aparece um padrão de listras (franjas) no anteparo. As listras são o sinal de que as duas possibilidades "se combinaram".

A versão temporal troca as duas aberturas no espaço por **duas janelas no tempo**: a partícula pode ter saído (ou passado) num instante ou num instante um pouco depois. Se não há como saber em qual dos dois, as listras aparecem de novo. Só que agora elas aparecem na **energia** da partícula, não na posição.

Isso foi feito de verdade:

| Experimento | O que interferiu | As "janelas no tempo" | Onde apareceram as listras |
|---|---|---|---|
| Szriftgiser e colegas, 1996 | Átomos lentos de césio | Um espelho para átomos, ligado por instantes curtos | Na energia dos átomos |
| Lindner e colegas, 2005 | Elétrons arrancados de átomos por um laser | Uma ou duas janelas de duração de attossegundos (bilionésimos de bilionésimo de segundo) dentro do pulso de laser | Na energia dos elétrons |
| Tirole e colegas, 2023 | Luz de laser | Um espelho que "liga" duas vezes, com intervalo de centenas de femtossegundos | Na cor (frequência) da luz |

Dois cuidados:

- O experimento de 2023 usou luz comum de laser, não fótons um a um. Ele mostra o comportamento de onda da luz no tempo. Não é, por si, uma demonstração de efeito quântico de partícula única.
- O de 2005, com elétrons, é o mais próximo da sua pergunta. O resumo do artigo diz que a nitidez das listras muda conforme há ou não informação sobre "por qual janela" o elétron saiu, exatamente como na fenda dupla comum.

A previsão teórica é mais antiga: em 1952, o físico Marcos Moshinsky calculou que abrir de repente uma "porta" para um feixe de partículas produz, no tempo, o mesmo tipo de ondulação que a luz produz ao passar pela borda de um obstáculo. Ele chamou isso de "difração no tempo".

### 3.2 Então a partícula tem uma nuvem no tempo?

**Tem incerteza sobre *quando um evento acontece*:** quando o elétron saiu do átomo, quando a partícula chegou ao detector, quando o átomo decaiu. Isso é real e mensurável.

**Mas essa incerteza não é um ingrediente novo.** Ela vem de coisas que a teoria já tem: a nuvem no espaço e a variedade de velocidades da partícula. O cálculo da seção 5.2 mostra isso.

### 3.3 A confusão escondida na pergunta

A pergunta original compara "posição" com "tempo". O físico Jan Hilgevoord argumenta que essa comparação mistura duas coisas diferentes:

- **As coordenadas do palco:** o "onde" e o "quando" do espaço-tempo. São só as marcações do mapa. Nenhuma das duas é quântica na teoria usual.
- **As propriedades da partícula:** a posição *da partícula* é uma propriedade dela, e essa é quântica (tem nuvem).

A comparação justa, segundo ele, é:

| | Coordenada do palco | Propriedade de um objeto |
|---|---|---|
| Espaço | o "onde" do mapa | a posição da partícula |
| Tempo | o "quando" do mapa | **a leitura de um relógio** |

Ou seja: a partícula tem uma propriedade "posição", mas não carrega uma propriedade "tempo". O equivalente temporal da posição da partícula seria o ponteiro de um relógio que ela levasse consigo. E relógios quânticos, esses sim, podem ter leitura incerta e ficar em superposição.

Essa é a ponte para o Estudo 03 (tempo surgindo de dentro): lá, o "tempo" é justamente a leitura de um relógio quântico que faz parte do universo.

**Atenção:** a visão mais repetida nos livros é que "o tempo é tratado de forma diferente da posição na teoria quântica". Hilgevoord cita essa visão para discordar dela: para ele, a diferença é só aparente, pelo motivo acima. É uma posição defendida em artigos sérios, mas não é consenso. Li apenas o resumo do artigo dele.

## 4. As três caixas

**Estabelecido**
- Alternativas em instantes diferentes podem interferir entre si. Há experimentos com átomos e com elétrons.
- A incerteza no tempo e a incerteza na energia andam juntas: quanto mais curta a janela de tempo, mais espalhada a energia.
- Não existe uma única regra de incerteza tempo–energia com o mesmo status da regra posição–velocidade. Há várias, cada uma para um tipo de situação (segundo o físico Paul Busch).

**Interpretação**
- Se a diferença de tratamento entre tempo e posição na teoria é profunda ou só aparente (a posição de Hilgevoord).

**Em aberto**
- Qual é a definição correta de "instante de chegada" de uma partícula. Há mais de uma proposta, e elas dão resultados quase iguais nos casos simples, mas não idênticos.
- Se tratar o próprio tempo do universo como quântico leva a alguma previsão nova.

## 5. Os cálculos

Fiz dois cálculos em computador. O código está em calculos_estudo_01.py, nesta pasta. Cada cálculo foi feito por dois caminhos independentes, e os resultados coincidiram.

### 5.1 Fenda dupla no tempo

![Fenda dupla no tempo](fig1_fenda_dupla_no_tempo.png)

- **Esquerda:** as duas janelas no tempo.
- **Direita, linha azul:** o que se mede na energia quando não há como saber por qual janela a partícula passou. Aparecem as listras.
- **Linha vermelha tracejada:** o mesmo, quando se sabe por qual janela ela passou. As listras somem.
- **Linha cinza pontilhada:** uma janela só. Sem listras.

A distância entre as listras depende só do intervalo entre as janelas: janelas mais afastadas no tempo dão listras mais juntas na energia. É o mesmo comportamento que os experimentos de 2005 e 2023 relatam.

**Conferência:** o resultado numérico coincidiu com a fórmula conhecida, e o espaçamento das listras saiu igual ao previsto (0,6283 nas unidades do cálculo).

### 5.2 Quando a partícula chega?

Uma partícula é lançada em direção a um detector distante. Uma bolinha comum chegaria num instante exato (20, nas unidades do cálculo). A partícula quântica chega num instante incerto:

![Tempo de chegada](fig2_tempo_de_chegada.png)

As três curvas são a mesma partícula, com a mesma velocidade média, mudando só o tamanho da nuvem no espaço no momento do lançamento:

- **Nuvem muito estreita (vermelha):** chegada muito incerta, entre 14 e 35. Uma nuvem estreita no espaço obriga a partícula a ter velocidades muito variadas, e isso espalha a chegada.
- **Nuvem larga (verde):** chegada entre 17 e 23. A própria nuvem é comprida e demora a passar pelo detector.
- **Nuvem média (azul):** a mais precisa das três, entre 19 e 21. A melhor de todas, um pouco mais larga que esta, quase não melhora: o espalhamento cai de 1,0 para 0,9.

**O que isso mostra:** a incerteza no instante de chegada é inteiramente explicada pela nuvem no espaço e pela variedade de velocidades. Não foi preciso supor uma "nuvem no tempo" separada. E há um limite: entre nuvens desse tipo e com essa velocidade média, nenhuma dá chegada exata. A versão técnica (estudo_01_tecnico.md) mostra a fórmula desse limite.

**Conferência:** os dois métodos de cálculo diferiram em menos de uma parte em dez milhões, e as probabilidades somaram 1 (99,8% no caso da nuvem estreita, porque uma pequena parte chega depois do intervalo calculado).

**Limite do cálculo:** usei a definição mais comum de "instante de chegada" (o fluxo de probabilidade passando pelo detector). Ela é uma boa aproximação neste caso, mas não é a única definição possível.

## 6. Fontes

Conferidas na internet em 27/11/2026. Para as quatro primeiras, o resumo foi lido em bases de dados (arXiv, OpenAlex, Crossref); o texto completo não foi lido.

- Moshinsky, M. "Diffraction in Time". Physical Review 88, 625 (1952). https://doi.org/10.1103/PhysRev.88.625
- Szriftgiser, P. e outros. "Atomic Wave Diffraction and Interference Using Temporal Slits". Physical Review Letters 77, 4 (1996). https://doi.org/10.1103/PhysRevLett.77.4
- Lindner, F. e outros. "Attosecond Double-Slit Experiment". Physical Review Letters 95, 040401 (2005). https://arxiv.org/abs/quant-ph/0503165
- Tirole, R. e outros. "Double-slit time diffraction at optical frequencies". Nature Physics 19, 999 (2023). https://arxiv.org/abs/2206.04362
- Hilgevoord, J. "Time in quantum mechanics". American Journal of Physics 70, 301 (2002). https://doi.org/10.1119/1.1430697
- Busch, P. "The Time-Energy Uncertainty Relation". https://arxiv.org/abs/quant-ph/0105049
- Hilgevoord, J. e Uffink, J. "The Uncertainty Principle". Stanford Encyclopedia of Philosophy. https://plato.stanford.edu/entries/qt-uncertainty/

## 7. O que isso muda na sua hipótese

1. **A intuição inicial tinha fundamento.** Há algo quântico acontecendo "no tempo": alternativas em instantes diferentes se combinam, e isso foi medido.
2. **A forma da pergunta precisa de ajuste.** A partícula não tem uma "posição no tempo" como tem uma posição no espaço. O que pode ser incerto no tempo são eventos (quando algo acontece) e relógios (o que o ponteiro marca).
3. **Nada aqui aponta para viagem ao passado ou influência do futuro.** A fenda dupla temporal é a combinação de duas possibilidades sobre *quando* algo ocorreu, não uma partícula indo e voltando no tempo.
4. **O caminho mais promissor para a ideia maior passa pelos relógios.** Se o tempo que vivemos é a leitura de relógios que fazem parte do universo, e relógios são objetos quânticos, a pergunta "o tempo pode ser quântico?" ganha um sentido preciso. É o tema do Estudo 03.

## 8. Quanto confiar

- Os experimentos existem e os resumos dizem o que está na tabela. Não li os artigos completos.
- Os cálculos foram conferidos por dois métodos cada, mas por mim mesmo. Nenhuma pessoa da área os revisou.
- A seção 3.3 apresenta o argumento de um autor, a partir do resumo do artigo. É a parte que mais merece ser lida no original ou perguntada a um físico.
