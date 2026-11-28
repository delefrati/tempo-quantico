# Estudo 06 — Ordem causal indefinida: interruptor quântico, matrizes de processo e orientação causal

**Versão técnica.** A versão em linguagem simples está em estudo_06_ordem_causal.md.

28 de novembro de 2026 | Documento de estudo, não revisado por pares. Redigido por Claude (Anthropic) dentro do projeto *tempo quântico*; cálculos e conferência bibliográfica descritos nas seções 5 e 8.

## Resumo

Examina-se em que sentido a ordem causal pode não ser fundamental na mecânica quântica. Distinguem-se a orientação causal (assimetria entre causa e efeito) e a ordem causal (relação de precedência entre eventos). Cinco resultados são obtidos em modelos mínimos, cada um por dois métodos independentes. (i) No interruptor quântico [2], a probabilidade do resultado "+" do controle é ‖{A, B}ψ‖²/4, o que permite decidir entre comutação e anticomutação com um uso de cada operação (2000 pares aleatórios em dimensão 4, sem erro); com o controle sem coerência, a probabilidade é 1/2. (ii) No jogo causal de Oreshkov, Costa e Brukner [1], a enumeração de 8192 estratégias determinísticas com ordem fixa dá sucesso máximo de 3/4, e a matriz de processo dos autores dá (2 + √2)/4 ≈ 0,8536; essa matriz produz probabilidades normalizadas para 500 pares de operações locais aleatórias, ao contrário de um laço causal fechado. (iii) Um ambiente que registra a ordem com distinguibilidade D reduz o sucesso da tarefa do interruptor a [1 + (1 − D²)^{1/2}]/2. (iv) No modelo reversível do Estudo 05, uma intervenção altera apenas o lado oposto à fronteira mantida fixa. (v) No mesmo modelo, uma ação condicionada a um registro tem sempre exatamente uma história consistente quando recai sobre um instante posterior, e um número de histórias igual ao de pontos fixos da regra de decisão (0, 1 ou 2) quando recai sobre o evento registrado, o que reproduz o argumento do laço de Adlam [19], lido na íntegra. A literatura consultada indica que os processos fisicamente realizáveis conhecidos não violam desigualdades causais, que a realizabilidade dos que violam é uma questão aberta e que a interpretação dos experimentos com o interruptor é disputada. Os arcabouços examinados dispensam a ordem global e pressupõem a ordem local.

## 1. Questão e escopo

**Questões.** (a) A mecânica quântica admite processos sem ordem causal definida? (b) Quais foram realizados, e o que os experimentos certificam? (c) O que faz a ordem definida reaparecer? (d) De onde vem a orientação causal?

**Escopo.** Sistemas de dimensão finita, dois laboratórios, operações ideais. Não se calculam testemunhas causais nem limites para estratégias de ordem fixa gerais, que exigem programação semidefinida.

## 2. Formalismo

### 2.1 Interruptor quântico

Para unitárias A e B sobre um alvo e um qubit de controle, o interruptor é a unitária de controle (eq. 20 de [2], em notação adaptada)

W = |0⟩⟨0| ⊗ BA + |1⟩⟨1| ⊗ AB.

Em [2]: "The quantum version of this transformation—the quantum switch—produces an output circuit where the order of the connections is controlled by a quantum bit, which becomes entangled with the circuit structure". Com o controle em |+⟩ e o alvo em |ψ⟩, a medição do controle na base |±⟩ dá

P(±) = ‖(BA ± AB)ψ‖²/4.

Se [A, B] = 0, P(+) = 1; se {A, B} = 0, P(+) = 0. Com o controle sem coerência (mistura das duas ordens), P(±) = 1/2 para quaisquer unitárias.

### 2.2 Matrizes de processo

Em [1], cada parte X dispõe de um sistema de entrada X₁ e de um de saída X₂, e pode realizar qualquer instrumento quântico entre eles. As hipóteses locais são explícitas: "The local operations of each party are described by quantum mechanics", e as partes "are each certain about the causal order of events in their respective laboratories". Nenhuma estrutura causal global é pressuposta.

