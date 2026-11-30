# Estudo 08 — O que sobrou da hipótese inicial?

Versão em linguagem simples. A versão técnica, com fórmulas e métodos, está em estudo_08_tecnico.md.

28 de novembro de 2026.

## 1. A pergunta

O projeto começou com uma pergunta, se uma partícula pode estar espalhada no tempo como está no espaço, e chegou a uma ideia maior: o universo seria um conjunto de histórias inteiras, e o tempo passando e as causas produzindo efeitos seriam o modo como nós, de dentro, percebemos as coisas.

Sete estudos examinaram essa ideia por partes. Este último junta os resultados e responde: o que ficou de pé, o que precisou mudar, o que caiu e o que continua sem resposta.

## 2. Resposta curta

- **A versão mínima ficou de pé, como física já conhecida.** Um universo descrito por histórias inteiras, sem instante privilegiado, com o tempo percebido de dentro, é uma maneira legítima de ler a física atual. Ela dá as mesmas previsões da maneira comum, e por isso é um modo de ver, e não uma teoria nova.
- **A versão forte continua sendo uma pergunta.** Em tudo o que examinamos, a ordem dos acontecimentos entra pronta. Ninguém mostrou essa ordem surgindo de algo mais profundo.
- **A hipótese precisou de dois ingredientes que não estavam nela.** Um é a "ponta em branco", o começo ordenado do universo. O outro são os registros.
- **Duas ideias iniciais caíram:** universos contraditórios sendo destruídos e partículas virtuais como sinais de outros universos.
- **Nada de novo foi descoberto.** O ganho foi saber onde cada parte da ideia está no mapa do que já se sabe, e quais partes são perguntas que os próprios pesquisadores ainda fazem.

## 3. A hipótese, parte por parte

| A ideia inicial | O que encontramos | Onde ficou |
|---|---|---|
| A partícula tem uma "nuvem no tempo" | O que fica incerto no tempo são os acontecimentos e a leitura dos relógios. A partícula não tem uma "posição no tempo" (Estudos 01 e 03) | Ajustada |
| O universo pode ser descrito por todas as histórias | Sim. É a mesma conta da descrição instante a instante (Estudo 04) | De pé, como física aceita |
| Todas as histórias existem de verdade | É uma leitura possível, já publicada. O custo dela é explicar o que significa chance (Estudo 07) | Interpretação, em disputa |
| O universo existe por inteiro, e o tempo surge de dentro | Há um modelo que funciona e dá as previsões de sempre (Estudo 03) | De pé, como modo de ver |
| Sentimos o tempo passar e lembramos só do passado | As lembranças ficam do lado em que o universo estava "em branco" (Estudo 05) | De pé, com um ingrediente novo |
| O futuro influencia o passado | Não há mensagem ao passado. O que os experimentos mostram é seleção de resultados. Sobra um sentido fraco: passado e futuro se condicionam mutuamente (Estudos 04, 06 e 07) | Reformulada |
| Histórias contraditórias são eliminadas | Elas têm peso zero pela própria lei, sem que nada as elimine. Uma regra de eliminação à parte abriria a porta a mensagens ao passado (Estudos 04 e 07) | Reformulada |
| Universos contraditórios são destruídos | Não há mecanismo nem necessidade | Abandonada |
| Partículas virtuais são sinais de outros universos | Não há mecanismo nem evidência | Abandonada |
| A direção de causa e efeito surge de algo mais básico | Há duas explicações candidatas, que podem se completar: a ponta em branco e a exigência de nunca haver contradição (Estudo 06) | Em aberto, com candidatas |
| A ordem de causa e efeito surge de algo mais básico | Em todos os modelos examinados, a ordem é pressuposta (Estudos 03, 06 e 07) | Em aberto, além do que existe |

## 4. Um modelo com tudo junto

