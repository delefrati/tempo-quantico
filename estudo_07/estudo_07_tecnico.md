# Estudo 07 — Simetria de eventos, formulação de pontos fixos e muitos mundos retrocausais

**Versão técnica.** A versão em linguagem simples está em estudo_07_muitos_mundos_retrocausais.md.

28 de novembro de 2026 | Documento de estudo, não revisado por pares. Redigido por Claude (Anthropic) dentro do projeto *tempo quântico*; cálculos e conferência bibliográfica descritos nas seções 5 e 8.

## Resumo

Examina-se a formulação de pontos fixos (FPF) da mecânica quântica, de Ridley [4], na apresentação de Ridley e Adlam [1] e na interpretação de muitos mundos retrocausais de Ridley [2], ambos lidos na íntegra em preprint. Na FPF, a função de onda universal é um objeto de múltiplos tempos definido sobre o contorno de Keldysh, os eventos são pontos fixos com componentes direta e reversa iguais, e a probabilidade de uma história é postulada igual à sua medida de existência. Cinco resultados são obtidos em modelos mínimos, cada um por dois métodos independentes. (i) Para dois pontos fixos, o produto das amplitudes dos dois ramos do contorno coincide com a regra de Born (2000 casos aleatórios, dimensões 2 a 6, diferença máxima 2,0 × 10⁻¹⁵). (ii) Para três pontos fixos, a medida normalizada coincide com a regra ABL e com uma simulação com pós-seleção. (iii) A inserção de um ponto fixo intermediário altera a estatística final em até 22,9 pontos percentuais e coincide com a de uma medição projetiva intermediária. (iv) No modelo de dois passados e dois futuros de [2], as quatro decomposições da medida total coincidem; a marginal sobre os passados é a retrodição com distribuição a priori uniforme, e a estatística de um ensemble com passado preparado só é reproduzida quando o evento anterior entra como ponto fixo adicional. (v) Na montagem de Maudlin, um modelo unitário de três qubits dá m(h₁) = m(h₄) = 1/2 e m(h₂) = m(h₃) = 0, como em [1]. Os resultados (i), (ii) e (v) reproduzem resultados publicados; (iii) e a segunda parte de (iv) são desta análise. A discussão situa a FPF no debate sobre probabilidade em teorias de muitos mundos, incluindo a crítica geral de Adlam e Barandes [3], lida na íntegra. A FPF é apresentada pelos autores como operacionalmente equivalente à teoria usual, pressupõe uma ordenação temporal global e não fornece uma orientação temporal.

## 1. Questão e escopo

**Questões.** (a) O que a FPF postula e o que ela deduz? (b) Em que sentido é retrocausal? (c) Ela fornece uma orientação temporal ou dispensa a ordem temporal? (d) Qual é o estatuto da sua explicação da regra de Born? (e) O que isso implica para a versão da hipótese do projeto em que todas as histórias existem?

**Escopo.** Sistemas de dimensão finita, evolução unitária, pontos fixos em bases ortonormais. Não se reimplementa a integral de linha de [2] sobre o contorno; usa-se o seu resultado (eq. 37 de [2]).

## 2. Formalismo

### 2.1 Simetria temporal e simetria de eventos

Em [1], *time symmetry* refere-se às duas orientações de evolução, e *event symmetry* a um princípio distinto: "there is no ontologically privileged moment of time (or in relativistic terms, no ontologically privileged spacelike hyperplane)". Os autores distinguem modelos calculacionais, que podem privilegiar instantes de contorno, de modelos representacionais, dos quais se espera a simetria de eventos. Afirmam que "any deterministic and reversible time-evolution model can be written in this way", como modelo *all-at-once* que "simply assigns probabilities over entire histories".

Sobre a retrocausalidade, [1] retoma a distinção de Adlam [5] entre a dinâmica, com evoluções direta e reversa a partir de estados inicial e final independentes, e a *all-at-once*, em que "the past and the future have a reciprocal effect on one another". Segundo [1], a primeira "tends to lead to contradictions like the grandfather paradox". Os autores observam que "there is a sense in which any 'all-at-once' theory can be regarded as retrocausal" e reservam o interesse para a retrocausalidade irredutível, a de um modelo cuja distribuição sobre histórias "cannot be rewritten as a distribution of probabilities over initial states plus an evolution law". Em [5], a própria autora ressalva, no preprint: "We will not address here the question of whether these reciprocal all-at-once influences can be properly called causal - there are certainly legitimate reasons to dispute this terminology".

### 2.2 Espaço de contorno e postulados

O contorno de Keldysh tem um ramo C_f, orientado para o futuro, e um ramo C_b, orientado para o passado. A cada instante t_i associam-se dois espaços de Hilbert, e uma sequência de N_t instantes define (eq. 20 de [1])

