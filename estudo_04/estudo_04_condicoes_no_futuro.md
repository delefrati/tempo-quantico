# Estudo 04 — O futuro pode entrar na conta sem mandar mensagens ao passado?

Versão em linguagem simples. A versão técnica, com fórmulas e métodos, está em estudo_04_tecnico.md.

27 de novembro de 2026. Este estudo inclui, na seção 3, o que seria o Estudo 02 (histórias em vez de instantes).

## 1. A pergunta

A sua hipótese diz que passado e futuro participam juntos da determinação da realidade. Este estudo pergunta duas coisas:

> A física permite que o futuro entre na conta?
>
> Se permite, isso significa que o futuro influencia o passado?

## 2. Resposta curta

- **A física pode ser escrita com histórias inteiras e com condições no começo e no fim.** Para a física comum, isso dá exatamente os mesmos resultados da conta "instante a instante".
- **Saber como algo terminou muda o que se pode dizer sobre o meio.** Mas isso é separar resultados depois, não mexer no passado. Não serve para mandar mensagem, e os experimentos famosos de "escolha atrasada" não mostram o futuro alterando o passado.
- **Tudo muda se o fim for imposto pela natureza, como lei.** Aí uma escolha feita depois mudaria, sim, resultados anteriores, e mensagens ao passado seriam possíveis em princípio. Os físicos que estudaram essa ideia concluem que nada no que observamos pede uma condição final desse tipo.

## 3. Antes: histórias em vez de instantes

Há duas formas de calcular o que uma partícula quântica faz:

- **Instante a instante:** parte-se do estado inicial e avança-se passo a passo.
- **Por histórias:** listam-se todos os caminhos possíveis do começo ao fim, cada um com um número associado (a amplitude), e somam-se esses números.

Em 1948, Richard Feynman mostrou que a segunda forma é, nas palavras dele, "matematicamente equivalente" à primeira.

Refiz a conta num caso pequeno: uma partícula que pula entre 5 casas dispostas em círculo, durante 6 passos.

![Histórias](fig1_historias.png)

**Gráfico da esquerda.** As barras são a conta passo a passo. Os pontos são a soma de todas as 15.625 histórias possíveis. Os dois resultados coincidem até a 14ª casa decimal.

**Gráfico da direita.** Aqui aparece a parte estranha. Uma história sozinha não tem uma chance própria, como teria um caminho num jogo de dados:

- As amplitudes de histórias diferentes podem se reforçar ou se cancelar. Isso é a interferência.
- Por isso, somar "as chances de cada história" dá o resultado errado. No cálculo, o erro chega a 18 pontos percentuais.
- A situação muda se o caminho deixar um registro. Com um registro de onde a partícula estava no passo 3, as histórias param de interferir e passam a se comportar como alternativas comuns. O resultado final também muda: a chance de terminar na casa 0 cai de 48% para 30%.

O que isso significa:

- "Todas as histórias" é uma forma de calcular. Se cada uma delas existe de verdade é interpretação.
- Histórias só se comportam como fatos quando deixam registro. É a segunda vez que os registros aparecem como peça central; a primeira foi no Estudo 03.
- A pergunta do antigo Estudo 02 fica respondida: descrever por histórias não é fisicamente diferente de descrever instante a instante. A diferença só aparece se for acrescentada uma condição no fim, que é o assunto do restante deste estudo.

## 4. Condições no começo e no fim

Em 1964, Aharonov, Bergmann e Lebowitz mostraram que a regra quântica pode ser escrita de forma simétrica no tempo: dá-se como o sistema começou e como terminou, e a regra diz o que se encontra no meio.

Eles também disseram de onde vem a assimetria a que estamos acostumados. Ela não está na regra. Está no que conseguimos fazer:

- **O começo nós preparamos.** Dá para montar o experimento no estado que quisermos.
- **O fim nós não escolhemos.** Só dá para esperar o resultado e ficar com os casos que terminaram do jeito desejado. Isso se chama pós-seleção.

Uma comparação: uma professora escolhe quem entra no curso, mas não escolhe quem passa na prova final. Depois da prova, ela pode olhar só para os aprovados e notar que eles iam melhor nas provas do meio do ano. A prova final não causou as notas anteriores. Foi a separação que criou o padrão.

## 5. O que os cálculos mostraram

Cada resultado foi obtido por dois caminhos diferentes, que coincidiram. O código está em calculos_estudo_04.py.