Os estudos anteriores usaram um modelo diferente para cada assunto. Para a síntese, montei um único universo de brinquedo com os ingredientes de todos, para ver se as peças se encaixam e para separar o que precisa ser posto do que aparece sozinho. O código está em calculos_estudo_08.py, e cada resultado foi obtido por dois caminhos diferentes.

O universo tem três partes:

- **Um relógio** com 13 tiques.
- **Uma seta**, um objeto quântico que pode apontar para cima ou para baixo e gira um pouco a cada tique.
- **Um caderno** de três páginas. Nos tiques 3, 6 e 9, uma página copia a posição da seta.

Como no Estudo 03, o universo inteiro é um estado parado, que não muda.

### 4.1 Três maneiras de fazer a conta, os mesmos números

Calculei a chance de cada uma das oito histórias possíveis da seta de três maneiras:

- **Universo parado:** olhando o que está escrito no caderno no último tique.
- **Histórias inteiras:** dando um peso a cada história completa, do começo ao fim.
- **Instante a instante:** avançando tique a tique e sorteando o resultado a cada registro, em 1 milhão de rodadas.

![Três descrições](fig1_tres_descricoes.png)

As três dão os mesmos números. São três maneiras de descrever a mesma coisa, e nenhuma medição feita dentro desse universo distingue uma da outra.

### 4.2 Neste modelo, sem caderno não há história definida

Tirei o caderno e refiz a conta das histórias.

![Caderno e histórias](fig2_caderno_e_historias.png)

Cada quadro mostra um par de histórias. Na diagonal está o peso de cada história. Fora da diagonal está o quanto duas histórias diferentes se misturam.

- **Sem caderno (esquerda):** as histórias se misturam. A conta que soma as histórias erra: dá 47% de chance de a seta terminar para baixo, quando o valor correto é 75%.
- **Com caderno (direita):** sobra só a diagonal. Cada história tem a sua chance, e a soma das histórias acerta.

Neste modelo, o caderno basta para que cada história tenha a sua chance bem definida. O cálculo não mostra que o registro seja o único jeito de isso acontecer, nem diz se as histórias "existem" de verdade. É o resultado dos Estudos 04 e 07.

### 4.3 A ponta em branco decide de que lado ficam as lembranças

A mesma lei admite duas soluções: uma com o caderno em branco no primeiro tique, outra com o caderno em branco no último.

![Ponta em branco](fig3_ponta_em_branco.png)

No painel da esquerda:

- **Caderno em branco no primeiro tique (azul):** em cada tique, o caderno guarda o que aconteceu nos tiques anteriores.
- **Caderno em branco no último tique (laranja):** em cada tique, o caderno guarda o que acontece nos tiques seguintes.

As duas soluções obedecem exatamente à mesma lei. O que muda é só qual ponta está em branco. Quem vive em qualquer uma delas chama de "passado" o lado de que tem lembranças. É o resultado do Estudo 05.

### 4.4 Agir só muda o lado de que não há lembranças

Inverti a seta à força no tique 5, mantendo a lei e a ponta em branco. O painel da direita da figura mostra o quanto muda o que cada página registra.

- **Caderno em branco no primeiro tique:** a página 1, escrita antes, não muda. As páginas 2 e 3, escritas depois, mudam.
- **Caderno em branco no último tique:** acontece o contrário. Só a página 1 muda.

Nos dois casos, a ação afeta apenas o lado oposto ao da ponta em branco, que é o lado de que o caderno ainda não tem nada naquele tique. É o resultado do Estudo 06.

### 4.5 Histórias que não batem com o caderno têm peso zero

Há 64 combinações de "história da seta" com "o que está escrito no caderno". Só 8 têm algum peso: aquelas em que o caderno bate com a história. As outras 56 têm peso zero, sem que nada as elimine. É o resultado do Estudo 07.

### 4.6 O que entra e o que sai

Esta é a parte que responde à pergunta do estudo.

**O que precisa ser posto no modelo**

- **Uma lei**, igual nos dois sentidos do tempo.
- **A ordem dos tiques do relógio.** O modelo dispensa um tempo de fora, mas a sequência dos tiques já vem pronta.
- **Uma ponta em branco.**
- **Algo que registre:** o caderno.
- **A regra das chances.**

