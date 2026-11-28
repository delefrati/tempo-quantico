# Estudo 03 — Tempo relacional: o mecanismo de Page–Wootters em dimensão finita

**Versão técnica.** A versão em linguagem simples está em estudo_03_tempo_de_dentro.md.

27 de novembro de 2026 | Documento de estudo, não revisado por pares. Redigido por Claude (Anthropic) dentro do projeto *tempo quântico*; cálculos e conferência bibliográfica descritos nas seções 6 e 9.

## Resumo

Reproduz-se numericamente o mecanismo de Page–Wootters [1, 2] num modelo mínimo: um relógio de N níveis igualmente espaçados e um qubit, num autoestado do Hamiltoniano total. Quatro resultados são obtidos, cada um por dois métodos independentes. (i) O estado global é estacionário, e os estados do qubit condicionados à leitura do relógio coincidem com a solução da equação de Schrödinger (fidelidade 1 até a precisão de máquina); as leituras do relógio são equiprováveis. (ii) A entropia de emaranhamento relógio–sistema é a entropia do estado do sistema promediado no tempo; para o qubit, a distinguibilidade máxima entre estados condicionados vale D_max = (2S_L)^{1/2}, com S_L a entropia linear, e anula-se sem emaranhamento. (iii) Uma leitura do relógio com resolução finita, descrita por uma POVM gaussiana de largura s, produz defasagem pura na base de energia do sistema, com fator exp(−(ΔE)²s²/2ħ²). (iv) A fórmula condicional aplicada duas vezes dá P = δ_jk δ_ab para perguntas em dois tempos, o que reproduz a redução ao absurdo de Kuchař [8]; com a primeira medição descrita como registro numa memória interna, na linha de [4], recuperam-se as probabilidades de transição usuais. O modelo com relógio ideal é empiricamente equivalente à mecânica quântica usual. Ele não seleciona uma seta do tempo, e a ordem das leituras é herdada do gerador do relógio. As objeções de Kuchař são descritas a partir do original; as que tratam de sistemas de Klein–Gordon e da violação do vínculo não são avaliadas.

## 1. Questão e escopo

**Questão.** Um estado global estacionário pode conter, em suas correlações internas, a evolução temporal observada por subsistemas?

**Escopo.** Dimensão finita, relógio ideal sem interação com o sistema, espectros comensuráveis. A única exceção é a seção 4.4(b), em que uma interação entre sistema e memória é disparada pelo relógio. Não se tratam relógios contínuos, relógios em interação [6], vários relógios [10] nem a formulação relativística.

## 2. Formalismo

### 2.1 Relógio finito

Relógio de N níveis igualmente espaçados (ħ = 1, tique δ = 1):

H_C = Σ_n E_n |n⟩⟨n|,  E_n = 2πn/(Nδ),  n = 0, …, N−1.

Estados de tempo:

|t_k⟩ = N^{−1/2} Σ_n e^{−iE_n t_k} |n⟩,  t_k = kδ.

Propriedades: ⟨t_j|t_k⟩ = δ_jk, e e^{−iH_C δ}|t_k⟩ = |t_{k+1 mod N}⟩. O relógio é periódico, com período Nδ. O operador T̂ = Σ_k t_k|t_k⟩⟨t_k| não é canonicamente conjugado a H_C, como exige a dimensão finita.

A atribuição dessa construção a Peres [11] apoia-se numa fonte secundária [12]; o resumo de [11] não a descreve.

### 2.2 Vínculo e espaço de soluções

O estado global satisfaz

Ĵ|Ψ⟩ = (H_C ⊗ 1 + 1 ⊗ H_S − E_tot)|Ψ⟩ = 0.

Para H_S = Σ_j ε_j|ε_j⟩⟨ε_j| não degenerado, o núcleo de Ĵ é gerado pelos produtos |n_j⟩|ε_j⟩ tais que E_{n_j} = E_tot − ε_j. Exige-se, portanto, que cada energia do sistema tenha um nível correspondente no relógio (comensurabilidade). Nesse caso dim ker Ĵ = dim ℋ_S, e

