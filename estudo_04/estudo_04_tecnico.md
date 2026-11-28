# Estudo 04 — Histórias, pré e pós-seleção e condições de contorno finais

**Versão técnica.** A versão em linguagem simples está em estudo_04_condicoes_no_futuro.md. Este estudo incorpora o Estudo 02 (equivalência entre soma sobre histórias e evolução sequencial).

27 de novembro de 2026 | Documento de estudo, não revisado por pares. Redigido por Claude (Anthropic) dentro do projeto *tempo quântico*; cálculos e conferência bibliográfica descritos nas seções 5 e 8.

## Resumo

Examina-se em que sentido condições impostas no futuro entram na mecânica quântica e se isso implica influência retroativa. Quatro resultados são obtidos em modelos mínimos, cada um por dois métodos independentes. (i) A soma explícita sobre 15 625 histórias de uma partícula num anel de cinco sítios reproduz a evolução unitária (diferença máxima de 1,7 × 10⁻¹⁴ nas amplitudes); histórias de dois tempos interferem, e um registro intermediário diagonaliza o funcional de decoerência e altera a distribuição final. (ii) Num modelo idealizado do apagador quântico de escolha atrasada [9], a distribuição marginal do fóton-sinal independe da escolha posterior (exato: 1,4 × 10⁻¹⁶; simulação sequencial com 6 × 10⁵ eventos: dentro de 1,8 erro-padrão), e as franjas aparecem apenas nos subconjuntos condicionados ao resultado do parceiro. (iii) No exemplo das três caixas [3, 4], a regra de Aharonov–Bergmann–Lebowitz [2] dá probabilidades 1, 1 e 1/5, reproduzidas por simulação de Born com colapso. (iv) Com uma condição final imposta a todas as realizações, na forma de Gell-Mann e Hartle [7], uma operação posterior altera a estatística de um resultado anterior; em circuitos aleatórios, o efeito médio decai com a profundidade de mistura e com a dimensão do ambiente, exceto quando os estados inicial e final são ambos puros. A diferença entre pós-seleção e condição final como lei é a diferença entre ausência e presença de sinalização retroativa. O resultado (iv) concorda qualitativamente com a análise de [7] sobre a detectabilidade de condições finais.

## 1. Questão e escopo

**Questão.** A mecânica quântica admite formulações com condições iniciais e finais. Em que casos elas são empiricamente equivalentes à formulação usual, e em que casos implicam dependência de eventos anteriores em relação a escolhas posteriores?

**Escopo.** Dimensão finita, ħ = 1. Medições projetivas ideais. Não se tratam medições fracas, valores fracos nem modelos retrocausais explícitos, estes reservados ao Estudo 07.

## 2. Formalismo

### 2.1 Soma sobre histórias e funcional de decoerência

Para uma evolução em passos discretos com unitária u:

⟨b|uⁿ|a⟩ = Σ_{x₁…x_{n−1}} u_{b x_{n−1}} ⋯ u_{x₂x₁} u_{x₁a}.

Cada sequência (a, x₁, …, x_{n−1}, b) é uma história de grão fino. Feynman [1] apresenta a formulação por caminhos como "mathematically equivalent to the familiar formulation".

Para histórias de grão grosso α, com operadores de classe C_α, o funcional de decoerência é D(α, α′) = Tr[C_α ρ C_α′†]. As probabilidades p(α) = D(α, α) são aditivas quando Re D(α, α′) = 0 para α ≠ α′ [17]. Para histórias de dois tempos, α = (x em t_m, b em t_n), com estado inicial puro:

D((x,b),(x′,b′)) = δ_{bb′} A_{bx} A*_{bx′},  A_{bx} = ⟨b|u^{n−m}|x⟩⟨x|ψ_m⟩.

Um registro de x em t_m, |x⟩ → |x⟩|x⟩_R, torna D diagonal, e então p(b) = Σ_x |A_{bx}|². A ligação entre registros e consistência de histórias é o tema de [18].

### 2.2 Pré e pós-seleção

