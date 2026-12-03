# Fundamentos 02 — Reversibilidade, entropia, granulação grossa, mistura e condições de contorno

**Versão técnica.** A versão em linguagem simples está em fundamentos_02_a_direcao_do_tempo.md.

3 de dezembro de 2026 | Documento de estudo, não revisado por pares. Redigido por Claude (Anthropic) dentro do projeto *tempo quântico*. É o segundo da série Fundamentos, proposta em consolidacao_estudos_01_a_09.md (seção 8) e treplica_chatgpt_consolidacao_01_a_09.md (seção 6). Os cálculos estão descritos na seção 7.

## Resumo

A tréplica do ChatGPT (seção 6) dá a finalidade deste estudo: "Entender reversibilidade, entropia, granulação grossa, mistura e condições de contorno." A pergunta norteadora, formulada aqui no molde da do Fundamentos 01, é: **o que a física estatística estabelece sobre a direção do tempo, nos termos da própria teoria?** A teoria é tratada nos seus próprios termos, sem procurar ligação com a hipótese do projeto. Há seis grupos de cálculos (C1 a C6), com 50 critérios fixados antes da execução (seção 3). Todos são de reprodução, ilustração ou derivação curta; nenhum testa hipótese. Na primeira execução, 3 critérios falharam por um erro de montagem e um cálculo não mediu o que se pretendia; as duas mudanças estão registradas na seção 7. Na versão final, os 50 critérios são cumpridos.

Resultados:

- **(i) Entropia como contagem.** Tirar a parede do meio de uma caixa multiplica por 2^N o número de arranjos. Numa rede com 10¹⁶ células e 10⁶ partículas, ln[C(M, N)/C(M/2, N)] e N ln 2 concordam a 7 × 10⁻¹¹. Para 1 mol, k_B N_A ln 2 = 5,7631463216 J/K, igual à integral de Clausius a 3 × 10⁻¹⁶. A probabilidade de todas as moléculas de 1 mol estarem numa metade é 10^(−1,81 × 10²³). A fração dos arranjos que se afasta mais de 1% da metade cai de 0,76 (N = 100) para 0,044 (N = 10⁴) e 5 × 10⁻⁸⁹ (N = 10⁶).
- **(ii) Anel de Kac.** Média e variância de um conjunto de 20 000 anéis reproduzem as fórmulas exatas de Gottwald e Oliver (2009, eqs. 17, 19 e 26), inclusive o comportamento "anti-Boltzmann" depois de t = N e a recorrência exata em t = 2N. Num anel de 20 000 bolas, a simulação passo a passo coincide, como inteiros, com a fórmula por paridade de marcadores em todos os 40 001 instantes; inverter a regra devolve a configuração inicial exatamente.
- **(iii) Granulação e mistura.** Para três mapas que preservam área (rotação irracional, cisalhamento e mapa do gato), a entropia fina fica constante (ln 0,01, determinante 1) e a entropia grossa (grade 20 × 20) vai de ln 4 a, respectivamente, no máximo ln 9 (rotação, que é ergódica mas não misturadora), ln 40 (cisalhamento, que conserva y) e ln 400 (gato, misturador). Uma perturbação de 10⁻¹² no instante da reversão cresce como e^(λt), com inclinação ajustada 0,9623 contra λ = ln((3 + √5)/2) = 0,9624. Numa rede 1000 × 1000, o gato devolve o quadrado inicial no passo 750, igual a metade do período de Pisano de 1000.
- **(iv) Urna de Ehrenfest.** O tempo médio de recorrência 2^N/C(N, k) coincide, em frações exatas, com a solução das equações de primeiro passo (N = 10, 20 e 100). Para N = 100, a um passo por segundo, dá 12,6 s para o estado meio a meio e 4,0 × 10²² anos para "todas numa urna", os números da página da Wikipedia. Sem condição de contorno, as flutuações de equilíbrio são simétricas no tempo: o valor esperado s passos antes de um estado raro é igual ao esperado s passos depois (diferença exata 1 × 10⁻¹⁴; simulação a menos de 1,3 erro padrão).
- **(v) Retrodição.** Com o presente fixado (15 bolas de 50 numa urna, no passo 23), a média passada sem condição no passado volta para o equilíbrio (21,1 no passo 0); com a condição "todas na outra urna no passo 0", a média passada vai de 0 a 15. A previsão do futuro é a mesma nos dois casos (diferença 1,4 × 10⁻¹⁴). Sem a condição no passado, a probabilidade de o estado no passo 0 ter sido o de mínima entropia é 1,3 × 10⁻¹³.
- **(vi) Teorema de flutuação.** Numa partícula que salta num anel com taxas 2 e 1, ln[P(+s)/P(−s)] = s (Seifert 2012, eq. 65) vale a 10⁻¹⁵ na conta exata, e a simulação de 10⁶ trajetórias concorda a menos de 1,5 erro padrão. A fração de trajetórias com entropia produzida negativa é 0,181, 0,148 e 0,039 para durações 0,5, 2 e 8.

Conclusão. Na física estatística clássica, são estabelecidos:

- a reversibilidade das leis microscópicas usadas (mecânica hamiltoniana) e a conservação do volume de fase (Liouville), da qual decorre que a entropia fina de Gibbs não muda;
- a entropia de Boltzmann como medida do tamanho de um macroestado, que pode aumentar e coincide com a de Clausius no equilíbrio;
- o caráter estatístico da segunda lei: o aumento é esmagadoramente provável, não certo, e as diminuições em sistemas pequenos foram medidas;
- a recorrência de sistemas limitados, com tempos astronômicos.

Também é estabelecido, como consequência da simetria das leis com a medida uniforme sobre o macroestado presente, que a retrodição sem condição no passado aponta para um passado de entropia maior. Por isso, a explicação padrão da direção termodinâmica acrescenta uma condição de baixa entropia no passado (a Hipótese do Passado).

Não são estabelecidos:
- **questão em aberto:** o estatuto da Hipótese do Passado (lei, fato contingente, algo que pede explicação, ou nem bem definido, como argumenta Earman 2006);
- **questão em aberto:** se todas as direções do tempo se reduzem à termodinâmica;
- **questão em aberto:** a justificação da granulação grossa e da medida;
- **demonstrada sob pressupostos:** a derivação rigorosa da equação de Boltzmann além de tempos curtos, anunciada para esferas duras em preprints de 2024 e 2025 (só os resumos foram lidos).

## 1. Objeto e regras

**Escopo.** O da tréplica (seção 6): reversibilidade, entropia, granulação grossa, mistura e condições de contorno. Entram também, por serem necessários a esses temas:
- as objeções de Loschmidt (reversibilidade) e de Zermelo (recorrência);
- a tipicidade;
- os teoremas de flutuação, que dão forma quantitativa ao caráter estatístico da segunda lei.

**Regras.**
1. A teoria é tratada nos seus próprios termos. Não se procura ligação com a hipótese do projeto. A única exceção é a seção 6, que confere afirmações sobre física estatística feitas em documentos anteriores do projeto.
2. O Estudo Futuro 01 não foi aberto.
3. Cada cálculo tem classe e critério definidos antes da execução (seção 3), conforme a seção 6.3 da tréplica.
4. As fontes foram conferidas na web, e a seção 10 diz o que foi lido de cada uma.

**Fora do escopo.** Física estatística quântica, termodinâmica da informação (Landauer, demônio de Maxwell) e cosmologia. A violação da simetria T nas interações fracas é mencionada só como ressalva. Os modelos são clássicos, exceto pela dinâmica estocástica da seção 2.6.

## 2. A teoria nos seus próprios termos

### 2.1 Microestados, macroestados e reversibilidade

O **microestado** de um gás clássico é um ponto do espaço de fase (posições e momentos de todas as partículas). Um **macroestado** é o que se mede em escala grande (densidade, temperatura); ele corresponde a uma região do espaço de fase. Na formulação de Boltzmann, "The core posit of BSM is that macro-states supervene on micro-states" (Frigg e Werndl, SEP, §4.1), e as regiões dos macroestados formam uma partição: "the elements of the set do not overlap and jointly cover X" (§4.1).

**Reversibilidade.** As equações de Newton valem com t trocado por −t e as velocidades trocadas de sinal (Gottwald e Oliver 2009, exercício 1). Daí a objeção de Loschmidt (1876): "no purely mechanical theorem could ever produce a time-asymmetrical result" (Uffink, SEP, §1.4).

**Liouville.** "it is a consequence of Liouville's theorem that the time evolution of a Hamiltonian system is measure-preserving" (Frigg e Werndl, §3). O volume de qualquer conjunto de microestados é conservado pela evolução, embora a forma do conjunto possa mudar.

