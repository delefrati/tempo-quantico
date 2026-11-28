# Estudo 05 — Registros, seta psicológica e o "agora" em modelos mínimos

**Versão técnica.** A versão em linguagem simples está em estudo_05_memoria_e_agora.md.

27 de novembro de 2026 | Documento de estudo, não revisado por pares. Redigido por Claude (Anthropic) dentro do projeto *tempo quântico*; cálculos e conferência bibliográfica descritos nas seções 5 e 8.

## Resumo

Examina-se por que registros se referem ao passado e o que é o presente subjetivo, em modelos mínimos com dinâmica reversível. Quatro resultados são obtidos, cada um por dois métodos independentes. (i) Num modelo clássico reversível com um bit de mundo, bits de acaso e células de memória, a informação mútua entre os dados presentes do observador e o estado do mundo em outro instante é total do lado em que a memória tem condição de contorno "em branco" e decai do outro lado; trocar a fronteira inicial pela final inverte o perfil, com a mesma lei. Registros do lado em branco são robustos a perturbações do sistema, e os do lado oposto não o são, o que ilustra o critério de generalidade de Mlodinow e Brun [2]. Impor a condição nas duas fronteiras deixa uma única história, a trivial. (ii) A fidelidade de um registro por cópia é 1 − h(q), com q a probabilidade de a célula não estar no estado padrão; a reutilização de uma célula exige troca com um reservatório, cuja entropia cresce 1 bit por reinicialização, em acordo com Landauer [6] e Bennett [7]. (iii) No estado estacionário de um universo quântico com relógio, sistema e três células de memória, a distribuição do conteúdo da memória condicionada a cada leitura do relógio coincide com as probabilidades de medições sequenciais usuais (diferença máxima de 3,6 × 10⁻¹⁴); o mesmo núcleo contém a solução espelhada. (iv) A acurácia de predição do passo seguinte a partir de um registro com atraso L é [1 + (1 − 2p)^{L+1}]/2, o que quantifica o argumento de Hartle [1] sobre a vantagem de usar o dado mais recente. Os modelos ilustram teses já presentes na literatura e não as estendem.

## 1. Questão e escopo

**Questões.** (a) Com leis dinâmicas reversíveis, o que fixa a direção temporal dos registros? (b) Qual é o custo físico de registrar? (c) Como registros aparecem num estado global estacionário? (d) Por que o dado mais recente ocupa lugar privilegiado no processamento de informação?

**Escopo.** Modelos de poucos bits ou qubits. Entropias de Shannon e de von Neumann em bits. Não se modelam termodinâmica com temperatura, radiação nem sistemas cognitivos.

## 2. Quadro conceitual

### 2.1 Estado pronto e Hipótese do Passado

Um registro é inferido da comparação entre o estado de um dispositivo em dois instantes; ele informa sobre o sistema se o dispositivo estava num estado padrão conhecido. Callender [4], resumindo Albert [5]: "the Past Hypothesis effectively is the world's Ready State. This very special state is what causes there to be macroscopic traces of the past in the present but not macroscopic traces of the future in the present". A Hipótese do Passado é o postulado cosmológico de que "the universe began in an extremely tiny section of its available phase space" [4].

Rovelli [3] deriva condições termodinâmicas suficientes para a formação de vestígios macroscópicos e conclui: "This mechanism transforms low entropy into available information".

### 2.2 Definições de memória

- **Wolpert [8]:** distingue memórias "photograph-type", que dependem de um estado inicializado e são temporalmente assimétricas, de memórias "computer-type", que "do not require any initialization" e "can be of the future as easily as of the past".
- **Mlodinow e Brun [2]:** exigem de uma memória a condição de generalidade. Uma memória do futuro "could remember only one possible configuration of that system. If the system changed its state even minutely, the memory would no longer create an accurate record". Concluem que a seta psicológica se alinha à termodinâmica "even if the memory system itself is completely reversible and nondissipative".
- **Hartle [1]:** usa "record" em sentido temporalmente neutro, como "an alternative at one time correlated with high probability with an alternative at another time — future or past". Registros do futuro existem como resultado de predição, obtidos por computação.

### 2.3 Custo termodinâmico