As probabilidades conjuntas são dadas por uma matriz de processo W:

P(resultados) = Tr[W (M^A ⊗ M^B)],

com M^X as matrizes de Choi das operações locais. W é válida se W ≥ 0 e se as probabilidades somam 1 para todo par de canais CPTP. Um processo é causalmente separável se for uma mistura de processos com ordem fixa A ≺ B e B ≺ A.

### 2.3 Jogo causal

Alice recebe o bit a; Bob recebe b e b′. Se b′ = 0, Alice deve produzir x = b; se b′ = 1, Bob deve produzir y = a. Sucesso (eq. 1 de [1]):

p = ½[P(x = b | b′ = 0) + P(y = a | b′ = 1)].

"If all events obey causal order, no strategy can allow Alice and Bob to exceed the bound" p ≤ 3/4 (eq. 2 de [1]). A matriz (eq. 7 de [1])

W = ¼[1 + (1/√2)(σ_z^{A₂}σ_z^{B₁} + σ_z^{A₁}σ_x^{B₁}σ_z^{B₂})]

dá p = (2 + √2)/4 (eq. 8 de [1]), "which proves that (7) is not causally separable".

## 3. Resultados

### 3.1 Interferência entre ordens

A = σ_z, B(φ) = cos φ σ_z + sin φ σ_x, |ψ⟩ aleatório. Então {A, B} = 2 cos φ e P(+) = cos²φ. Ver fig1_interruptor_quantico.png.

| Grandeza | Valor |
|---|---|
| Diferença máxima, simulação × ‖{A, B}ψ‖²/4 | 2,2 × 10⁻¹⁶ |
| Diferença máxima, simulação × cos²φ | 4,4 × 10⁻¹⁶ |
| P(+) com controle sem coerência, mínimo e máximo sobre φ | 0,500000; 0,500000 |

**Tarefa de comutação.** 2000 pares de unitárias em dimensão 4, sorteados entre pares que comutam (diagonais numa base aleatória comum) e pares que anticomutam (conjugados de σ_x ⊗ G₁ e σ_z ⊗ G₂, com G₁ e G₂ diagonais), com alvo aleatório. O interruptor acerta 2000 de 2000; desvio máximo de P(+) em relação a 0 ou 1: 4,4 × 10⁻¹⁵. Com a ordem sorteada e a mesma medição, o acerto médio é 0,5000.

O valor 1/2 refere-se a esse protocolo com a ordem aleatória. Não é o ótimo de estratégias de ordem fixa. Procopio et al. [4] dão, para o seu conjunto de portas, "the maximum average success rate is 0.9288" com ordem fixa e um uso de cada porta, e medem 0,973 ± 0,016 com portas de Pauli e 0,976 ± 0,015 em 100 pares. A impossibilidade de discriminação perfeita com ordem fixa e uma consulta é demonstrada por Chiribella [3] para um par específico de canais, com operadores de Kraus que comutam num caso e anticomutam no outro. O limite de [4] não foi recalculado aqui.

### 3.2 Jogo causal e consistência

**Processo de [1].** Estratégias dos autores: Alice mede σ_z na entrada (palpite x) e prepara |a⟩ na saída; Bob mede σ_z se b′ = 1, e, se b′ = 0, mede σ_x com resultado y e prepara |b ⊕ y⟩. Ver fig2_jogo_causal.png.

| Grandeza | Valor numérico | Esperado |
|---|---|---|
| Menor autovalor de W | 2,8 × 10⁻¹⁷ | 0 |
| Tr W | 4,0000 | d_{A₂}d_{B₂} = 4 |
| Sucesso p | 0,853553 | (2 + √2)/4 = 0,853553 |

**Limite com ordem fixa.** Enumeração de todas as estratégias determinísticas clássicas com um bit de mensagem:

| Ordem | Estratégias | Sucesso máximo |
|---|---|---|
| Alice ≺ Bob | 4096 | 0,7500 |
| Bob ≺ Alice | 4096 | 0,7500 |