**Ressalva.** A simetria T das leis é violada nas interações fracas; o documento-base (v0.4.1, seção 7) registra isso e a simetria CPT. Nada disso foi estudado aqui; os modelos usam dinâmica reversível.

### 2.2 Duas entropias

**Boltzmann.** A cada microestado associa-se o tamanho do seu macroestado: S_B(X) = k log|Γ_M(X)| (Goldstein 2001, eq. 1; Lebowitz 1999, eq. 2.1; Frigg e Werndl, §4.1). Segundo Lebowitz (§2), "when X∈Meq then SB(X) agrees" com a entropia termodinâmica de Clausius. A fórmula S = k log W "has been engraved on his tombstone (even though he never actually wrote this formula down)" (Uffink, resumo).

**Dominância.** Para um gás diluído, tirar uma parede que confinava as N partículas numa metade multiplica o volume acessível "by a factor of 2^N" (Goldstein, §2; Lebowitz, §2). Para 10²⁰ partículas, Goldstein escreve que os macroestados de equilíbrio superam os de não equilíbrio por um fator "of order 10^{10^{20}}" (§2) e acrescenta que, nessa escala, "of order 10^{10^{20}}" não deve ser distinguido de "of order 2^{10^{20}}". Frigg e Werndl ressalvam, citando Lavis (2008), que "it is not a general truism that it takes up most of the state space" (§4.2).

**Gibbs.** A entropia de Gibbs é definida para uma distribuição de probabilidade no espaço de fase, não para um microestado (Lebowitz, §2). Por Liouville, ela não muda: "One of the most important features of the Gibbs entropy is that it is a constant of the motion" (Goldstein, §2); "So not only does S_G fail to increase monotonically; it does not change at all!" (Frigg e Werndl, §6.3). Lebowitz conclui: "Hence the relevant entropy for understanding the time evolution of macroscopic systems is SB and not SG." (§2).

**Granulação grossa.** Gibbs "proposed coarse-graining as a solution" (Frigg e Werndl, §6.4): dividir o espaço de fase em células e calcular a entropia da distribuição sobre as células. A entropia grossa "is not a constant of motion and it is possible for the entropy to increase" (§6.4). O verbete registra duas críticas. A primeira é que o argumento padrão troca a definição de equilíbrio, de estacionariedade para uniformidade. A segunda é que a granulação se justifica por a distribuição fina e a grossa serem indistinguíveis na prática; Blatt (1959) e Ridderbos e Redhead (1998) argumentam que o experimento de eco de spins as distingue, e o verbete diz que o peso desse experimento continua em discussão. A dependência da grade aparece também no lado de Boltzmann: a grade "cannot be eliminated by taking a limit which lets the grid size tend toward zero" (§4.2).

### 2.3 O teorema H, a hipótese do caos molecular e as objeções

**Teorema H (1872).** Boltzmann deduziu da sua equação cinética uma quantidade H que não aumenta e identificou −H com a entropia de Clausius (Gottwald e Oliver, §2). A dedução usa o **Stoßzahlansatz**, a independência estatística das partículas que vão colidir. Gottwald e Oliver (§2) o descrevem como a hipótese de que "the model has no memory of trajectories of individual molecules". Segundo Uffink (§2), "by choosing the initial, rather than the final velocities of the collision, the assumption introduced an explicit time-asymmetric element. This, however, was not noticed until 1895."

**As duas objeções.**
- "Loschmidt 1876/1877 and Zermelo 1896 launched objections to the H-theorem." (verbete da SEP sobre assimetria termodinâmica, §3).
- Zermelo aplicou o teorema de recorrência de Poincaré: um sistema limitado "will eventually return arbitrarily close to its initial state" (mesmo verbete, §3). Gottwald e Oliver (§2) notam que, num sistema finito, discreto e reversível, toda órbita volta ao estado inicial (exercício 2).

**A resposta estatística.**
- "Boltzmann did not (finally) claim that all phase points should behave properly, but only that by far most of them" (Goldstein, §2).
- Lebowitz (§2) cita Gibbs, reproduzido por Boltzmann na capa das *Lições sobre a teoria dos gases*: "the impossibility of an uncompensated decrease of entropy seems to be reduced to an improbability."
- Lebowitz também cita Maxwell: a segunda lei "is continually being violated, ..., in any sufficiently small group of molecules".
- Sobre Zermelo, Goldstein diz que o teorema de Poincaré "is clearly correct" e que a aplicação ao calor não é. O tempo de recorrência de um estado de não equilíbrio de um gás macroscópico é "of order 10^{10^{20}} in your favorite unit of time", "a time far far larger than that believed to be the age of the universe" (§2).

**Tipicidade.** "Typical, as used here, means that the set of microstates corresponding to a given macrostate M" que não se comportam assim tem volume relativo que vai a zero exponencialmente com N (Lebowitz, §2, paráfrase do fim da frase). A medida pressuposta "assigns (at least approximately) equal weights to the different microstates consistent with the 'initial' macrostate" (Lebowitz, §2). Frigg e Werndl (§4.5) registram a crítica de Frigg (2009, 2011) e Uffink (2007): sem hipóteses dinâmicas adicionais, não há razão para que microestados de um conjunto atípico evoluam para um conjunto típico.

**Resultados rigorosos.**
- **Lanford (1975).** No limite de Boltzmann-Grad, as distribuições dadas pela dinâmica hamiltoniana de esferas duras e pela equação de Boltzmann ficam próximas só até um tempo t* que "is roughly two fifths of the mean time a particle moves freely between two collisions" (Frigg e Werndl, §5). O verbete comenta: "But this is a very short time!"
- **Deng, Hani e Ma (2024, 2025).** Pelo resumo, "We provide a rigorous derivation of Boltzmann's kinetic equation from the hard sphere system for rarefied gas", "valid for arbitrarily long times, as long as the solution to the Boltzmann equation exists". O resumo diz que isso "extends Lanford's landmark theorem (1975)" e "completes the resolution of Hilbert's Sixth Problem" para o gás rarefeito de esferas duras. São preprints (v3 de 18/7/2025 e v1 de 3/3/2025); a página do arXiv não mostra publicação em revista. Só os resumos foram lidos.
- **Leitura desta análise.** Os dois resultados partem de uma distribuição inicial e seguem para o futuro. Pelo que foi lido, não derivam a direção do tempo sem uma condição inicial; isso é leitura minha, não afirmação das fontes.

### 2.4 Ergodicidade e mistura

**Definições** (verbete "The Ergodic Hierarchy" da SEP, §§2–3):
- **Ergódico:** médias no tempo iguais a médias no espaço, para quase todo ponto. Equivale a μ(T^k B ∩ A) tender a μ(B)μ(A) em média de Cesàro.
- **Misturador (forte):** μ(T^n B ∩ A) → μ(B)μ(A) para todos A e B. Intuição de Gibbs: "Begin with a glass of water, then add a shot of scotch".
- **Hierarquia:** "Bernoulli ⊂ Kolmogorov ⊂ Strong Mixing ⊂ Weak Mixing ⊂ Ergodic"; "the converse relations do not hold". A transformação do padeiro é de Bernoulli.
- **Exemplos fora da SEP:** a rotação irracional "is a measure-preserving ergodic transformation, but it is not mixing" (Wikipedia, "Irrational rotation"). O mapa do gato Γ(x, y) = (2x + y, x + y) mod 1 "is ergodic and mixing" e é um difeomorfismo de Anosov (Wikipedia, "Arnold's cat map").

**Relevância para o equilíbrio** (mesmo verbete, §4):
- "ergodicity is not necessary for thermodynamic behaviour"; o verbete cita o anel de Kac como exemplo;
- "even if ergodicity obtains, this is not sufficient to give us what we need";
- o "measure zero problem";
- a hipótese ergódica de Boltzmann-Sinai para esferas duras, com prova geral de Simányi (2010);
- no enfoque de Gibbs, com mistura, "the coarse-grained Gibbs entropy approaches a maximum" (§4.2), e as controvérsias são "the justification of coarse-graining and the assumption that the system is mixing";
- Frigg e Werndl (§6.4) acrescentam: "The problem is that mixing is a very demanding condition", e sistemas reais chegam ao equilíbrio em tempo finito, enquanto a mistura só se completa no limite t → ∞ (paráfrase).

**Tempo de recorrência e ergodicidade.** Goldstein (§2) argumenta que o tempo para uma trajetória ergódica percorrer o espaço de fase "is at least as long as a Poincaré recurrence time", e por isso a ergodicidade "couldn't possibly be very relevant" para fenômenos em escalas de tempo razoáveis.

### 2.5 Condições de contorno

