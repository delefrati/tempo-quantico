# Estudo 09 — Orientação da influência sem escolher a fronteira: perturbações com duas fronteiras e influência causal quântica (H6)

**Versão técnica.** A versão em linguagem simples está em estudo_09_agir_sobre_o_passado.md.

1º de dezembro de 2026 | Documento de estudo, não revisado por pares. Redigido por Claude (Anthropic) dentro do projeto *tempo quântico*; cálculos descritos na seção 7.

## Resumo

O Estudo 08 deixou a proposição H6 na forma: a impossibilidade de agir sobre o lado registrado é redutível à condição de fronteira, ou exige uma restrição de consistência independente? Deixou também uma objeção. Nos modelos dos Estudos 06 e 08, intervir era substituir uma etapa da dinâmica mantendo fixo o vetor de fronteira, e com essa definição o lado da fronteira não muda por identidade. A orientação da influência entrava pela definição.

Fez-se a leitura dirigida combinada após o Estudo 08, com uma única pergunta: como Ismael (2023), Adlam (2023), Schulman (2000, 2005, 2021) e Cotler, Han, Qi e Yang (2019) definem "intervir", e se a definição pressupõe a direção. Zeh (2005) foi lido como crítica a Schulman. Duas das definições mantêm as duas fronteiras e não escolhem um lado: a perturbação com condições macroscópicas nos dois tempos, de Schulman, e a influência causal quântica (QCI) de Cotler et al. Ambas foram calculadas em modelos mínimos, cada resultado por dois métodos independentes.

Cinco resultados:

- **(i) Duas fronteiras macroscópicas.** Num gás de mapa do gato, com a perturbação perto do começo, a diferença macroscópica é de 0,428 depois e no máximo 0,0014 antes. Perto do fim, é de 0,495 antes e 0,001 depois. A orientação é obtida, e não posta, como propriedade estatística do conjunto de soluções; a ordenação dos passos é pressuposta.
- **(ii) Uma fronteira só.** O lado da fronteira não muda por identidade. Os resultados com duas fronteiras coincidem com os de uma fronteira só (a mais próxima), com diferença de até 0,0025.
- **(iii) O resto do lado errado.** O efeito no lado da fronteira próxima cai de 1,0 para 0,0013 quando a distância até a outra fronteira passa de 4 para 10 passos. Daí em diante fica no nível de ruído.
- **(iv) Nível fino.** As soluções microscópicas comuns às dinâmicas com e sem perturbação são 0,99% do total. No nível fino, os conjuntos de soluções diferem em 0,990 em todos os instantes, antes e depois, sem correspondência individual entre as soluções de um e de outro.
- **(v) Versão quântica.** Num circuito de 6 qubits, a QCI vai da fronteira pura para a maximamente misturada. Para o outro lado é nula a menos de 10⁻¹⁶. Com condições parciais nas duas fronteiras, a influência fina tem intensidade comparável nos dois sentidos. Com fronteira inicial pura e uma condição final de intensidade λ, a razão entre a influência para trás e a para frente cresce de 0 (λ = 0) para 0,84 (λ = 1).

O resto no lado errado é o mesmo efeito de condição final já calculado no Estudo 04, seção 3.4.

Conclusão. Nos modelos, a orientação da influência é determinada pelas fronteiras mesmo quando a definição de intervenção não escolhe a fronteira. Ela é exata quando a outra fronteira não impõe condição; essa condição é suficiente, não necessária. Quando a outra fronteira impõe condição, a orientação em geral deixa de ser exata e, no caso clássico, vale só para a descrição macroscópica; há exceções onde a condição não alcança a região da operação. Nos modelos, a alternativa de Adlam, uma assimetria exata e não estatística, só se separa das explicações por fronteira se houver condição na outra fronteira; isso não foi demonstrado em geral, porque as definições de intervenção diferem. H6 fica restringida e reformulada, sem resposta geral. O papel dos registros não foi modelado.

## 1. Objeto

**H6.** Na versão 0.4.1 do documento-base (seção 3.2): "investigar se a estrutura dos registros explica diferenças de influência causal além de medidas entrópicas escolhidas e como essa dependência se relaciona com as condições de contorno, a dinâmica e o acesso às intervenções". Na forma deixada pelo Estudo 08 (seção 11): "a impossibilidade de agir sobre o lado registrado é redutível à condição de fronteira ou exige uma restrição de consistência independente?"

**Objeção pendente.** O estado de história do Estudo 08 é |Ψ⟩ = N^{−1/2} Σ_k |k⟩ ⊗ V_k ⋯ V_1 φ, com φ fixado pela fronteira. Substituir V_j mantendo φ deixa inalterado todo estado condicionado com k < j, quaisquer que sejam os registros. A orientação do efeito vem da escolha de qual fronteira se mantém (resposta_ao_chatgpt_pos_estudo_08.md, seção 4; treplica_chatgpt_pos_estudo_08.md, seção 4). O passo que faltava era uma definição de intervenção que não fixasse, por si, a fronteira mantida.

**Plano combinado.** Leitura dirigida, sem simulação, com uma pergunta: cada autor define "intervir" de modo a não pressupor a direção? Só depois, decidir se há um modelo que valha calcular (resposta_ao_chatgpt_pos_estudo_08.md, seção 6; tréplica, seção 5). O primeiro passo daquele plano era a leitura dos estudos pelo autor do projeto, que optou por seguir adiante sem ele.

## 2. Leitura dirigida: o que cada definição mantém fixo

As citações estão no original. A seção 10 diz como cada texto foi lido.

### 2.1 Ismael (2023)