H_C(N_t) = H^b_{t_Nt} ⊗ H^f_{t_Nt} ⊗ … ⊗ H^b_{t_1} ⊗ H^f_{t_1}.

- **Postulado ontológico.** A função de onda universal é "a 'stack' of 2N_t temporal parts with fixed ordering on C" [1].
- **Postulado dinâmico.** Em cada ramo vale a equação de Schrödinger, com o mesmo hamiltoniano nos dois ramos.
- **Postulado estatístico (regra de Vaidman).** "The quantum probability of a quantum history is equal to its measure of existence in the universal wavefunction" [1, 2].

Em [2]: "ordering in time is distinct from causal ordering, since causal influences propagate in the antichronological direction on the lower branch C_b".

### 2.3 Pontos fixos, histórias e medida de existência

Um ponto fixo em t é "a temporal part of the wavefunction in the H^b_t ⊗ H^f_t subspace, with equal f and b parts" [1]:

⟦ψ⟧_t ≡ |ψ^b(t)⟩ ⊗ |ψ^f(t)⟩.

Corresponde a um evento em que o estado é especificado em t, "or a time-indexed projection, in the consistent histories language" [1]. Uma história é um produto de N_t ≥ 2 pontos fixos, |h_k⟩ = ⊗_i ⟦ψ_{k_i}⟧_{t_i}, e uma família de histórias satisfaz ⟨h_l|h_k⟩ = δ_kl (eq. 26 de [1]). A medida de existência é a fração (eq. 27 de [1])

m(h_k) = ΔΨ_k / Σ_k′ ΔΨ_k′,

com ΔΨ_k "the integral of the wavefunction […] along this history". Em [2], ΔΨ é obtida de uma integral de linha da variação da função de onda ao longo dos dois ramos, projetada nos estados de chegada, com o resultado (eq. 37 de [2])

ΔΨ = |⟨ϕ_{N_t−1}|U(t_{N_t−1}, t_{N_t})|ϕ_{N_t}⟩ ⋯ ⟨ϕ_1|U(t_1, t_2)|ϕ_2⟩|².

O autor conclui: "the factor of 2 in the exponent of the probability law is a direct result of the integration along two branches of the Keldysh contour".

### 2.4 Implementação usada aqui

Para uma história com segmentos (ϕ_j, U_j, ϕ_{j+1}), calcula-se separadamente o produto das amplitudes do ramo direto e o das amplitudes do ramo reverso:

ΔΨ = Π_j ⟨ϕ_{j+1}|U_j|ϕ_j⟩ · Π_j ⟨ϕ_j|U_j†|ϕ_{j+1}⟩.

Pela unitariedade, o segundo fator é o conjugado do primeiro, e ΔΨ = Π_j |⟨ϕ_{j+1}|U_j|ϕ_j⟩|². Os cálculos da seção 3 partem dessa expressão.

## 3. Resultados

### 3.1 Dois pontos fixos: regra de Born

U de Haar em dimensão 4, |ϕ⟩ aleatório, pontos fixos finais na base computacional. Ver fig1_ida_e_volta.png, painel esquerdo.

| Grandeza | Valor |
|---|---|
| Parte imaginária máxima do produto dos dois ramos | 6,9 × 10⁻¹⁸ |
| Soma das medidas sobre a base final | 1,000000000000 |
| Diferença máxima em relação a \|⟨k\|U\|ϕ⟩\|² | 1,1 × 10⁻¹⁶ |
| Idem, 2000 casos aleatórios (dimensões 2 a 6, bases finais aleatórias) | 2,0 × 10⁻¹⁵ |

É o caso N_t = 2 com o estado conhecido em t₁ (eq. 39 de [2]). A coincidência é consequência da identidade da seção 2.4 e confirma a implementação.

### 3.2 Três pontos fixos: regra ABL

Dimensão 3, U₁ e U₂ de Haar, pré-seleção |ψ⟩ e pós-seleção |ϕ⟩ aleatórias, ponto fixo intermediário |n⟩. A medida normalizada é

m(n) = |⟨ϕ|U₂|n⟩|² |⟨n|U₁|ψ⟩|² / Σ_n′ |⟨ϕ|U₂|n′⟩|² |⟨n′|U₁|ψ⟩|²,

que é a regra de Aharonov, Bergmann e Lebowitz (Estudo 04). Ver fig1_ida_e_volta.png, painel direito.

| n | Medida normalizada | Simulação com pós-seleção |
|---|---|---|
| 0 | 0,1061 | 0,1060 |
| 1 | 0,8054 | 0,8049 |
| 2 | 0,0886 | 0,0891 |