**O problema da retrodição.** A medida uniforme sobre o macroestado presente prevê bem o futuro. Mas, pela simetria das leis, ela também diz que o presente veio de estados de entropia maior. O verbete da SEP sobre assimetria termodinâmica (§3) diz que estados de baixa entropia, pelas mesmas razões, "...it is also highly likely that they evolved from higher entropy states", e que "the problem is that statistical mechanics seems to make a prediction that is falsified". Na discussão das teorias de colapso (§3.8), a assimetria desejada aparece assim: "although entropy is overwhelmingly likely to increase toward the future, it is not also overwhelmingly likely to increase toward the past".

**A Hipótese do Passado.**
- "A cosmological hypothesis claiming that in the very distant past entropy was much lower will work." "Albert (2000) calls this the 'Past Hypothesis'" (mesmo verbete, §3.1).
- Na formulação de Albert, citada por Frigg e Werndl (§4.6), é a hipótese "that the world first came into being in whatever particular low-entropy highly condensed big-bang sort of macrocondition".
- Combinada com o postulado estatístico, compõe o que Albert (2015) chama de "Mentaculus" (Frigg e Werndl, §4.6).
- Lebowitz (§2): "We do not, however, have to assume a very special initial microstate", só um macroestado inicial de entropia de Boltzmann muito pequena.
- Feynman, citado por Lebowitz e por Goldstein: "it is necessary to add to the physical laws the hypothesis that in the past the universe was more ordered".
- Goldstein (§3) chama a hipótese de "in effect an additional physical law" e observa que, para partículas que se atraem pela gravidade, a distribuição uniforme é de entropia baixa. Ele cita a estimativa de Penrose: o volume dos estados iniciais possíveis seria uma parte em 10^{10^{123}} do volume relevante.

**A alternativa de Boltzmann: uma flutuação.**
- "Boltzmann, however, explained this low-entropy condition by treating the observable universe as a natural statistical fluctuation away from equilibrium in a vastly larger universe." (mesmo verbete, §3.1).
- Goldstein (§3) diz que essa resposta "is quite unsatisfactory" e que Feynman a chama de "ridiculous". O argumento: a flutuação "should have been no larger than necessary – that is, to a state like the present state of the universe, and not to a state of much lower entropy as seems to have existed in the past". O cálculo C5 ilustra o mecanismo num modelo de brinquedo.

**Críticas e estatuto.**
- **Explicar ou não.** "Even if one doesn't go down this path, there is the question of whether the Past Hypothesis itself demands explanation." (mesmo verbete, §3.1). Frigg e Werndl (§4.6) registram que Callender, Price e Wald tratam a hipótese como fato contingente e divergem sobre se ela pede explicação: Price (1996, 2004) diz que sim, porque a pergunta central seria por que a entropia chegou a ser baixa; Callender (1998, 2004a, 2004b) discorda. No §3.9 do verbete sobre assimetria: "it seems we are left with a bald posit of special initial conditions. One can question whether there really is anything unsatisfactory about this".
- **Earman (2006).** "Earman (2006) is very critical of the Past Hypothesis, concluding that it isn't even coherent enough to be false." (verbete sobre assimetria, §3.1). Pelo resumo, mesmo que a entropia inicial tivesse um valor baixo e bem definido, "this would not suffice" para explicar o sucesso da termodinâmica nos sistemas que nos interessam.
- **Origem dinâmica.** Wald (2005), pelo resumo: "We argue that it is not plausible that these special initial conditions have a dynamical origin."
- **Lei ou fato.** Frigg e Werndl (§4.6) registram que Chen, Goldstein (2001) e Loewer (2001) atribuem à hipótese o estatuto de lei fundamental da natureza, e que Albert parece tratá-la como algo próximo de um princípio regulador kantiano (paráfrase).

**Outras setas.** "it's premature to say that the thermodynamic arrow is the one arrow to rule them all" (mesmo verbete, §3.2). As seções do verbete sobre a redução das setas epistemológica, psicológica e causal à termodinâmica (§4.1–4.2) não foram lidas.

### 2.6 Teoremas de flutuação

Para dinâmicas estocásticas (Langevin ou equação mestra), a entropia total produzida numa trajetória, Δs_tot, obedece a duas relações (Seifert 2012):
- a relação integral ⟨exp(−Δs_tot)⟩ = 1 (eq. 64), "for arbitrary initial distribution p(x, 0), arbitrary time-dependent driving λ(τ) and an arbitrary length t of the process" (§3.3.1);
- num estado estacionário fora do equilíbrio, p(−Δs_tot)/p(Δs_tot) = exp(−Δs_tot) (eq. 65), "again for arbitrary length t" (§3.3.2). Seifert explica que nas primeiras provas a relação valia só no limite de tempos longos e que, incluindo a variação de entropia do sistema, vale para tempos finitos.

Numa equação mestra, a entropia do meio num salto de m para n é ln(w_mn/w_nm) (§6.2.2, eq. 123). Seifert avisa que "this identification is by analogy only" (mesma seção).

**O que esses teoremas não fazem.**
- Seifert (§3.3.1): "by using the Langevin equation a fundamental irreversibility has been implemented from the very beginning. Thus, this IFT should definitely not be considered to constitute a fundamental proof of the second law."
- Sobre a palavra "violação", Seifert (§1): eventos com produção de entropia negativa "have occasionally been called (transient) violations of the second law"; mas, "If the second law is understood as refering to the mean entropy production, it is indeed confirmed by these more recent exact relations".

**Experimentos.**
- Wang et al. (2002), pelo resumo: uma partícula coloidal numa armadilha óptica transladada na água. "Our results show entropy consumption can occur over colloidal length and time scales."
- Nieuwenhuizen e Allahverdyan, em comentário, objetam que o observado "is not a violation but even a confirmation of the second law" (resumo).
- Collin et al. (2005), com moléculas de RNA puxadas por pinças ópticas: "we experimentally verify the Crooks Fluctuation Theorem (CFT) under weak and strong nonequilibrium conditions" (resumo).

## 3. Cálculos: classes e critérios definidos antes da execução

Os critérios abaixo foram escritos em 3/12/2026, antes de rodar o script pela primeira vez. A tabela reproduz esse texto com duas mudanças de forma: a tipografia dos expoentes e a identificação de dois verbetes da SEP pelo título, e não pelo autor, porque os autores que eu tinha escrito de memória não aparecem nas páginas lidas. Nenhum cálculo é teste de hipótese, e por isso nenhum tem resultado contrário definido antes, como prevê a seção 6.3 da tréplica.

