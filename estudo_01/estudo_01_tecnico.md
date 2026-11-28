# Estudo 01 — Indeterminação temporal em mecânica quântica: interferência em janelas temporais e distribuições de tempo de chegada

**Versão técnica.** A versão em linguagem simples está em estudo_01_incerteza_no_tempo.md.

27 de novembro de 2026 | Documento de estudo, não revisado por pares. Redigido por Claude (Anthropic) dentro do projeto *tempo quântico*; cálculos e conferência bibliográfica descritos nas seções 5 e 8.

## Resumo

Examina-se em que sentido um sistema quântico apresenta indeterminação temporal análoga à indeterminação de posição. Distinguem-se três noções: o tempo como parâmetro externo da equação de Schrödinger, o instante de ocorrência de um evento e a leitura de um relógio físico. Dois modelos mínimos são calculados numericamente e conferidos por métodos independentes. (i) Uma amplitude modulada por duas janelas temporais gaussianas produz franjas espectrais de período Δω = 2π/T, que desaparecem quando as janelas são distinguíveis. É a estrutura observada em experimentos com átomos de césio [4], fotoelétrons [5] e luz clássica [6]. (ii) Para um pacote gaussiano livre, a distribuição de tempo de chegada definida pelo fluxo de probabilidade tem largura bem descrita, quando a dispersão de velocidades é pequena, por Δt² ≈ (σ/v)² + (ħL/(2mσv²))², com mínimo Δt_min = (ħL/(mv³))^{1/2} nessa família. A indeterminação temporal de eventos decorre, nesses modelos, da estrutura espacial e espectral do estado, sem um grau de liberdade temporal independente. Conclui-se que a pergunta "uma partícula tem posição incerta no tempo?" é mal posta na mecânica quântica usual. A formulação adequada, seguindo Hilgevoord [7], compara a posição de uma partícula com a leitura de um relógio, não com a coordenada temporal.

## 1. Questão e escopo

**Questão.** Se a posição de uma partícula é descrita por uma distribuição |ψ(x,t)|², existe uma distribuição análoga para "a posição da partícula no tempo"?

**Escopo.** Mecânica quântica não relativística de uma partícula, ħ = m = 1 nos cálculos. Não se tratam formulações em que o próprio tempo é quantizado (Page–Wootters, estados de história), reservadas ao Estudo 03.

## 2. Fundamentos

### 2.1 O tempo como parâmetro

Na mecânica quântica usual, t parametriza a evolução, iħ∂_tψ = Hψ, e a normalização vale em cada instante: ∫|ψ(x,t)|²dx = 1 para todo t. Não há normalização análoga sobre t: ∫|ψ(x,t)|²dt não é, em geral, uma distribuição de probabilidade de nada. A assimetria é estrutural.

O argumento de Pauli [1] estabelece que, sob a relação de Weyl ou a covariância e^{iHs/ħ}Te^{−iHs/ħ} = T + s, não existe operador autoadjunto T conjugado a um Hamiltoniano limitado inferiormente. Construções sob hipóteses mais fracas existem [2], e observáveis temporais podem ser representadas por medidas com valores em operadores positivos (POVMs) [3].

### 2.2 Coordenada versus variável dinâmica

Hilgevoord [7] argumenta que a assimetria aparente entre posição e tempo resulta de uma comparação mal feita. Ele separa:

| | Coordenada do espaço-tempo | Variável dinâmica de um sistema |
|---|---|---|
| Espaço | x (rótulo de pontos) | q, posição de uma partícula (operador) |
| Tempo | t (rótulo de instantes) | leitura de um relógio físico |

Nem x nem t são operadores na mecânica quântica usual. A comparação correta é entre q e a variável de um relógio, que é uma variável dinâmica e pode, em princípio, ser representada por um operador ou por uma POVM. Hilgevoord cita a visão contrária para rejeitá-la ("Time is often said to play an essentially different role from position… It is argued that the problem is only apparent"). Apenas o resumo de [7] foi lido; a posição não é consensual.

### 2.3 Relações tempo–energia

Busch [8] observa que "there is no unique universal relation that could stand on equal footing with the position-momentum uncertainty relation". Distinguem-se, entre outras, três famílias:

1. **Tempo externo:** a duração de uma preparação ou interação limita a largura espectral do estado produzido. É o caso das janelas temporais da seção 3.
2. **Tempo intrínseco** (Mandelstam–Tamm): para um observável A, τ_A = ΔA/|d⟨A⟩/dt| satisfaz ΔE·τ_A ≥ ħ/2.
3. **Tempo observável:** distribuições de instantes de eventos, como o tempo de chegada (seção 4).