Diferença máxima entre a medida normalizada e a fórmula ABL: 1,1 × 10⁻¹⁶. A simulação sorteia o resultado intermediário pela regra de Born, aplica o colapso e retém as rodadas que terminam em |ϕ⟩: 706.988 de 2.000.000, com desvio máximo de 1,60 erro-padrão.

### 3.3 Ponto fixo intermediário e interferência

Com U₁, U₂ e |ψ⟩ da seção 3.2, compara-se a distribuição do resultado final k em histórias de dois pontos fixos (início e fim) e de três (início, meio e fim), somando-se neste caso sobre o ponto intermediário. Ver fig4_ponto_fixo_no_meio.png.

| Caso | k = 0 | k = 1 | k = 2 |
|---|---|---|---|
| N_t = 2: \|Σ_n ⟨k\|U₂\|n⟩⟨n\|U₁\|ψ⟩\|² | 0,1689 | 0,5199 | 0,3112 |
| Simulação sem medição intermediária | 0,1690 | 0,5197 | 0,3113 |
| N_t = 3: Σ_n \|⟨k\|U₂\|n⟩\|² \|⟨n\|U₁\|ψ⟩\|² | 0,3188 | 0,2907 | 0,3906 |
| Simulação com medição projetiva intermediária | 0,3187 | 0,2908 | 0,3905 |

Simulações com 10⁶ rodadas; desvios máximos de 0,42 e 0,39 erro-padrão. A diferença máxima entre os dois casos é de 22,9 pontos percentuais.

As histórias com N_t = 2 e com N_t = 3 pertencem a setores distintos do espaço de contorno: "The consistency condition Eq. (26) prevents the overlap of histories composed of different numbers of times N_t" [1]. Nas histórias com ponto fixo intermediário somam-se medidas, e não amplitudes, em acordo com a regra enunciada em [2]: "quantum history segments that are simultaneous in time contribute additively to the measure of existence; consecutive quantum history segments are multiplied". Operacionalmente, um ponto fixo equivale a uma medição projetiva com registro. Em [2], as histórias de uma família delimitam a região da função de onda acessível a um observador "constrained by a sequence of N_t projections or strong measurements".

### 3.4 Modelo de dois passados e dois futuros

Modelo da seção 4.4 de [2]: um ponto fixo ⟦ψ⟧_t, dois pontos fixos possíveis em t₁ < t (a, b) e dois em t₂ > t (c, d). Parâmetros escolhidos aqui: |⟨ψ|U(t, t₁)|a⟩|² = 0,3, |⟨ψ|U(t, t₁)|b⟩|² = 0,7, |⟨c|U(t₂, t)|ψ⟩|² = 0,6 e |⟨d|U(t₂, t)|ψ⟩|² = 0,4.

| Medida | c | d |
|---|---|---|
| a | 0,18 | 0,12 |
| b | 0,42 | 0,28 |

As quatro decomposições da medida total (eqs. 42 a 45 de [2]), associadas às leituras MORW, MMWF, MMWP e MDRW, dão todas 1,000000000000. Em [2]: "the formalism does not distinguish between the MORW, MMWF, MMWP and MDRW pictures". O autor adota a leitura MDRW, de quatro histórias divergentes, com base nos registros: na leitura de mundos sobrepostos os observadores "should have records of their multiple pasts. Since in practice they do not, I rule out this view".

**Marginais.** Sobre os futuros, a medida dá (0,6; 0,4), a regra de Born. Sobre os passados, dá (0,3; 0,7), isto é, |⟨ψ|U(t, t₁)|x⟩|²: a retrodição com distribuição a priori uniforme sobre {a, b}.

**Comparação com ensembles.** Simulação de 2 × 10⁶ rodadas: sorteia-se o estado em t₁ com distribuição π, evolui-se e retêm-se as rodadas que estão em ψ no instante t. Ver fig2_dois_passados.png.

| Caso | P(a \| ψ) | P(b \| ψ) |
|---|---|---|
| FPF, histórias restritas apenas por ⟦ψ⟧_t | 0,3000 | 0,7000 |
| Simulação, π = (1/2, 1/2); 1.000.474 rodadas retidas | 0,3000 | 0,7000 |
| Simulação, π = (0,9; 0,1); 680.822 rodadas retidas | 0,7942 | 0,2058 |
| Regra de Bayes, π = (0,9; 0,1) | 0,7941 | 0,2059 |
| FPF com ponto fixo adicional em t₀ < t₁, \|⟨a\|U(t₁, t₀)\|ϕ₀⟩\|² = 0,9 | 0,7941 | 0,2059 |