| Cálculo | Classe | Critério | Comparação |
|---|---|---|---|
| C1a Entropia da expansão livre por contagem | Reprodução | Rede de M = 10¹⁶ células, N = 10⁶ partículas: ln[C(M,N)/C(M/2,N)] e N ln 2 com diferença relativa < 10⁻⁶. Para 1 mol, k_B N_A ln 2 e a integral de Clausius ∫p dV/T (quadratura numérica, isotérmica reversível) com diferença relativa < 10⁻⁹ | Lebowitz 1999, §2 (fator 2^N; S_B igual à entropia de Clausius no equilíbrio); Goldstein 2001, §2 |
| C1b Todas na metade esquerda | Reprodução | 2^−N para N = 100 e N = N_A; comparar com "of order 10^(10^20)" (Lebowitz, 1 mol) e registrar a diferença, se houver | Lebowitz 1999, §2; Goldstein 2001, §2 |
| C1c Tipicidade | Ilustração | P(\|n/N − 1/2\| > 0,01) para N = 10², 10⁴, 10⁶: soma binomial exata (em log) ≤ cota de Hoeffding 2exp(−2Nε²) em todos; exata × aproximação normal com \|Δlog₁₀\| < 0,1 para N ≥ 10⁴ | — |
| C2a Anel de Kac, conjunto | Reprodução | N = 500, μ = 0,009, todas as bolas pretas (montagem da fig. 3 de Gottwald e Oliver), M = 20 000 anéis. Média de Δ(t)/N × eq. (17) para t < N e eq. (19) para N ≤ t ≤ 2N: fração de instantes com \|z\| > 3 abaixo de 1% e max \|z\| < 5; em t = 2N, Δ = N em todos os anéis. Variância amostral × eq. (26) (igualdade quando \|Δ(0)\| = N) em t = 10, 50, 100, 200, 250: \|razão − 1\| < 4√(2/M) | Gottwald e Oliver 2009, eqs. (17), (19), (26) |
| C2b Anel de Kac, um anel grande | Reprodução | N = 20 000, μ = 0,01, um sorteio. Simulação passo a passo × fórmula por paridade de marcadores (eq. 11): iguais como inteiros em todos os t ≤ 2N. Δ(N) = (−1)^n N; Δ(2N) = N. Reversão após T = 3 000 passos: configuração idêntica à inicial. Para t ≤ N/2, \|Δ(t) − ⟨Δ(t)⟩\| ≤ 5σ(t), com σ da eq. (26) | Gottwald e Oliver 2009, §3 e §5 |
| C3a Três mapas, entropia grossa e fina | Ilustração | Rotação irracional (α = (√5 − 1)/2, β = √2 − 1), cisalhamento (x + y, y) e mapa do gato (2x + y, x + y), todos mod 1. Quadrado [0,1; 0,2)² com 2 × 10⁵ pontos; grade 20 × 20. Entropia grossa por empurrar pontos × por puxar pontos de cada célula com o mapa inverso: diferença < 0,05 nat em todo t. Área da imagem (sorteio uniforme no toro, puxado para trás) = 0,01 a menos de 4 erros padrão em todo t. Gato em t = 25: a menos de 0,02 de ln 400. Cisalhamento em t = 200: a menos de 0,02 de ln 40. Rotação: ≤ ln 9 em todo t. Rotação, média temporal da ocupação em 10⁵ passos: desvio relativo máximo por célula < 10% | Frigg e Werndl (SEP), §§6.3–6.4; verbete da hierarquia ergódica (SEP), §3 e §4.2; Wikipedia (rotação irracional; mapa do gato) |
| C3b Reversão do gato em ponto flutuante | Ilustração | Erro de retorno após t passos para frente e t para trás: inclinação de ln(erro) × t, ajustada entre erros de 10⁻¹⁴ e 10⁻², a menos de 5% de λ = ln((3 + √5)/2). Na rede inteira, retorno exato | — (λ: autovalor da matriz) |
| C3c Recorrência na rede q × q | Derivação + reprodução | Período do gato na rede, por iteração da matriz mod q, igual a π(q)/2 (q > 2; π o período de Pisano, calculado pela sequência de Fibonacci mod q) para todo q de 3 a 400; período ≤ 3q (Dyson e Falk) para todo q de 2 a 400; função de Pisano reproduz os 12 valores da tabela da Wikipedia | Wikipedia (mapa do gato discreto; período de Pisano) |
| C4a Ehrenfest, tempos médios de recorrência | Reprodução | 2^N/C(N,k) × solução exata (frações racionais) das equações de primeiro passo, para N = 10, 20 e 100 e todo k: iguais. Simulação para N = 10 (k = 0 e k = 5): a menos de 4 erros padrão. N = 100, um passo por segundo: "13 seconds" (k = 50) e "4·10^22 years" (k = 0) após arredondamento | Kac 1947 via Bellman e Harris 1951, §1; números da Wikipedia (modelo de Ehrenfest) |
| C4b Ehrenfest, relaxação da média | Derivação | (X₀ − N/2)(1 − 2/N)^t × potência da matriz de transição: diferença relativa < 10⁻⁹ | — |
| C4c Ehrenfest, flutuações simétricas | Ilustração | N = 50, k = 15, s = 1 a 60. Exato: balanço detalhado max\|π_i P_ij − π_j P_ji\| < 10⁻¹⁵, logo E[X₋ₛ \| X₀ = k] = E[Xₛ \| X₀ = k]. Simulação estacionária: as duas curvas a menos de 4 erros padrão da exata em todo s | Ehrenfest 1907 (via Gottwald e Oliver, §8) |
| C5 Retrodição com e sem condição no passado | Ilustração | N = 50, presente X_T = 15 com T = 22. (a) Sem condição no passado; (b) com X₀ = 0. Médias passadas e futuras: forward-backward exato × trajetórias sorteadas e filtradas, a menos de 4 erros padrão em todo t. Previsão futura igual em (a) e (b): diferença < 10⁻¹² no exato e a menos de 4 erros padrão no sorteio | Verbete da SEP sobre assimetria termodinâmica, §3 e §3.1; Frigg e Werndl, §4.6; Goldstein 2001, §3 |
| C6 Teorema de flutuação | Reprodução | Partícula num anel de 10 sítios, taxas k₊ = 2 e k₋ = 1; Δs_tot = n ln 2. τ = 0,5, 2 e 8. Exato (Skellam por convolução de Poissons): P(n)/P(−n) = 2^n a 10⁻¹⁰ relativo; ⟨e^(−Δs)⟩ = 1 a 10⁻¹⁰. Gillespie com 10⁶ trajetórias por τ: ln[P̂(n)/P̂(−n)] a menos de 4 erros padrão de n ln 2, para \|n\| ≤ 4 com pelo menos 100 contagens em n e −n; ⟨e^(−Δs)⟩ a menos de 4 erros padrão de 1 | Seifert 2012, eqs. (64)–(65) e §6.2.2 |

Duas mudanças foram feitas depois da primeira execução, e as duas estão registradas na seção 7:
- no C3b, uma perturbação de 10⁻¹² passou a ser aplicada no instante da reversão;
- no C5, o presente passou de T = 22 para T = 23.

Nenhum critério foi alterado. Uma conferência sem critério foi acrescentada ao C2a depois da execução (seção 4.2).

## 4. Resultados

### 4.1 Entropia como contagem (C1)

**Expansão livre.** Numa rede de M células, com no máximo uma partícula por célula, o número de arranjos de N partículas é C(M, N). Dobrar o volume dá

ln[C(M, N)/C(M/2, N)] = Σ_{j<N} ln[(M − j)/(M/2 − j)] = N ln 2 + O(N²/M).

| Caminho | Valor |
|---|---|
| Contagem (M = 10¹⁶, N = 10⁶) | 693 147,180610 |
| N ln 2 | 693 147,180560 |
| Diferença relativa | 7,2 × 10⁻¹¹ (o termo N²/2M previsto é 50, isto é, 7 × 10⁻¹¹ relativo) |

Para 1 mol, a entropia de Boltzmann aumenta k_B N_A ln 2 = R ln 2 = 5,7631463216 J/K. Pelo caminho de Clausius, numa expansão isotérmica reversível de V a 2V a 300 K, Q = ∫p dV foi integrado por Simpson com 20 000 intervalos e ΔS = Q/T. Os dois concordam a 3,1 × 10⁻¹⁶. A expansão livre real é irreversível, mas a entropia é função de estado; por isso a variação se calcula por um caminho reversível entre os mesmos estados. A fórmula ΔS = nR ln(V₂/V₁) é de livro-texto; a página aberta que a traria (HyperPhysics) não pôde ser carregada.

**Todas numa metade.** Para N = 100, a probabilidade é 2⁻¹⁰⁰ = 7,9 × 10⁻³¹. Para 1 mol, é 10^(−1,81 × 10²³), e a razão de volumes é 10^(1,81 × 10²³). Lebowitz (§2) escreve que, para 1 mol, a razão "is of order 10^{10^{20}}". A conta dá 10^{10^{23,3}}. A diferença está no expoente do expoente e não afeta o argumento; o expoente foi lido na extração do PDF, que perde a tipografia.

**Tipicidade.** Fração das configurações com mais de 1% de afastamento da metade (ε = 0,01):

| N | Exata | Aproximação normal | Cota de Hoeffding |
|---|---|---|---|
| 10² | 0,764 | 0,764 | > 1 (vazia) |
| 10⁴ | 0,0445 | 0,0445 | 0,27 |
| 10⁶ | 5,3 × 10⁻⁸⁹ | 5,4 × 10⁻⁸⁹ | 2,8 × 10⁻⁸⁷ |

A soma exata foi feita em logaritmo, sobre todos os termos da binomial. A âncora da soma acumulada confere com lgamma a 2 × 10⁻⁸ no pior caso. A figura 1 mostra a concentração.

### 4.2 Anel de Kac (C2)

**O modelo** (Gottwald e Oliver, §3):
- N sítios num círculo, cada um com uma bola preta ou branca;
- algumas arestas têm marcador;
- a cada passo, toda bola avança um sítio e troca de cor ao passar por um marcador.

A dinâmica é determinista e reversível. Em N passos, cada bola passou por todos os n marcadores: "if n is even, the initial state recurs; if n is odd, it takes at most 2N clock ticks" (§3). Supondo que a fração de bolas pretas diante de marcadores é igual à fração de marcadores (o análogo do Stoßzahlansatz), obtém-se Δ(t) = (1 − 2μ)^t Δ(0) (eq. 7). Essa equação é monotônica e não recorre, um exemplo dos paradoxos de Loschmidt e Zermelo (§3). Para o conjunto de anéis com marcadores sorteados independentemente com probabilidade μ, a média é exatamente (1 − 2μ)^t Δ(0) para t < N (eq. 17) e (1 − 2μ)^(2N−t) Δ(0) para N ≤ t < 2N (eq. 19), o comportamento que os autores chamam de "anti-Boltzmann".