A enumeração cobre estratégias clássicas com mensagem de um bit. O limite geral, para quaisquer recursos com ordem definida, é o teorema de [1].

**Consistência.** Para 500 pares de canais CPTP aleatórios de um qubit, a soma das probabilidades Tr[W(M^A ⊗ M^B)] ficou em 1,000000000000 em todos os casos. Para comparação, o laço causal fechado W_laço = |w⟩⟨w|, com |w⟩ = Σ_{s,t}|t⟩_{A₁}|s⟩_{A₂}|s⟩_{B₁}|t⟩_{B₂} (canal identidade de A₂ para B₁ e de B₂ para A₁), tem o mesmo traço e é positivo, mas não é um processo válido:

| Operações locais | Tr[W_laço (M^A ⊗ M^B)] |
|---|---|
| Identidade e identidade | 4,0000 |
| Identidade e σ_x | 0,0000 |
| 500 pares aleatórios | de 0,1788 a 2,2454 |

Para unitárias, o valor é |Tr(U_A U_B)|². O valor nulo é o análogo do paradoxo do avô: nenhuma história é compatível com as operações. As matrizes de processo válidas são as que excluem esses casos sem exigir ordem global.

### 3.3 Registro da ordem

Após o interruptor, um ambiente fica em |e₀⟩ ou |e₁⟩ conforme o ramo do controle, com ⟨e₀|e₁⟩ = γ. Então

P(+) = ½[1 + γ Re⟨BAψ|ABψ⟩],

e o sucesso na tarefa de comutação é (1 + γ)/2. Em termos da distinguibilidade das ordens pelo ambiente, D = (1 − γ²)^{1/2}, o sucesso é [1 + (1 − D²)^{1/2}]/2. Ver fig3_registro_da_ordem.png.

| D | 0,000 | 0,309 | 0,588 | 0,809 | 0,951 | 1,000 |
|---|---|---|---|---|---|---|
| Sucesso | 1,0000 | 0,9755 | 0,9045 | 0,7939 | 0,6545 | 0,5000 |

Diferença máxima entre a simulação com o ambiente incluído e a expressão com a coerência reduzida: 3,3 × 10⁻¹⁶.

A relação tem a forma das relações de complementaridade entre informação de caminho e visibilidade, com a ordem das operações no lugar do caminho. Com D = 1, o processo reduzido é uma mistura de ordens fixas, causalmente separável. Em [1], os autores mostram que "in the classical limit all correlations are causally ordered" e sugerem que a ordem causal observada possa "emerge from a more fundamental theory […] in a quantum-to-classical transition due to, for example, decoherence […] or coarse-grained measurements" (números de referência omitidos). O cálculo desta seção ilustra o mecanismo num caso; a aproximação com a passagem citada é desta análise.

### 3.4 Orientação causal e fronteira

Modelo da seção 3.1 do Estudo 05 (N = 8, p = 0,2), nos ensembles 𝓕 (memória em estado padrão no início) e 𝓑 (no fim). Intervenção: inverte-se S em t₄, mantêm-se a fronteira em estado padrão e os bits de acaso, e recalcula-se a trajetória a partir de t₄ no sentido oposto ao da fronteira. Ver fig4_direcao_da_influencia.png.

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| P(S_k muda) em 𝓕 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 |
| P(S_k muda) em 𝓑 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

O resultado é determinístico e decorre de a perturbação se propagar por XOR. Seu conteúdo está na definição de intervenção: o que se mantém fixo é a fronteira em estado padrão, e os efeitos ficam do lado oposto, o mesmo lado de que o observador não tem registros (Estudo 05). O modelo não é de granulação grossa e por isso não reproduz a estrutura do argumento de Ismael [17], em que a assimetria "emerges only under the macroscopic coarse-graining".

### 3.5 Teste do argumento do laço