- **Definição.** "The heart of interventionism is the idea that A is a cause of B if and only if it there are circumstances in which it is possible to manipulate B by intervening on A" (§2). Uma intervenção é "an idealized, unconfounded experimental manipulation intended to cut ties between the manipulated variable and other past causes" (§2).
- **Simetria do arcabouço.** "The framework is temporally symmetric." "Normally, we are looking for causal effects in the future, so we define interventions in a temporally asymmetric way" (§5). "There is nothing in the interventionist framework, however, that forces us to think that way" (§5).
- **O que se mantém.** Na leitura da autora, mantêm-se as restrições do arranjo experimental, o macroestado observável e a hipótese do passado, que é "a fact about the world, something that is part of the fixed background against which we act" (§5). Nota 11: "everything depends on what you hold fixed and what you allow to vary."
- **De onde vem a direção.** "The present surveyable macrostate together with the low entropy past will fix every past event about which there is a macroscopic record" (§5). A assimetria "emerges only under the macroscopic coarse-graining" (resumo).
- **Influência sobre o passado.** "there will not (with overwhelming probability) be any reliable, emergent probabilistic correlations to past events" (§4). Na nota 10, a dependência para trás nos contraexemplos a Albert "disappears when the event in question is an intervention".
- **Agentes (§6).** Pergunta-se se a escolha de sensores e atuadores poderia inverter a perspectiva temporal de um agente. A resposta remete a Evans, Milburn e Shrapnel (não conferido aqui): "the internal arrow of any such agent is going to be aligned with the thermodynamic gradient."

**Avaliação.** O arcabouço é simétrico. Na aplicação, mantém-se uma fronteira, a do passado de baixa entropia, justificada como fato do mundo e não como escolha. A estrutura é a do Estudo 08. A definição não diz o que ocorre se as duas fronteiras impõem condições.

### 2.2 Adlam (2023)

O argumento geral foi resumido no Estudo 06, seção 4.4. Para a pergunta deste estudo:

- **Simetria do encadeamento.** "a consistent-chaining mechanism does not have to rely on the existence of an objective preferred direction of time"; "once we choose a temporal orientation for one process, that will induce an orientation for all the other processes" (§2.3).
- **Agir.** Uma decisão é um processo sinalizador que toma "a set of memories and/or present perceptions" como entrada e produz a decisão como saída (§2.4). A orientação vem das memórias: "the asymmetry comes solely from the fact that the agent has a perspective defined by the fact that they have memories of one temporal direction and not the other" (§2.4).
- **Papel da termodinâmica.** A existência de um agente com memórias deve ser explicada, provavelmente, "by appeal to thermodynamics". Dada essa existência, a impossibilidade de afetar o passado "is an objective fact about the modal structure", e "there is nothing epistemic or approximate about the temporal asymmetry of influence" (§2.4).

**Avaliação.** Não há direção global pressuposta. Cada processo tem uma orientação local entre entrada e saída (Estudo 06, seção 4.3). A orientação do agente vem das memórias, e estas, pelo Estudo 05, vêm da fronteira. A previsão distintiva é influência nula sobre o passado em qualquer circunstância, dado o encadeamento consistente, que a autora trata como premissa empírica.

### 2.3 Schulman (2000, 2005, 2021)

- **A objeção do Estudo 08, formulada em 2000.** "It is clear that it would be pointless to study causality as defined above using initial values for macroscopic problems, since such a formulation forces the effect of a perturbation to be subsequent." Por isso, "one should formulate the problem time-symmetrically if one's conclusions are to be noncircular" (2000, §1).
- **Definição.** Dois sistemas com as mesmas condições macroscópicas em 0 e em T diferem na dinâmica num instante t₀. O sistema B sofre uma transformação ψ "invertible and measure preserving" (2000, §4). Os conjuntos de soluções são ε_A = ε₀ ∩ φ^{(−T)}(ε_T) e ε_B = ε₀ ∩ φ^{(−t₀)}ψ^{−1}φ^{(−T+t₀)}(ε_T). Há causalidade macroscópica se as densidades nos grãos diferem só de um lado de t₀.
- **Resultado.** Para dinâmica misturadora e T grande: "1) for t₀ close to 0, the only differences in macroscopic behavior between A and B are for t > t₀; 2) for t₀ close to T, the only differences in macroscopic behavior between A and B are for t < t₀" (2000, §4). Daí "the direction of causality follows the direction of entropy increase". A prova usa a fatoração μ(Δ_α ∩ φ^{(t)}(ε₀) ∩ φ^{(t−T)}(ε_T)) ≈ μ(Δ_α ∩ φ^{(t)}(ε₀)) μ(ε_T) para T − t > τ (eqs. 4–5 e seguintes).
- **Osciladores.** Sem mistura, o "precursor não causal" máximo é t₀/T < 1/G, menor que um grão (2000, §4).
- **Perturbação sem livre-arbítrio** (2000, apêndice B). B é atingido em t₀ por algo vindo de outra parte do universo, não correlacionado com A e B, mantidas as mesmas condições de contorno.
- **Versão quântica** (2021). A demonstração é estendida a um gás de pacotes gaussianos e se apoia na localização por espalhamento. O autor a declara "extremely limited".

**Avaliação.** Nenhuma fronteira é escolhida, e a orientação é um resultado. Ela vale para densidades em grãos, isto é, para a descrição grossa de um conjunto de soluções. Exige mistura e T maior que duas vezes o tempo de relaxação.

### 2.4 Zeh (2005) e a réplica de Schulman (2005)