|Ψ⟩ = Σ_j c_j |n_j⟩|ε_j⟩.

A escolha do vetor no núcleo equivale à escolha da condição inicial do sistema.

### 2.3 Estado condicionado

Como ⟨t|n⟩ = N^{−1/2}e^{iE_n t}, para qualquer t real:

(⟨t| ⊗ 1)|Ψ⟩ = N^{−1/2} e^{iE_tot t} e^{−iH_S t}|ψ_0⟩,  |ψ_0⟩ = Σ_j c_j|ε_j⟩.

O estado condicionado obedece à equação de Schrödinger com Hamiltoniano H_S, a menos de uma fase global. Segue que P(t_k) = 1/N para todo k, e que o estado global tem a forma de estado de história:

|Ψ⟩ = N^{−1/2} Σ_k |t_k⟩ ⊗ e^{iE_tot t_k} e^{−iH_S t_k}|ψ_0⟩.

### 2.4 Estado reduzido e emaranhamento

ρ_S = Tr_C|Ψ⟩⟨Ψ| = Σ_j |c_j|² |ε_j⟩⟨ε_j| = (1/N) Σ_k |ψ_k⟩⟨ψ_k|.

O estado reduzido do sistema é o estado promediado no tempo, diagonal na base de energia. A entropia de emaranhamento entre relógio e sistema é a entropia de von Neumann dessa média temporal. Sem emaranhamento, |ψ_0⟩ é autoestado de H_S e o sistema é estacionário em relação ao relógio.

## 3. Modelo numérico

Qubit com H_S = (ω/2)σ_x e ω = 2πr/(Nδ), r inteiro; E_tot = ω/2. O núcleo de Ĵ é gerado por |0⟩|+x⟩ e |r⟩|−x⟩. Parâmetros: N = 32, r = 2 (seções 4.1 e 4.2); N = 240, r variável (seção 4.3).

## 4. Resultados

### 4.1 Estado estacionário e evolução condicionada

Estado inicial |ψ_0⟩ = |↑_z⟩, para o qual ⟨σ_z⟩(t) = cos ωt. Ver fig1_fora_e_dentro.png.

| Grandeza | Valor numérico | Esperado |
|---|---|---|
| dim ker Ĵ | 2 | 2 |
| ‖Ĵ\|Ψ⟩‖ | 0,0 | 0 |
| min_τ \|⟨Ψ\|e^{−iĴτ}\|Ψ⟩\|², τ ∈ [0, Nδ] | 1,000000000000000 | 1 |
| P(t_k), mínimo e máximo | 0,031250 | 1/N = 0,031250 |
| Fidelidade mínima entre estado condicionado e solução de Schrödinger | 0,999999999999999 | 1 |
| max_k \|⟨σ_z⟩_PW − ⟨σ_z⟩_Schr\| | 6,7 × 10⁻¹⁶ | 0 |
| max_k \|⟨σ_z⟩_PW − cos ωt_k\| | 3,3 × 10⁻¹⁶ | 0 |
| \|⟨Ψ_história\|Ψ⟩\| (forma da seção 2.3) | 1,000000000000000 | 1 |
| ⟨σ_z⟩ sem condicionar | 0,0 | 0 |

Para contraste, o estado produto |t_0⟩|↑_z⟩, que não satisfaz o vínculo, tem sobreposição nula com o estado inicial já em τ = δ (painel esquerdo da figura).

### 4.2 Emaranhamento e distinguibilidade

Família |ψ_0(α)⟩ = cos α|+x⟩ + sin α|−x⟩, para a qual |Ψ⟩ = cos α|0⟩|+x⟩ + sin α|r⟩|−x⟩ já está na forma de Schmidt. Com p = cos²α:

S = −p log₂ p − (1−p) log₂(1−p),

|⟨ψ_0|ψ_t⟩|² = 1 − sin²(2α) sin²(ωt/2),

D_max = max_t (1 − |⟨ψ_0|ψ_t⟩|²)^{1/2} = |sin 2α| = (2S_L)^{1/2},  S_L = 1 − Tr ρ_S² = 2p(1−p).