No ensemble 𝓕 da seção 3.4, um agente lê em t₄ a célula m₃, registro de S₃, e impõe a S, num passo-alvo, o valor g(m₃), para as quatro funções g de um bit. Para cada uma das 256 histórias de acaso conta-se o número de valores impostos v ∈ {0, 1} consistentes com v = g(m₃), com m₃ calculado na história em que v foi imposto. Ver fig5_laco_de_adlam.png.

| g | Alvo t₅ | Alvo t₃ | Pontos fixos de g |
|---|---|---|---|
| Identidade | 1 | 2 | 2 |
| Negação | 1 | 0 | 0 |
| Constante 0 | 1 | 1 | 1 |
| Constante 1 | 1 | 1 | 1 |

Os valores são os mesmos em todas as histórias de acaso. Com o alvo posterior à decisão, m₃ não depende de v e há sempre exatamente uma história. Com o alvo no evento registrado, m₃ = v, e as histórias consistentes são os pontos fixos de g: nenhuma para a negação (contradição) e duas para a identidade (subdeterminação). É a versão, neste modelo, do ciclo da figura 1 de [19]. A contagem de pontos fixos é o análogo clássico do valor |Tr(U_A U_B)|² do laço da seção 3.2: 0 para a negação e 2² para a identidade.

## 4. Discussão

### 4.1 Realizável e violador

A literatura consultada separa duas classes:

- **Processos realizados ou realizáveis.** O interruptor é causalmente não separável, mas "does not violate any causal inequality" [7]. Wechs et al. [15] caracterizam os circuitos com controle quântico da ordem, que englobam "all known examples of physically realizable processes with indefinite causal order", e provam que eles "can only generate 'causal' correlations".
- **Processos que violam desigualdades causais.** "No example of a physically implementable process violating causal inequalities is known" [7]. O postulado de purificação de [9] reprova a matriz de [1] ("it is not purifiable"), mas os autores advertem que existe um processo tripartite purificável que viola desigualdades causais e que o postulado "does not rule out the violation of causal inequalities in Nature".

A certificação experimental do interruptor em [5] e [6] usa testemunhas causais, que dependem da descrição dos dispositivos: "almost 7 SDs" em [5] e "18 standard deviations beyond the definite-order bound" em [6]. Van der Lugt, Barrett e Chiribella [16] propõem uma certificação independente de dispositivos, com um observador adicional em separação tipo espaço e as hipóteses que chamam de Relativistic Causality e Free Interventions.

### 4.2 Interpretação dos experimentos

- **Oreshkov [10]:** reconhece que a interpretação "as realizations of a process with indefinite causal structure as opposed to some form of simulation of such a process has remained controversial". Propõe que os sistemas de entrada e saída das operações são subsistemas deslocalizados no tempo, o que fornece "a rigorous sense in which processes with indefinite causal structure can be said to exist within the known quantum mechanics".
- **Paunković e Vojinović [11]:** "the current quantum switch experimental implementations do not feature superpositions of causal orders between spacetime events", e tais superposições "can only occur in the context of superposed gravitational fields".
- **Zych et al. [12]:** num experimento mental com um corpo massivo em superposição espacial, a ordem temporal entre eventos fica emaranhada, e uma desigualdade de Bell para a ordem temporal pode ser violada. Concluem que "a classical notion of a causal structure is therefore untenable in any framework compatible with the basic principles of quantum mechanics and classical general relativity". Não há realização experimental.

### 4.3 Estatuto fundamental da ordem causal

As posições encontradas não convergem:

- [1] sugere que a ordem causal emerge numa transição do quântico para o clássico.
- Bombelli et al. [14] propõem que o espaço-tempo "at the smallest scales is in reality a causal set: a locally finite set of elements endowed with a partial order". A ordem causal é o dado primitivo.
- Hardy [13] constrói "a framework for probabilistic theories with non-fixed causal structure", motivado pela combinação de uma teoria probabilística com estrutura causal fixa (quântica) e de uma teoria determinística com estrutura causal dinâmica (relatividade geral).
- Van Raamsdonk [18] argumenta que "the emergence of classically connected spacetimes is intimately related to the quantum entanglement of degrees of freedom".