- **Zeh, §4.** "In order to define causality without presuming a direction of time, one has to refer to the internal structure of the evolving dynamical states." Os exemplos são a sobredeterminação do passado ("the existence and consistency of multiple documents") e as ondas concêntricas de uma fonte local.
- **Contra a definição por perturbação.** As soluções individuais na interseção "are generically different from the unperturbed ones on both sides of the perturbation". Além disso, "Individual solutions can not be compared in this way, since there is no individual relation between them". E ainda: "The very concept of a 'perturbation' seems to be ill-defined for two-time boundary conditions." No modelo de partículas num anel, Zeh selecionou soluções com entropia um pouco menor em t₀ e afirma que os resultados "do not confirm Schulman's claim".
- **Réplica, §4.** Schulman concorda que definir causalidade com fronteiras fixas nos dois extremos "is not easy". Responde que "anyone wanting to define a causality concept close to this will need some such strategy just to keep causality from already being fixed by the use of initial conditions". Propõe um critério para histórias individuais: conhecendo só o macroestado de um lado da perturbação, o cálculo do outro lado acerta? Num sistema dissipativo, "it is only possible to make reliable predictions in the direction of information loss".

**Avaliação.** A crítica de Zeh não refuta o resultado de Schulman sobre médias. Ela diz que esse resultado não é uma propriedade de histórias individuais. As duas propostas para o nível individual, registros (Zeh) e previsibilidade a partir do macroestado (Schulman), não foram desenvolvidas nos textos lidos.

### 2.5 Cotler, Han, Qi e Yang (2019)

- **Sem direção prévia.** Redes tensoriais "are not endowed with a pre-defined causal structure"; a proposta permite estudar a influência "without any a priori knowledge of a time direction" (§1).
- **Definição** (§2.3). Para uma região unitária R₁, M(U_{R₁} : O_{R₂}) = ⟨L|(U_{R₁} ⊗ O_{R₂}) ρ_P (U_{R₁}† ⊗ O_{R₂}†)|L⟩. A influência de R₁ sobre R₂ é a dependência de M em U. A versão média (aQCI, eq. 13) é ∫dU ∫dO |M − ∫dU M|², com U de Haar e O uniforme na esfera ‖O‖₂ = 1. Para regiões não unitárias, como na pós-seleção, usa-se M′ = M / ⟨L|U ρ_P U†|L⟩ (apêndice A, eqs. 90–92).
- **Fronteiras** (§3.1). Com estado inicial puro e traço no fim, equivalente a um estado final maximamente misturado, vale CI(y : x) = 0 e CI(x : y) ≠ 0 para y depois de x. Os autores escrevem que "the initial state has picked out a preferred arrow of time"; o estado inicial é "a barrier and a source of causal flow", e o final maximamente misturado, "a passageway or sink". Com as duas fronteiras maximamente misturadas, todos os pares são do tipo espaço.
- **Ressalva dos autores.** "One might naïvely guess that more generally, given an initial state ρᵢ and final state ρ_f, there would be a forward arrow of time if S[ρᵢ] < S[ρ_f], but this is not generally true" (§3.1). No exemplo da §3.4, com condições parciais nas duas fronteiras, há setas locais opostas em regiões diferentes. Na conclusão, fica em aberto o caso de fronteiras com entropia alta mas não máxima.

**Avaliação.** A definição não escolhe fronteira. A orientação vem das fronteiras, e é fina: O é qualquer operador da região, sem granulação grossa.

### 2.6 Quadro

| Autor | O que varia | O que se mantém | A definição traz a direção? | Origem da orientação | Influência sobre o passado |
|---|---|---|---|---|---|
| Ismael | Valor de uma variável, cortando os laços com as causas anteriores | Arranjo, macroestado, hipótese do passado | O arcabouço é simétrico; a aplicação usual mantém a fronteira passada | Hipótese do passado e granulação grossa | Sem correlações confiáveis, "with overwhelming probability" |
| Adlam | Saída de um processo sinalizador (decisão) | Estrutura modal e encadeamento consistente | Sem direção global; orientação local entrada→saída pressuposta | Memórias do agente, mais o encadeamento | Nula, não estatística, dado o encadeamento |
| Schulman | Dinâmica num instante (ψ invertível, preserva medida) | Condições macroscópicas nas duas pontas | Não | Proximidade da fronteira de baixa entropia | Macroscopicamente desprezível com a outra fronteira longe |
| Cotler et al. | Unitária num ponto | As duas fronteiras da rede | Não | Fronteira pura como fonte, maximamente misturada como sumidouro | Nula se a fronteira final é maximamente misturada |

Duas definições, a de Schulman e a de Cotler et al., satisfazem o critério do plano, e ambas são calculáveis em modelos pequenos. Por isso o terceiro passo do plano, calcular, foi executado neste estudo.

## 3. Modelos

### 3.1 Modelo clássico

- **Espaço e dinâmica.** Espaço de fase: toro [0, 1)². Dinâmica: mapa do gato φ(x, y) = (x + y, x + 2y) mod 1. Perturbação: no passo t₀ → t₀ + 1 aplica-se ψ(x, y) = (2x + 3y, x + 2y) mod 1, o mesmo mapa usado por Schulman (2000, §5). Ambos têm determinante 1.
- **Grãos e pontas.** Grãos: grade 10 × 10, com G = 100 e v_α = 0,01. Condições: grão (2, 3) em t = 0, isto é, x ∈ [0,2; 0,3) e y ∈ [0,3; 0,4); grão (6, 1) em t = T. O padrão é T = 16.
- **Observáveis.** Densidade nos grãos ρ_α(t). "Desordem" H(t) = −Σ_α ρ_α ln ρ_α, que é a entropia de Schulman (2000, eq. 2) somada a ln G e vai de 0 a ln 100 = 4,61. Diferença macroscópica D(t) = ½ Σ_α |ρ_α^A(t) − ρ_α^B(t)|.
- **Nível fino.** As distribuições são uniformes sobre os conjuntos de soluções X_A(t) e X_B(t). D_fino(t) = 1 − |X_A(t) ∩ X_B(t)| / max(|X_A|, |X_B|).
- **Implementação 1.** Rede finita N × N com N = 30000. As matrizes inteiras permutam ℤ_N², e o resultado é um sistema finito, determinista e reversível. O grão inicial contém 9 × 10⁶ pontos, todos percorridos.
- **Implementação 2.** Sorteio de 9 × 10⁶ pontos contínuos no grão inicial, iterados em ponto flutuante, retendo os que caem no grão final, como faz Schulman (2021, apêndice C).