### 5.1 A "borracha quântica": a escolha feita depois não muda o que já aconteceu

Este é o experimento mais citado como prova de que "o futuro muda o passado". Ele foi feito em 2000 por Yoon-Ho Kim e colegas:

- Criam-se pares de fótons (partículas de luz) emaranhados.
- Um fóton de cada par vai para uma tela, passando por duas fendas. O outro, o parceiro, carrega a informação de por qual fenda o primeiro passou.
- Depois que o primeiro fóton já foi registrado na tela, decide-se o que fazer com o parceiro: ler a informação da fenda ou apagá-la.

A versão popular diz que, ao apagar a informação depois, faz-se o primeiro fóton "ter se comportado como onda" no passado. Simulei o experimento na ordem em que as coisas acontecem: primeiro o registro na tela, depois a escolha.

![Borracha quântica](fig2_borracha_quantica.png)

- **Esquerda, todos os fótons.** O padrão na tela é o mesmo borrão sem listras, qualquer que seja a escolha feita depois. No cálculo exato, a diferença entre as duas escolhas é zero. Na simulação com 600 mil fótons, ela fica dentro do ruído estatístico.
- **Direita, os mesmos fótons, separados pelo resultado do parceiro.** Quando a informação é apagada, o parceiro dá um de dois resultados. Separando os pontos da tela por esse resultado, aparecem listras num grupo (azul) e listras invertidas no outro (laranja). Somados, os dois grupos voltam ao borrão (cinza).

Os pontos na tela já estavam lá. A escolha posterior só decide em que pilhas eles serão separados. Quem olha a tela sozinho vê sempre o mesmo borrão e não tem como saber qual escolha foi feita, então não há mensagem ao passado.

Isso é um caso de uma regra geral da física quântica: nenhuma ação feita depois muda as chances de um resultado anterior. Conferi a regra com 200 operações posteriores sorteadas ao acaso, e a mudança foi zero até a 16ª casa decimal.

Um cuidado com a fonte: o artigo de 2000 relata os padrões já separados. Que o total não tem listras decorre das fórmulas do artigo e é o que o cálculo mostra, mas não é uma frase que eu tenha encontrado no texto.

### 5.2 As três caixas: o fim muda o que se pode dizer do meio

Este é um resultado em que conhecer o fim faz diferença de um jeito que só a física quântica produz.

- Uma partícula é preparada "espalhada" por três caixas: A, B e C.
- No meio do experimento, abre-se uma das caixas para ver se ela está lá.
- No fim, faz-se uma medição e ficam só os casos em que ela deu um resultado específico.

![Três caixas](fig3_tres_caixas.png)

- **Sabendo só o começo (cinza):** a chance de achar a partícula na caixa aberta é de 1 em 3, qualquer que seja a caixa.
- **Sabendo o começo e o fim (azul):** se a caixa aberta for a A, a partícula está lá com certeza. Se for a B, também está lá com certeza. Se for a C, a chance é de 20%.

Simulei 900 mil rodadas de cada versão, uma por uma, sem usar a fórmula. Das cerca de 100 mil que terminaram do jeito certo, em todas a partícula estava na caixa aberta, fosse a A ou a B.

Três cuidados:

- **São dois experimentos diferentes.** Em cada rodada só se abre uma caixa. Os autores notam que, abrindo as duas, pode-se não ver a partícula em nenhuma.
- **Antes de separar pelo fim, nada muda.** A chance continua 1 em 3. Quem não conhece o fim não percebe nada de diferente.
- **Há debate sobre o quanto isso é quântico.** Um autor (Kirkpatrick) reproduziu o efeito com um jogo de cartas comum; Vaidman contesta. Leifer e Spekkens mostram que o efeito pode ser explicado pelo fato de a medição perturbar o sistema, mas que ele está ligado a uma propriedade genuinamente quântica. Não tenho como julgar esse debate.

Para Aharonov e Vaidman, resultados assim indicam que o presente é descrito por dois estados: um que vem do passado e outro que vem do futuro.

### 5.3 E se o fim fosse lei da natureza?

Até aqui o fim foi uma separação feita por nós: a maioria das rodadas é descartada, e ninguém consegue forçar o resultado final. A pergunta agora é outra: e se a natureza impusesse uma condição final a tudo o que acontece?