**Conjunto (C2a).** N = 500, μ = 0,009, 20 000 anéis, todas as bolas pretas.

| t | Média de Δ/N | Previsto (eqs. 17, 19) |
|---|---|---|
| 0 | 1 (exato) | 1 |
| 50 | 0,4015 ± 0,0017 | 0,4033 |
| 100 | 0,1591 ± 0,0022 | 0,1626 |
| 250 | 0,0085 ± 0,0023 | 0,0107 |
| 500 | −0,0053 ± 0,0071 | 0,0001 |
| 750 | 0,0085 ± 0,0023 | 0,0107 |
| 1000 | 1 (exato) | 1 |

- **Média:** em 999 instantes com dispersão, max |z| = 2,57, e nenhum |z| > 3.
- **Recorrência:** em t = 2N, Δ = N nos 20 000 anéis; em t = N, Δ = (−1)^n N em todos.
- **Variância** × eq. (26): razões 0,971, 0,979, 0,990, 0,979 e 0,989 em t = 10, 50, 100, 200 e 250, dentro do limite 0,04. As cinco abaixo de 1 levaram a uma conferência acrescentada depois da execução, sem critério: com 12 outras sementes, a razão média por t fica entre 0,997 e 1,002, com desvio padrão entre sementes de 0,007 a 0,014. O desvio da execução principal é flutuação da amostra; as cinco razões usam os mesmos anéis e por isso andam juntas.

**Um anel grande (C2b).** N = 20 000, μ = 0,01, 211 marcadores (número ímpar).
- A simulação passo a passo e a fórmula por paridade (eq. 11 de Gottwald e Oliver) coincidem como inteiros nos 40 001 instantes.
- Δ(N) = −N: todas as bolas brancas. Δ(2N) = N: o estado inicial.
- Para t ≤ N/2, o desvio máximo em relação à média do conjunto é 2,59σ, com σ da eq. (26). O desvio padrão relativo é cerca de (2μN)^(−1/2) = 0,05, o que explica flutuações como Δ/N = −0,067 em t = 500, onde a média prevista é 4 × 10⁻⁵.
- **Reversão.** Após 3 000 passos, a regra inversa (χ_i(t) = m_i χ_{i+1}(t + 1)) aplicada por 3 000 passos devolve a configuração inicial, sítio por sítio. A entropia de Boltzmann por bola, ln C(N, B)/N (Gottwald e Oliver, eq. 41), vai de 0 a 0,6917 (ln 2 = 0,6931) e volta a 0 (figura 2, direita).

### 4.3 Granulação grossa e mistura (C3)

**Montagem.** Toro [0, 1)², quadrado inicial Q = [0,1; 0,2)² (área 0,01) com 2 × 10⁵ pontos, grade 20 × 20. Entropia grossa S_g = −Σ_c P_c ln P_c sobre as células. Entropia fina de uma densidade uniforme sobre um conjunto de área A: ln A. Os três mapas têm determinante 1, logo a área da imagem é 0,01 e a entropia fina é ln 0,01 = −4,605 em todo t.

| Mapa | Tipo | S_g(0) | S_g no fim | Valor-limite | Empurrar × puxar (max) | Área (max desvio) |
|---|---|---|---|---|---|---|
| Rotação irracional | ergódico, não misturador | 1,3863 | 1,791 (t = 200); máximo 2,077 | ≤ ln 9 = 2,197 | 0,016 nat | 2,6 erros padrão |
| Cisalhamento (x + y, y) | integrável; y conservado | 1,3863 | 3,6888 (t = 200) | ln 40 = 3,6889 | 0,007 nat | 3,9 erros padrão |
| Gato (2x + y, x + y) | misturador (Anosov) | 1,3863 | 5,9904 (t = 25) | ln 400 = 5,9915 | 0,029 nat | 1,9 erros padrão |

- **Dois caminhos.** "Empurrar" leva os pontos de Q para a frente. "Puxar" sorteia 2 000 pontos em cada célula C e conta a fração cuja pré-imagem T^(−t) cai em Q. A identidade usada é P_c(t) = μ(T^t Q ∩ C)/μ(Q) = μ(C) Pr_{u∈C}[T^(−t)u ∈ Q]/μ(Q), que vale porque os mapas preservam a área.
- **Rotação.** É ergódica: em 10⁵ passos, a média temporal de ocupação de cada célula pelo centro do quadrado difere no máximo 2,0% de 1/400. A cada instante, porém, o quadrado é só transladado e ocupa no máximo 9 células.
- **Cisalhamento.** Estica o quadrado em faixas, mas conserva y; a entropia grossa vai ao máximo compatível com essa conservação (2 linhas de células, 40 células).
- **Gato.** Leva a distribuição grossa à uniforme em cerca de 8 passos (figura 3).

**Reversão (C3b).** 1 000 pontos são levados t passos para a frente; no instante da reversão, cada um é deslocado de 10⁻¹² numa direção sorteada, e aplicam-se t passos do mapa inverso. A distância mediana ao ponto de partida vale 8,7 × 10⁻¹¹ em t = 5 e 1,6 × 10⁻⁴ em t = 20, e satura em torno de 0,4 a partir de t ≈ 28. A inclinação de ln(erro) × t, ajustada de t = 1 a 24, é 0,9623, contra λ = ln((3 + √5)/2) = 0,9624. Na rede inteira (q = 10 007), 45 passos para a frente e 45 para trás devolvem os pontos exatamente. Lebowitz (§2) registra o mesmo em simulações com aritmética inteira: "when its velocities are reversed the system retraces its steps until it comes back to the initial state".

**Recorrência na rede (C3c).** Com M = [[1, 1], [1, 0]] (matriz de Fibonacci), o gato é A = M². A ordem de M módulo q é o período de Pisano π(q), e a ordem de A é π(q)/mdc(2, π(q)), isto é, π(q)/2 para q > 2. Essa derivação é feita aqui. O que foi conferido numericamente:
- a função de Pisano reproduz os 12 valores da tabela da Wikipedia;
- o período calculado pela matriz é igual a π(q)/2 para todo q de 3 a 400 (para q = 2, os dois valem 3);
- o período nunca passa de 3q, a cota de Dyson e Falk (1992) citada pela Wikipedia, para q de 2 a 400.

Na rede 1000 × 1000, com os 10⁴ pontos de Q, o período é 750. A entropia grossa sobe de ln 4 a 5,99 e volta exatamente a ln 4 no passo 750. Há quedas parciais nos passos 150, 300, 450 e 600, onde a entropia desce a 3,00, e no passo 375, onde desce a 4,23; nesse passo, A^375 ≡ 749·I (mod 1000). Nos passos 746 a 749, a entropia desce aos poucos (4,84; 3,88; 2,96; 2,19) antes da volta (figura 3, direita).

### 4.4 Urna de Ehrenfest (C4)

**O modelo** (Ehrenfest e Ehrenfest 1907, na descrição de Gottwald e Oliver, §8): N bolas numeradas em duas urnas; a cada passo, sorteia-se um número e a bola correspondente muda de urna. O estado é X, o número de bolas na urna A. A cadeia tem distribuição estacionária binomial, π(k) = C(N, k)/2^N, e é reversível (balanço detalhado). Bellman e Harris (1951, §1) atribuem a Kac (1947) a distribuição de X(n) e "the mean and variance" dos tempos de recorrência.

**Tempos de recorrência (C4a).** O tempo médio de retorno a k é 1/π(k) = 2^N/C(N, k).
- **Caminho 2.** As equações de primeiro passo de uma cadeia de nascimento e morte foram resolvidas em frações racionais exatas. Elas coincidem com 2^N/C(N, k) para N = 10, 20 e 100 e todo k.
- **Simulação**, N = 10: retorno a k = 0 em 1 022,8 ± 8,2 passos (exato: 1 024); a k = 5, em 4,065 ± 0,026 (exato: 4,063).
- **N = 100, um passo por segundo.** O retorno ao meio a meio leva 12,56 s, que a Wikipedia arredonda para "13 seconds". O retorno a "todas numa urna" leva 2¹⁰⁰ = 1,27 × 10³⁰ s = 4,0 × 10²² anos, o "4⋅10^22 years" da página. A mesma página, na extração lida, diz que o tempo esperado de volta ao estado inicial "is 2N"; provavelmente é 2^N com o expoente perdido na extração, porque só 2^N dá os 4 × 10²² anos.

**Relaxação da média (C4b).** De E[X_{t+1} | X_t] = X_t(1 − 2/N) + 1 sai E[X_t] − N/2 = (X₀ − N/2)(1 − 2/N)^t. A potência da matriz de transição confere a 2,6 × 10⁻¹⁵ relativo (N = 50, X₀ = 0, t ≤ 200).