### 3.2 Modelo quântico

- **Circuito.** n = 6 qubits (d = 64) e 12 camadas alternadas de portas de dois qubits sorteadas pela medida de Haar, com semente fixa: pares (0,1), (2,3), (4,5) nas camadas ímpares e (1,2), (3,4) nas pares.
- **Fatias e inserções.** A fatia s é o instante após s camadas. Age-se no qubit 2 na fatia k (x = (2, k)), e O atua na fatia m inteira.
- **Valor da rede.** M′(U : O) = Tr[ρ_f 𝒲(U, O)] / Tr[ρ_f 𝒲(U)], onde 𝒲 é a evolução de ρᵢ com as inserções (Cotler et al., eq. 90). ρ_f = 1 corresponde a ausência de condição final.
- **Influência.** I(k → m) = ∫dU ∫dO |M′ − ∫dU M′|² (eq. 92). "Para frente" é a média de I sobre m > k, e "para trás", sobre m < k.
- **Unidade.** A influência para frente no caso (a) com k = 6, que vale 2,8554 × 10⁻⁶.
- **Casos.**
  - (a) ρᵢ = |0⁶⟩⟨0⁶| e ρ_f = 1.
  - (b) ρᵢ = 1/64 e ρ_f = |0⁶⟩⟨0⁶|.
  - (c) ρᵢ = 1/64 e ρ_f = 1.
  - (d) ρᵢ = |00⟩⟨00|₀₁ ⊗ 1/16 e ρ_f = |00⟩⟨00|₄₅ ⊗ 1.
  - (e) ρᵢ = |0⁶⟩⟨0⁶| e ρ_f = (1 − λ) 1 + λ |00⟩⟨00|₄₅ ⊗ 1.
- **Média em O.** Com O na fatia inteira, M(U : O) = Tr[F O R O†], em que F e R são os operadores propagados das duas fronteiras até a fatia m, e um deles depende de U. Com o = vec(O) uniforme na esfera de ℂ^D, D = d², vale E[(o†Ko)²] = ((Tr K)² + Tr K²) / (D(D + 1)) para K hermitiano. Aplica-se com K = F ⊗ Rᵀ / Z − E_U[F ⊗ Rᵀ / Z]; os traços saem de matrizes de Gram.

## 4. Resultados

### 4.1 Duas fronteiras fixas: o lado do efeito sai da conta

Com T = 16, há 90 002 soluções na rede (de 9 × 10⁶) e 90 033 no sorteio.

| Perturbação | D máximo antes (t ≤ t₀): rede / sorteio | D máximo depois: rede / sorteio |
|---|---|---|
| Passo 3 → 4 | 0,0014 / 0,0128 | 0,428 / 0,429 |
| Passo 12 → 13 | 0,4948 / 0,4971 | 0,001 / 0,010 |

D(t) na rede, t = 0 a 16:

- Passo 3 → 4: 0,000 0,000 0,001 0,001 **0,428 0,081** 0,009 0,006 0,006 0,005 0,004 0,004 0,003 0,002 0,001 0,001 0,000.
- Passo 12 → 13: 0,000 0,000 0,001 0,001 0,002 0,002 0,003 0,005 0,006 0,005 0,009 **0,060 0,495** 0,001 0,001 0,000 0,000.

Entre dois sorteios independentes do mesmo conjunto, a diferença chega a 0,010 em t = 3 e a 0,020 no meio. Os valores do sorteio do lado sem efeito estão nesse nível. O efeito dura um ou dois passos porque o sistema chega ao equilíbrio, onde uma perturbação que preserva a medida não altera as densidades (Schulman 2000, nota 14). Nos dois casos, a desordem sobe a partir das duas pontas, e o efeito fica do lado oposto ao da ponta mais próxima, isto é, no sentido de aumento da desordem (figura 1).

**Fatoração de Schulman.** A distribuição com duas fronteiras difere em no máximo 0,0023 da evolução só com a condição inicial, para t = 0 a 6. Para t = 10 a 16, difere em no máximo 0,0025 da evolução para trás só com a condição final.

### 4.2 Uma fronteira só

| Perturbação | Só o começo fixo: antes / depois | Só o fim fixo: antes / depois |
|---|---|---|
| Passo 3 → 4 | 0 (exato) / 0,427 | 0,000 / 0 (exato) |
| Passo 12 → 13 | 0 (exato) / 0,000 | 0,494 / 0 (exato) |

Com uma fronteira só, o lado dela não muda por construção. É a situação dos Estudos 06 e 08. Do outro lado, há efeito apenas se a perturbação ocorre antes do equilíbrio. Com as duas fronteiras, os valores da seção 4.1 coincidem com os da fronteira mais próxima: 0,428 contra 0,427 e 0,495 contra 0,494. A construção dos Estudos 06 e 08 é o limite da construção de Schulman quando a outra fronteira está distante.