A FPF reproduz a estatística do ensemble com passado preparado quando a preparação entra como ponto fixo conhecido; é a regra ABL com pré-seleção em t₀ e pós-seleção em t. Sem esse ponto fixo, a medida trata os dois sentidos de modo idêntico. A assimetria entre predição e retrodição não decorre do formalismo. Ela entra pelo conjunto de pontos fixos tomados como dados.

### 3.5 Desafio de Maudlin

Montagem descrita em [1] (seção 3.1 e figura 2): uma partícula é dividida em dois ramos de amplitude igual; à direita, é detectada por A em t₁ e depois por B, situado atrás de A; se A não dispara em t₁, B é deslocado para a esquerda e detecta a partícula em t₂. Modelo usado aqui: três qubits (caminho, A, B), estado inicial (|D⟩ + |E⟩)/√2 ⊗ |0_A 0_B⟩ e duas unitárias de permutação, uma de t₀ a t₁ (A dispara se o caminho é D) e outra de t₁ a t₂ (B dispara se A disparou e o caminho é D, ou se A não disparou e o caminho é E). As histórias são classificadas pelo estado dos detectores em t₁ e em t₂. Ver fig3_peso_das_historias.png.

| História | Em t₁ | Em t₂ | Medida | Simulação (400.000 rodadas) | [1] |
|---|---|---|---|---|---|
| h₁ | A ∧ ¬B | A ∧ B | 0,5000 | 0,4995 | 1/2 |
| h₂ | A ∧ ¬B | ¬A ∧ B | 0,0000 | 0,0000 | 0 |
| h₃ | ¬A ∧ ¬B | A ∧ B | 0,0000 | 0,0000 | 0 |
| h₄ | ¬A ∧ ¬B | ¬A ∧ B | 0,5000 | 0,5005 | 1/2 |

Soma das medidas: 1,000000000000. Das 16 histórias de registros possíveis, 14 têm medida nula. Em [1], os valores das eqs. 36 a 39 são dados sem um modelo dinâmico explícito, e as demais histórias são excluídas por inspeção da montagem. No modelo de três qubits, todas resultam da mesma expressão.

A medida nula de h₂ e h₃ coincide com a probabilidade nula dessas sequências na teoria usual. O que [1] acrescenta é a leitura de h₁ e h₄: "both histories |h₁⟩ and |h₄⟩ are realised, on parallel trajectories through the universal wavefunction. These trajectories may be thought of as distinct time-extended Everettian worlds". A objeção de Maudlin dirige-se à receita dinâmica da interpretação transacional, em que a configuração dos absorvedores é tomada como condição de contorno fixa. Na FPF, os pontos fixos são tratados "as constraints on the future and past, not as dynamical pairs of 'offer' and 'confirmation' waves" [1].

## 4. Discussão

### 4.1 Estatuto da derivação da regra de Born

- **O que é identidade.** ⟨ψ|U†|ϕ⟩⟨ϕ|U|ψ⟩ = |⟨ϕ|U|ψ⟩|². A leitura da probabilidade como produto de amplitudes de orientações opostas é anterior à FPF. Em [2]: "quantum statistical expectation values are products of pairs of amplitudes describing processes with opposite time orientations", atribuído a Schwinger e a Keldysh. Na interpretação transacional, o resumo de [11] refere a lei "P = ψψ*".
- **O que é postulado.** A ontologia de 2N_t partes temporais, a definição da medida de existência como fração da função de onda ao longo de uma história e a regra de Vaidman. Em [2]: "The Vaidman rule is a conceptual postulate, which is weaker than postulating the mathematical form of the Born measure outright".
- **Avaliação desta análise.** A derivação mostra que, definida a quantidade de função de onda pela integral sobre o contorno, ela tem a forma do módulo ao quadrado. As premissas não triviais são essa definição e a identificação de probabilidade com fração. Os cálculos da seção 3 não as testam.
- **Equivalência operacional.** [2] propõe fundamentar "a rule with the same operational content as P4 in terms of a time-symmetric framework which is operationally equivalent to P1-P3". P1 a P3 são os postulados ontológico, dinâmico e de composição da teoria usual, e P4 é o postulado estatístico, com colapso e regra de Born. Não há previsão que distinga a FPF da teoria usual.

### 4.2 Probabilidade em teorias de muitos mundos