**Flutuações simétricas (C4c).** N = 50, X₀ = 15 (a entropia ln C(50, k) vale 28,44 em k = 15 e 32,47 em k = 25):
- **Exato.** Balanço detalhado com resíduo máximo 6,9 × 10⁻¹⁸. O núcleo invertido P*_ij = π_j P_ji/π_i, calculado sem supor que seja igual a P, dá E[X₋ₛ | X₀ = 15] = E[Xₛ | X₀ = 15] a 1,1 × 10⁻¹⁴, para s até 60.
- **Simulação.** 20 000 cadeias estacionárias de 600 passos, com 19 095 visitas a X = 15 na janela usada. Erro padrão agrupado por cadeia. Os desvios máximos são 1,26 erro padrão para o futuro e 1,12 para o passado (figura 4, centro).

Num processo estacionário reversível, um estado raro é, em média, o fundo de uma flutuação: a entropia é maior antes e depois.

### 4.5 Retrodição com e sem condição no passado (C5)

Mesma urna, N = 50. O "presente" é X₂₃ = 15.

| | Sem condição no passado (a) | Com X₀ = 0 (b) |
|---|---|---|
| Média no passo 0 | 21,09 | 0 (condição) |
| Forma da curva passada | volta para o equilíbrio (25) | vai de 0 a 15 |
| Média 10 passos depois do presente | 18,35 | 18,35 |
| Média 30 passos depois do presente | 22,06 | 22,06 |

- **Exato** (forward-backward com potências da matriz). A diferença entre as previsões futuras de (a) e (b) é 1,4 × 10⁻¹⁴: pela propriedade de Markov, dado o presente, a condição no passado não muda o futuro.
- **Sorteio.** (a) usa as cadeias estacionárias do C4c; desvio máximo de 1,26 erro padrão. (b) usa 200 000 cadeias que começam em 0, das quais 59 282 têm X₂₃ = 15; desvio máximo de 2,25 erros padrão. A igualdade das previsões futuras, no sorteio, fica a 1,19 erro padrão.
- **Em (a),** P(X₀ = 0 | X₂₃ = 15) = 1,3 × 10⁻¹³.

**Leitura desta análise.** No modelo, a medida estacionária mais as leis reversíveis predizem o futuro corretamente e retrodizem um passado de entropia maior (curva azul da figura 4, direita). A condição no passado muda a retrodição e não muda a predição. É a estrutura descrita no verbete da SEP (§3 e §3.1) e por Goldstein (§3) para o argumento de Feynman. O modelo é de brinquedo: não tem registros, gravidade nem cosmologia.

**Mudança depois da primeira execução.** O critério foi escrito com T = 22. Como a urna muda uma bola por passo, de X₀ = 0 só se chega a valores pares em 22 passos, e o caso (b) era impossível. Na primeira execução, 3 critérios falharam por isso. T passou a 23; o critério não mudou. Foi erro de montagem, não resultado.

### 4.6 Teorema de flutuação (C6)

**Montagem.** Uma partícula num anel de 10 sítios salta para a frente com taxa k₊ = 2 e para trás com k₋ = 1. O estado estacionário é uniforme, então a parte do sistema em Δs_tot é zero, e Δs_tot é a entropia do meio, n ln 2, com n o número líquido de saltos (Seifert, eqs. 122–124). O número líquido de saltos tem distribuição de Skellam, calculada exatamente pela convolução de duas Poissons. O segundo caminho é o algoritmo de Gillespie, com tempos de espera exponenciais e direção sorteada a cada salto, em 10⁶ trajetórias por duração.

| Duração τ | ⟨Δs⟩ (k_B) | P(Δs < 0) exato | P(Δs < 0) Gillespie | max \|P(n)/P(−n)/2ⁿ − 1\| exato | max z das razões (Gillespie) | ⟨e^(−Δs)⟩ Gillespie |
|---|---|---|---|---|---|---|
| 0,5 | 0,347 | 0,1807 | 0,1803 | 1,1 × 10⁻¹⁵ | 0,96 | 0,9997 ± 0,0010 |
| 2 | 1,386 | 0,1481 | 0,1476 | 3,3 × 10⁻¹⁶ | 1,16 | 1,0035 ± 0,0041 |
| 8 | 5,545 | 0,0390 | 0,0391 | 4,4 × 10⁻¹⁶ | 1,46 | 1,004 ± 0,081 |

A relação integral vale a 3 × 10⁻¹⁵ na conta exata. Na simulação, o teste é fraco em τ = 8, onde o erro padrão é 0,08: a média de e^(−Δs) é dominada por trajetórias raras. A fração com Δs < 0 não é monotônica: cresce para durações curtas, porque a maioria das trajetórias ainda não saltou e tem Δs = 0, atinge o máximo 0,187 em τ ≈ 0,73 e depois cai (figura 5, direita).

## 5. O que é resultado físico e o que é interpretação

Classificação nos dois eixos da consolidação (seção 1).

| # | Afirmação | Estatuto | Compreensão | Onde |
|---|---|---|---|---|
| 1 | As leis da mecânica clássica são invertíveis no tempo, e a evolução hamiltoniana conserva o volume de fase | Estabelecida (teorema; com a ressalva das interações fracas, não estudada) | Conceitual | 2.1 |
| 2 | A entropia fina de Gibbs é constante sob evolução hamiltoniana | Estabelecida (teorema) | Técnica (nos mapas) | 2.2, 4.3 |
| 3 | A entropia de Boltzmann mede o tamanho do macroestado, pode aumentar e coincide com a de Clausius no equilíbrio | Estabelecida | Técnica (gás ideal, rede) | 2.2, 4.1 |
| 4 | O macroestado de equilíbrio ocupa quase todo o espaço acessível | Demonstrada sob pressupostos (gás diluído; "not a general truism", Lavis) | Técnica (no modelo) | 2.2, 4.1 |
| 5 | A segunda lei é estatística: o aumento é esmagadoramente provável, não certo; diminuições foram medidas em sistemas pequenos | Estabelecida (teoria e experimentos) | Técnica (no modelo) | 2.3, 2.6, 4.6 |
| 6 | Os teoremas de flutuação valem exatamente para dinâmicas estocásticas | Demonstrada sob pressupostos (a dinâmica estocástica já contém a irreversibilidade; não é prova fundamental da segunda lei, segundo Seifert) | Técnica | 2.6, 4.6 |
| 7 | Sistemas limitados recorrem; para sistemas macroscópicos, os tempos são astronômicos | Estabelecida (Poincaré; estimativas) | Técnica (modelos) | 2.3, 4.2–4.4 |
| 8 | Quase todo microestado de um macroestado de baixa entropia evolui para entropia maior | Demonstrada sob pressupostos (modelos; Lanford por tempo curto; esferas duras por tempo longo em preprint) | Conceitual | 2.3, 4.2 |
| 9 | Mistura leva a entropia grossa de Gibbs ao máximo; ergodicidade não é necessária nem suficiente | Estabelecida (matemática); a relevância para sistemas reais é contestada | Técnica (mapas) | 2.4, 4.3 |
| 10 | A escolha da granulação grossa é objetiva | Questão em aberto (justificação contestada) | Parcial | 2.2, 2.4 |
| 11 | Com leis reversíveis e medida uniforme sobre o presente, a retrodição aponta para entropia maior no passado | Estabelecida (consequência da simetria e do postulado) | Técnica (modelo) | 2.5, 4.4, 4.5 |
| 12 | A explicação padrão da direção termodinâmica acrescenta uma condição de baixa entropia no passado | Estabelecida (como explicação padrão) | Conceitual | 2.5, 4.5 |
| 13 | A Hipótese do Passado é uma lei, um fato contingente ou algo que pede explicação | Questão em aberto (Albert, Callender, Price, Chen–Goldstein–Loewer; Earman a considera nem bem definida) | Conceitual | 2.5 |
| 14 | A baixa entropia inicial veio de uma flutuação de um universo em equilíbrio | Hipótese; considerada insatisfatória nas fontes lidas (Feynman, Goldstein) | Conceitual | 2.5, 4.5 |
| 15 | Todas as direções do tempo se reduzem à termodinâmica | Questão em aberto ("premature", SEP §3.2) | Não estudada | 2.5 |
| 16 | A baixa entropia inicial tem origem dinâmica | Questão em aberto (Wald argumenta que não é plausível; só o resumo lido) | Não estudada | 2.5 |
| 17 | A equação de Boltzmann deriva-se da mecânica de esferas duras por tempos longos | Demonstrada sob pressupostos (preprints de 2024 e 2025, só resumos lidos, publicação não conferida) | Não estudada | 2.3 |

## 6. Efeito sobre documentos anteriores