### 4.3 O resto do lado errado

A perturbação é sempre no passo 2 → 3, e varia-se T. "Lado da ponta próxima" é o máximo de D para t ≤ 2. O "ruído da rede" é a diferença, para t ≤ 2, entre o conjunto sem perturbação calculado na rede N = 30000 e na rede N = 30010.

| T | Lado da ponta próxima: rede | Sorteio | Lado oposto: rede | Ruído da rede |
|---|---|---|---|---|
| 4 | 1,0000 | 1,0000 | 0,836 | 0,0000 |
| 5 | 0,7315 | 0,7317 | 0,896 | 0,0000 |
| 6 | 0,5952 | 0,5969 | 0,853 | 0,0000 |
| 7 | 0,3283 | 0,3300 | 0,807 | 0,0000 |
| 8 | 0,0439 | 0,0450 | 0,816 | 0,0000 |
| 9 | 0,0097 | 0,0109 | 0,790 | 0,0002 |
| 10 | 0,0013 | 0,0040 | 0,790 | 0,0002 |
| 12 | 0,0004 | 0,0040 | 0,791 | 0,0015 |
| 14 | 0,0005 | 0,0067 | 0,791 | 0,0033 |
| 16 | 0,0010 | 0,0051 | 0,791 | 0,0015 |

Até T = 7, as densidades nos grãos mudam dos dois lados da perturbação, e não há orientação definida. O efeito no lado da ponta próxima cai por um fator de 4 a 8 por passo entre T = 7 e T = 10. A partir de T = 12, fica abaixo do ruído da rede. O sorteio fica no seu próprio nível de ruído, de 0,004 a 0,007, a partir de T = 10 (figura 2).

A proteção do lado da fronteira próxima é, portanto, a decorrelação produzida pela mistura entre a perturbação e a outra fronteira. É a condição T − t > τ da prova de Schulman. Nada no modelo a torna exata. É o mesmo fenômeno do Estudo 04, seção 3.4: lá, com uma condição final imposta como lei, o sinal retroativo ε decaía com a profundidade de mistura, de acordo com a observação de Gell-Mann e Hartle sobre a aproximação ao equilíbrio. Aqui ele aparece a partir da definição de intervenção com duas fronteiras.

### 4.4 Nível fino

Das 90 002 soluções sem perturbação, 889 (0,0099) são também soluções com perturbação. O valor é o mesmo calculado pela interseção dos conjuntos e testando cada solução. A previsão por mistura completa é a área do grão final, 0,01. A diferença fina D_fino(t) vale 0,990 em todos os instantes, antes e depois da perturbação. A diferença macroscópica é a da seção 4.1 (figura 3).

Isso quantifica a observação de Zeh: os conjuntos de soluções com e sem perturbação são quase disjuntos em todos os instantes, e não há correspondência individual entre as soluções de um e de outro. D_fino mede a sobreposição dos conjuntos; não mede a mudança de soluções individuais, que não está definida. A orientação é uma propriedade da descrição grossa do conjunto e não pode ser atribuída solução por solução.

### 4.5 Versão quântica

Influência relativa, em média sobre k = 1 a 11:

| Caso | Fronteiras | Para frente | Para trás |
|---|---|---|---|
| (a) | Início puro, fim sem condição | 0,945 (de 0,821 a 1 conforme k) | \|I\| ≤ 1,7 × 10⁻¹⁶ |
| (b) | Início maximamente misturado, fim puro | \|I\| ≤ 3,0 × 10⁻¹⁶ | 0,980 (de 0,919 a 1) |
| (c) | As duas maximamente misturadas | \|I\| ≤ 5 × 10⁻¹⁸ | \|I\| ≤ 5 × 10⁻¹⁸ |
| (d) | Condição parcial nas duas | 0,280 | 0,257 |

**O caso (d) por posição** (frente; trás):

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Frente | 0,000 | 0,257 | 0,236 | 0,340 | 0,302 | 0,340 | 0,297 | 0,311 | 0,348 | 0,437 | 0,211 |
| Trás | 0,210 | 0,283 | 0,258 | 0,304 | 0,274 | 0,307 | 0,259 | 0,277 | 0,270 | 0,389 | 0,000 |

Para k = 2 a 10, a razão entre a influência para trás e a para frente fica entre 0,78 e 1,10. Os zeros nas extremidades seguem a regra de Cotler et al. (§3.3, figura 10). Em k = 1, o qubit 2 está no domínio de dependência da parte maximamente misturada de ρᵢ (qubits 2 a 5), e a unitária se cancela através da fronteira inicial para qualquer O posterior. Em k = 11, a última camada só a espalha pelos qubits 1 e 2, que ρ_f não restringe, e ela se cancela através da fronteira final. Nos dois casos, a influência corre na direção da parte misturada (de entropia máxima) da fronteira próxima. Os zeros mostram também que uma condição não trivial na fronteira oposta pode deixar intacta a ausência de influência numa região: basta que ela não dependa do que a operação alcança.

**Caso (e), k = 6:**

| λ | 0 | 0,25 | 0,5 | 0,75 | 1 |
|---|---|---|---|---|---|
| Para trás ÷ para frente | 0 (7 × 10⁻³⁰ em valor absoluto) | 0,037 | 0,205 | 0,529 | 0,838 |

Os valores absolutos crescem com λ (para frente: 1,00; 1,05; 1,30; 2,41; 10,58), porque M′ é normalizado pela probabilidade de pós-seleção Z(U), que diminui. A razão não depende dessa escala (figura 4). O caso (e) é a versão, em termos de influência causal quântica, do modelo de condição final do Estudo 04 (seção 3.4).