Para um sistema pré-selecionado em |Ψ⟩ e pós-selecionado em |Φ⟩, com a evolução absorvida nos estados, a probabilidade do resultado c_n de uma medição ideal intermediária é (regra ABL, eq. 9 de [3]):

Prob(c_n) = |⟨Φ|P_n|Ψ⟩|² / Σ_j |⟨Φ|P_j|Ψ⟩|².

Segundo [2], a assimetria temporal usual "is actually related to the manner in which statistical ensembles are constructed": ensembles definidos por estados inicial e final têm distribuições simétricas no tempo.

### 2.3 Ausência de sinalização retroativa

Seja {K_y} um instrumento aplicado em t₁, com σ_y = K_y ρ K_y†, e 𝓔_a um canal que preserva traço (CPTP) aplicado depois, escolhido livremente. Então

p(y | a) = Tr[𝓔_a(σ_y)] = Tr[σ_y],

independente de a. Com condicionamento a um efeito final F:

p(y | a, F) = Tr[F 𝓔_a(σ_y)] / Σ_z Tr[F 𝓔_a(σ_z)],

que depende de a em geral. A dependência existe só no subensemble selecionado. Em [3], o ponto é formulado assim: um estado que evolui para o passado "can be created only with some probability", e, se pudesse ser preparado à vontade, isso permitiria "signalling to the past and contradicting causality".

### 2.4 Condição final como lei

Gell-Mann e Hartle [7] generalizam a mecânica quântica de sistemas fechados com matrizes densidade inicial e final (eqs. 3.1 e 6.1 de [7]):

p(α_n, …, α_1) = N Tr[ρ_f P^n_{α_n}(t_n) ⋯ P^1_{α_1}(t_1) ρ_i P^1_{α_1}(t_1) ⋯ P^n_{α_n}(t_n)],  N⁻¹ = Tr(ρ_f ρ_i),

D(α′, α) = N Tr[ρ_f C_α′ ρ_i C_α†].

Para ρ_f ∝ I recupera-se a formulação usual. A expressão coincide com a da pós-seleção, com F ∝ ρ_f. A diferença é de estatuto: a condição vale para todas as realizações, e não há ensemble não selecionado. A dependência em a da seção 2.3 passa a ser a estatística observada. Os autores dizem: "Lost in this generalization is a built-in notion of causality in quantum mechanics", e as violações de causalidade "become testable features of the universe rather than axioms of the fundamental quantum framework".

## 3. Resultados

### 3.1 Histórias e evolução sequencial

Modelo: partícula num anel de L = 5 sítios, H = −Σ_x (|x⟩⟨x+1| + h.c.), u = e^{−i0,6H}, n = 6 passos, estado inicial |0⟩, registro opcional em m = 3. Ver fig1_historias.png.

| Grandeza | Valor |
|---|---|
| Histórias de grão fino somadas (5 sítios finais × 5⁵) | 15 625 |
| Diferença máxima de amplitude, soma × u⁶ | 1,7 × 10⁻¹⁴ |
| max_b \|Σ_x \|A_bx\|² − \|Σ_x A_bx\|²\| | 0,1825 |
| Σ_b Σ_{x≠x′} \|D((x,b),(x′,b))\| | 2,632 |
| Com registro, diferença entre os dois métodos | 5,6 × 10⁻¹⁷ |

| Sítio final b | p(b) sem registro | p(b) com registro em m = 3 |
|---|---|---|
| 0 | 0,4827 | 0,3002 |
| 1 | 0,0723 | 0,1806 |
| 2 | 0,1863 | 0,1693 |
| 3 | 0,1863 | 0,1693 |
| 4 | 0,0723 | 0,1806 |

O registro não é uma mudança de descrição. Ele é uma interação física, e a distribuição final muda.

### 3.2 Apagador quântico de escolha atrasada