A matemática é a mesma da pós-seleção, e a consequência é diferente. Como todas as rodadas passam a obedecer ao fim, não sobra nada "antes de separar". Uma escolha feita depois passa a mudar as chances de um resultado anterior.

Calculei o tamanho desse efeito num universo de brinquedo: uma "seta" quântica é medida; depois alguém escolhe se a inverte ou não; depois ela se mistura com o resto do universo; e o universo termina com uma condição final. Cada unidade do "resto do universo" é um qubit, que é uma seta quântica como a do Estudo 03.

![Condição final](fig4_condicao_final.png)

- **Sem mistura (esquerda, início das curvas):** o efeito é total. A escolha posterior decide o resultado anterior em 100% dos casos.
- **Com mistura:** o efeito cai depressa. Com um resto de universo de 8 qubits, vai a 28% depois de uma camada de interação e a 2% depois de 40.
- **Com um resto maior (direita, linha azul):** depois de mistura completa, o efeito cai de 21% (2 qubits) para 2% (8 qubits).
- **A exceção (direita, linha laranja):** se a condição final fixasse o universo inteiro, e ele tivesse começado totalmente definido, o efeito ficaria perto de 50% em qualquer tamanho.

O efeito de uma condição final imposta como lei existiria, mas seria tanto mais difícil de notar quanto mais as coisas se misturam até o fim.

Isso bate com o que Murray Gell-Mann e James Hartle concluíram em 1993, por outro caminho:

- Com uma condição final, a causalidade deixa de ser garantida pela teoria e passa a ser algo a testar. Nas palavras deles, violações de causalidade tornam-se "características testáveis do universo".
- Só daria para notar a condição final por meio de sistemas que "enxergam" o fim do universo hoje. Se o universo durar o bastante, talvez nunca desse para notar.
- O caso extremo, com começo e fim ambos totalmente definidos, é patológico: quase nenhuma pergunta tem resposta. É o caso da linha laranja.
- A possibilidade mais simples, e a que se ajusta bem ao que observamos, é um universo com um começo especial e um fim "indiferente", isto é, sem condição final.

Há um lugar onde a ideia foi proposta a sério: o interior dos buracos negros (Horowitz e Maldacena, 2004). Lloyd e Preskill analisaram a proposta em 2014 e encontraram que ela poderia, em princípio, permitir sinais para trás no tempo, talvez bloqueados na prática pela dificuldade de decifrá-los.

## 6. E quem defende que o futuro influencia de verdade?

Alguns físicos e filósofos, como Huw Price, Ken Wharton e Nathan Argaman, propõem ler essa mesma matemática como influência real do futuro. São as chamadas interpretações retrocausais.

- **A motivação.** Partículas emaranhadas mostram correlações à distância que nenhuma explicação "local e comum" reproduz (teorema de Bell). A leitura padrão aceita algum tipo de ligação instantânea à distância. A leitura retrocausal troca isso por outra coisa: as partículas levam propriedades que dependem das medições que serão feitas nelas no futuro.
- **Um resultado a favor.** Leifer e Pusey mostraram em 2017 que, sob certas hipóteses, uma descrição da realidade simétrica no tempo precisa ser retrocausal.
- **A situação atual.** São interpretações: preveem o mesmo que a física comum. Segundo Wharton e Argaman, só existem modelos de brinquedo para alguns fenômenos, e estender a ideia a toda a física quântica é um "grande desafio" em aberto.

Este tema volta no Estudo 07.

## 7. Estabelecido, interpretação, em aberto

**Estabelecido**
- Calcular por histórias e calcular instante a instante dão o mesmo resultado.
- Histórias que não deixam registro interferem entre si e não têm chance própria.
- Nenhuma ação posterior muda as chances de um resultado anterior. Separar resultados pelo fim cria padrões, mas não transmite mensagem.
- Com começo e fim conhecidos, a regra quântica dá previsões para o meio que o começo sozinho não dá.

**Interpretação**
- Que todas as histórias existam de verdade.
- Que o presente seja descrito por dois estados, um vindo do passado e outro do futuro.
- Que as correlações quânticas venham de influência do futuro.

**Em aberto**
- Se o universo tem alguma condição final. Nada observado pede uma, e a ideia é difícil de testar.
- Se a proposta de condição final em buracos negros se sustenta.
- Se as interpretações retrocausais conseguem cobrir toda a física quântica.

## 8. O que isso muda na sua hipótese