Em todos os arcabouços de ordem indefinida examinados, a ordem local entre entrada e saída de cada operação é pressuposta. O que se dispensa é a ordem global.

### 4.4 Orientação causal

- **Ismael [17]:** com um gradiente termodinâmico e a concepção intervencionista, as vias causais "will propagate influence into the future, but not into the past", porque o macroestado presente, na presença de uma condição de contorno de baixa entropia, "will screen off probabilistic correlations to the past".
- **Adlam [19]:** "the temporal asymmetry of influence is not merely the result of thermodynamics: it is a consequence of the fact that the modal structure of the universe must admit only processes that cannot give rise to contradictions".

**O argumento de [19], a partir do texto integral.**

1. **Alvo.** A explicação de Albert, Kutach e Loewer, em que a assimetria decorre de haver "a far wider variety of what you might call causal handles on the future" (Albert, citado em [19]). Como o gradiente termodinâmico é estatístico, essa explicação "seems to suggest that we should be able to influence the past at least a little".
2. **Laço.** Com um processo orientado para o futuro e outro orientado para o passado, compõe-se um ciclo com uma função g sem ponto fixo, e uma variável teria dois valores num mesmo ponto do espaço-tempo. "If contradictions of this kind are indeed logically and/or physically impossible, their absence cannot be a statistical matter".
3. **Quadro.** Universo-bloco com no máximo um valor por variável em cada ponto; "we will exclude branching worlds from consideration". A exclusão é estipulada, sem justificativa no texto. Exclui-se também que o valor de uma variável num ponto difira de um observador para outro. A estrutura modal não pode gerar contradições. A autora aproxima a exigência do princípio de autoconsistência de Novikov, aplicado às possibilidades e não só aos eventos.
4. **Três interditos temporais.** (1) A estrutura modal não admite processos que possam gerar contradições; (2) admite, mas "arranges accidents or interferes with free choice"; (3) o universo se ramifica. O terceiro é descartado por hipótese, e o primeiro é adotado com justificativa declaradamente empírica.
5. **Formalismo.** Matrizes e funções de processo [20] caracterizam os processos compatíveis com livre escolha local e ausência de contradições. "Thus far, all processes known to be realized in nature (without postselection) are causal." Daí o encadeamento consistente: "the output of a signaling process that is oriented forward in time can only be used as input to other signaling processes that are also oriented forward in time". O grafo de processos resulta acíclico.
6. **Agência.** Uma decisão é um processo sinalizador com memórias na entrada e ação na saída. O agente toma por passado a direção de que tem memórias, e a saída só pode alimentar processos de mesma orientação. "The asymmetry comes solely from the fact that the agent has a perspective defined by the fact that they have memories of one temporal direction and not the other".
7. **Papel da termodinâmica.** Sobre a existência de um agente com memórias, "it seems likely those questions must be answered by appeal to thermodynamics". Dada essa existência, "it is not thermodynamics that is primarily responsible for the fact that they find themselves unable to access the past".
8. **Ausência de direção objetiva.** A descrição pode ser invertida globalmente, e "differently oriented agents or devices will be subject to different temporal asymmetries".
9. **Processos não sinalizadores.** Correlações de Bell não precisam obedecer ao encadeamento; a ausência de sinalização é lida como condição para evitar contradições.
10. **Retrocausalidade.** Distingue a dinâmica, com evoluções direta e reversa independentes, que violaria o encadeamento, da "all-at-once", em que as leis se aplicam à história inteira [21] e que "does not lead to these kinds of paradoxes".
11. **Metafísica.** Propõe um grafo de processos que existe "eternally and atemporally, just like the block universe".
12. **Processos não causais.** A condição é suficiente, não necessária. "At present, there is no known way of creating noncausal processes using either classical or quantum mechanics." Sugere buscar "a theory that allows all possible process matrices and then show that only the causal processes survive in some appropriate limit"; nesse caso seria possível "acessar" o passado, mas não "mudá-lo".