Landauer [6]: a irreversibilidade lógica "requires a minimal heat generation, per machine cycle, typically of the order of kT for each irreversible function". Bennett [7]: a medição "in principle can be done reversibly", e o passo essencialmente irreversível é "the logically irreversible act of erasing the record of one measurement to make room for the next"; a cópia para uma fita em branco não tem custo irredutível, desde que o aparelho esteja "in a standard state before the measurement". Acrescenta: "a tape full of zeros […] has fuel value". O limite de Landauer foi verificado experimentalmente [9].

### 2.4 IGUS e presente subjetivo

Hartle [1] modela sistemas de coleta e uso de informação (IGUS) com um robô de registros P₀, …, P_n, em que P₀ guarda a imagem mais recente. A computação "consciente" C usa diretamente apenas P₀, e as demais imagens entram por um esquema atualizado por computação "inconsciente" U. Teses principais:

- "Past, present, and future are not properties of four-dimensional spacetime. Rather, they are properties of a specific class of subsystems of the universe".
- "The 'flow of time' is the movement of information into the register of conscious focus and out again".
- Organizações alternativas (Split Screen, Always Behind, No Schema) são compatíveis com as leis: "The laws of physics supply no obstacle of principle". O autor especula que não seriam favorecidas pela evolução: "the nearest data in space and time is usually the most relevant for what happens next".
- A ausência de memória do futuro decorre das setas de radiação e termodinâmica, cuja origem são "the time-asymmetric boundary conditions that single out our universe".

### 2.5 Estados estacionários e cápsulas do tempo

Barbour [10] propõe que a aparência de dinâmica e história esteja codificada em registros mutuamente consistentes contidos em configurações estáticas, que chama de "time capsules", e condiciona a proposta a uma demonstração: "If it can be shown that solutions of the Wheeler--DeWitt equation are spontaneously and generically concentrated on time capsules". No Estudo 03 (seção 4.4), perguntas de dois tempos num estado estacionário foram reduzidas a correlações de tempo único com registros internos.

## 3. Modelos e resultados

### 3.1 Universo-diário clássico e reversível

**Modelo.** Bits: mundo S, acasos e₁, …, e_N e células de memória m₁, …, m_N. Passo k: S ← S ⊕ e_k, depois m_k ← m_k ⊕ S. A lei é uma composição de involuções e foi conferida numericamente como reversível.

**Ensembles.**
- 𝓕 (memória em branco no início): S₀ = 0, m = 0, e_k independentes com P(e_k = 1) = p, evolução direta.
- 𝓑 (memória em branco no fim): S_N = 0, m = 0 em t_N, mesmos e_k, evolução inversa.

**Grandeza.** Dados do observador em t_j: O_j = (S_j, m(t_j)). Fração da incerteza sobre S_k removida: f(j, k) = I(O_j; S_k)/H(S_k).

**Previsão analítica.** Com P_d = [1 − (1 − 2p)^d]/2 e h a entropia binária:

- 𝓕: f = 1 para 1 ≤ k ≤ j; f = 1 − h(P_{k−j})/h(P_k) para k > j.
- 𝓑: f = 1 para j ≤ k < N; f = 1 − h(P_{j−k})/h(P_{N−k}) para k < j.

**Resultados** (N = 8, p = 0,2, j = 4; enumeração das 256 histórias). Ver fig1_caderno_e_fronteira.png.

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| f em 𝓕 | — | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 0,2749 | 0,0942 | 0,0334 | 0,0119 |
| f em 𝓑 | 0,0119 | 0,0334 | 0,0942 | 0,2749 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | — |

Os traços marcam instantes em que S é fixado pela fronteira e H(S_k) = 0. Diferença máxima entre enumeração e fórmula: 6,9 × 10⁻¹⁶ em 𝓕 e 5,6 × 10⁻¹⁶ em 𝓑.

**Teste de generalidade.** Em t_j inverte-se S, mantém-se a memória e aplica-se a lei direta até t_N.

| Ensemble | Grandeza | Sem perturbação | Com perturbação |
|---|---|---|---|
| 𝓕 | Células k ≤ j iguais a S_k | 1 | 1,0000 |
| 𝓕 | Células k > j iguais ao novo S_k | 1 | 1,0000 |
| 𝓑 | Células k > j, lidas antes do passo k, iguais ao S_k que ocorre | 1,0000 | 0,0000 |
| 𝓑 | Probabilidade de a memória terminar em branco | 1 | 0,0000 |