- **Estado do debate.** Na entrada de Vaidman [8]: "the value of the probability has to be postulated"; as tentativas de derivar o postulado por teoria da decisão [17] ou por argumentos de simetria [18] "have faced strong opposition"; e o problema da incoerência "is arguably the most serious difficulty. How can probability exist if all possible outcomes occur?". Críticas anteriores incluem [7] e [16]; Saunders [19] defende uma regra de contagem de ramos.
- **Cautela de [1].** Sobre a medida de existência: "there remains an ongoing debate over whether it provides an adequate solution to the problem of defining quantum probabilities […]. It's possible that similar concerns would apply within the approach we suggest here as well"; e "we will set conceptual difficulties aside and simply postulate the Vaidman rule".
- **Posição de [2].** Definição 1: "process A has probability p(A) = x if and only if A occurs in a fraction x of the total available wavefunction", com a norma de que um observador racional iguale a ela a sua incerteza de autolocalização.
- **Crítica de Adlam, segundo [2].** "Adlam has recently mounted a critique of the concept of the measure of existence, in Chapter 6 of Adlam (2025)" [6]. Ridley responde que é "a straw-man argument when applied to the Vaidman rule", pois a crítica valeria para a regra de Born–Vaidman, que postula diretamente o módulo ao quadrado.
- **Adlam e Barandes [3].** Sustentam que "no formulation of the Many Worlds interpretation is capable of meeting the challenge of accounting for" a regra de Born. O argumento é uma tricotomia: a regra teria de ser obtida por via axiomática, dedutiva ou indutiva, e as três encontrariam obstruções.
  - **Via axiomática.** "It has sometimes been proposed that the Born rule should simply be included as an additional physical axiom of the Many Worlds interpretation, sometimes known as the 'Vaidman Rule' (Ridley, 2023), but it should be kept in mind that it would need to be a very unusual kind of physical axiom". Como os ramos são emergentes, "at the level of the theory's fundamental ontology there is nothing to which its probabilities could attach".
  - **Frações e probabilidades.** Para os autores, "merely having multiple things is not enough, by itself, to imply a conception of probability". Uma fração só se torna probabilidade com um processo de seleção, e na interpretação de muitos mundos "there is no structure in the world picking out a privileged branch".
  - **Autolocalização.** Os autores afirmam que esse recurso "cannot successfully yield the Born rule".
- **Alcance de [3] sobre a FPF.** [3] cita [4] apenas pelo nome da regra e não examina a FPF. Esta análise nota duas coisas. Primeira: o argumento contra a via axiomática supõe ramos emergentes por decoerência; na FPF, as histórias de pontos fixos são parte da ontologia postulada, e essa premissa não se aplica tal como formulada. O próprio [3] indica o custo: se os ramos forem ontologia fundamental, a interpretação "would seem to be no better off than 'single-world' approaches that add additional mathematical structure". Segunda: o argumento das frações incide diretamente sobre a Definição 1 de [2]. A resposta disponível em [2] é o princípio de indiferença "with respect to units of wavefunction"; [3] sustenta que princípios de indiferença só se justificam pelas simetrias de um processo de seleção. O desacordo está nesse ponto.

### 4.3 Orientação temporal

- A seção 3.4 mostra que a FPF dá, para o passado de um ponto fixo, a retrodição com distribuição uniforme. Watanabe [12] já notava que, apesar da simetria formal, "the actual success of a retrodiction depends on the satisfaction of an additional condition which is not required in prediction, and which is not always fulfilled".
- [1] rejeita o tratamento privilegiado da condição inicial cosmológica: "the mathematical form of these theories offers no grounds whatsoever for the idea that everything must be explained by appeal to the initial state".
- [2] lista como questão aberta: "Can an effective thermodynamic arrow of time be shown to emerge from the 'mutual causation' picture of the FPF?".
- No modelo, uma condição de contorno de baixa entropia pode ser incluída como ponto fixo conhecido, com os resultados do Estudo 05. Ela tem então o estatuto de dado, e a simetria de eventos impede tratá-la como lei. Não se encontrou em [1] ou [2] uma explicação de por que os registros se orientam todos no mesmo sentido.

### 4.4 Ordem temporal e relatividade

- A FPF separa a ordenação temporal da direção de dependência: no ramo C_b as dependências correm em sentido anticronológico (seção 2.2). A ordenação dos instantes, porém, é pressuposta: "the current approach assumes a global time-ordering or perhaps preferred foliation of spacetime" [1].
- A formulação é não relativística. [2] lista a extensão a sistemas relativísticos como questão aberta.
- A FPF dispensa uma orientação privilegiada e conserva a ordem. É a mesma repartição encontrada no Estudo 06 entre orientação causal e ordem causal.

### 4.5 Seleção das histórias

- [2] não define as famílias de histórias por um funcional de decoerência: "This is intentional, but may come under criticism".
- A condição de consistência da FPF é a ortogonalidade no espaço de contorno, satisfeita por quaisquer sequências distintas de estados de base. A família correspondente no formalismo de histórias consistentes, com os mesmos projetores, é em geral inconsistente na ausência de registros (Estudo 04). A seção 3.3 mostra a consequência: as probabilidades atribuídas a histórias com pontos fixos intermediários são as de medições projetivas sucessivas.
- A pergunta sobre onde há pontos fixos é, portanto, a pergunta sobre o que conta como medição. [1] reconhece a dificuldade análoga na interpretação transacional: "the fact that we cannot easily give a clear physical condition defining 'measurements' is in many ways the essence of the measurement problem". Para a FPF, [2] remete a emergência de mundos clássicos estáveis à física de muitos corpos e não fornece um critério.