- **onde_estamos_linguagem_simples.md, seção 3.6.** Diz que "as leis básicas da física funcionam quase igual para frente e para trás" e que a diferença entre passado e futuro "é atribuída ao fato de o universo ter começado num estado de altíssima ordem", explicação "dominante, mas ainda é debatida". Isso confere com as seções 2.1, 2.5 e 5 (itens 1, 12 e 13). Acrescentou-se um parágrafo curto com o que este estudo mostrou: o aumento é estatístico, e a condição no começo é necessária sobretudo para entender o passado, não para prever o futuro.
- **onde_estamos_linguagem_simples.md, seção 4.** Acrescentou-se ao "Estabelecido" o caráter estatístico da segunda lei (item 5), e ao "Em aberto" a redução das outras direções do tempo ao começo ordenado (item 15).
- **onde_estamos_linguagem_simples.md, seção 5.** Dizia que a "ponta em branco" é a origem da "direção do tempo". O que a física estatística estabelece é mais restrito: na explicação padrão, a condição de baixa entropia, junto com as leis, a contagem de estados e a granulação, explica a direção **termodinâmica**; se todas as direções do tempo vêm dela continua em aberto (itens 12 e 15). A frase foi ajustada, com nota. Ela agora registra também que, nos modelos do Estudo 05, a memória segue a mesma ponta.
- **README.md, "O resultado, em resumo".** Tinha a mesma formulação ("de onde vem a direção do tempo") e foi ajustado do mesmo modo, sem nota, por ser página de apresentação.
- **consolidacao_estudos_01_a_09.md, item 12.** Diz que o passado de baixa entropia é "ingrediente central da explicação estatística usual da direção do tempo termodinâmica, junto com dinâmica, medida e granulação", estabelecido como explicação padrão, sem derivar todas as setas, e que a origem do começo ordenado está em aberto. Confere com os itens 12, 13 e 15. Não foi alterado.
- **hipotese_consistencia_quantica_v0.4.md, seção 9 (Q6).** Diz que "a seta termodinâmica tem explicação padrão na Hipótese do Passado [40], cujo estatuto é debatido". Confere com os itens 12 e 13. O documento está congelado e não foi alterado.
- **Estudos 05 e 09.** O Estudo 05 trata a Hipótese do Passado como postulado, o que confere com o item 13. O Estudo 09 usou o mapa do gato como sistema misturador, citando Arnold e Avez por meio de Schulman; a seção 2.4 confere que o mapa é misturador (Wikipedia). Nenhum dos dois foi alterado.

## 7. Métodos numéricos e verificação

Código: calculos_fundamentos_02.py (Python 3.14, NumPy 2.5.5, Matplotlib 3.11.2), com sementes fixas. A execução leva cerca de 40 s, regenera as cinco figuras, imprime os números das tabelas e confere os 50 critérios.

| Seção | Caminho 1 | Caminho 2 | Concordância |
|---|---|---|---|
| 4.1 | Produto exato da razão binomial (soma de logaritmos) | N ln 2; integral de Clausius por Simpson | 7 × 10⁻¹¹; 3 × 10⁻¹⁶ |
| 4.1 | Soma binomial exata (log) | Aproximação normal; cota de Hoeffding | \|Δlog₁₀\| ≤ 0,006; exata abaixo da cota |
| 4.2 | Simulação passo a passo (conjunto e anel grande) | Eqs. (17), (19), (26); paridade dos marcadores (eq. 11) | max \|z\| 2,57; inteiros iguais |
| 4.3 | Pontos empurrados para a frente | Pontos puxados para trás, célula por célula; área por sorteio uniforme | ≤ 0,03 nat; ≤ 3,9 erros padrão |
| 4.3 | Inclinação ajustada do erro de retorno | λ do autovalor | 0,9623 × 0,9624 |
| 4.3 | Ordem da matriz módulo q | Período de Pisano / 2; cota 3q | iguais (q = 3 a 400) |
| 4.4 | 2^N/C(N, k) | Equações de primeiro passo em frações; simulação | iguais; ≤ 0,15 erro padrão |
| 4.4 | Fórmula da relaxação | Potência da matriz | 2,6 × 10⁻¹⁵ |
| 4.4 | Núcleo invertido exato | Simulação estacionária | ≤ 1,26 erro padrão |
| 4.5 | Forward-backward exato | Trajetórias sorteadas e filtradas | ≤ 2,25 erros padrão |
| 4.6 | Skellam exato | Gillespie | ≤ 1,46 erro padrão |

**Mudanças depois da primeira execução.**
1. **C3b.** Sem perturbação, a ida e volta em ponto flutuante foi quase exata: a distância mediana ficou em 4 × 10⁻¹⁶ para todo t até 45, e o ajuste não tinha pontos. Só a média do erro crescia, puxada por uma minoria de pontos. A explicação provável, não demonstrada aqui, é que, para a maioria dos pontos, o mapa em ponto flutuante age como uma permutação exata de uma rede binária, porque as operações 2x + y e x − y perdem poucos bits. O cálculo passou a aplicar uma perturbação de 10⁻¹² no instante da reversão, que é a situação fisicamente relevante (uma inversão imperfeita). O critério foi mantido, e a perturbação é declarada na figura.
2. **C5.** O presente passou de T = 22 para T = 23, pela paridade (seção 4.5). Três critérios falharam na primeira execução por esse erro de montagem e passaram depois da correção, sem mudança de critério.
3. **C2a, conferência posterior sem critério.** As cinco razões de variância ficaram todas abaixo de 1. Uma conferência com 12 outras sementes foi acrescentada ao script (seção 4.2).
4. **Figuras.** Rótulos e legendas foram reposicionados depois da primeira execução, sem mudança numérica; a saída numérica das execuções foi conferida como idêntica.

## 8. Limitações

- **Modelos de brinquedo.** Anel de Kac, urna de Ehrenfest, mapas do toro e salto num anel ilustram mecanismos; nenhum é um gás. A urna e a partícula no anel são estocásticas: a irreversibilidade está posta na dinâmica, como Seifert adverte para os teoremas de flutuação. O cisalhamento é um modelo integrável genérico (forma ângulo-ação), não um pêndulo calculado.
- **Fontes lidas em parte.**
  - Lebowitz (1999): introdução e seção 2.
  - Goldstein (2001): seções 1 a 3 e o início da 4.
  - Gottwald e Oliver (2009): seções 1 a 5, 7 e 8.
  - Seifert (2012): seções 1 (parte), 3.3 e 6.1 a 6.3.2.
  - Verbete da SEP sobre assimetria termodinâmica: até a seção 3.9; o autor e as seções 4.1 e 4.2 não foram vistos.
  - Verbete da hierarquia ergódica: seções 1 a 5; os autores não foram vistos na página lida.
  - Verbete de Uffink: resumo, seção 1 e início da seção 2.
  - Frigg e Werndl: na íntegra, por ferramenta que devolve citações curtas.
- **Resumos apenas.** Deng, Hani e Ma (2024, 2025), Earman (2006), Wald (2005), Wang et al. (2002), Collin et al. (2005) e o comentário de Nieuwenhuizen e Allahverdyan.
- **Citados por meio de outros, não lidos.** Boltzmann, Loschmidt, Zermelo, Poincaré, Gibbs, Maxwell, Kac (1947, 1956), os Ehrenfest (1907), Lanford (1975), Albert (2000), Price, Callender (2004), Penrose, Feynman e Dyson e Falk (1992).
- **Wikipedia.** Os números do modelo de Ehrenfest, as propriedades da rotação irracional e do gato e a tabela de Pisano vieram da Wikipedia, que é fonte terciária. A fórmula de Kac está apoiada também em Bellman e Harris.
- **A fórmula de Clausius** para a expansão do gás ideal é de livro-texto; a fonte aberta tentada não carregou.
- **Física estatística clássica.** A versão quântica (estados puros, termalização, decoerência) fica fora; a decoerência está prevista para o Fundamentos 03 (informação quântica).
- **Mesma autoria e sem revisão.** Os dois caminhos de cada cálculo foram feitos pelo mesmo agente, um modelo de linguagem; a concordância pega erro de programação, mas não erro de montagem comum aos dois. Dois erros de montagem apareceram na primeira execução (seção 7). Nenhum físico revisou.

## 9. Conclusões

- A física estatística clássica estabelece:
  - leis microscópicas reversíveis que conservam o volume de fase, e por isso uma entropia fina de Gibbs constante;
  - uma entropia de Boltzmann que mede o tamanho do macroestado, pode crescer e coincide com a de Clausius no equilíbrio;
  - o caráter estatístico do crescimento: esmagadoramente provável para quase todos os microestados de um macroestado de baixa entropia, com exceções que foram medidas em sistemas pequenos;
  - recorrências com tempos astronômicos.