## 5. Discussão: o que muda na H6

**5.1 A objeção do Estudo 08 tem resposta nos modelos.** Com a definição de Schulman, que mantém as duas fronteiras, a orientação macroscópica é calculada: aponta para longe da fronteira de baixa entropia mais próxima (4.1). Com a de Cotler et al., aponta da fronteira pura para a maximamente misturada (4.5, casos a e b). Em nenhuma das duas o lado é escolhido na definição. Continuam pressupostos o parâmetro de ordenação (passos do mapa, camadas do circuito), as condições de fronteira e a granulação grossa (no caso clássico). Obtém-se a orientação, não a ordem. O resultado do Estudo 08 sobre a versão forte não muda.

**5.2 Exata ou aproximada.** A ausência de influência na direção de uma fronteira é exata quando a outra fronteira não impõe condição: nos casos de uma fronteira só (4.2), nos casos quânticos (a) a (c) e no caso (e) com λ = 0. Essa condição é suficiente, não necessária. Quando as duas fronteiras impõem condições, em geral a ausência deixa de ser exata:

- No caso clássico macroscópico, o resto diminui com a distância até a outra fronteira (4.3).
- No caso quântico fino, a influência tem intensidade comparável nos dois sentidos (4.5d) e cresce de modo contínuo com a intensidade da condição final (4.5e).
- Há exceções. No caso (d), em k = 1 e k = 11, a influência num dos sentidos é nula, porque a condição da fronteira oposta não alcança a região afetada. Uma condição final não trivial pode, portanto, ser insensível a certas operações.

**5.3 Macroscópica ou fina.** No modelo clássico, a orientação existe só para as densidades nos grãos, e os conjuntos de soluções diferem quase por inteiro, sem correspondência individual (4.4). Isso concorda com Ismael ("emerges only under the macroscopic coarse-graining") e com a crítica de Zeh. No modelo quântico, a medida é fina. Com uma das fronteiras maximamente misturada, a orientação é exata mesmo no nível fino. Com condições parciais nas duas, não há orientação no nível fino. Uma versão quântica grossa não foi calculada.

**5.4 Onde Adlam se separa.** No argumento de Adlam, dado o encadeamento consistente, a influência sobre o passado é nula, sem resto estatístico. Nos modelos deste estudo, as explicações por fronteira dão o mesmo resultado, nulo e exato, quando não há condição na outra fronteira, e dão um resto quando há. Nos modelos, as duas alternativas da H6 só se separam se houver uma condição na fronteira futura, como numa cosmologia simétrica no tempo à maneira de Gold e Schulman ou numa proposta de estado final. Essa condição não está estabelecida. A separação não foi demonstrada em geral. Adlam define a intervenção pela decisão de um agente com memórias; Schulman, pela comparação de conjuntos de universos com dinâmicas diferentes; Cotler et al., pela inserção de unitárias por um superobservador. A relação entre essas noções não foi examinada. Além disso, o alvo de Adlam é a explicação de Albert e Loewer, em que se mantém fixo o macroestado presente, e esse procedimento não foi modelado aqui.

**5.5 Registros.** Ismael localiza no macroestado presente, junto com a hipótese do passado, a fixação de todo evento passado com registro macroscópico. Zeh propõe os registros como estrutura interna capaz de definir causalidade sem direção prévia. Schulman (2005) propõe a previsibilidade a partir do macroestado. Os modelos deste estudo não têm registros nem agente. Nos dois, a intervenção não produz registro. No caso quântico, U é unitária e não se emaranha com nenhum aparato, escolha de Cotler et al. para separar influência de correlação: a operação "changes the state of the system but does not introduce entanglement with her apparatus" (§1). Uma intervenção real é macroscópica: tem memórias na entrada (Adlam) e deixa registros na saída, ambos produzidos por decoerência. A combinação de intervenção, registro e duas fronteiras não foi examinada, e a parte da H6 sobre a estrutura dos registros não foi testada.

**5.6 Estado da H6.** Proposta de reformulação, como leitura desta análise:

> Com uma definição de intervenção que mantém as duas fronteiras, a orientação da influência é determinada pelas fronteiras. A impossibilidade de agir sobre o lado da fronteira de baixa entropia é exata se a outra fronteira não impõe condição (condição suficiente, não necessária). Se impõe, em geral deixa de ser exata e, no caso clássico, vale para a descrição macroscópica. Uma impossibilidade exata em todos os casos, como em Adlam, exige uma restrição adicional; nos modelos, a diferença observável só existiria com uma condição futura.

Classificação, pelos critérios da seção 8.1 do documento-base: H6 está restringida nos modelos e em aberto em geral. Continuam em aberto a versão com registros e agentes e a questão empírica da fronteira futura.

## 6. Efeito sobre documentos anteriores

- Estudo 08, seções 3.4 e 4.6, e onde_estamos_linguagem_simples.md, seção 5. "A direção das ações vem da definição de agir" continua correto para o modelo do Estudo 08. O Estudo 09 mostra que, com uma definição que mantém as duas fronteiras, a orientação é obtida. Não há erro a corrigir. Acrescentou-se uma nota em onde_estamos_linguagem_simples.md.
- Estudo 04, seção 3.4. Os resultados 4.3 e 4.5(e) repetem, por outra via, o efeito retroativo de uma condição final imposta como lei e o seu decaimento com a mistura. O que o Estudo 09 acrescenta é a leitura desse efeito como resto da orientação obtida com a definição de duas fronteiras.
- A observação do documento-base (seção 3.1) de que "uma fronteira não trivial pode alterar estatísticas condicionadas" corresponde aos casos (d) e (e).