Modelo idealizado de [9]. Estado do par: |Ψ⟩ = (|E⟩_s|e⟩_i + |D⟩_s|d⟩_i)/√2, com ⟨e|d⟩ = 0. Detecção do sinal na fase φ: POVM E_φ = (1/π)|x_φ⟩⟨x_φ| dφ em [−π, π), com |x_φ⟩ = (|E⟩ + e^{iφ}|D⟩)/√2. O parceiro é medido na base {|e⟩, |d⟩} ou na base {|±⟩ = (|e⟩ ± |d⟩)/√2}. Então:

p(φ) = 1/2π,  p(φ, ±) = (1 ± cos φ)/4π,  p(φ, e) = p(φ, d) = 1/4π.

Omitem-se a envoltória de fenda única e a marcação imperfeita. Em [9], R₀₁ ∝ sinc²(xπa/λf) cos²(xπd/λf) e R₀₂ ∝ sinc²(xπa/λf) sin²(xπd/λf).

Ver fig2_borracha_quantica.png.

| Grandeza | Valor |
|---|---|
| Exato: max_φ \|p(φ \| base ±) − p(φ \| base e, d)\| | 1,4 × 10⁻¹⁶ |
| Exato: desvio máximo de 1/2π | 1,9 × 10⁻¹⁶ |
| Simulação: eventos (escolha ±; escolha e, d) | 600 000 (299 421; 300 579) |
| Simulação × exato, 4 subconjuntos × 36 faixas: desvio máximo | 3,21 erros-padrão |
| χ² por grau de liberdade | 1,06 |
| Marginais das duas escolhas: diferença máxima por faixa | 1,79 erro-padrão |
| Contraste (máx − mín)/(máx + mín): total; +; −; base e, d | 0,022; 0,958; 0,962; 0,025 |
| Contraste esperado para franjas ideais com 12 faixas por período | 0,955 |

Na simulação, o sinal é detectado e registrado primeiro. O estado do parceiro é então (|e⟩ + e^{−iφ}|d⟩)/√2, e só depois se sorteia a base de medição. A ordem dos passos reproduz a ordem temporal do experimento.

**Conferência do teorema da seção 2.3.** Sistema de dimensão 4, estado puro aleatório, instrumento aleatório de 3 resultados e 200 canais posteriores aleatórios com 5 operadores de Kraus: variação máxima de p(y) igual a 3,3 × 10⁻¹⁶.

**Sobre a fonte.** O preprint de [9] relata as taxas em coincidência: franjas em R₀₁ e R₀₂, com "a π phase shift between the two interference fringes", e "an absence of interference" em R₀₃ e R₀₄. A ausência de franjas no padrão total decorre dessas expressões (cos² + sin² = 1), mas não foi encontrada como afirmação explícita no texto consultado.

### 3.3 Três caixas

Pré-seleção |Ψ⟩ = (|1⟩ + |2⟩ + |3⟩)/√3 e pós-seleção |Φ⟩ = (|1⟩ + |2⟩ − |3⟩)/√3 (eqs. 13 e 14 de [3]; caso N = 2 das eqs. 11 e 12 de [4]). Medição intermediária: {P_k, 1 − P_k}. As caixas 1, 2 e 3 correspondem a A, B e C na versão simples. Ver fig3_tres_caixas.png.

| Caixa aberta | Só pré-seleção | ABL | Simulação | Rodadas pós-selecionadas, de 900 000 |
|---|---|---|---|---|
| 1 | 1/3 | 1 | 1,0000 | 99 832 |
| 2 | 1/3 | 1 | 1,0000 | 100 088 |
| 3 | 1/3 | 1/5 | 0,1990 | 500 770 |

Erro-padrão da simulação para a caixa 3: 0,0006. A fração que encontra a partícula antes da pós-seleção ficou em 0,3333, 0,3335 e 0,3326.

Os autores observam em [3]: "if we open both box 1 and box 2, we might not see the particle at all". O alcance do exemplo é disputado:

- Kirkpatrick [6] constrói um análogo com cartas e conclui que o exemplo "is neither quantal nor a paradox". Segundo [3], Ravon e Vaidman mostraram depois que a proposta "fails to mimic quantum behavior".
- Leifer e Spekkens [5] afirmam que esses efeitos, por si, "do not demonstrate the impossibility of a noncontextual hidden variable theory, since an explanation in terms of measurement disturbance is possible", mas que a cada paradoxo lógico de pré e pós-seleção com estados não ortogonais corresponde uma prova de contextualidade.

Este estudo não avalia a disputa.

### 3.4 Condição final como lei

**Modelo.** Qubit S preparado em |+⟩ e medido em Z, com resultado y e σ_y = ½|y⟩⟨y|. Em seguida, operação posterior a ∈ {I, X} em S. Depois, S e um ambiente E de n_E qubits evoluem por um circuito aleatório U em camadas alternadas de portas de dois qubits, sorteadas na medida de Haar. Condição final F. Supõe-se que o registro de y não é atingido por F; com isso a família {y} decoere, pois D(y, y′) ∝ ⟨y′|y⟩_M = 0. Então

p(y | a, F) = Tr[F U(aσ_y a† ⊗ ρ_E)U†] / Σ_z Tr[F U(aσ_z a† ⊗ ρ_E)U†].

Como Xσ_y X = σ_{1−y}, define-se o efeito

ε = |p(0 | I, F) − p(0 | X, F)| = |w₀ − w₁| / (w₀ + w₁),  w_y = Tr[F U(|y⟩⟨y| ⊗ ρ_E)U†].

ε mede a sinalização retroativa disponível, e ε/2 é o desvio de p(0) em relação a 1/2. Para F ∝ I, ε = 0.

**Casos.** Condição final parcial, F = |0⟩⟨0|_S ⊗ 1_E, ou total, F = |0…0⟩⟨0…0|. Ambiente inicial puro, |0…0⟩, ou maximamente misto. Médias sobre 60 circuitos por tamanho. Ver fig4_condicao_final.png.

Efeito médio em função da profundidade, condição parcial, E puro, n_E = 8:

| Camadas | 0 | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 16 | 24 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ε | 1,000 | 0,284 | 0,284 | 0,181 | 0,181 | 0,159 | 0,108 | 0,061 | 0,043 | 0,026 | 0,023 |

Os patamares em pares de camadas vêm da geometria do circuito: as camadas ímpares não atuam sobre S.

Efeito médio após 40 camadas, com a previsão para U de Haar entre parênteses:

| Caso | n_E = 2 | n_E = 4 | n_E = 6 | n_E = 8 |
|---|---|---|---|---|
| Parcial, E puro | 0,210 (0,188) | 0,117 (0,098) | 0,046 (0,050) | 0,023 (0,025) |
| Parcial, E misto | 0,119 | 0,028 | 0,006 | 0,001 |
| Total, E misto | 0,258 (0,266) | 0,130 (0,139) | 0,076 (0,070) | 0,029 (0,035) |
| Total, E puro | 0,481 (0,500) | 0,511 (0,500) | 0,496 (0,500) | 0,489 (0,500) |

Previsões, com D = 2^{n_E+1} e d_E = 2^{n_E}:

- **Parcial, E puro:** w_y ~ Beta(D/2, D/2), independentes; E[ε] ≈ (2/√π) · 1/(2√(D+1)) = 0,564/√(D+1).
- **Total, E misto:** p(0) ~ Beta(d_E, d_E); E[ε] ≈ √(2/π)/√(2d_E + 1).
- **Total, E puro:** p(0) uniforme em [0, 1]; E[ε] = 1/2, independente da dimensão.
- **Parcial, E misto:** os valores são compatíveis com decaimento ~1/D; nenhuma previsão foi derivada.

O erro estatístico da média sobre 60 circuitos é da ordem de 10% do valor. A diferença máxima entre os dois métodos de cálculo de w_y foi 3,3 × 10⁻¹⁶.

## 4. Discussão

### 4.1 Seleção e lei

A expressão de p(y | a, F) é a mesma nos dois casos. O que muda é o que se observa:

- **Pós-seleção.** A estatística não selecionada obedece à seção 2.3 e não depende de a. A dependência aparece apenas depois de descartar eventos com base num resultado que o agente não controla. As seções 3.2 e 3.3 são desse tipo.
- **Condição final como lei.** A estatística observada é p(y | a, F). Uma escolha posterior altera resultados anteriores, e ε quantifica o sinal. É o regime de [7] e dos modelos de projeção de estado final em buracos negros [14, 15, 16]. Lloyd e Preskill [16] escrevem que medições no interior poderiam permitir a observadores externos "to send signals backward in time", sinalização que só funcionaria com decodificação rápida da radiação de Hawking, de modo que a complexidade computacional "may suffice to enforce causality".

Uma condição final como lei é um filtro obrigatório no sentido do documento-base (§4.1). O exemplo de viés de colisor do documento-base (§7.3) corresponde ao primeiro caso.

### 4.2 Detectabilidade de uma condição final

Os resultados da seção 3.4 concordam qualitativamente com [7]:

- **Mistura.** Em [7], Sec. IV.A: "For the system with a relaxation time short compared to the time at which the final condition is imposed, the initial approach to equilibrium is nearly indistinguishable from that in the case with no final condition". No modelo, ε decai com a profundidade.
- **Acesso.** Em [7], Sec. III: a detecção depende de sistemas "which can 'see' the final condition of the universe today". No modelo, uma condição parcial deixa de ser vista quando a informação sobre y se espalha pelo ambiente.
- **Ambos os estados puros.** Em [7]: "The initial and final density matrices cannot both be pure; if they are there is no decoherence and no prediction". No modelo, é o único caso em que ε não decai. O valor só está definido graças à hipótese de um registro externo à condição final, e deve ser lido como ilustração formal.

Sobre o universo real, [7] conclui que "a final condition of indifference, ρf ∝ I, and a special initial condition, ρi, seem to fit our data well". Indica também que a transparência do cone de luz futuro à radiação poderia restringir condições finais simétricas "no matter how long the separation between the big bang and the big crunch". Hartle [8] acrescenta que a condição final de indiferença "is consistent with causality, and allows a finer-grained description of the model universe in terms of decoherent histories than any other final state".

### 4.3 Leituras retrocausais

As estatísticas das seções 3.2 e 3.3 são reproduzidas por uma simulação ordenada no tempo, ao custo de atualizar instantaneamente o estado do parceiro distante. As propostas retrocausais trocam essa atualização não local por dependência em relação a escolhas futuras:

- Wharton e Argaman [13]: modelos localmente mediados "require the relaxation of an arrow-of-time assumption", pois alguns parâmetros "must functionally depend on measurement settings in their future"; há apenas modelos de brinquedo, e generalizá-los é um "grand challenge".
- Price [12]: sob certas hipóteses ontológicas, "the combination of time-symmetry without retrocausality is unavailable in quantum mechanics"; em interpretações que não as compartilham, a simetria temporal não implica retrocausalidade.
- Leifer e Pusey [11]: substituem a hipótese de Price por λ-mediação e mostram "the impossibility of a (non-retrocausal) time-symmetric ontology".

São interpretações empiricamente equivalentes à mecânica quântica usual. Este estudo não as avalia.

### 4.4 Implicações para a hipótese do projeto

- A versão mínima de H com condição final trivial é a formulação por histórias, equivalente à dinâmica usual (seção 3.1).
- "Influência do futuro" tem dois sentidos distintos: correlação condicionada, estabelecida e sem sinalização; e condição final como lei, que tornaria a hipótese empiricamente distinta e admitiria sinalização retroativa.
- A exclusão de histórias incompatíveis com uma restrição, presente na intuição original, corresponde formalmente a ρ_f não trivial.
- Registros voltam a ser o elemento que confere estatuto de fato a histórias (seção 3.1), como no Estudo 03 (seção 4.4).

## 5. Métodos numéricos e verificação