**Avaliação.** É um argumento filosófico com premissas explícitas (universo-bloco, univocidade, livre escolha local, exclusão de ramificação) e uma premissa empírica (o interdito 1). Não é uma demonstração. A seção 3.4 ilustra a explicação por fronteira, e a seção 3.5, o argumento do laço. No modelo, as duas descrições coexistem: a fronteira fixa a orientação dos registros, e a consistência proíbe agir sobre o lado registrado. O modelo não decide se a segunda é redutível à primeira.

### 4.5 Implicações para a hipótese do projeto

- A versão forte de H coincide com a pergunta de abertura de [1]: "where does causal order come from, and is it a necessary property of nature?".
- A literatura sustenta ordem global indefinida com ordem local pressuposta. A ausência de qualquer ordem fundamental não tem formalismo entre os examinados.
- A noção de consistência de H tem contraparte formal: as condições de validade de uma matriz de processo.
- [19] é o texto examinado mais próximo de H em conjunto: universo-bloco de processos, consistência como restrição sobre a estrutura modal e causalidade perspectival. Há três diferenças. Primeira: [19] exclui ramificação por estipulação, e o argumento depende disso, pois a ramificação é o interdito 3. A versão de H em que as histórias são alternativas das quais uma se realiza satisfaz a premissa; a versão em que todas existem como ramos fica fora do alcance do argumento. Segunda: em [19] a consistência restringe os processos disponíveis (interdito 1) e não elimina histórias; a formulação original de H e a condição final como lei do Estudo 04 correspondem, respectivamente, aos interditos 3 e 2, correspondência proposta por esta análise. Terceira: em [19] a ordem parcial é, nos regimes conhecidos, a forma que a consistência assume, e não algo emergente.
- A retrocausalidade que [19] considera livre de paradoxos é a do tipo all-at-once, que corresponde à versão mínima de H.
- Em [19], a orientação do agente é definida pelas memórias, e a assimetria de influência decorre do encadeamento consistente, não primariamente da termodinâmica. Isso atribui aos registros um papel próprio e leva a rever a avaliação do Estudo 05, que considerou a proposição H6 sem apoio.
- A definição da ordem por registro (seção 3.3) é compatível com a tese, recorrente nos Estudos 03 a 05, de que registros conferem caráter definido a alternativas quânticas.
- Não há evidência empírica de ordem causal indefinida entre eventos do espaço-tempo.

## 5. Métodos numéricos e verificação

Código: calculos_estudo_06.py (Python 3, NumPy 2.5, Matplotlib 3.11), com semente fixa. Executar `python calculos_estudo_06.py` na pasta; as figuras são regeneradas e os números das tabelas, impressos.

| Seção | Método 1 | Método 2 |
|---|---|---|
| 3.1 | Aplicação da unitária do interruptor ao vetor de estado e projeção do controle | Norma do anticomutador; matriz densidade do controle sem coerência |
| 3.2, sucesso | Tr[W(ξ ⊗ η)] com matrizes de Choi 16 × 16 | Valor analítico (2 + √2)/4 |
| 3.2, limite | Enumeração de 2 × 4096 estratégias determinísticas | Teorema de [1] |
| 3.2, consistência | Canais aleatórios por isometrias de Haar | Expressão \|Tr(U_A U_B)\|² para o laço |
| 3.3 | Vetor de estado de controle, alvo e ambiente | Coerência do controle multiplicada por γ |
| 3.4 | Enumeração das 256 histórias com a lei aplicada bit a bit | Propagação da perturbação por XOR |
| 3.5 | Enumeração de histórias e valores impostos, com a lei aplicada bit a bit | Contagem dos pontos fixos de g |

## 6. Limitações