**O que aparece sem ser posto**

- O tempo passando, para quem está dentro.
- Histórias definidas, cada uma com a sua chance.
- Lembranças de um lado só.
- Peso zero para as histórias que contradizem os registros.
- A mesma resposta nas três maneiras de fazer a conta.

**O que sai da definição escolhida, e não do modelo**

- Ações que só afetam o lado de que não há lembranças. Na seção 4.4, "agir" foi definido como mudar a seta mantendo a ponta em branco. Com essa definição, o lado da ponta em branco não pode mudar, qualquer que seja o resto do modelo, com caderno ou sem. A direção das ações foi posta junto com a definição. O cálculo confere que as peças combinam, mas não explica por que só se age sobre um lado.

**O que o modelo não responde**

- Por que existe uma ponta em branco.
- De onde vem a ordem dos tiques.
- Se todas as histórias existem ou só uma.
- O que, na natureza, conta como registro.
- Por que só se age sobre o lado de que não há lembranças (é a pergunta 5 da seção 7).

A sua hipótese dizia que o tempo e a causalidade "emergem". O modelo mostra em que medida isso se sustenta: a mudança das coisas a cada tique do relógio e a memória de um lado só aparecem sozinhas, desde que se ponham uma ordem e uma ponta em branco. Essas duas não emergem. São postas. A direção das ações também não emerge: vem da definição de "agir" que escolhi. E a sensação de o tempo passar não foi explicada pelo modelo.

## 5. As duas versões, no fim

O documento técnico da hipótese tinha fixado critérios: rejeitar uma versão que leve a contradições ou contrarie experimentos, classificá-la como interpretação equivalente se não previr nada de diferente, e considerá-la em aberto se faltarem definições.

- **Versão mínima: interpretação equivalente.** Não leva a contradições e não prevê nada diferente da física comum. Tem modelos concretos (Estudos 03 e 07) e deixa a direção do tempo por conta do começo ordenado do universo.
- **Versão forte: em aberto.** Falta a ela uma formulação que não pressuponha alguma ordem. A literatura dispensa a ordem global entre laboratórios (Estudo 06), mas mantém a ordem dentro de cada um.

O mesmo documento distinguia três possibilidades:

- **A.** O universo acontece instante a instante.
- **B.** O universo existe por inteiro, com causa e efeito reais dentro dele.
- **C.** O universo existe por inteiro, e a própria ordem de causa e efeito surge de algo mais fundo.

Entre A e B, nada decide: as duas dão as mesmas previsões, e a escolha é de interpretação. C não foi demonstrada nem refutada.

## 6. O que apareceu sem ter sido pedido

- **Os registros.** Apareceram em quase todos os estudos como aquilo que torna as coisas definidas: as histórias (04), o passado (03 e 05), a ordem dos acontecimentos (06) e os próprios acontecimentos (07). É o resultado mais constante do projeto.
- **A ponta em branco.** A direção do tempo não sai das leis nem do universo parado. Vem de uma condição no começo, que ninguém sabe explicar.
- **Direção e ordem são coisas diferentes.** "Causa e efeito" mistura por que a causa vem antes e o que vem antes de quê. A primeira tem explicações candidatas. A segunda é a que está realmente em aberto.
- **"Influência do futuro" tem dois sentidos.** Algo viajando para trás no tempo leva a paradoxos. Passado e futuro se condicionando mutuamente, numa história tomada por inteiro, não leva. A sua hipótese é do segundo tipo.
- **Dizer que todas as histórias existem tem um preço.** É preciso explicar o que significa chance quando tudo acontece, e isso continua em disputa.

## 7. O que continua em aberto

São perguntas em aberto para a física, e não só para este projeto.