Código: calculos_estudo_04.py (Python 3, NumPy 2.5, Matplotlib 3.11), com semente fixa. Executar `python calculos_estudo_04.py` na pasta; as figuras são regeneradas e os números das tabelas, impressos.

| Seção | Método 1 | Método 2 |
|---|---|---|
| 3.1, amplitudes | Potência de matriz u⁶ | Enumeração explícita das sequências de sítios |
| 3.1, registro | Estado em S ⊗ R com isometria de cópia | Canal de defasagem em t_m e evolução da matriz densidade |
| 3.2 | Densidade conjunta exata a partir do vetor de estado | Simulação sequencial: detecção do sinal, colapso do parceiro, escolha da base, regra de Born |
| 3.3 | Regra ABL | Simulação de Born com colapso, rodada a rodada, e pós-seleção |
| 3.4 | Construção de U por aplicação de portas; w_y a partir de \|U\|² | Imagem de Heisenberg, F → U†FU por conjugação porta a porta, em 6 circuitos por tamanho e profundidades 0, 4 e 16 |

## 6. Limitações

- **Modelos mínimos.** Poucos graus de liberdade; os circuitos aleatórios não representam uma dinâmica física específica.
- **Seção 3.4.** Depende da hipótese de um registro fora do alcance da condição final. Condições finais que atuam sobre registros exigem a análise de decoerência de [7], não feita aqui.
- **Seção 3.2.** Modelo idealizado; não reproduz a geometria de [9] nem a envoltória de difração.
- **Debates não avaliados.** O caráter quântico das três caixas (seção 3.3) e os argumentos das leituras retrocausais (seção 4.3).
- **Mesma autoria.** Cálculos feitos e conferidos pelo mesmo agente, um modelo de linguagem.
- **Sem revisão humana.** Nenhum físico revisou este documento.

## 7. Conclusões

- A soma sobre histórias e a evolução sequencial coincidem; a formulação por histórias, sozinha, não acrescenta conteúdo empírico.
- A pós-seleção produz dependências estatísticas em relação a escolhas posteriores sem permitir sinalização, o que foi verificado no apagador quântico e num teste com operações aleatórias.
- Uma condição final imposta como lei torna essas dependências observáveis e admite sinalização retroativa. No modelo, o efeito decai com a mistura e com a dimensão do ambiente, salvo com estados inicial e final ambos puros.
- A literatura consultada considera a condição final de indiferença a hipótese mais simples e compatível com os dados.

## 8. Referências

Existência e dados bibliográficos conferidos em 27/11/2026 por busca automatizada (Crossref, arXiv, INSPIRE, páginas das editoras). Indica-se o que foi lido.