- **Sem otimização sobre estratégias.** Não se calcularam testemunhas causais, o ótimo de ordem fixa para a tarefa de comutação nem o limite quântico do jogo causal.
- **Seção 3.2.** A enumeração do limite causal é restrita a estratégias clássicas determinísticas com um bit de mensagem.
- **Seção 3.3.** Um único modelo de registro; não se demonstrou a separabilidade causal do processo reduzido além do caso D = 1.
- **Seção 3.4.** Modelo sem granulação grossa; o resultado depende da definição de intervenção adotada.
- **Literatura.** Campo ativo e com posições divergentes. Leram-se os textos completos de [1], [2], [3], [4], [7], [9], [15] e [16] por busca automatizada; [19] foi lido diretamente, na íntegra; dos demais, o resumo. As referências [20] e [21] são citadas por meio de [19].
- **Mesma autoria.** Cálculos feitos e conferidos pelo mesmo agente, um modelo de linguagem.
- **Sem revisão humana.** Nenhum físico revisou este documento.

## 7. Conclusões

- A mecânica quântica admite, formalmente, processos sem ordem causal global definida e livres de contradição; a condição de validade é a normalização das probabilidades para todas as operações locais.
- O interruptor quântico realiza uma superposição de ordens com vantagem mensurável, mas não viola desigualdades causais; não se conhece realização física de processos que as violem.
- Um registro da ordem restaura a ordem definida, com sucesso [1 + (1 − D²)^{1/2}]/2 no modelo estudado.
- A orientação causal pode ser descrita como consequência de uma condição de contorno, posição defendida e contestada na literatura.
- O argumento de [19], de que a impossibilidade de agir sobre o passado decorre da exclusão de contradições e não é estatística, é reproduzível num modelo mínimo: agir sobre o evento registrado admite regras sem história consistente, e agir sobre o lado oposto nunca.
- A hipótese de que nenhuma ordem causal é fundamental excede os formalismos disponíveis, que mantêm a ordem local.

## 8. Referências

Existência e dados bibliográficos conferidos em 27 e 28/11/2026 por busca automatizada (Crossref, arXiv, páginas das editoras). Indica-se o que foi lido.