1. **"Passado e futuro determinam juntos" tem forma precisa.** É a descrição com condições no começo e no fim. Com a física comum, ela dá as mesmas previsões de sempre.
2. **O que os experimentos mostram é seleção, não influência.** Os experimentos de escolha atrasada não mostram o futuro mudando o passado.
3. **Se o fim for lei, a hipótese deixa de ser só um modo de ver.** Ela passa a prever coisas diferentes da física comum, inclusive a possibilidade de mensagens ao passado. Não há evidência disso, e quem estudou a ideia considera mais simples um universo sem condição final.
4. **A "eliminação de histórias incompatíveis" tem um nome na física.** Uma condição final faz exatamente isso: histórias que não chegam ao fim exigido ficam com peso zero. Era a sua ideia de universos contraditórios sendo excluídos. Este estudo mostra o preço dela: se a exclusão for lei, abre-se a porta a mensagens ao passado.
5. **Os registros apareceram de novo.** Histórias só valem como fatos quando deixam registro (seção 3), e o passado só existe como registro presente (Estudo 03). O Estudo 05 trata disso diretamente.

## 9. Fontes

Conferidas em 27/11/2026 em bases bibliográficas e páginas de editoras. A versão técnica indica o que foi lido de cada uma.

- Feynman, R. P. "Space-Time Approach to Non-Relativistic Quantum Mechanics". Reviews of Modern Physics 20, 367 (1948). https://doi.org/10.1103/RevModPhys.20.367
- Aharonov, Y., Bergmann, P. G. e Lebowitz, J. L. "Time Symmetry in the Quantum Process of Measurement". Physical Review 134, B1410 (1964). https://doi.org/10.1103/PhysRev.134.B1410
- Aharonov, Y. e Vaidman, L. "The Two-State Vector Formalism: an Updated Review". https://arxiv.org/abs/quant-ph/0105101
- Kim, Y.-H. e outros. "Delayed 'Choice' Quantum Eraser". Physical Review Letters 84, 1 (2000). https://arxiv.org/abs/quant-ph/9903047
- Leifer, M. S. e Spekkens, R. W. "Pre- and Post-Selection Paradoxes and Contextuality in Quantum Mechanics". Physical Review Letters 95, 200405 (2005). https://arxiv.org/abs/quant-ph/0412178
- Kirkpatrick, K. A. "Classical three-box 'paradox'". Journal of Physics A 36, 4891 (2003). https://arxiv.org/abs/quant-ph/0207124
- Gell-Mann, M. e Hartle, J. B. "Time Symmetry and Asymmetry in Quantum Mechanics and Quantum Cosmology" (1993). https://arxiv.org/abs/gr-qc/9304023
- Lloyd, S. e Preskill, J. "Unitarity of black hole evaporation in final-state projection models". Journal of High Energy Physics 08, 126 (2014). https://arxiv.org/abs/1308.4209
- Leifer, M. S. e Pusey, M. F. "Is a time symmetric interpretation of quantum theory possible without retrocausality?". Proceedings of the Royal Society A 473, 20160607 (2017). https://arxiv.org/abs/1607.07871
- Wharton, K. B. e Argaman, N. "Colloquium: Bell's theorem and locally mediated reformulations of quantum mechanics". Reviews of Modern Physics 92, 021002 (2020). https://arxiv.org/abs/1906.04313
- Para leitura sem matemática: Feynman, R. P. *QED: a estranha teoria da luz e da matéria*. Gradiva (Portugal). Só encontrei a edição portuguesa, vendida no Brasil como livro importado.

## 10. Quanto confiar

- **Cálculos:** cada um foi feito por dois caminhos diferentes, que coincidiram. Isso pega erro de programação, mas não erro na montagem do modelo: os dois caminhos partem do mesmo modelo, e fui eu que fiz ambos. Nenhuma pessoa da área revisou.
- **Seções 3, 5.1 e 5.2:** reproduzem resultados conhecidos e publicados. São as partes mais seguras.
- **Seção 5.3:** o universo de brinquedo é meu, com poucas unidades e interações sorteadas ao acaso. Ele concorda com a conclusão qualitativa de Gell-Mann e Hartle, mas não é um modelo do universo real. É a parte em que mais vale ouvir um físico.
- **Seção 6:** resume posições a partir dos resumos dos artigos. Não avalia os argumentos.
- **Literatura:** os artigos existem e dizem o que relatei. De seis deles, uma busca automatizada consultou o texto completo; dos demais, só o resumo.