Nenhuma delas atribui ao sistema uma "posição temporal".

## 3. Interferência em janelas temporais

### 3.1 Modelo

Seja uma amplitude modulada por duas janelas temporais gaussianas de largura τ separadas por T:

a(t) = g(t + T/2) + g(t − T/2),  g(t) = exp(−t²/2τ²).

A portadora foi omitida (banda base). O espectro medido é |ã(ω)|², com ã(ω) = ∫a(t)e^{−iωt}dt:

|ã(ω)|² = 2πτ² e^{−ω²τ²} · 4cos²(ωT/2).

A envoltória gaussiana tem largura ~1/τ, fixada pela duração de cada janela (relação de tempo externo). As franjas têm período

Δω = 2π/T,  ou seja, ΔE = h/T,

fixado apenas pela separação das janelas.

### 3.2 Distinguibilidade

Se as janelas são marcadas por estados ortogonais de um registro (informação de caminho), o espectro é a soma incoerente |g̃(ω)|²·2, sem franjas. Com sobreposição parcial γ = ⟨r₁|r₂⟩ dos estados do registro, o termo de interferência é multiplicado por |γ| e a visibilidade das franjas vale |γ|. Esta generalização é padrão e não foi calculada aqui.

### 3.3 Resultado numérico

Ver fig1_fenda_dupla_no_tempo.png (τ = 1, T = 10).

| Grandeza | Valor numérico | Previsão |
|---|---|---|
| Erro relativo máximo, FFT × expressão analítica | 5,7 × 10⁻¹⁶ | 0 |
| Período das franjas (distância entre mínimos) | 0,6283 | 2π/T = 0,6283 |
| Razão mínimo/máximo, caso coerente | 4 × 10⁻³⁶ | 0 (visibilidade 1) |
| Caso distinguível | igual à soma das intensidades | sem franjas |

### 3.4 Evidência experimental

Abstracts verificados em bases bibliográficas (seção 8); textos completos não lidos, exceto o preprint de [6].

| Ref. | Sistema | Janelas temporais | Observável com franjas | Observação |
|---|---|---|---|---|
| [4] Szriftgiser et al. 1996 | Feixe lento de átomos de Cs | Espelho atômico de onda evanescente, pulsado | Distribuição de energia | Interferômetro tipo Young com trajetórias que refletem em dois instantes |
| [5] Lindner et al. 2005 | Fotoelétrons | Uma ou duas janelas de fotoionização de duração attossegundo, abertas por pulsos de poucos ciclos com fase estabilizada | Espectro de energia resolvido em ângulo | Visibilidade depende da informação de caminho; janelas de ~500 as |
| [6] Tirole et al. 2023 | Luz de laser (clássica) | Refletividade de filme de ITO de 40 nm comutada duas vezes por pulsos de 225 fs | Espectro de frequência da sonda | Efeito ondulatório clássico, não de fóton único |

A previsão teórica precursora é a "difração no tempo" de Moshinsky [9]: o abrir súbito de um obturador gera transientes na corrente com a forma matemática da difração de Fresnel por uma borda, característica da equação de Schrödinger e ausente na equação de onda ordinária.

### 3.5 Limitações do modelo

- O modelo é escalar e cinemático. Não representa a dinâmica de fotoionização de [5] nem a física de materiais de [6].
- Janelas de amplitude puras. Em [5] e [6] há também modulação de fase e assimetria das janelas, que alteram a envoltória (em [6], a decaída lenta da refletividade).
- A interferência ocorre entre alternativas de *quando* uma transição ocorreu, para um sistema cujo estado evolui no parâmetro t. Não envolve superposição de "posições temporais" de uma partícula no sentido da questão da seção 1.

## 4. Distribuição de tempo de chegada

### 4.1 Modelo

Pacote gaussiano livre, ħ = m = 1:

ψ(x,0) = (2πσ²)^{−1/4} exp(−x²/4σ² + ivx),

ψ(x,t) = (2πσ²)^{−1/4} z^{−1/2} exp[−(x − vt)²/(4σ²z) + ivx − iv²t/2],  z = 1 + it/(2σ²).

Detector em x = L. Parâmetros: v = 5, L = 100 (tempo clássico L/v = 20).

### 4.2 Definição adotada

Π(t) = J(L,t) = Im[ψ*∂_xψ](L,t).