Em 𝓑 a correlação com o futuro depende do ajuste exato entre memória e sistema, e uma perturbação de um bit a destrói em todos os passos seguintes. Em 𝓕 os registros passados não são afetados, e os novos acompanham o sistema perturbado. É o comportamento que a condição 3 de [2] descreve.

**Duas fronteiras.** Exigir m = 0 em t₀ e em t_N seleciona 1 das 256 histórias, a de e_k = 0 para todo k. Corresponde, neste modelo, à observação de Gell-Mann e Hartle (Estudo 04, [7] de lá) de que condições iguais nas duas fronteiras só admitem dinâmica trivial.

### 3.2 Estado padrão e custo de reinicialização

**Fidelidade.** S uniforme; a célula m tem P(m = 1) = q antes da cópia m ← m ⊕ S. Então I(S; m) = 1 − h(q). Enumeração contra fórmula em 11 valores de q em [0; 0,5]: diferença máxima de 2,2 × 10⁻¹⁶.

**Reutilização.** Observador com uma célula de trabalho c e um reservatório r₁, …, r_N, do qual os R primeiros bits estão em 0 e os demais são uniformes. S é uniforme e independente a cada passo. Passo k: S muda; c ↔ r_k (reinicialização); c ← c ⊕ S. Compara-se com a variante sem reinicialização. N = 6. Ver fig2_pagina_em_branco.png.

| Passo k | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| I(c; S_k), R = 3 | 1 | 1 | 1 | 0 | 0 | 0 |
| I(c; S_k), R = 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| I(c; S_k), sem reinicializar | 1 | 0 | 0 | 0 | 0 | 0 |

| Após o passo | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| H(reservatório), R = 6 | 0 | 0 | 1 | 2 | 3 | 4 | 5 |
| H(reservatório), R = 3 | 3 | 3 | 4 | 5 | 5 | 5 | 5 |

A partir da segunda reinicialização, cada troca transfere ao reservatório 1 bit de entropia, o registro anterior. Sem reinicialização, c acumula S₁ ⊕ ⋯ ⊕ S_k e não informa sobre S_k para k ≥ 2. O modelo reproduz, em bits, a divisão de [7]: a cópia para um estado padrão é reversível e fiel, e o custo está na restauração do estado padrão.

### 3.3 Estado estacionário com três registros

**Modelo.** Construção da seção 4.4(b) do Estudo 03, estendida. Relógio de N = 21 posições; qubit S com rotação u = e^{−iθσ_x/2} por tique, θ = π/12; três células M₁, M₂, M₃ e portas CNOT_{S→M_i} nos tiques 6, 10 e 14. Hamiltoniano de propagação H_prop de dimensão 336, cujo núcleo é o conjunto dos estados de história. Ver fig3_cada_tique_seu_caderno.png.

**Solução 𝓕.** Semente |k = 0⟩|↑_z⟩|000⟩ projetada no núcleo.

| Grandeza | Valor numérico | Esperado |
|---|---|---|
| dim ker H_prop | 16 | dim(ℋ_S ⊗ ℋ_M) = 16 |
| Primeiro autovalor não nulo | 0,0112 | 1 − cos(π/21) = 0,0112 |
| ‖H_prop\|Ψ⟩‖ | 7,5 × 10⁻¹⁶ | 0 |
| P(relógio = k), mínimo e máximo | 0,047619 | 1/21 |
| Distribuição da memória em cada tique × medições sequenciais | diferença máxima de 3,6 × 10⁻¹⁴ | 0 |

Soma das entropias de von Neumann das células por tique: 0 para k < 6; 1 para 6 ≤ k < 10; 2 para 10 ≤ k < 14; 3 para k ≥ 14.

Distribuição do conteúdo da memória no último tique, igual à probabilidade das histórias (σ_z nos tiques 6, 10 e 14) com colapso sequencial:

| (m₁, m₂, m₃) | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---|---|---|---|---|---|---|---|
| Estado estacionário | 0,281250 | 0,093750 | 0,031250 | 0,093750 | 0,093750 | 0,031250 | 0,093750 | 0,281250 |
| Sequencial | 0,281250 | 0,093750 | 0,031250 | 0,093750 | 0,093750 | 0,031250 | 0,093750 | 0,281250 |