Ver fig2_emaranhamento_e_mudanca.png.

| α (graus) | S (bits) | D_max |
|---|---|---|
| 0 | 0,0000 | 0,0000 |
| 5 | 0,0644 | 0,1736 |
| 10 | 0,1952 | 0,3420 |
| 15 | 0,3546 | 0,5000 |
| 20 | 0,5206 | 0,6428 |
| 25 | 0,6770 | 0,7660 |
| 30 | 0,8113 | 0,8660 |
| 35 | 0,9139 | 0,9397 |
| 40 | 0,9781 | 0,9848 |
| 45 | 1,0000 | 1,0000 |

Erro máximo em relação às expressões analíticas: 1,1 × 10⁻¹⁵ em S (via valores singulares de Ψ) e 2,1 × 10⁻⁸ em D_max. O segundo é o esperado: a raiz quadrada de 1 − F amplifica o erro de arredondamento de F quando F ≈ 1.

### 4.3 Leitura do relógio com resolução finita

Leitura imprecisa descrita pela POVM

E_T = Σ_k w_s(k − T) |t_k⟩⟨t_k|,  Σ_T E_T = 1,

com w_s gaussiana periódica normalizada de desvio padrão s. O estado do sistema dado o resultado T é

ρ_S(T) = Tr_C[(E_T ⊗ 1)|Ψ⟩⟨Ψ|] / p_T = Σ_k w_s(k − T) |ψ_k⟩⟨ψ_k|.

Na base de energia de S, as populações não mudam e as coerências são multiplicadas por

F(Δ) = Σ_m w_s(m) cos(Δ·mδ) ≈ exp(−Δ²s²/2),  Δ = ε_j − ε_l.

É um canal de defasagem pura. Para o qubit, ⟨σ_z⟩_T = F(ω) cos ωT e Tr ρ_S² = (1 + F²)/2. Em termos do período P = 2π/ω, F = exp(−2π²(s/P)²).

Parâmetros: N = 240, s = 8. Ver fig3_relogio_impreciso.png.

| r (ciclos por volta) | s/P | F numérico | Soma discreta | exp(−2π²(s/P)²) | Pureza mínima | Diferença entre métodos |
|---|---|---|---|---|---|---|
| 1 | 0,033 | 0,978306 | 0,978306 | 0,978306 | 0,9785 | 1,7 × 10⁻¹⁵ |
| 2 | 0,067 | 0,916008 | 0,916008 | 0,916008 | 0,9195 | 8,9 × 10⁻¹⁶ |
| 3 | 0,100 | 0,820869 | 0,820869 | 0,820869 | 0,8369 | 1,1 × 10⁻¹⁵ |
| 4 | 0,133 | 0,704041 | 0,704041 | 0,704041 | 0,7478 | 8,9 × 10⁻¹⁶ |
| 5 | 0,167 | 0,577925 | 0,577925 | 0,577925 | 0,6670 | 1,2 × 10⁻¹⁵ |
| 6 | 0,200 | 0,454041 | 0,454041 | 0,454041 | 0,6031 | 8,9 × 10⁻¹⁶ |
| 8 | 0,267 | 0,245692 | 0,245692 | 0,245692 | 0,5302 | 1,0 × 10⁻¹⁵ |
| 10 | 0,333 | 0,111554 | 0,111554 | 0,111554 | 0,5062 | 8,9 × 10⁻¹⁶ |
| 12 | 0,400 | 0,042499 | 0,042499 | 0,042499 | 0,5009 | 1,0 × 10⁻¹⁵ |
| 16 | 0,533 | 0,003644 | 0,003644 | 0,003644 | 0,5000 | 8,9 × 10⁻¹⁶ |

A soma discreta e a gaussiana contínua coincidem em seis casas porque s ≫ δ.

**Relação com a literatura.**