### 6.1 Correções após a revisão do ChatGPT (1º de dezembro de 2026)

O ChatGPT revisou a primeira versão deste estudo (commit d2ef16a), na conversa compartilhada pelo Jean, sem refazer os cálculos. As seis ressalvas foram conferidas contra os dados e procedem; uma, em parte.

1. **Números na versão simples.** Ela dizia que, com as pontas a 4 passos, a diferença era 1,0 "dos dois lados". A tabela 4.3 dá 1,0 no lado da ponta próxima e 0,836 no outro. Corrigido.
2. **"Exata somente sem condição na outra fronteira".** Forte demais. A ausência de condição é suficiente para a exatidão, não necessária: no caso (d), em k = 1 e k = 11, a influência num sentido é nula com condições nas duas fronteiras. Corrigido no resumo e nas seções 4.5, 5.2, 5.6 e 9, e na versão simples.
3. **Separação entre Adlam e as explicações por fronteira.** Estava afirmada em geral; vale nos modelos. As definições de intervenção diferem. Corrigido nas seções 5.4 e 9 e na versão simples.
4. **"No nível fino, tudo muda".** Impreciso. D_fino mede a sobreposição dos conjuntos de soluções; não há correspondência individual entre soluções, e "mudança de uma solução" não está definida. Corrigido no resumo, nas seções 4.4 e 5.3, na versão simples e na figura 3.
5. **"Ponta misturada = sem condição".** Só vale para a fronteira maximamente misturada. Corrigido no glossário da versão simples.
6. **"A direção sai da conta".** Procede em parte. No modelo clássico, a orientação obtida é estatística, uma propriedade do conjunto de soluções; nos casos quânticos (a) e (b), ela é exata. A ordenação dos passos é pressuposta nos dois. A qualificação foi acrescentada no resumo, nas conclusões e na versão simples.

O ChatGPT observou ainda que, com O na fatia inteira, a medida não mostra a propagação entre regiões, e sugeriu separar a parte da influência que vem da dinâmica da parte que vem da normalização pela pós-seleção. A primeira observação já estava nas limitações; a segunda foi acrescentada a elas.

## 7. Métodos numéricos e verificação

Código: calculos_estudo_09.py (Python 3, NumPy 2.5.5, Matplotlib 3.11.2), com sementes fixas. A execução leva cerca de dois minutos e meio. As figuras são regeneradas e os números das tabelas, impressos.

| Seção | Método 1 | Método 2 | Concordância |
|---|---|---|---|
| 4.1 | Contagem exata na rede N = 30000 | Sorteio contínuo de 9 × 10⁶ pontos | Distribuição sem perturbação: maior diferença por grão 0,0024. D com efeito: 0,428/0,429 e 0,495/0,497 |
| 4.1 | Contagem com duas fronteiras | Fatoração de Schulman (evolução de uma fronteira só, para frente e para trás com os mapas inversos) | ≤ 0,0025 |
| 4.2 | Rede, para frente e para trás | Sorteio (só o começo) | Zeros exatos nos dois; 0,427/0,428 |
| 4.3 | Rede | Sorteio | Até T = 9: diferença ≤ 0,0017. Depois, o sorteio fica no seu ruído |
| 4.4 | Interseção dos conjuntos de soluções | Teste das soluções sem perturbação, uma a uma, na dinâmica perturbada | 0,0099 nos dois; previsão de mistura 0,01 |
| 4.5 | Literal: 120 U de Haar × 40 O na esfera, circuito contraído inteiro para cada par | Semianalítico: média exata em O, média em U pelo grupo de Clifford de 1 qubit (24 elementos, exata quando Z não depende de U) ou por 900 U de Haar | Ver abaixo |

Conferências da seção 4.5:

| Caso | k → m | Literal (± erro da média em O) | Semianalítico |
|---|---|---|---|
| (a) | 3 → 9 | 0,892 ± 0,074 | 0,975 |
| (a) | 9 → 3 | 0,0000 | 0,0000 |
| (b) | 9 → 3 | 1,059 ± 0,068 | 0,980 |
| (b) | 3 → 9 | 0,0000 | 0,0000 |
| (d) | 3 → 9 | 0,2365 ± 0,0216 | 0,2362 |
| (d) | 9 → 3 | 0,2485 ± 0,0190 | 0,2699 |

As diferenças ficam dentro de 1,2 vez o erro da média em O, sem contar o erro da amostra de U no método literal. A média de Clifford e a de 900 U de Haar dão 1,0000 e 0,9991 no caso (a), com k = 6 e m = 10.

## 8. Limitações