Os valores decorrem de P(m₁ = 1) = sin²(π/4) = 1/2 e de probabilidade de inversão sin²(π/6) = 1/4 entre registros consecutivos.

**Solução 𝓑.** Semente |k = 20⟩|↑_z⟩|000⟩ projetada no mesmo núcleo.

- ‖H_prop|Ψ⟩‖ = 2,2 × 10⁻¹⁵; probabilidades de tique uniformes; |⟨Ψ_𝓕|Ψ_𝓑⟩| = 0,375.
- Soma das entropias das células: 3 para k < 6; 2 para 6 ≤ k < 10; 1 para 10 ≤ k < 14; 0 para k ≥ 14.
- Relação de espelhamento: a soma em 𝓑 no tique k é igual à de 𝓕 no tique 19 − k, com diferença máxima de 1,9 × 10⁻¹⁵.

Em 𝓑, cada célula está emaranhada com o restante antes do tique de sua porta, e a porta a desemaranha. As duas soluções são autoestados de energia zero do mesmo Hamiltoniano. A orientação dos registros é fixada pela escolha do vetor no núcleo, isto é, pela condição de contorno.

**Leitura.** Em 𝓕, o estado condicionado a cada leitura do relógio contém registros consistentes dos eventos de leituras menores e nenhum dos de leituras maiores. Isso tem a estrutura que Barbour [10] chama de cápsula do tempo. A identificação é desta análise; o artigo de Barbour trata de configurações do universo na gravidade quântica canônica e foi consultado apenas pelo resumo.

### 3.4 Atraso do dado e acurácia de predição

**Modelo.** Cadeia de Markov binária com probabilidade de inversão p por passo. Um agente prevê S_{t+1} repetindo o valor registrado S_{t−L}. Acurácia:

A(L) = 1 − P_{L+1} = [1 + (1 − 2p)^{L+1}]/2.

**Resultados** (p = 0,2). Ver fig4_dado_recente.png.

| L | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Enumeração | 0,8000 | 0,6800 | 0,6080 | 0,5648 | 0,5389 | 0,5233 | 0,5140 |
| Simulação (2 × 10⁶ passos) | 0,7998 | 0,6795 | 0,6075 | 0,5648 | 0,5393 | 0,5240 | 0,5146 |

Diferença máxima entre enumeração e fórmula: 4,4 × 10⁻¹⁶. Entre simulação e fórmula: 6,9 × 10⁻⁴, para erro-padrão nominal de 3,5 × 10⁻⁴ com amostras correlacionadas.

O modelo quantifica, num caso mínimo, a desvantagem do robô "Always Behind" de [1]. Não modela seleção natural nem a arquitetura com esquema.

## 4. Discussão

### 4.1 O que fixa a direção dos registros

Nos modelos das seções 3.1 e 3.3, a lei é simétrica, e a assimetria vem exclusivamente da fronteira em que a memória está no estado padrão. Isso concorda com [1] ("time-asymmetric boundary conditions"), com [4, 5] (Hipótese do Passado como estado pronto) e com [3]. O ruído e_k do modelo 3.1 faz o papel dos graus de liberdade não controlados: é ele que torna o futuro imprevisível em 𝓕 e o passado irrecuperável em 𝓑.

A orientação é, nesse sentido, relacional. Os ensembles 𝓕 e 𝓑 são imagens um do outro sob k → N − k, e nenhuma grandeza interna os distingue; "passado" designa o lado da fronteira em estado padrão. A extensão a observadores depende de a seta psicológica acompanhar a termodinâmica, o que os modelos não testam. Hartle [1] afirma que, para um robô com seta psicológica invertida, "it would be necessary to reverse the thermodynamic arrow, not only of the robot, but also of the local environment it is observing. That is possible in principle". Um observador assim descreveria os processos ao seu redor na ordem usual, e a inversão só seria constatável na comparação com um sistema de seta oposta, como no modelo de [14].