- Moreva et al. [3] relatam, na segunda parte do experimento, visibilidade reduzida, que atribuem a "decoherence effect due to the use of a low-resolution clock".
- Gambini, Porto e Pullin [7] propõem que relógios realistas levam a ∂ρ/∂T = −i[H,ρ] − σ(T)[H,[H,ρ]], com σ ligado à taxa de crescimento da dispersão do relógio. A estrutura é a mesma: supressão das coerências na base de energia, dependente de (ΔE × dispersão do relógio)². A diferença é que, em [7], a dispersão cresce com o tempo decorrido e o efeito se acumula; aqui ela é constante. A correspondência exata de fatores numéricos não foi verificada.

### 4.4 Probabilidades em dois tempos

Pergunta posta por Kuchař [8, p. 74]: "If one finds the particle at Q′ at the time T′, what is the probability of finding it at Q″ at the time T″ > T′?"

**(a) Fórmula condicional iterada.** Seja Â_{k,a} = |t_k⟩⟨t_k| ⊗ |a⟩⟨a|. A fórmula fundamental da interpretação, P(B|C) = ⟨Ψ|ĈB̂Ĉ|Ψ⟩/⟨Ψ|Ĉ|Ψ⟩ (eq. 13.3 de [8]), aplicada como na eq. (13.19), dá

P(Â_{k,b} | Â_{j,a}) = |⟨t_j|t_k⟩|² |⟨a|b⟩|² = δ_jk δ_ab.

É o análogo discreto das eqs. (13.20) e (13.22) de [8]. No modelo da seção 4.1, com j = 4 e a = ↑_z:

| Grandeza | Valor numérico |
|---|---|
| Probabilidade de inversão (b = ↓_z), máximo sobre k | 0,0 |
| Probabilidade de permanência (b = ↑_z) em k = j | 1,000000 |
| Probabilidade de permanência, máximo sobre k ≠ j | 8 × 10⁻¹⁸ |
| Resposta usual sin²(ω(t_k − t_j)/2), máximo sobre k | 1,000000 |
| ‖ĴÂ_{j,a}\|Ψ⟩‖ / ‖Â_{j,a}\|Ψ⟩‖ | 3,38 |

A última linha mostra que o estado projetado, proporcional a |t_j⟩|a⟩, deixa o núcleo de Ĵ. É a violação do vínculo que Kuchař aponta como causa do resultado.

**(b) Registro interno.** Universo = relógio ⊗ S ⊗ M, com M uma memória de um qubit. O relógio é agora um registro de posição k = 0, …, N−1. A cada tique o sistema evolui por u = e^{−iH_S δ}, e no tique j uma porta CNOT copia σ_z de S em M:

V_k = u ⊗ 1 (k ≠ j),  V_j = CNOT_{S→M}(u ⊗ 1).

Hamiltoniano de propagação, independente do tempo:

H_prop = ½ Σ_{k=1}^{N−1} [(|k−1⟩⟨k−1| + |k⟩⟨k|) ⊗ 1 − |k⟩⟨k−1| ⊗ V_k − |k−1⟩⟨k| ⊗ V_k†].

H_prop é positivo semidefinido, e seu núcleo é formado pelos estados de história

|Ψ⟩ = N^{−1/2} Σ_k |k⟩ ⊗ V_k ⋯ V_1 |φ_0⟩.

O estado global continua sendo um autoestado de energia zero de um Hamiltoniano fixo. Com |φ_0⟩ = |↑_z⟩_S|0⟩_M, para k ≥ j:

P(S = b | M = a, relógio = k) = |⟨b|u^{k−j}|a⟩|²,

que é a probabilidade de transição usual. A pergunta em dois tempos tornou-se uma pergunta de tempo único sobre a correlação entre S e o registro em M.

Ver fig4_dois_instantes.png. Parâmetros: N = 32, r = 2, j = 4 (ωt_j = π/2).