### 4.6 Relação com outras formulações

- **Interpretação transacional [11].** Segundo [1], falha na simetria de eventos, porque os instantes de emissão e absorção funcionam como condições de contorno, e está sujeita à objeção de Maudlin [15]. A entrada [9] cita o veredito de Maudlin: "Cramer's theory collapses". [1] regista que existem várias respostas propostas à objeção.
- **Formalismo de dois estados.** A entrada [9] afirma que ele "is empirically equivalent to standard quantum mechanics". Para [1], é naturalmente lido como retrocausalidade dinâmica. Na interpretação de dois tempos [14], com um "destiny vector", "the final state of the universe is selected to give the right measurement statistics, which begs the question as to why these statistics and no other". Corresponde à condição final imposta como lei, examinada no Estudo 04.
- **Histórias consistentes e Everett.** A FPF "can essentially be regarded as a time-symmetric formulation of the Everett interpretation, or a consistent histories picture with time symmetric branching" [1]. Os autores acrescentam: "The possibility remains, however, that this mathematical formalism could be interpreted in other ways".
- **Page e Wootters.** [2] classifica o mecanismo do Estudo 03 como abordagem *all-at-once*. Ridley e Cohen [22] comparam a abordagem sem tempo com a de dois tempos; só o resumo foi lido.
- **Retrocausalidade dinâmica.** Bracken, Hance e Hossenfelder [21], citados em [1], constroem um paradoxo para modelos locais com retrocausalidade dinâmica. Só o resumo foi lido. A expressão "fixed-point" tem ali outro sentido, o de modelos que impõem consistência.

### 4.7 Implicações para a hipótese do projeto

- A versão de H em que todas as histórias existem tem formulação publicada: função de onda de múltiplos tempos, simetria de eventos, eventos como restrições simétricas e histórias realizadas em paralelo. Em [2]: "all histories are simultaneously realized".
- Nessa formulação, H é uma interpretação, operacionalmente equivalente à teoria usual.
- A atribuição de peso nulo a histórias inadmissíveis, presente na formulação original de H, corresponde a m(h₂) = m(h₃) = 0. O valor decorre da dinâmica unitária, sem mecanismo de eliminação.
- O Estudo 06 deixou em aberto por que não se age sobre o passado se há ramificação. Na FPF, cada observador vê a estatística da teoria usual, na qual vale a ausência de sinalização para o passado (Estudo 04), uma vez fixados os pontos tomados como dados. A escolha desses pontos, e com ela a orientação, não é fornecida pelo modelo. A leitura é desta análise.
- A versão forte de H não é sustentada: a FPF pressupõe uma ordenação temporal global. É o terceiro formalismo examinado em que a ordem é pressuposta, depois do relógio de Page e Wootters (Estudo 03) e da ordem local das matrizes de processo (Estudo 06).
- A proposição H6, sobre registros e assimetria, permanece aberta. A FPF não a resolve e torna a pergunta mais nítida: num modelo com simetria de eventos, a orientação dos registros precisa de explicação que não recorra a um instante privilegiado.
- Os registros reaparecem em dois pontos: o ponto fixo tem o papel operacional de um registro (seção 3.3), e a escolha da leitura MDRW apoia-se na ausência de registros de passados múltiplos (seção 3.4).
- As duas leituras de H distinguidas no Estudo 06 têm custos diferentes. Se todas as histórias existem, H herda o problema da probabilidade das teorias de muitos mundos, em disputa (seção 4.2). Se as histórias são alternativas das quais uma se realiza, esse problema não se coloca, e resta o problema usual da medição.
- A exclusão de ramificação em Adlam (2023), que o Estudo 06 registrou como estipulada, é coerente com a posição da autora em [7] e [3]. A coautoria de [1] não a contradiz, pois [1] admite outras interpretações do formalismo.

## 5. Métodos numéricos e verificação

Código: calculos_estudo_07.py (Python 3, NumPy 2.5, Matplotlib 3.11), com semente fixa. Executar `python calculos_estudo_07.py` na pasta; as figuras são regeneradas e os números das tabelas, impressos.