Maccone [11] propôs, em chave quântica, que processos com diminuição de entropia não deixam registro. Jennings e Rudolph [12] apresentaram um contraexemplo e sustentam que a mecânica quântica "allows enhanced classical memory records of entropy-decreasing events". Na réplica [13], Maccone mantém o argumento central, mas admite: "it seems that a low entropy initial state […] must be separately postulated". A solução 𝓑 da seção 3.3 tem a estrutura do caso de Maccone: os eventos reduzem a entropia das células e apagam as correlações. Ela existe, porém, por escolha de fronteira, e não mostra que tais processos sejam inobserváveis em geral.

### 4.2 Limites da explicação

- A Hipótese do Passado é um postulado; os modelos a pressupõem na forma da fronteira em branco.
- Callender [4] registra que as setas psicológica e de mutabilidade "have not been discussed as extensively in this program" e cita autores que negam que o programa dê conta da seta psicológica.
- As teses de [1] sobre evolução são apresentadas pelo autor como especulação e conjectura testável.
- A proposta de [10] depende de um resultado não demonstrado.
- Schulman [14] exibe um modelo em que "two weakly coupled systems maintain opposite running thermodynamic arrows of time". A coexistência de setas opostas não é excluída pelos modelos deste estudo, que tratam um único sistema.

### 4.3 Implicações para a hipótese do projeto

- A experiência interna de ordem temporal num estado estacionário tem um mecanismo explícito: registros correlacionados com a leitura do relógio (seção 3.3).
- A orientação não decorre do estado estacionário nem da lei. H precisa de uma condição de contorno assimétrica como ingrediente adicional.
- Fronteiras simétricas e restritivas levam a dinâmica trivial (seção 3.1), em linha com o Estudo 04.
- A proposição H6 do documento-base perguntava se a estrutura de registros explica diferenças de influência causal além das medidas entrópicas. Nos modelos estudados, a orientação dos registros e a assimetria entre predição e retrodição têm a mesma origem, a fronteira em estado padrão; a redundância não aparece como fator independente. Isso não é uma demonstração geral.
- **Revisão (Estudo 06).** A leitura integral de Adlam (referência [19] do Estudo 06) mostra uma posição em que as memórias definem a orientação do agente e a assimetria de influência decorre de uma exigência de consistência, e não primariamente da termodinâmica. Isso dá aos registros um papel não redutível a medidas entrópicas, e a conclusão acima deve ser lida como restrita aos modelos deste estudo. H6 permanece em aberto.

## 5. Métodos numéricos e verificação

Código: calculos_estudo_05.py (Python 3, NumPy 2.5, Matplotlib 3.11), com semente fixa. Executar `python calculos_estudo_05.py` na pasta; as figuras são regeneradas e os números das tabelas, impressos.

| Seção | Método 1 | Método 2 |
|---|---|---|
| 3.1, f(j, k) | Enumeração das 2⁸ histórias com a lei aplicada bit a bit; informação mútua da distribuição exata | Expressão analítica com P_d |
| 3.1, generalidade e duas fronteiras | Enumeração | Argumento analítico: a perturbação se propaga por XOR a todos os passos seguintes |
| 3.2 | Enumeração dos estados iniciais (até 512) com a lei aplicada bit a bit | 1 − h(q); contagem de bits em estado padrão |
| 3.3 | Núcleo de H_prop e distribuições condicionadas ao tique | Probabilidades de medições sequenciais com colapso, calculadas só em ℋ_S |
| 3.4 | Enumeração no ensemble 𝓕 | Simulação de Monte Carlo da cadeia; expressão analítica |

## 6. Limitações

- **Modelos mínimos.** Um bit de mundo; memória sem dinâmica própria; ausência de temperatura e de energia.
- **Ruído imposto.** A imprevisibilidade em 3.1 vem de bits aleatórios postulados, não de dinâmica caótica ou de graus de liberdade ambientais modelados.
- **Seção 3.3.** Um qubit, três registros projetivos ideais, relógio ideal. A objeção de Kuchař sobre o condicionamento (Estudo 03, seção 5.2) continua valendo.
- **Seção 3.4.** Agente trivial; não representa a arquitetura de [1].
- **Mesma autoria.** Cálculos feitos e conferidos pelo mesmo agente, um modelo de linguagem.
- **Sem revisão humana.** Nenhum físico revisou este documento.

## 7. Conclusões