| Grandeza | Valor numérico | Esperado |
|---|---|---|
| dim ker H_prop | 4 | dim(ℋ_S ⊗ ℋ_M) = 4 |
| ‖H_prop\|Ψ⟩‖ | 1,4 × 10⁻¹⁵ | 0 |
| Primeiro autovalor não nulo | 0,0048 | 1 − cos(π/N) = 0,0048 |
| P(M = ↑), P(M = ↓) em k = j | 0,500000; 0,500000 | 1/2; 1/2 |
| Amplitude máxima de M = 1 para k < j | 2,5 × 10⁻¹⁵ | 0 |
| Infidelidade máxima de S contra Schrödinger, k < j | 2,8 × 10⁻¹⁴ | 0 |
| Diferença máxima, P(↓ \| ↑) estático × sequencial | 1,3 × 10⁻¹⁴ | 0 |
| Diferença máxima, probabilidades conjuntas (4 combinações, k ≥ j) | 4,6 × 10⁻¹⁴ | 0 |

| k | Usual (sequencial) | Registro interno | Fórmula iterada |
|---|---|---|---|
| 4 | 0,000000 | 0,000000 | 0,000000 |
| 6 | 0,146447 | 0,146447 | 0,000000 |
| 8 | 0,500000 | 0,500000 | 0,000000 |
| 12 | 1,000000 | 1,000000 | 0,000000 |
| 16 | 0,500000 | 0,500000 | 0,000000 |
| 20 | 0,000000 | 0,000000 | 0,000000 |

**Alcance do resultado.**

- A construção (b) segue a ideia de [4], medição como interação unitária com uma memória interna e condicionamento ao relógio e aos registros. Não reproduz o formalismo de [4], que usa relógio contínuo e vínculo com Hamiltoniano dependente da leitura do relógio.
- O relógio de (b) é um registro de posição com Hamiltoniano de salto (construção de Feynman–Kitaev [13]), e não o relógio de níveis de energia da seção 2. A mudança é necessária porque uma interação disparada pelo relógio não tem a forma H_C + H_S.
- O condicionamento final em (b) ainda usa um projetor que não comuta com H_prop. A objeção de Kuchař sobre a derivação da fórmula condicional (seção 5.2, objeção 2) não é respondida por este cálculo.

## 5. Discussão

### 5.1 Equivalência e conteúdo empírico

Com relógio ideal, o modelo reproduz exatamente as estatísticas de tempo único da mecânica quântica usual (seção 4.1). Wootters [2] formula isso como substituição "without loss of observational content". Höhn, Smith e Lock [5] demonstram a equivalência entre Page–Wootters, observáveis relacionais de Dirac e quantização reduzida. Pela classificação do documento-base (§8.1), trata-se de uma formulação empiricamente equivalente.

Desvios só aparecem quando se relaxam as idealizações:

- **Relógio em interação com o sistema:** equação de Schrödinger não local no tempo; a evolução permanece unitária [6].
- **Relógios que gravitam:** emaranham-se por dilatação temporal, e o tempo de um relógio isolado deixa de ser bem definido [10].
- **Relógios de resolução finita:** defasagem (seção 4.3 e [7]).

Nenhum desses desvios foi observado como efeito fundamental.

### 5.2 A crítica de Kuchař, a partir do original

Foram lidas as seções 12, 13 e 16 do preprint de [8]. A seção 13 ocupa as páginas 69 a 76 do preprint, o que explica a citação "pg. 69-76" em [4].

**Enquadramento.** Kuchař classifica a proposta entre as interpretações de "quantum gravity without time" e a apresenta como "an attempt to introduce dynamics into the naive Schrödinger interpretation". Declara deixar de lado o argumento de superseleção de Page e Wootters. Analisa dois modelos:

- a partícula newtoniana parametrizada, H = P_T + P_Q²/2m + W(Q) = 0 (eq. 13.4);
- duas partículas sem interação num estado estacionário, H = h_T + h_Q − E = 0 (eq. 13.5), com a primeira no papel de relógio.

O segundo tem a estrutura do modelo da seção 3.

**O que ele reconhece.** A fórmula condicional reproduz a densidade |Ψ(T′,Q′)|² normalizada (eq. 13.8). No tratamento de Page–Wootters, a probabilidade condicional depende de τ como se o observável obedecesse à equação de Heisenberg, "in spite of the fact that |Ψ⟩ is a stationary state". Ele nota que isso "seems to suggest that the problems of time are pseudoproblems". É o regime verificado na seção 4.1. Exige-se que o projetor do relógio não comute com Ĥ (eq. 13.11); do contrário, "the particle clock would not run".