- **Modelos mínimos e idealizados.** O mapa do gato é um sistema misturador de brinquedo. Zeh objeta justamente que esses mapas não representam graus de liberdade que guardam informação por muito tempo. Não há registros, agente nem acoplamento com ambiente.
- **Modelo clássico.** Os resultados dependem da mistura e de T. A rede finita não é o sistema contínuo: o ruído da rede (seção 4.3) limita a precisão do resto do lado errado. O período do mapa na rede N = 30000 não foi calculado; a concordância com o sorteio contínuo indica que não interfere até T = 16.
- **Modelo quântico.** Seis qubits e um único circuito sorteado. O operador O atua na fatia inteira, e a medida é, portanto, fina. Não se calculou uma versão grossa. O caso (d) depende de quais qubits cada fronteira restringe. A medida normalizada M′ cresce quando a pós-seleção fica rara, e não se separou a parte da influência que vem da dinâmica da parte que vem dessa normalização. Com O na fatia inteira, a medida não mostra a propagação entre regiões espaciais. O caso com as duas fronteiras puras foi examinado na exploração e não foi incluído, porque nele M′ é dominado pela variação de Z(U).
- **Definições não equivalentes.** A comparação de Schulman é entre conjuntos de universos com dinâmicas diferentes, e não uma intervenção realizável por um agente interno, ressalva feita na tréplica do ChatGPT e por Zeh. A de Cotler et al. supõe um "superobservador" que reinicia o sistema. Nenhuma das duas é a intervenção de um agente com memórias, que é a noção de Adlam e de Ismael.
- **Leitura.** Ismael foi lido no texto integral da PMC, por uma ferramenta que devolve citações de até 125 caracteres e paráfrases; as citações acima vêm dessa leitura. Cotler et al. foram lidos em parte: resumo, §1, §2.3, §3.1 a 3.4, conclusão e apêndice A. Zeh foi lido no preprint arXiv v1 (2003), não na versão publicada.
- **Interpretação.** As seções 2 (avaliações), 5 e 6 são leitura desta análise e podem estar erradas.
- **Mesma autoria e sem revisão.** Cálculos feitos e conferidos pelo mesmo agente, um modelo de linguagem. A concordância entre métodos não exclui erro de modelagem comum aos dois. Nenhum físico revisou.

## 9. Conclusões

- Duas definições publicadas de intervenção, a de Schulman e a de Cotler et al., não escolhem a fronteira mantida. Com elas, a orientação da influência é calculada nos modelos e aponta para longe da fronteira de baixa entropia; no caso clássico, como propriedade estatística do conjunto de soluções. A ordenação dos passos continua pressuposta.
- A construção dos Estudos 06 e 08, com uma fronteira mantida, é o limite da construção com duas fronteiras quando a outra está distante.
- A orientação é exata se a outra fronteira não impõe condição. Com condição nas duas, em geral deixa de ser exata, com exceções onde a condição não alcança a operação. No modelo clássico, vale só para a descrição macroscópica; no quântico fino com condições parciais, a influência vai para os dois lados.
- Nos modelos, o argumento de Adlam e as explicações por fronteira só se distinguem com condição na fronteira futura. Isso não foi demonstrado em geral, porque as definições de intervenção diferem.
- H6: restringida nos modelos e em aberto em geral. O papel dos registros não foi modelado.
- Não há resultado novo. Os cálculos reproduzem, em modelos mínimos, resultados de Schulman (2000) e de Cotler et al. (2019), ilustram a crítica de Zeh (2005) e reencontram o efeito de condição final do Estudo 04. O caso quântico com condições parciais nas duas fronteiras ilustra uma questão que os próprios Cotler et al. deixam em aberto. O caso não foi resolvido aqui.

## 10. Referências

Conferidas em 30/11 e 1º/12/2026. Indica-se o que foi lido de cada uma.

- [1] SCHULMAN, L. S. Causality is an effect. arXiv:cond-mat/0011507, 2000. Publicado em: MUGNAI, D.; RANFAGNI, A.; SCHULMAN, L. S. (ed.). Time's Arrows, Quantum Measurements and Superluminal Behavior. Roma: CNR, 2001, p. 99–112. (preprint lido na íntegra)
- [2] SCHULMAN, L. S. Two-way thermodynamics: Could it really happen? Entropy, 7(4), 208–220, 2005. https://doi.org/10.3390/e7040208 (versão publicada lida na íntegra)
- [3] SCHULMAN, L. S. Causality Is an Effect, II. Entropy, 23(6), 682, 2021. https://doi.org/10.3390/e23060682 (texto integral lido pela Europe PMC, PMC8229640)
- [4] ZEH, H. D. Remarks on the Compatibility of Opposite Arrows of Time. Entropy, 7(4), 199–207, 2005. https://doi.org/10.3390/e7040199 — arXiv:physics/0306083 (preprint v1, de 2003, lido na íntegra)
- [5] ADLAM, E. The Temporal Asymmetry of Influence Is Not Statistical. Philosophy of Science, 90, 855–879, 2023. https://doi.org/10.1017/psa.2023.55 (versão publicada, de acesso aberto, lida na íntegra no Estudo 06; seções 2.3 e 2.4 relidas aqui)
- [6] ISMAEL, J. Reflections on the asymmetry of causation. Interface Focus, 13, 20220081, 2023. https://doi.org/10.1098/rsfs.2022.0081 (texto integral na PMC, PMC10102723, lido por ferramenta que devolve citações curtas e paráfrases)
- [7] COTLER, J.; HAN, X.; QI, X.-L.; YANG, Z. Quantum causal influence. Journal of High Energy Physics, 07, 042, 2019. https://doi.org/10.1007/JHEP07(2019)042 — arXiv:1811.05485v2 (lidos: resumo, §1, §2.3, §3.1–3.4, §7, apêndice A)
- [8] GOLD, T. The Arrow of Time. American Journal of Physics, 30, 403–410, 1962. (citado por meio de [1] e [2]; não lido)
- [9] ARNOLD, V. I.; AVEZ, A. Ergodic Problems of Classical Mechanics. Benjamin, 1968. (fonte do mapa do gato, citada por meio de [1]; não lida)
- [10] ALBERT, D. Z. Time and Chance. Harvard University Press, 2000. (citado por meio de [5] e [6]; não lido)
- Documentos do projeto: estudo_06/estudo_06_tecnico.md (seções 3.4 e 4.4), estudo_08/estudo_08_tecnico.md (seções 3.4 e 11), resposta_ao_chatgpt_pos_estudo_08.md (seções 4 e 6), treplica_chatgpt_pos_estudo_08.md (seções 3 a 5), hipotese_consistencia_quantica_v0.4.md (seções 3.1 e 3.2).