- Com lei reversível, a direção em que existem registros fiéis e robustos é determinada pela fronteira em que a memória está no estado padrão.
- Registrar por cópia exige estado padrão; reutilizar memória exporta entropia a um reservatório finito.
- Um estado estacionário com relógio contém, em cada leitura, registros consistentes das leituras de um lado; a solução espelhada pertence ao mesmo espaço de soluções.
- O privilégio do dado mais recente tem uma justificativa quantitativa simples em termos de acurácia de predição.
- Os resultados ilustram posições estabelecidas ou propostas na literatura; a origem da condição inicial e a seta psicológica permanecem fora do alcance dos modelos.

## 8. Referências

Existência e dados bibliográficos conferidos em 27/11/2026 por busca automatizada (Crossref, arXiv, INSPIRE, páginas das editoras, Library of Congress). Indica-se o que foi lido.

- [1] HARTLE, J. B. The physics of now. American Journal of Physics, 73, 101–109, 2005. https://doi.org/10.1119/1.1783900 — arXiv:gr-qc/0403001 (preprint lido na íntegra; citações conferidas contra o texto)
- [2] MLODINOW, L.; BRUN, T. A. Relation between the psychological and thermodynamic arrows of time. Physical Review E, 89, 052102, 2014. https://doi.org/10.1103/PhysRevE.89.052102 — arXiv:1310.1095 (preprint lido)
- [3] ROVELLI, C. Memory and Entropy. Entropy, 24, 1022, 2022. https://doi.org/10.3390/e24081022 — arXiv:2003.06687 (resumo)
- [4] CALLENDER, C. Thermodynamic Asymmetry in Time. Stanford Encyclopedia of Philosophy, publicado em 2001, revisão substantiva de 12 de junho de 2026. https://plato.stanford.edu/entries/time-thermo/ (lido)
- [5] ALBERT, D. Z. Time and Chance. Harvard University Press, 2000. (existência conferida; não lido)
- [6] LANDAUER, R. Irreversibility and Heat Generation in the Computing Process. IBM Journal of Research and Development, 5, 183–191, 1961. https://doi.org/10.1147/rd.53.0183 (resumo)
- [7] BENNETT, C. H. The thermodynamics of computation—a review. International Journal of Theoretical Physics, 21, 905–940, 1982. https://doi.org/10.1007/BF02084158 (texto lido em cópia de terceiros)
- [8] WOLPERT, D. H. Memory systems, computation, and the second law of thermodynamics. International Journal of Theoretical Physics, 31, 743–785, 1992. https://doi.org/10.1007/BF00670829 (resumo)
- [9] BÉRUT, A.; ARAKELYAN, A.; PETROSYAN, A.; CILIBERTO, S.; DILLENSCHNEIDER, R.; LUTZ, E. Experimental verification of Landauer's principle linking information and thermodynamics. Nature, 483, 187–189, 2012. https://doi.org/10.1038/nature10872 (resumo)
- [10] BARBOUR, J. B. The timelessness of quantum gravity: II. The appearance of dynamics in static configurations. Classical and Quantum Gravity, 11, 2875–2897, 1994. https://doi.org/10.1088/0264-9381/11/12/006 (resumo)
- [11] MACCONE, L. Quantum Solution to the Arrow-of-Time Dilemma. Physical Review Letters, 103, 080401, 2009. https://doi.org/10.1103/PhysRevLett.103.080401 — arXiv:0802.0438 (resumo)
- [12] JENNINGS, D.; RUDOLPH, T. Comment on "Quantum Solution to the Arrow-of-Time Dilemma". Physical Review Letters, 104, 148901, 2010. https://doi.org/10.1103/PhysRevLett.104.148901 — arXiv:0909.1726 (preprint lido)
- [13] MACCONE, L. A quantum solution to the arrow-of-time dilemma: reply. arXiv:0912.5394, 2009. (lido; não publicado em periódico)
- [14] SCHULMAN, L. S. Opposite Thermodynamic Arrows of Time. Physical Review Letters, 83, 5419–5422, 1999. https://doi.org/10.1103/PhysRevLett.83.5419 — arXiv:cond-mat/9911101 (resumo)
- [15] ZUREK, W. H. Quantum Darwinism. Nature Physics, 5, 181–188, 2009. https://doi.org/10.1038/nphys1202 — arXiv:0903.5082 (resumo; não usado no texto)