- [1] ORESHKOV, O.; COSTA, F.; BRUKNER, Č. Quantum correlations with no causal order. Nature Communications, 3, 1092, 2012. https://doi.org/10.1038/ncomms2076 — arXiv:1105.4464 (texto completo)
- [2] CHIRIBELLA, G.; D'ARIANO, G. M.; PERINOTTI, P.; VALIRON, B. Quantum computations without definite causal structure. Physical Review A, 88, 022318, 2013. https://doi.org/10.1103/PhysRevA.88.022318 — arXiv:0912.0195 (preprint)
- [3] CHIRIBELLA, G. Perfect discrimination of no-signalling channels via quantum superposition of causal structures. Physical Review A, 86, 040301(R), 2012. https://doi.org/10.1103/PhysRevA.86.040301 — arXiv:1109.5154 (preprint)
- [4] PROCOPIO, L. M. et al. Experimental superposition of orders of quantum gates. Nature Communications, 6, 7913, 2015. https://doi.org/10.1038/ncomms8913 — arXiv:1412.4006 (texto completo)
- [5] RUBINO, G. et al. Experimental verification of an indefinite causal order. Science Advances, 3, e1602589, 2017. https://doi.org/10.1126/sciadv.1602589 — arXiv:1608.01683 (resumo)
- [6] GOSWAMI, K. et al. Indefinite Causal Order in a Quantum Switch. Physical Review Letters, 121, 090503, 2018. https://doi.org/10.1103/PhysRevLett.121.090503 — arXiv:1803.04302 (resumo)
- [7] ARAÚJO, M.; BRANCIARD, C.; COSTA, F.; FEIX, A.; GIARMATZI, C.; BRUKNER, Č. Witnessing causal nonseparability. New Journal of Physics, 17, 102001, 2015. https://doi.org/10.1088/1367-2630/17/10/102001 — arXiv:1506.03776 (texto completo)
- [8] ORESHKOV, O.; GIARMATZI, C. Causal and causally separable processes. New Journal of Physics, 18, 093020, 2016. https://doi.org/10.1088/1367-2630/18/9/093020 — arXiv:1506.05449 (resumo; não usado no texto)
- [9] ARAÚJO, M.; FEIX, A.; NAVASCUÉS, M.; BRUKNER, Č. A purification postulate for quantum mechanics with indefinite causal order. Quantum, 1, 10, 2017. https://doi.org/10.22331/q-2017-04-26-10 — arXiv:1611.08535 (texto completo)
- [10] ORESHKOV, O. Time-delocalized quantum subsystems and operations: on the existence of processes with indefinite causal structure in quantum mechanics. Quantum, 3, 206, 2019. https://doi.org/10.22331/q-2019-12-02-206 — arXiv:1801.07594 (resumo)
- [11] PAUNKOVIĆ, N.; VOJINOVIĆ, M. Causal orders, quantum circuits and spacetime: distinguishing between definite and superposed causal orders. Quantum, 4, 275, 2020. https://doi.org/10.22331/q-2020-05-28-275 — arXiv:1905.09682 (resumo)
- [12] ZYCH, M.; COSTA, F.; PIKOVSKI, I.; BRUKNER, Č. Bell's theorem for temporal order. Nature Communications, 10, 3772, 2019. https://doi.org/10.1038/s41467-019-11579-x — arXiv:1708.00248 (resumo)
- [13] HARDY, L. Towards quantum gravity: a framework for probabilistic theories with non-fixed causal structure. Journal of Physics A: Mathematical and Theoretical, 40, 3081–3099, 2007. https://doi.org/10.1088/1751-8113/40/12/S12 — arXiv:gr-qc/0608043 (resumo)
- [14] BOMBELLI, L.; LEE, J.; MEYER, D.; SORKIN, R. D. Space-time as a causal set. Physical Review Letters, 59, 521–524, 1987. https://doi.org/10.1103/PhysRevLett.59.521 (resumo)
- [15] WECHS, J.; DOURDENT, H.; ABBOTT, A. A.; BRANCIARD, C. Quantum Circuits with Classical Versus Quantum Control of Causal Order. PRX Quantum, 2, 030335, 2021. https://doi.org/10.1103/PRXQuantum.2.030335 — arXiv:2101.08796 (preprint)
- [16] VAN DER LUGT, T.; BARRETT, J.; CHIRIBELLA, G. Device-independent certification of indefinite causal order in the quantum switch. Nature Communications, 14, 5811, 2023. https://doi.org/10.1038/s41467-023-40162-8 — arXiv:2208.00719 (texto completo)
- [17] ISMAEL, J. Reflections on the asymmetry of causation. Interface Focus, 13, 20220081, 2023. https://doi.org/10.1098/rsfs.2022.0081 (resumo)
- [18] VAN RAAMSDONK, M. Building up spacetime with quantum entanglement. General Relativity and Gravitation, 42, 2323–2329, 2010. https://doi.org/10.1007/s10714-010-1034-0 — arXiv:1005.3035 (resumo)
- [19] ADLAM, E. The Temporal Asymmetry of Influence Is Not Statistical. Philosophy of Science, 90, 855–879, 2023. https://doi.org/10.1017/psa.2023.55 — preprint em PhilSci-Archive 22138 (versão publicada, de acesso aberto, lida na íntegra)
- [20] BAUMELER, Ä.; COSTA, F.; RALPH, T. C.; WOLF, S.; ZYCH, M. Reversible time travel with freedom of choice. Classical and Quantum Gravity, 36, 224002, 2019. https://doi.org/10.1088/1361-6382/ab4973 — arXiv:1703.00779 (citado por meio de [19]; dados e resumo conferidos em 28/11/2026, no Estudo 07)
- [21] ADLAM, E. Two roads to retrocausality. Synthese, 200, 422, 2022. https://doi.org/10.1007/s11229-022-03919-0 — arXiv:2201.12934 (citado por meio de [19]; dados, resumo e seção 3 do preprint conferidos em 28/11/2026, no Estudo 07)