1. **Por que o universo começou "em branco".**
2. **Se a ordem de causa e efeito é fundamental.** A resposta provavelmente depende de uma teoria que una a física quântica e a gravidade.
3. **O que significa chance, se todas as histórias existirem.** E, se só uma existir, o que a torna a real.
4. **O que conta como registro,** isto é, quando uma possibilidade passa a ser um fato.
5. **Por que não se age sobre o passado.** Pode ser só por causa da desordem crescente, ou por uma exigência de nunca haver contradição (Estudo 06). É a pergunta sobre o papel dos registros, que o documento técnico chamava de H6.
6. **O que acontece com relógios reais,** que são imperfeitos (Estudo 03).

## 8. O que mudaria estas conclusões

Nenhuma destas coisas foi observada. Qualquer uma mudaria o quadro.

- **Um desvio das estatísticas quânticas que indicasse um fim imposto ao universo** (Estudo 04). A versão mínima deixaria de ser só um modo de ver.
- **Um processo da natureza que vencesse o "jogo causal"** (Estudo 06). Seria prova incontestável de ordem indefinida.
- **Um experimento com um corpo de grande massa em superposição** que mostrasse a ordem de dois acontecimentos indefinida (Estudo 06).
- **As pequenas perdas de nitidez previstas para relógios imperfeitos** (Estudo 03).
- **Qualquer influência sobre o passado, mesmo pequena** (Estudo 06). Pelo argumento de Adlam, isso deveria ser impossível, e não só improvável.

## 9. Como ler este resultado

- **O objetivo foi cumprido.** O projeto pretendia entender a física existente e avaliar se a ideia era plausível. Pelos próprios termos dele, descobrir que a ideia equivale a coisas já conhecidas era um resultado bom, e foi o que aconteceu com a versão mínima.
- **As perguntas eram boas.** As duas mais ousadas, de onde vem a ordem de causa e efeito e por que não se age sobre o passado, são perguntas que aparecem em artigos de pesquisa (Estudo 06).
- **Duas partes da ideia inicial estavam erradas,** e foram abandonadas cedo.
- **Não há descoberta aqui.** Os cálculos refazem resultados conhecidos em modelos pequenos. Onde fiz uma leitura minha, ela está marcada, e pode estar errada.
- **Ninguém da área revisou o trabalho.** Tudo foi escrito e conferido por um modelo de linguagem, com revisões cruzadas com outro.

## 10. Para continuar

**Leituras em português, sem matemática**

- Carlo Rovelli, *A ordem do tempo* (Objetiva, 2018). Cobre o universo sem um "agora", a direção do tempo e a memória. É o livro mais próximo do projeto como um todo.
- Brian Greene, *O tecido do cosmo* (Companhia das Letras, 2005). Trata do universo-bloco, da direção do tempo e da medição quântica.
- Osvaldo Pessoa Jr., *Conceitos de Física Quântica* (Livraria da Física, dois volumes, 2003 e 2006). É mais exigente. Escrito por um filósofo da física brasileiro, compara as interpretações da física quântica.
- David Deutsch, *A essência da realidade* (Makron Books, 2000). Defende os muitos mundos.
- Richard Feynman, *QED: a estranha teoria da luz e da matéria* (Gradiva, Portugal). Explica a soma de todos os caminhos. Só encontrei a edição portuguesa.

**Perguntas para levar a uma pessoa da área**

1. O modelo único da seção 4 está montado corretamente, e a separação entre o que entra e o que sai (seção 4.6) é justa?
2. A leitura de que um "ponto fixo" do modelo de Ridley se comporta como um registro (Estudo 07, seção 4.3) está certa?
3. O argumento de Adlam e Barandes contra os muitos mundos atinge o modelo de Ridley (Estudo 07, seção 6)?
4. As outras duas críticas de Kuchař ao modelo do universo parado foram respondidas (Estudo 03, seção 6)?
5. Existe alguma formulação da física em que nenhuma ordem seja pressuposta, nem dentro de cada laboratório (Estudo 06)?

**Os documentos do projeto**