| Seção | Método 1 | Método 2 |
|---|---|---|
| 3.1 | Produto das amplitudes dos dois ramos | \|⟨k\|U\|ϕ⟩\|² calculado diretamente; varredura em 2000 casos |
| 3.2 | Medida normalizada de histórias de três pontos fixos | Fórmula ABL; simulação com colapso e pós-seleção |
| 3.3 | Medidas com N_t = 2 e N_t = 3 | Soma de amplitudes e soma de probabilidades; simulação com e sem medição intermediária |
| 3.4 | Medidas das quatro histórias e quatro decomposições | Simulação de ensembles com seleção em t; regra de Bayes |
| 3.5 | Medidas das 16 histórias de registros | Simulação com medições em t₁ e t₂; valores de [1] |

## 6. Limitações

- **Integral sobre o contorno não reimplementada.** Os cálculos partem da eq. 37 de [2]. A passagem da eq. 35 à eq. 37 foi lida e não foi verificada de forma independente.
- **Seção 3.1.** A coincidência com a regra de Born é uma identidade algébrica. O cálculo verifica a implementação e não a derivação.
- **Seção 3.4.** Os parâmetros são desta análise. A interpretação da marginal sobre os passados como retrodição uniforme, e a conclusão sobre a orientação temporal, não constam de [2].
- **Seção 3.5.** O modelo de três qubits é desta análise; [1] não especifica um modelo dinâmico. Segue-se a descrição da montagem em [1]; [15] não foi lido.
- **Versões lidas.** [1] e [2] foram lidos nos preprints (arXiv v1, únicas versões no arXiv). As versões publicadas, de acesso aberto, não foram comparadas, porque o site da editora bloqueou o acesso automatizado. O preprint de [1] precede a publicação em um ano.
- **Não lidos.** [4], onde a FPF foi proposta e a derivação original é dada; [6], conhecido pelo relato de [2] e pela citação em [3]; [15].
- **Literatura.** [3] é um preprint ainda não publicado. [8] e [9] foram lidos na íntegra por busca automatizada, e os trechos citados, conferidos no texto baixado. Dos demais, leu-se o resumo. A recepção da FPF é limitada: na base OpenAlex, em 28/11/2026, [4], [1] e [2] tinham 29, 9 e 4 citações, parte delas dos próprios autores.
- **Natureza dos argumentos.** As seções 4.2 a 4.5 tratam de argumentos de filosofia da física, sem demonstrações.
- **Mesma autoria.** Cálculos feitos e conferidos pelo mesmo agente, um modelo de linguagem.
- **Sem revisão humana.** Nenhum físico revisou este documento.

## 7. Conclusões

- A FPF é uma formulação com simetria de eventos em que as histórias são sequências de pontos fixos sobre o contorno de Keldysh e todas são tomadas como realizadas.
- Nos casos calculados, a medida de existência reproduz a regra de Born, a regra ABL e os valores de [1] para a montagem de Maudlin. Segundo o autor, a formulação é operacionalmente equivalente à teoria usual.
- Um ponto fixo intermediário tem o efeito de uma medição projetiva. A formulação não especifica onde há pontos fixos.
- A FPF não fornece uma orientação temporal: a estatística de passados preparados é reproduzida apenas com a preparação incluída como ponto fixo.
- A FPF pressupõe uma ordenação temporal global e é não relativística.
- A identificação de probabilidade com fração da função de onda é um postulado. O seu estatuto é disputado, inclusive pela coautora de [1] em [3].
- Para a hipótese do projeto, a FPF mostra que a leitura em que todas as histórias existem é formulável e publicada, sem conteúdo empírico próprio, e que o seu custo é o problema da probabilidade.

## 8. Referências

Existência e dados bibliográficos conferidos em 28/11/2026 por busca automatizada (Crossref, arXiv, OpenAlex, INSPIRE, páginas das editoras). Indica-se o que foi lido.