**As três objeções.**

1. **Sistemas de Klein–Gordon.** Para a partícula relativística parametrizada, a previsão (13.8) "is different from the accepted expression for the probability of the localization of a relativistic particle".
2. **Violação dos vínculos.** A fórmula condicional é ordinariamente derivada das regras de medição por um aparelho externo: seleciona-se o subensemble |Ψ_C⟩ = Ĉ|Ψ⟩ e mede-se B̂ nele. Como Ĉ e B̂ não comutam com Ĥ, a medição leva o estado para fora do espaço físico. "The conditional probability interpretation is thus based on a postulate whose derivation violates the constraints." Kuchař cita a resposta de Page, para quem o estado intermediário é "actually only a calculational tool" e o colapso deve ser pensado "as part of one's computational process, not as a physical process", e a rejeita: "such an attempt to brush aside the violation of the constraint as a mere verbal artifice does not stand closer scrutiny".
3. **Propagadores errados.** Os proponentes só haviam calculado probabilidades num único instante. Para a pergunta em dois tempos, a eq. (13.19) dá |δ(T′−T″)δ(Q′−Q″)|² (eq. 13.20) em vez do quadrado do propagador: "the conditional probability interpretation prohibits the absolute time to flow and the Newtonian particle to move!". O tratamento de Page–Wootters dá o mesmo (eq. 13.22). Kuchař atribui o resultado à objeção 2: a primeira medição é completa e reduz o estado físico a um estado não físico "that has nothing to do with the original |Ψ⟩". Conclui: "I regard Eq. (13.20) as a reduction ad absurdum of the conditional probability interpretation."

Ele antecipa a possibilidade de reprojetar o estado no espaço físico após cada medição e declina analisá-la "before someone seriously proposes it". No resumo (p. 90): "the conditional probability interpretation predicts wrong dynamics for well understood systems, like the parametrized Newtonian particle".

**Comparação com a descrição de segunda mão.** A versão anterior deste estudo descrevia as objeções a partir de [5]. As três estavam corretas. O original acrescenta o reconhecimento explícito do resultado de tempo único, a relação causal entre as objeções 2 e 3, a resposta de Page e o fato de o modelo analisado ser da mesma classe do usado aqui.

**Respostas na literatura.**

- **Giovannetti, Lloyd e Maccone [4]:** descrevem cada medição como interação de von Neumann com uma memória interna ao estado global; condicionar ao relógio e aos registros dá as estatísticas corretas de medições sequenciais.
- **Höhn, Smith e Lock [5]:** afirmam que a objeção 2 é incorreta e resolvem a 3 com probabilidades condicionais de observáveis relacionais, sem aproximações, relógios ideais ou sistemas auxiliares.
- **Marletto e Vedral [9]:** afirmam que as ambiguidades atribuídas ao modelo não existem.

**Situação neste estudo.** A objeção 3 foi reproduzida (seção 4.4a), e uma resolução por registros internos foi verificada num modelo mínimo (seção 4.4b). As objeções 1 e 2 não foram avaliadas, e não se verificou se a 1 recebeu resposta na literatura.

### 5.3 O que o mecanismo não fornece

1. **Seta do tempo.** A construção é invariante sob a reindexação k → −k. As duas ordenações são igualmente consistentes com o mesmo |Ψ⟩.
2. **Ordem emergente.** A ordenação das leituras é fixada pelo grupo gerado por H_C. O mecanismo elimina o parâmetro externo, mas herda a ordem do gerador do relógio. Não é um modelo de ordem causal emergente.
3. **Um "agora" único.** Todas as leituras são equiprováveis, e o condicionamento é imposto. Estruturalmente, |Ψ⟩ = N^{−1/2}Σ_k|t_k⟩|ψ_k⟩ é uma decomposição em estados relativos, com o índice temporal no lugar do índice de ramo. Esta é uma observação deste estudo, não extraída das fontes consultadas.