- O documento técnico da hipótese (versão 0.4.1) fica como está. A versão técnica deste estudo responde, uma a uma, às perguntas que ele deixou registradas.
- O documento principal para leitura continua sendo onde_estamos_linguagem_simples.md.

## 11. Fontes

As fontes de cada afirmação estão nos estudos indicados, com a data em que foram conferidas e o que foi lido de cada uma. As principais:

- Feynman, R. P. "Space-Time Approach to Non-Relativistic Quantum Mechanics". Reviews of Modern Physics 20, 367 (1948). https://doi.org/10.1103/RevModPhys.20.367 (Estudo 04)
- Page, D. N. e Wootters, W. K. "Evolution without evolution". Physical Review D 27, 2885 (1983). https://doi.org/10.1103/PhysRevD.27.2885 (Estudo 03)
- Gell-Mann, M. e Hartle, J. B. "Time Symmetry and Asymmetry in Quantum Mechanics and Quantum Cosmology" (1993). https://arxiv.org/abs/gr-qc/9304023 (Estudo 04)
- Hartle, J. B. "The physics of now". American Journal of Physics 73, 101 (2005). https://arxiv.org/abs/gr-qc/0403001 (Estudo 05)
- Callender, C. "Thermodynamic Asymmetry in Time". Stanford Encyclopedia of Philosophy. https://plato.stanford.edu/entries/time-thermo/ (Estudo 05)
- Oreshkov, O., Costa, F. e Brukner, Č. "Quantum correlations with no causal order". Nature Communications 3, 1092 (2012). https://arxiv.org/abs/1105.4464 (Estudo 06)
- Adlam, E. "The Temporal Asymmetry of Influence Is Not Statistical". Philosophy of Science 90, 855 (2023). https://doi.org/10.1017/psa.2023.55 (Estudo 06)
- Ridley, M. e Adlam, E. "Time and event symmetry in quantum mechanics". Quantum Studies: Mathematics and Foundations 12, artigo 9 (2024). https://arxiv.org/abs/2312.13524 (Estudo 07)
- Ridley, M. "Many retrocausal worlds: A foundation for quantum probability". European Journal for Philosophy of Science 15, artigo 70 (2025). https://arxiv.org/abs/2510.02505 (Estudo 07)
- Adlam, E. e Barandes, J. A. "Against Many Worlds". https://arxiv.org/abs/2607.17086 (Estudo 07)

As edições dos livros da seção 10 foram conferidas em 28/11/2026 nas páginas das editoras e em catálogos na internet.

## 12. Quanto confiar

- **A síntese depende dos sete estudos.** Ela não é mais segura do que eles. Os limites de cada um estão na seção "Quanto confiar" de cada documento.
- **Cálculos da seção 4:** cada um foi feito por dois caminhos diferentes, que coincidiram. Isso pega erro de programação, mas não erro na montagem do modelo: os dois caminhos partem do mesmo modelo, e fui eu que fiz ambos. Nenhuma pessoa da área revisou.
- **Seções 4.1 a 4.5:** refazem, num só modelo, resultados dos estudos anteriores. O modelo é pequeno e idealizado: o relógio é perfeito e o caderno copia sem erro.
- **Seção 4.4:** o resultado depende de como se define "agir". Aqui, agir é mudar a seta mantendo a lei e a ponta em branco, e é essa definição que fixa o lado afetado. Por isso a seção 4.6 não lista a direção das ações entre as coisas que aparecem sozinhas.
- **Seção 4.6:** a separação entre o que entra e o que sai é leitura minha. Vale para este modelo, e outro modelo poderia repartir de outro jeito.
- **Seções 3, 5 e 6:** resumem as conclusões dos estudos. As classificações ("de pé", "reformulada", "em aberto") são avaliações minhas.
- **Seção 7:** as perguntas listadas são discutidas na literatura que consultei. Dizer que são as principais é avaliação minha.
- **Seção 10:** não li os livros indicados para este projeto. As descrições vêm do que sei deles e não foram conferidas capítulo a capítulo.