- [1] RIDLEY, M.; ADLAM, E. Time and event symmetry in quantum mechanics. Quantum Studies: Mathematics and Foundations, 12(1), 9, 2025 (publicado em 23/12/2024). https://doi.org/10.1007/s40509-024-00358-z — arXiv:2312.13524v1 (preprint lido na íntegra)
- [2] RIDLEY, M. Many retrocausal worlds: A foundation for quantum probability. European Journal for Philosophy of Science, 15(4), 70, 2025. https://doi.org/10.1007/s13194-025-00696-8 — arXiv:2510.02505v1 (preprint lido na íntegra)
- [3] ADLAM, E.; BARANDES, J. A. Against Many Worlds. arXiv:2607.17086v1, 19 de julho de 2026. Preprint; segundo os autores, "to appear in The Blackwell Companion to Philosophy and the Multiverse" (lido na íntegra)
- [4] RIDLEY, M. Quantum Probability from Temporal Structure. Quantum Reports, 5(2), 496–509, 2023. https://doi.org/10.3390/quantum5020033 (dados conferidos; não lido)
- [5] ADLAM, E. Two roads to retrocausality. Synthese, 200, 422, 2022. https://doi.org/10.1007/s11229-022-03919-0 — arXiv:2201.12934 (resumo publicado; seção 3 do preprint)
- [6] ADLAM, E. Saving Science from Quantum Mechanics: The Epistemology of the Measurement Problem. Oxford University Press, 2025. (citado por meio de [2] e [3]; não lido)
- [7] ADLAM, E. The problem of confirmation in the Everett interpretation. Studies in History and Philosophy of Modern Physics, 47, 21–32, 2014. https://doi.org/10.1016/j.shpsb.2014.03.004 — arXiv:1504.01063 (resumo)
- [8] VAIDMAN, L. Many-Worlds Interpretation of Quantum Mechanics. Stanford Encyclopedia of Philosophy, revisão substantiva de 17/06/2026. https://plato.stanford.edu/entries/qm-manyworlds/ (texto completo)
- [9] FRIEDERICH, S.; EVANS, P. W. Retrocausality in Quantum Mechanics. Stanford Encyclopedia of Philosophy, revisão substantiva de 13/11/2023. https://plato.stanford.edu/entries/qm-retrocausality/ (texto completo)
- [10] EVERETT, H. "Relative State" Formulation of Quantum Mechanics. Reviews of Modern Physics, 29, 454–462, 1957. https://doi.org/10.1103/RevModPhys.29.454 (parágrafos iniciais; o artigo não tem resumo)
- [11] CRAMER, J. G. The transactional interpretation of quantum mechanics. Reviews of Modern Physics, 58, 647–687, 1986. https://doi.org/10.1103/RevModPhys.58.647 (resumo)
- [12] WATANABE, S. Symmetry of Physical Laws. Part III. Prediction and Retrodiction. Reviews of Modern Physics, 27, 179–186, 1955. https://doi.org/10.1103/RevModPhys.27.179 (resumo)
- [13] AHARONOV, Y.; COHEN, E.; GRUSS, E.; LANDSBERGER, T. Measurement and collapse within the two-state vector formalism. Quantum Studies: Mathematics and Foundations, 1, 133–146, 2014. https://doi.org/10.1007/s40509-014-0011-9 — arXiv:1406.6382 (resumo; trecho citado em [1])
- [14] AHARONOV, Y.; COHEN, E.; LANDSBERGER, T. The Two-Time Interpretation and Macroscopic Time-Reversibility. Entropy, 19, 111, 2017. (citado por meio de [1]; não conferido à parte)
- [15] MAUDLIN, T. Quantum Non-Locality and Relativity. Wiley, 2011. (citado por meio de [1] e [9]; não lido)
- [16] KENT, A. One world versus many: the inadequacy of Everettian accounts of evolution, probability, and scientific confirmation. In: SAUNDERS, S. et al. (ed.). Many Worlds? Everett, Quantum Theory, and Reality. Oxford University Press, 2010, p. 307–354. https://doi.org/10.1093/acprof:oso/9780199560561.003.0012 — arXiv:0905.0624 (resumo)
- [17] DEUTSCH, D. Quantum theory of probability and decisions. Proceedings of the Royal Society A, 455, 3129–3137, 1999. https://doi.org/10.1098/rspa.1999.0443 — arXiv:quant-ph/9906015 (resumo). WALLACE, D. The Emergent Multiverse. Oxford University Press, 2012. (dados conferidos)
- [18] SEBENS, C. T.; CARROLL, S. M. Self-locating Uncertainty and the Origin of Probability in Everettian Quantum Mechanics. British Journal for the Philosophy of Science, 69, 25–74, 2018. https://doi.org/10.1093/bjps/axw004 — arXiv:1405.7577 (resumo)
- [19] SAUNDERS, S. Branch-counting in the Everett interpretation of quantum mechanics. Proceedings of the Royal Society A, 477, 20210600, 2021. https://doi.org/10.1098/rspa.2021.0600 — arXiv:2201.06087 (resumo)
- [20] WHARTON, K. A New Class of Retrocausal Models. Entropy, 20, 410, 2018. https://doi.org/10.3390/e20060410 — arXiv:1805.09731 (resumo; exemplo de modelo all-at-once citado em [1] e [5])
- [21] BRACKEN, C.; HANCE, J. R.; HOSSENFELDER, S. The Quantum Eraser Paradox. arXiv:2111.09347v3, 5 de outubro de 2026. Preprint, sem publicação em periódico localizada (resumo)
- [22] RIDLEY, M.; COHEN, E. Two times or none? arXiv:2509.22264v1, 2025. (resumo; a base OpenAlex indica publicação em Philosophy of Physics, 2026, não conferida)