O fluxo é uma densidade de tempo de chegada válida quando J(L,t) ≥ 0 e o estado tem componentes de momento negativo desprezíveis. Em geral o fluxo pode ser negativo (*backflow*) e não é a única proposta: há a distribuição de Kijowski e outras [10, 11]. Para os estados usados aqui, as componentes de momento negativo têm peso ≤ 1,4 × 10⁻³ e as definições usuais coincidem em boa aproximação. Isso não foi calculado.

### 4.3 Resultados

Ver fig2_tempo_de_chegada.png (três primeiras linhas da tabela, exceto σ_ótimo).

| σ | ∫Π dt (até t = 400) | ⟨t⟩ | Δt (desvio padrão) | Faixa de 80% | Estimativa (4.4) | Concordância entre métodos |
|---|---|---|---|---|---|---|
| 0,30 | 0,9978 | 23,55 | 15,82 | 14,0 – 34,7 | 6,67 | 6,6 × 10⁻⁸ |
| 2,20 | 1,0000 | 20,04 | 1,02 | 18,8 – 21,4 | 1,01 | 2,2 × 10⁻⁸ |
| 3,16 (ótimo) | 1,0000 | 20,02 | 0,90 | 18,9 – 21,2 | 0,89 | 2,1 × 10⁻⁸ |
| 12,0 | 1,0000 | 20,00 | 2,41 | 16,9 – 23,1 | 2,41 | 3,8 × 10⁻⁸ |

**Normalização para σ = 0,30.** O déficit 1 − 0,9978 = 0,0022 é explicado pelo espectro de momentos, gaussiano com σ_k = 1/(2σ) = 1,67: P(k < 0) = 0,00135 (nunca chega) e P(0 < k < L/400) = 0,00084 (chega depois do intervalo integrado). Soma 0,00219.

### 4.4 Estimativa semiclássica e largura ótima

Para σ_v/v ≪ 1, linearizando t = L/v' em torno de v e somando em quadratura a largura espacial inicial e a dispersão de velocidades σ_v = ħ/(2mσ):

Δt² ≈ (σ/v)² + (Lσ_v/v²)² = σ²/v² + ħ²L²/(4m²σ²v⁴).

O mínimo ocorre em σ²_ótimo = ħL/(2mv) e vale

Δt_min = (ħL/(mv³))^{1/2}.

Com os parâmetros usados, σ_ótimo = 3,16 e Δt_min = 0,89, contra 0,90 numérico. A estimativa falha para σ = 0,30 (6,67 contra 15,82), onde σ_v/v = 0,33 e a relação não linear t = L/v' produz uma cauda longa para velocidades pequenas.

**Leitura.** A indeterminação do instante de chegada é inteiramente determinada pelo estado espacial e espectral. Há dois regimes: dominado pela extensão espacial (σ grande) e dominado pela dispersão de velocidades (σ pequeno). Dentro da família gaussiana de velocidade média fixa, ela não pode ser anulada. O resultado não prova um limite inferior para estados arbitrários.

## 5. Métodos numéricos e verificação

Código: calculos_estudo_01.py (Python 3, NumPy 2.3, Matplotlib 3.11). Executar `python calculos_estudo_01.py` na pasta; as figuras são regeneradas e os números das tabelas impressos.

**Modelo 3.**
- Método: transformada de Fourier discreta em grade de 2¹⁶ pontos em [−200, 200).
- Conferência: comparação com a expressão analítica de 3.1; período das franjas medido pela distância média entre mínimos locais em |ω| < 4.

**Modelo 4, dois métodos independentes:**
1. **Analítico:** ψ(x,t) pela expressão fechada de 4.1; derivada espacial por diferença central (δx = 10⁻⁴).
2. **Espectral:** evolução livre exata no espaço de momentos sobre grade de 2¹⁶ pontos em [−1024, 1024) com L sobre a grade; derivada espectral.

Comparação em 20 instantes entre t ≈ 0 e t ≈ 57, normalizada pelo máximo de J: discrepância ≤ 7 × 10⁻⁸. Momentos de Π calculados com 20 000 pontos em (0, 400].

**Correção registrada.** Na primeira execução, o período das franjas foi medido por máximos locais, que a envoltória desloca (0,6074); a medida por mínimos dá o valor exato. A versão em linguagem simples afirmava que σ = 2,2 era a largura de chegada mais precisa; a seção 4.4 mostra que o ótimo é σ = 3,16 (Δt = 0,90 contra 1,02). As duas foram corrigidas.

## 6. Discussão