### 5.4 Implicações para a hipótese do projeto

- A versão mínima de H tem aqui uma realização matemática explícita e empiricamente equivalente à dinâmica usual.
- A intuição de "indeterminação temporal" adquire sentido preciso: a leitura do relógio está uniformemente distribuída e emaranhada com o restante do universo.
- A versão forte não é apoiada (seção 5.3, item 2).
- Não há qualquer elemento retrocausal.
- Uma eventual diferença empírica estaria no regime de relógios não ideais (seção 5.1).

## 6. Métodos numéricos e verificação

Código: calculos_estudo_03.py (Python 3, NumPy 2.5, Matplotlib 3.11). Executar `python calculos_estudo_03.py` na pasta; as figuras são regeneradas e os números das tabelas, impressos.

**Método sem tempo (seções 4.1 a 4.3).** Constrói-se Ĵ como matriz 2N × 2N, diagonaliza-se, toma-se o núcleo (autovalores com módulo < 10⁻⁹) e projeta-se nele a semente |t_0⟩|ψ_0⟩. Os estados condicionados são (⟨t_k| ⊗ 1)|Ψ⟩ normalizados. Nenhuma equação de evolução entra nesse caminho.

**Método dinâmico.** Diagonaliza-se apenas H_S (2 × 2) e calcula-se e^{−iH_S t}|ψ_0⟩.

**Conferências adicionais.**

- Seção 4.1: comparação com o estado de história montado a partir do método dinâmico; estacionariedade sob e^{−iĴτ} em 1601 valores de τ.
- Seção 4.2: entropia pelos valores singulares de Ψ (matriz N × 2) contra a expressão analítica.
- Seção 4.3: caminho 1, elemento de POVM no espaço do relógio e traço parcial do estado global; caminho 2, média ponderada dos estados dinâmicos. Diferença máxima entre as matrizes densidade: 1,7 × 10⁻¹⁵.
- Seção 4.4(a): produto explícito de projetores 2N × 2N sobre o estado da seção 4.1, comparado com a expressão δ_jk δ_ab.
- Seção 4.4(b): caminho 1, diagonalização de H_prop (4N × 4N), núcleo e projeção da semente |0⟩|φ_0⟩, seguida de probabilidades condicionais num único tique; caminho 2, dinâmica sequencial usual com colapso (evoluir até t_j, medir σ_z, evoluir até t_k, medir).

## 7. Limitações

- **Comensurabilidade e periodicidade.** O relógio finito exige energias do sistema alinhadas aos seus níveis, e o universo do modelo é periódico. Um sistema genérico requer relógio contínuo ou solução aproximada.
- **Sistema mínimo.** Um qubit não permite testar a dependência com a dimensão nem espectros não triviais.
- **Dois tempos só num caso.** A seção 4.4 trata uma única medição intermediária, projetiva e ideal, num qubit. Medições repetidas, não ideais ou em sistemas maiores não foram testadas.
- **Objeções 1 e 2 de Kuchař.** Não foram avaliadas (seção 5.2).
- **Mesma autoria.** Cálculos feitos e conferidos pelo mesmo agente, um modelo de linguagem. A concordância entre métodos não exclui erro de modelagem comum aos dois.
- **Sem revisão humana.** Nenhum físico revisou este documento.

## 8. Conclusões

- Um autoestado do Hamiltoniano total de relógio mais sistema codifica a evolução de Schrödinger do sistema nas correlações com o relógio. Verificado numericamente até a precisão de máquina.
- O emaranhamento relógio–sistema é a entropia do estado promediado no tempo. Sem ele, não há evolução relacional.
- Resolução finita na leitura do relógio equivale a defasagem na base de energia, com fator gaussiano em ΔE·s.
- A fórmula condicional iterada falha em perguntas de dois tempos, como apontou Kuchař. Tratar a primeira medição como registro interno recupera as probabilidades usuais no modelo testado.
- O mecanismo é uma reformulação empiricamente equivalente no caso ideal. Não fornece seta do tempo nem ordem emergente.