- [1] FEYNMAN, R. P. Space-Time Approach to Non-Relativistic Quantum Mechanics. Reviews of Modern Physics, 20, 367–387, 1948. https://doi.org/10.1103/RevModPhys.20.367 (resumo)
- [2] AHARONOV, Y.; BERGMANN, P. G.; LEBOWITZ, J. L. Time Symmetry in the Quantum Process of Measurement. Physical Review, 134, B1410–B1416, 1964. https://doi.org/10.1103/PhysRev.134.B1410 (resumo)
- [3] AHARONOV, Y.; VAIDMAN, L. The Two-State Vector Formalism: an Updated Review. In: MUGA, J. G.; SALA MAYATO, R.; EGUSQUIZA, I. L. (eds.). Time in Quantum Mechanics. Lecture Notes in Physics, Springer, 2008, p. 399–447. https://doi.org/10.1007/978-3-540-73473-4_13 — arXiv:quant-ph/0105101 (preprint consultado)
- [4] AHARONOV, Y.; VAIDMAN, L. Complete description of a quantum system at a given time. Journal of Physics A: Mathematical and General, 24, 2315–2328, 1991. https://doi.org/10.1088/0305-4470/24/10/018 (texto consultado em cópia do autor; o artigo trata o caso de N + 1 caixas)
- [5] LEIFER, M. S.; SPEKKENS, R. W. Pre- and Post-Selection Paradoxes and Contextuality in Quantum Mechanics. Physical Review Letters, 95, 200405, 2005. https://doi.org/10.1103/PhysRevLett.95.200405 — arXiv:quant-ph/0412178 (preprint consultado)
- [6] KIRKPATRICK, K. A. Classical three-box "paradox". Journal of Physics A: Mathematical and General, 36, 4891–4900, 2003. https://doi.org/10.1088/0305-4470/36/17/315 — arXiv:quant-ph/0207124 (resumo)
- [7] GELL-MANN, M.; HARTLE, J. B. Time Symmetry and Asymmetry in Quantum Mechanics and Quantum Cosmology. In: HALLIWELL, J. J.; PÉREZ-MERCADER, J.; ZUREK, W. H. (eds.). Physical Origins of Time Asymmetry. Cambridge University Press, 1994, p. 311–345. arXiv:gr-qc/9304023 (preprint consultado)
- [8] HARTLE, J. B. Arrows of Time and Initial and Final Conditions in the Quantum Mechanics of Closed Systems Like the Universe. arXiv:2002.07093, 2020 (resumo; sem publicação em periódico localizada)
- [9] KIM, Y.-H.; YU, R.; KULIK, S. P.; SHIH, Y.; SCULLY, M. O. Delayed "Choice" Quantum Eraser. Physical Review Letters, 84, 1–5, 2000. https://doi.org/10.1103/PhysRevLett.84.1 — arXiv:quant-ph/9903047 (preprint consultado)
- [10] JACQUES, V. et al. Experimental Realization of Wheeler's Delayed-Choice Gedanken Experiment. Science, 315, 966–968, 2007. https://doi.org/10.1126/science.1136303 — arXiv:quant-ph/0610241 (resumo; não usado no texto)
- [11] LEIFER, M. S.; PUSEY, M. F. Is a time symmetric interpretation of quantum theory possible without retrocausality? Proceedings of the Royal Society A, 473, 20160607, 2017. https://doi.org/10.1098/rspa.2016.0607 — arXiv:1607.07871 (resumo)
- [12] PRICE, H. Does time-symmetry imply retrocausality? How the quantum world says "Maybe"? Studies in History and Philosophy of Modern Physics, 43, 75–83, 2012. https://doi.org/10.1016/j.shpsb.2011.12.003 — arXiv:1002.0906 (resumo)
- [13] WHARTON, K. B.; ARGAMAN, N. Colloquium: Bell's theorem and locally mediated reformulations of quantum mechanics. Reviews of Modern Physics, 92, 021002, 2020. https://doi.org/10.1103/RevModPhys.92.021002 — arXiv:1906.04313 (resumo)
- [14] HOROWITZ, G. T.; MALDACENA, J. The black hole final state. Journal of High Energy Physics, 02, 008, 2004. https://doi.org/10.1088/1126-6708/2004/02/008 — arXiv:hep-th/0310281 (resumo)
- [15] GOTTESMAN, D.; PRESKILL, J. Comment on "The black hole final state". Journal of High Energy Physics, 03, 026, 2004. https://doi.org/10.1088/1126-6708/2004/03/026 — arXiv:hep-th/0311269 (resumo)
- [16] LLOYD, S.; PRESKILL, J. Unitarity of black hole evaporation in final-state projection models. Journal of High Energy Physics, 08, 126, 2014. https://doi.org/10.1007/JHEP08(2014)126 — arXiv:1308.4209 (preprint consultado)
- [17] GRIFFITHS, R. B. Consistent histories and the interpretation of quantum mechanics. Journal of Statistical Physics, 36, 219–272, 1984. https://doi.org/10.1007/BF01015734 (resumo)
- [18] RIEDEL, C. J.; ZUREK, W. H.; ZWOLAK, M. Objective past of a quantum universe: Redundant records of consistent histories. Physical Review A, 93, 032126, 2016. https://doi.org/10.1103/PhysRevA.93.032126 — arXiv:1312.0331 (resumo)