1. **A indeterminação temporal existe, mas como indeterminação de eventos.** Os dois modelos e os três experimentos mostram incerteza e interferência quanto a *quando* algo ocorre: uma transição dentro de uma janela, uma passagem pelo detector. Em ambos os casos ela é derivada do estado num instante e da dinâmica, não postulada.
2. **Não há "nuvem temporal" independente na teoria usual.** A distribuição de chegada depende da definição operacional (fluxo, Kijowski, modelos de detector) e não decorre de uma densidade |ψ|² sobre t.
3. **A analogia correta é com relógios.** Seguindo [7], a contraparte temporal da posição de uma partícula é a variável de um relógio. Relógios são sistemas quânticos e podem ter leitura indeterminada ou em superposição. É a porta de entrada para formulações relacionais (Page–Wootters), em que a evolução de um subsistema é condicionada à leitura de outro (Estudo 03).
4. **Implicações para a hipótese do projeto.** Nenhum dos resultados envolve influência do futuro sobre o passado. A interferência entre instantes alternativos é compatível com a dinâmica usual, ordenada no tempo.

## 7. Conclusões

- A interferência entre alternativas temporais é estabelecida teórica e experimentalmente. O período espectral h/T depende só da separação das janelas.
- A distribuição de tempo de chegada de um pacote livre tem largura determinada pela largura espacial e pela dispersão de velocidades. Na família gaussiana, Δt_min = (ħL/mv³)^{1/2}.
- A questão original deve ser reformulada: comparar posição de partícula com leitura de relógio, não com a coordenada t.

## 8. Referências

**Verificadas (existência e dados bibliográficos conferidos em Crossref, arXiv, OpenAlex ou página da editora, em 27/11/2026; lido apenas o resumo, salvo indicação):**

- [4] SZRIFTGISER, P.; GUÉRY-ODELIN, D.; ARNDT, M.; DALIBARD, J. Atomic wave diffraction and interference using temporal slits. Physical Review Letters, 77, 4–7, 1996. https://doi.org/10.1103/PhysRevLett.77.4
- [5] LINDNER, F. et al. Attosecond double-slit experiment. Physical Review Letters, 95, 040401, 2005. https://doi.org/10.1103/PhysRevLett.95.040401 — arXiv:quant-ph/0503165
- [6] TIROLE, R. et al. Double-slit time diffraction at optical frequencies. Nature Physics, 19, 999–1002, 2023. https://doi.org/10.1038/s41567-023-01993-w — arXiv:2206.04362 (preprint lido)
- [7] HILGEVOORD, J. Time in quantum mechanics. American Journal of Physics, 70, 301–306, 2002. https://doi.org/10.1119/1.1430697
- [8] BUSCH, P. The time-energy uncertainty relation. In: Time in Quantum Mechanics, Springer. https://arxiv.org/abs/quant-ph/0105049
- [9] MOSHINSKY, M. Diffraction in time. Physical Review, 88, 625–631, 1952. https://doi.org/10.1103/PhysRev.88.625
- [12] HILGEVOORD, J.; UFFINK, J. The Uncertainty Principle. Stanford Encyclopedia of Philosophy (rev. 2016). https://plato.stanford.edu/entries/qt-uncertainty/ (texto lido)
- [2] GALAPON, E. A. Pauli's theorem and quantum canonical pairs. Proceedings of the Royal Society A, 458, 451–472, 2002. https://doi.org/10.1098/rspa.2001.0874

**Citadas de memória, não conferidas:**

- [1] PAULI, W. Die allgemeinen Prinzipien der Wellenmechanik. Handbuch der Physik, 1933/1958.
- [3] BUSCH, P.; GRABOWSKI, M.; LAHTI, P. J. Operational Quantum Physics. Springer, 1995.
- [10] MUGA, J. G.; LEAVENS, C. R. Arrival time in quantum mechanics. Physics Reports, 338, 353, 2000.
- [11] KIJOWSKI, J. On the time operator in quantum mechanics and the Heisenberg uncertainty relation for energy and time. Reports on Mathematical Physics, 6, 361, 1974.
- MANDELSTAM, L.; TAMM, I. The uncertainty relation between energy and time in non-relativistic quantum mechanics. Journal of Physics (USSR), 9, 249, 1945.

## 9. Limitações deste estudo

- Cálculos feitos e conferidos pelo mesmo agente (um modelo de linguagem). Concordância entre métodos numéricos não exclui erro de modelagem comum aos dois.
- A literatura sobre tempo de chegada é extensa e não foi revisada; a escolha do fluxo como densidade é a mais simples, não a única.
- A seção 2.2 baseia-se no resumo de [7].
- Nenhum físico revisou este documento.