## 9. Referências

Existência e dados bibliográficos conferidos em 27/11/2026 por busca automatizada (Crossref, arXiv, OpenAlex, páginas das editoras). Indica-se o que foi lido.

- [1] PAGE, D. N.; WOOTTERS, W. K. Evolution without evolution: Dynamics described by stationary observables. Physical Review D, 27, 2885–2892, 1983. https://doi.org/10.1103/PhysRevD.27.2885 (resumo)
- [2] WOOTTERS, W. K. "Time" replaced by quantum correlations. International Journal of Theoretical Physics, 23, 701–711, 1984. https://doi.org/10.1007/BF02214098 (resumo)
- [3] MOREVA, E.; BRIDA, G.; GRAMEGNA, M.; GIOVANNETTI, V.; MACCONE, L.; GENOVESE, M. Time from quantum entanglement: An experimental illustration. Physical Review A, 89, 052122, 2014. https://doi.org/10.1103/PhysRevA.89.052122 — arXiv:1310.4691 (preprint consultado)
- [4] GIOVANNETTI, V.; LLOYD, S.; MACCONE, L. Quantum time. Physical Review D, 92, 045033, 2015. https://doi.org/10.1103/PhysRevD.92.045033 — arXiv:1504.04215 (preprint consultado)
- [5] HÖHN, P. A.; SMITH, A. R. H.; LOCK, M. P. E. Trinity of relational quantum dynamics. Physical Review D, 104, 066001, 2021. https://doi.org/10.1103/PhysRevD.104.066001 — arXiv:1912.00033 (preprint consultado)
- [6] SMITH, A. R. H.; AHMADI, M. Quantizing time: Interacting clocks and systems. Quantum, 3, 160, 2019. https://doi.org/10.22331/q-2019-07-08-160 — arXiv:1712.00081 (preprint consultado)
- [7] GAMBINI, R.; PORTO, R. A.; PULLIN, J. Realistic clocks, universal decoherence, and the black hole information paradox. Physical Review Letters, 93, 240401, 2004. https://doi.org/10.1103/PhysRevLett.93.240401 — arXiv:hep-th/0406260 (preprint consultado)
- [8] KUCHAŘ, K. V. Time and interpretations of quantum gravity. International Journal of Modern Physics D, 20 (supp01), 3–86, 2011. https://doi.org/10.1142/S0218271811019347. Reimpressão do original de 1992 (Proceedings of the 4th Canadian Conference on General Relativity and Relativistic Astrophysics, World Scientific). Lidas as seções 12, 13 e 16 no preprint de 1992 (cópia digitalizada, 106 páginas): https://www.phys.lsu.edu/faculty/pullin/kvk.pdf. As páginas e equações citadas seguem a paginação do preprint.
- [9] MARLETTO, C.; VEDRAL, V. Evolution without evolution and without ambiguities. Physical Review D, 95, 043510, 2017. https://doi.org/10.1103/PhysRevD.95.043510 — arXiv:1610.04773 (resumo)
- [10] CASTRO-RUIZ, E.; GIACOMINI, F.; BRUKNER, Č. Entanglement of quantum clocks through gravity. PNAS, 114, E2303–E2309, 2017. https://doi.org/10.1073/pnas.1616427114 — arXiv:1507.01955 (resumo)
- [11] PERES, A. Measurement of time by quantum clocks. American Journal of Physics, 48, 552–557, 1980. https://doi.org/10.1119/1.12061 (resumo)
- [12] WOODS, M. P.; SILVA, R.; OPPENHEIM, J. Autonomous quantum machines and finite-sized clocks. arXiv:1607.04591 (apêndice sobre o relógio finito de Salecker–Wigner–Peres consultado; título citado de memória, não conferido)
- [13] FEYNMAN, R. P. Quantum mechanical computers. Optics News, 11, 11, 1985; KITAEV, A. Yu.; SHEN, A. H.; VYALYI, M. N. Classical and Quantum Computation. American Mathematical Society, 2002. (citados de memória, não conferidos)