- Granulação e mistura explicam como a entropia grossa cresce sob uma dinâmica reversível: a informação fina não se perde, apenas passa a escalas abaixo da grade. Voltar exige controle do microestado com precisão que cresce exponencialmente com o tempo em sistemas caóticos.
- As leis e a medida, sozinhas, não dão a direção: retrodizem um passado de entropia maior. A explicação padrão acrescenta uma condição de baixa entropia no passado. O estatuto dessa condição (lei, fato, algo que pede explicação, ou nem bem definida) e a redução de todas as setas a ela continuam em aberto.
- Os teoremas de flutuação dão a forma exata do caráter estatístico em dinâmicas estocásticas e foram confirmados experimentalmente. Não provam a segunda lei a partir de leis reversíveis.
- Os cálculos reproduzem os números e fórmulas publicados, com uma diferença registrada: o "of order 10^{10^{20}}" de Lebowitz para 1 mol, que a conta dá como 10^{10^{23,3}}.
- Dois documentos do projeto foram ajustados: onde_estamos (seção 5) e o README atribuíam à "ponta em branco" a origem da direção do tempo, sem dizer que se trata da direção termodinâmica na explicação padrão.

## 10. Referências

Conferidas em 3/12/2026. Indica-se o que foi lido de cada uma.

- [1] GOTTWALD, G. A.; OLIVER, M. Boltzmann's Dilemma: An Introduction to Statistical Mechanics via the Kac Ring. SIAM Review, 51(3), 613–635, 2009. https://doi.org/10.1137/070705799 — cópia dos autores: https://mids.ku.de/oliver/publications/SIR000613.pdf (lidas as seções 1 a 5, 7 e 8, por extração de texto do PDF)
- [2] BELLMAN, R.; HARRIS, T. E. Recurrence times for the Ehrenfest model. Pacific Journal of Mathematics, 1(2), 179–193, 1951. https://msp.org/pjm/1951/1-2/pjm-v1-n2-p03-s.pdf (seção 1 lida)
- [3] LEBOWITZ, J. L. Statistical mechanics: a selective review of two central issues. Reviews of Modern Physics, 71, S346–S357, 1999. https://doi.org/10.1103/RevModPhys.71.S346 — arXiv:math-ph/0010018 (introdução e seção 2 lidas; páginas da revista conforme o registro do arXiv, só a primeira conferida)
- [4] GOLDSTEIN, S. Boltzmann's approach to statistical mechanics. arXiv:cond-mat/0105242, 2001 (seções 1 a 3 e início da 4 lidas; os dados do volume em que foi publicado não foram conferidos)
- [5] FRIGG, R.; WERNDL, C. Philosophy of Statistical Mechanics. Stanford Encyclopedia of Philosophy, primeira publicação em 10/1/2023. https://plato.stanford.edu/entries/statphys-statmech/ (lido na íntegra, por ferramenta que devolve citações curtas; data da revisão atual não vista)
- [6] The Ergodic Hierarchy. Stanford Encyclopedia of Philosophy, revisão de 8/10/2025. https://plato.stanford.edu/entries/ergodic-hierarchy/ (seções 1 a 5 lidas; autores não vistos na página lida)
- [7] Thermodynamic Asymmetry in Time. Stanford Encyclopedia of Philosophy, revisão de 12/6/2026. https://plato.stanford.edu/entries/time-thermo/ (introdução e seções 1 a 3.9 lidas; autor não visto na página lida; seções 4.1 e 4.2 não lidas)
- [8] UFFINK, J. Boltzmann's Work in Statistical Physics. Stanford Encyclopedia of Philosophy, revisão de 10/10/2024. https://plato.stanford.edu/entries/statphys-Boltzmann/ (resumo, seção 1 e início da seção 2 lidos; autoria pela linha de copyright, conferida só em resumo da ferramenta)
- [9] SEIFERT, U. Stochastic thermodynamics, fluctuation theorems, and molecular machines. Reports on Progress in Physics, 75, 126001, 2012. arXiv:1205.4176 (lidas: seção 1 em parte, 3.3 e 6.1 a 6.3.2)
- [10] WANG, G. M.; SEVICK, E. M.; MITTAG, E.; SEARLES, D. J.; EVANS, D. J. Experimental demonstration of violations of the second law of thermodynamics for small systems and short time scales. Physical Review Letters, 89, 050601, 2002. Resumo em https://researchportalplus.anu.edu.au/en/publications/experimental-demonstration-of-violations-of-the-second-law-of-the/ (só o resumo)
- [11] NIEUWENHUIZEN, T. M.; ALLAHVERDYAN, A. E. Comment on "Experimental violations of the second law of thermodynamics for small systems and short timescales". arXiv:cond-mat/0207587, 2002 (só o resumo)
- [12] COLLIN, D.; RITORT, F.; JARZYNSKI, C.; SMITH, S. B.; TINOCO, I.; BUSTAMANTE, C. Verification of the Crooks fluctuation theorem and recovery of RNA folding free energies. Nature, 437, 231–234, 2005. https://doi.org/10.1038/nature04061 — arXiv:cond-mat/0512266 (só o resumo)
- [13] DENG, Y.; HANI, Z.; MA, X. Long time derivation of the Boltzmann equation from hard sphere dynamics. arXiv:2408.07818v3, 2024–2025 (só o resumo; sem publicação em revista indicada no arXiv)
- [14] DENG, Y.; HANI, Z.; MA, X. Hilbert's sixth problem: derivation of fluid equations via Boltzmann's kinetic theory. arXiv:2503.01800, 2025 (só o resumo)
- [15] EARMAN, J. The "Past Hypothesis": Not even false. Studies in History and Philosophy of Modern Physics, 37(3), 399–430, 2006. https://doi.org/10.1016/j.shpsb.2006.03.002 (só o resumo, numa cópia de terceiros: https://colab.ws/articles/10.1016/j.shpsb.2006.03.002)
- [16] WALD, R. M. The arrow of time and the initial conditions of the universe. arXiv:gr-qc/0507094, 2005 (só o resumo)
- [17] Wikipedia: "Ehrenfest model" (edição de 17/8/2026), "Arnold's cat map" (20/11/2026), "Irrational rotation" (12/8/2026), "Pisano period". https://en.wikipedia.org/wiki/Ehrenfest_model ; https://en.wikipedia.org/wiki/Arnold%27s_cat_map ; https://en.wikipedia.org/wiki/Irrational_rotation ; https://en.wikipedia.org/wiki/Pisano_period (lidas; fonte terciária)
- Citados por meio de [1]: EHRENFEST, P.; EHRENFEST, T. Über zwei bekannte Einwände gegen das Boltzmannsche H-Theorem. Physikalische Zeitschrift, 8, 311–314, 1907. KAC, M. Some remarks on the use of probability in classical statistical mechanics. Académie Royale de Belgique, Bulletin de la Classe des Sciences (5), 42, 356–361, 1956. Não lidos.
- Citado por meio de [2]: KAC, M. Random walk and the theory of Brownian motion. American Mathematical Monthly, 54, 369–391, 1947. Não lido.
- Citados por meio de [5] a [7]: LOSCHMIDT (1876); ZERMELO (1896); POINCARÉ (1890); ALBERT, D. Z. Time and Chance. Harvard University Press, 2000; ALBERT (2015); PRICE (1996, 2004); CALLENDER (1998, 2004a, 2004b); CHEN (no prelo); LOEWER (2001); FRIGG (2009, 2011); UFFINK (2007); BLATT (1959); RIDDERBOS e REDHEAD (1998); HAHN (1950); LANFORD, O. E. (1975); LAVIS (2008); SIMÁNYI (2010). Não lidos; os dados bibliográficos completos não foram conferidos.
- Citado por meio de [4]: PENROSE, R. The Emperor's New Mind, 1989. Não lido.
- Citados por meio de [3] e [4]: MAXWELL; GIBBS; BOLTZMANN (respostas a Zermelo, 1896–1897); FEYNMAN, R. The Character of Physical Law (Goldstein cita a edição do MIT Press de 1967). Não lidos.
- Citado por meio de [17]: DYSON, F. J.; FALK, H. Period of a discrete cat mapping. American Mathematical Monthly, 99(7), 603–614, 1992. https://doi.org/10.2307/2324989. Não lido.
- Documentos do projeto: consolidacao_estudos_01_a_09.md (seções 4 e 8), treplica_chatgpt_consolidacao_01_a_09.md (seção 6), onde_estamos_linguagem_simples.md (seções 3.6, 4 e 5), hipotese_consistencia_quantica_v0.4.md (seção 9), estudo_05 e estudo_09.
