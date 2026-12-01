# Fundamentos 01 — Espaço, tempo e causalidade na relatividade especial

**Versão técnica.** A versão em linguagem simples está em fundamentos_01_o_tempo_na_relatividade.md.

1º de dezembro de 2026 | Documento de estudo, não revisado por pares. Redigido por Claude (Anthropic) dentro do projeto *tempo quântico*. É o primeiro da série Fundamentos, proposta em consolidacao_estudos_01_a_09.md (seção 8) e treplica_chatgpt_consolidacao_01_a_09.md (seção 6.1). Os cálculos estão descritos na seção 7.

## Resumo

Pergunta norteadora, como formulada na tréplica do ChatGPT (seção 6.1): "o que a relatividade especial estabelece sobre a natureza do tempo, independentemente de nossa hipótese quântica?". A teoria é tratada nos seus próprios termos. O Estudo Futuro 01 não foi aberto, e nenhuma ligação com muitos mundos ou retrocausalidade foi procurada. Há nove cálculos, mais um acréscimo ao dos gêmeos (C3a′, feito depois da primeira versão), todos de reprodução ou de ilustração; nenhum testa hipótese. Classes e critérios foram fixados antes da execução (seção 3), e cada resultado, exceto a ordem de grandeza da seção 4.8, foi obtido por pelo menos dois caminhos.

Resultados:

- **(i) Simultaneidade.** Dois eventos simultâneos para a plataforma ficam separados por 1,5 s para um trem a 0,6c, quando eles estão a ±1 segundo-luz. A transformação de Lorentz e o procedimento de radar de Einstein (1905, §1), executado com raios de luz, concordam a 4 × 10⁻¹⁶.
- **(ii) Ordem.** Em 4 200 pares de eventos, cada um visto por 442 observadores, nenhum par tipo tempo (1 009) ou tipo luz (200) teve a ordem invertida. Todos os 2 991 pares tipo espaço tiveram, para algum observador. O critério fechado |Δx| > c|Δt| concorda em 4 200 de 4 200 casos. O intervalo é invariante a 7 × 10⁻¹⁰.
- **(iii) Sinal mais rápido que a luz.** Um sinal a 4c, respondido por um foguete a 0,8c, volta à Terra em t = 0,5625, antes de ter saído (t = 1). A condição "chega antes de sair", v > 2u/(1 + u²), coincide com a conta direta nos 5 940 casos da grade.
- **(iv) Tempo próprio.** No exemplo de Wortel, Malin e Semon (2007), a Terra envelhece 10 anos e o viajante 8, pelos três caminhos. Na virada, a leitura do relógio da Terra atribuída pelo viajante salta de 3,2 para 6,8 anos. Na ida, a situação é simétrica; a assimetria está em quando cada um passa a receber o ritmo rápido (viajante a 50% da espera, Terra a 80%). Na variante de três relógios, nenhum acelera e o resultado é o mesmo (4.6.1, acrescentado depois da primeira versão).
- **(v) Múons do CERN.** A previsão γτ é 64,431 µs. Os valores medidos (Bailey et al. 1977, lidos em fontes secundárias) são 64,419(58) µs para µ⁺ e 64,368(29) µs para µ⁻, a −1,8 × 10⁻⁴ e −9,8 × 10⁻⁴ da previsão. A aceleração própria é 1,1 × 10¹⁹ m/s², cerca de 10¹⁸ g.
- **(vi) Andrômeda.** A distância entre A e B, 5,72 dias, reproduz o "about 5 ¾ days apart" do verbete de Savitt na Stanford Encyclopedia of Philosophy. Para o ponto C, a conta dá 5,72 dias, e não os "about 11 ½ days after O" do verbete. O próprio verbete atribui cerca de 3 dias a cada pedestre (§3.2), valor coerente com a conta e que dá 5¾ para C. A discrepância não afeta o argumento.

Conclusão. Na relatividade especial, quatro coisas são estabelecidas:

- a equivalência dos referenciais inerciais;
- a estrutura de cones de luz e a ordem temporal invariante entre eventos que podem se afetar;
- a dependência do tempo próprio em relação ao caminho;
- a ausência, na teoria e nos experimentos, de um referencial ou de um "agora" privilegiado.

Três outras não são estabelecidas:
- **convenção, em debate:** a simultaneidade de eventos distantes dentro de um referencial;
- **interpretação:** o universo-bloco (eternalismo) e as alternativas a ele;
- **interpretação:** a não existência de um "agora" universal. A teoria não o contém e nenhum experimento o detecta, mas acrescentá-lo não contradiz observação; Dieks chama isso de acrescentar estrutura à teoria.

## 1. Objeto e regras

**Escopo.** O escopo é o proposto na tréplica (seção 6.1):
- referenciais inerciais e postulados;
- transformações de Lorentz e intervalo;
- tempo próprio;
- relatividade da simultaneidade;
- separações e cones de luz;
- relação entre simetria, ordem causal e limite de propagação;
- separação entre resultado físico e interpretação.

**Regras.**

1. A teoria é tratada nos seus próprios termos. Não se procura ligação com a hipótese do projeto. A única exceção é a seção 6, que confere afirmações sobre relatividade feitas em documentos anteriores do projeto.
2. O Estudo Futuro 01, guardado no ramo estudos-futuros, não foi aberto nem consultado.
3. Cada cálculo tem classe e critério de concordância definidos antes da execução (seção 3), conforme a seção 5 da consolidação.
4. As fontes foram conferidas na web, e a seção 10 diz o que foi lido de cada uma.

**Fora do escopo.** Relatividade geral, teoria quântica de campos e mecânica relativística (energia e momento), exceto onde o cálculo do CERN precisa do momento.

## 2. A teoria nos seus próprios termos

### 2.1 Referenciais inerciais e os dois postulados

Einstein (1905) parte de dois postulados. Ele os enuncia assim na introdução, na tradução inglesa publicada pela Fourmilab. Segundo a nota do editor, a tradução escreve c onde o original usa V:

- **Relatividade:** "the same laws of electrodynamics and optics will be valid for all frames of reference for which the equations of mechanics hold good".
- **Luz:** "light is always propagated in empty space with a definite velocity c which is independent of the state of motion of the emitting body".

Os referenciais "for which the equations of mechanics hold good" são os inerciais. Na forma do verbete de Savitt, o princípio da relatividade diz: "All inertial frames are completely equivalent for the formulation of the laws of physics" (SEP, §3).

### 2.2 A simultaneidade é definida por um procedimento

Para comparar relógios distantes, Einstein (§1) diz que "we have to establish by definition that" "the 'time' required by light to travel from A to B equals the 'time' it requires to travel from B to A". A condição de sincronia é t_B − t_A = t′_A − t_B. Com isso, "we have evidently obtained a definition of 'simultaneous,' or 'synchronous,' and of 'time.'"

Aplicada por observadores em movimento relativo, a mesma definição dá resultados diferentes. Daí, no §2, "we cannot attach any absolute signification to the concept of simultaneity", e "two events which, viewed from a system of co-ordinates, are simultaneous, can no longer be looked upon as simultaneous events" quando vistos de um sistema em movimento em relação ao primeiro.

**Convenção.** A escolha de que a luz leva o mesmo tempo na ida e na volta é discutida como convenção, no verbete de Janis (SEP, 2018):

- Na notação de Reichenbach, qualquer evento em A no instante t₁ + ε(t₂ − t₁), "where 0 < ε < 1, could be simultaneous with E". A escolha "ε=1/2 (which corresponds to standard synchrony)" é a de Einstein.
- "If ε differs from 1/2, the one-way speeds of a light ray would differ (in an ε-dependent fashion)."
- O teorema de Malament (1977) diz que a sincronia padrão é "the only simultaneity relation that can be defined, relative to a given inertial frame, from the relation of (symmetric) causal connectibility". Grünbaum e Redhead contestam o alcance do teorema; um dos pontos é a exigência de que a simultaneidade seja uma relação de equivalência.
- Veredito do verbete: "The debate about the conventionality of simultaneity seems far from settled, although some proponents on both sides of the argument might disagree with that statement."

**Leitura desta análise.** A expressão usual da relatividade da simultaneidade emprega a sincronia de Einstein em cada referencial. Uma ressincronização admissível altera os rótulos temporais de eventos distantes e as velocidades coordenadas de ida e volta separadamente, mas não altera a conectabilidade causal nem os tempos próprios. Não se segue que toda noção de simultaneidade seja arbitrária: o alcance do teorema de Malament depende das hipóteses sobre a relação admitida.

### 2.3 Transformações de Lorentz e velocidade-limite

Para um observador com velocidade v ao longo de x:

- t′ = γ(t − vx/c²)
- x′ = γ(x − vt)
- γ = 1/√(1 − v²/c²)

**Velocidade-limite.** Pal (2003) deduz a forma mais geral das transformações sem usar o postulado da luz. Ele parte de: "Suppose one takes the principle of relativity, but does not take the second axiom of Einstein". Usa também a isotropia e a homogeneidade do espaço e do tempo. Resultados:
- Aparece uma constante K, e "K^{-1/2} is an invariant speed, independent of the frame of reference".
- Com K = 0 obtém-se Galileu ("Obviously, this requires K=0", com a universalidade do tempo como hipótese extra). Com K = 1/c² > 0 obtém-se Einstein. Com K < 0, "this option is not self-consistent".
- O valor de K não sai da simetria: "Specific theories of relativity, of course, have to make extra assumptions in order to determine the value of K". Na física de Einstein, a hipótese extra é a constância da velocidade da luz.

Pal cita derivações anteriores do mesmo tipo, entre elas Lévy-Leblond (1976) e Mermin (1984), que não foram lidas.

**Composição de velocidades** (§5): V = (v + w)/(1 + vw/c²). Duas velocidades menores que c dão sempre uma menor que c ("there always results a velocity less than c"), e "the velocity of light c cannot be altered by composition with a velocity less than that of light". No §4, sobre velocidades maiores que a da luz: "For velocities greater than that of light our deliberations become meaningless".

### 2.4 Intervalo, cones de luz e a classificação das separações

**Intervalo.** Para dois eventos, s² = c²Δt² − |Δx|² é o mesmo em todos os referenciais inerciais. Minkowski (1908; tradução de Saha, 1920, no Wikisource) abre com: "Henceforth, space for itself, and time for itself shall completely reduce to a mere shadow, and only some sort of union of the two shall preserve independence." A forma conhecida "doomed to fade away" é de outra tradução, que não foi conferida.

**Cones.** O cone de um ponto O é c²t² − x² − y² − z² = 0 (Minkowski, §III):
- O cone anterior: "The first, the fore-cone consists of all those points which 'send light towards O'".
- O cone posterior: "the second, the aft-cone, consists of all those points which 'receive their light from O'".
- A ordem dentro dos cones é fixa: "Every world-point on the fore-side of O is necessarily always earlier" que O, e os do lado posterior são "necessarily later than O".
- Fora dos cones, que Minkowski chama de região entre os dois cones, um ponto "may by means of the system of reference be regarded either as synchronous with O" ou como anterior ou posterior, conforme o referencial.

**Classificação.** A separação entre dois eventos é:
- **tipo tempo** se s² > 0: um sinal mais lento que a luz pode ligá-los;
- **tipo luz** se s² = 0: só a luz os liga;
- **tipo espaço** se s² < 0: nem a luz chega a tempo.

Com Δt′ = γ(Δt − v·Δx/c²), o sinal de Δt é o mesmo para todo |v| < c se e só se c|Δt| ≥ |Δx|. Para pares tipo espaço, a ordem se inverte acima da velocidade crítica c²|Δt|/|Δx| < c.

**A ordem causal restringe a geometria.** Zeeman (1964), pelo resumo: "Causality is represented by a partial ordering on Minkowski space, and the group of all automorphisms that preserve this partial ordering is shown to be generated by the inhomogeneous Lorentz group and dilatations." No espaço-tempo de Minkowski de quatro dimensões, trata-se de automorfismos (bijeções que preservam a ordem causal nos dois sentidos): o grupo é gerado por transformações de Poincaré que preservam a orientação temporal e por dilatações positivas globais. Isso não é uma derivação da origem física dos cones. O artigo integral e as hipóteses exatas não foram examinados.

### 2.5 Tempo próprio

**Definição.** Minkowski (§III) define o tempo próprio como "The integral τ=∫dτ of this sum, taken over the world-line from any fixed initial point P0 to any variable endpoint P", que "may be called the 'proper-time' of the substantial point in P". O elemento é dτ = (1/c)√(c²dt² − dx² − dy² − dz²). Essa forma é reconstruída, porque o sinal de raiz se perdeu na página do Wikisource.

**Relógio que dá a volta.** Einstein (§4) já trata o caso. Um relógio em movimento atrasa 1 − √(1 − v²/c²) segundo por segundo. Se um relógio "is moved in a closed curve with constant velocity until it returns to A", ele volta atrasado em ½tv²/c² em relação ao que ficou, até segunda ordem em v/c.

**Invariância.** Savitt (SEP, §3.3): "Proper time is path-dependent." E: "On the other hand, proper time is not frame-dependent. It is an invariant quantity (given a worldline and the specified points on it)". Stein (1968, nota 6, citado pelo verbete) atribui ao tempo próprio o papel físico central: "the time rates in the dynamical principles that govern that process are to be understood in terms of the proper time along that line (and not in terms of a 'time coordinate'...)".

**Hipótese do relógio.** Supõe-se que o ritmo de um relógio ideal dependa só da velocidade instantânea, e não da aceleração. Sobre os múons do CERN, Wortel, Malin e Semon (2007) escrevem que os experimentos "confirm that for accelerations of that magnitude, the rate of an ideal clock depends only upon its speed and is independent of its acceleration to within an experimental uncertainty of 0.1%". A aceleração em questão é de cerca de 10¹⁸ g.

### 2.6 Limite de propagação e ordem causal

**O paradoxo de Tolman.** Benford, Book e Newcomb (1970), pelo resumo: "The problem of detecting faster-than-light particles is reconsidered in relation to Tolman's paradox. It is shown that some of the experiments already under way or contemplated must either yield negative results or give rise to causal contradictions." A estrutura lógica, ilustrada na seção 4.5, tem três partes:

- **(a)** as transformações de Lorentz ligam todos os referenciais inerciais;
- **(b)** um sinal com velocidade u > c no referencial de quem o emite pode ser emitido em qualquer referencial, como pede o princípio da relatividade;
- **(c)** então existe um laço: a resposta chega antes da pergunta.

O resultado é condicional. Não demonstra que toda hipótese de propagação superluminal gere paradoxos: exige disponibilidade de sinais controláveis recíprocos nos referenciais considerados. Uma velocidade de fase ou correlações não sinalizáveis não satisfazem essa premissa. Na teoria usual, a estrutura causal é delimitada pelos cones; a cinemática por si só não especifica todas as dinâmicas admissíveis.

### 2.6.1 Contração do comprimento e efeito Doppler

**Comprimento.** Na direção do movimento, uma régua em repouso em S′ tem comprimento próprio L₀ = Δx′. Em S, para medir as duas extremidades simultaneamente, impõe-se Δt = 0. A transformação Δx′ = γ(Δx − vΔt) dá L = L₀/γ. As coordenadas transversais não mudam num boost longitudinal. Para L₀ = 10 m e v = 0,6c, L = 8 m. A comparação depende dos pares de eventos escolhidos para medir a régua; não é uma deformação física no seu próprio referencial, nem equivale à imagem fotográfica obtida por sinais com tempos de propagação diferentes.

**Doppler longitudinal.** Seja β = |v|/c. Um emissor que se afasta envia pulsos separados por um intervalo próprio T₀. No referencial inercial do receptor, a separação temporal das emissões é γT₀; a distância extra percorrida pelo segundo pulso acrescenta βγT₀. Portanto:

- afastamento: T_rec = γ(1 + β)T₀; f_rec/f_emit = √((1 − β)/(1 + β));
- aproximação: T_rec = γ(1 − β)T₀; f_rec/f_emit = √((1 + β)/(1 − β)).

Para 0,6c, os fatores de frequência são 0,5 e 2, enquanto a dilatação temporal coordenada dá 1/γ = 0,8. A primeira comparação é entre recepções locais de sinais; a segunda usa relógios distantes e sincronização de Einstein. As expressões são para movimento retilíneo uniforme e sinais longitudinais. São derivações elementares das transformações já apresentadas, não novos testes numéricos; ver Einstein [1], §§4 e 7.

### 2.7 Situação experimental

- **Invariância de Lorentz.** Mattingly (2005), na revisão da Living Reviews, conclui (§8): "Currently, we have no experimental evidence that Lorentz symmetry is not an exact symmetry in nature." A motivação para continuar testando é a gravidade quântica: "there have been theoretical suggestions that Lorentz invariance may not be an exact symmetry at all energies", ainda que "no quantum gravity model predicts Lorentz violation conclusively". O estado posterior a 2005 não foi conferido.
- **Dilatação do tempo em alta velocidade.** Múons num anel do CERN, a γ ≈ 29,3 (Bailey et al. 1977; seção 4.7).
- **Dilatação do tempo em velocidade baixa.** Chou et al. (2010): "We observed time dilation from relative speeds of less than 10 meters per second by comparing two optical atomic clocks connected by a 75-meter length of optical fiber."

## 3. Cálculos: classes e critérios definidos antes da execução

Os critérios abaixo foram escritos antes de rodar o script. Nenhum cálculo é teste de hipótese, e por isso nenhum tem resultado contrário definido antes, como prevê a seção 5 da consolidação.

| Cálculo | Classe | Critério | Comparação |
|---|---|---|---|
| C1a Claros vistos do trem | Ilustração | Lorentz × radar com diferença < 10⁻⁹. Pressupostos: postulados e ε = 1/2 | Einstein 1905, §§1–2 |
| C1b Andrômeda | Reprodução | Valor arredondado ao quarto de dia igual ao do verbete (5¾ e 11½ dias); se divergir, registrar e conferir por dois caminhos | Savitt, SEP, §3 |
| C1c Soma de velocidades | Reprodução | Fórmula × composição de matrizes, < 10⁻⁹ | Einstein 1905, §5 |
| C2a Ordem dos pares | Reprodução (teorema da teoria) | 100% dos pares tipo tempo e tipo luz sem inversão; inversão para tipo espaço exatamente quando a velocidade crítica < c; intervalo invariante a 10⁻⁹ | Minkowski 1908, §III |
| C2b Sinal a 4c | Ilustração | Dois caminhos < 10⁻⁹; condição fechada × numérica sem discordância | Benford et al. 1970 (resumo) |
| C3a Gêmeos | Reprodução | 10 e 8 anos; salto de 3,2 para 6,8; contagens inteiras de sinais | Wortel et al. 2007, apêndice II |
| C3a′ Gêmeos: simetria e três relógios | Ilustração | Na ida, cada gêmeo recebe os sinais do outro com o mesmo espaçamento no próprio relógio. Momento em que cada um passa a receber o ritmo rápido: viajante na idade 4 (50% da espera), Terra em t = 8 (80%). Três relógios, todos inerciais: o de volta chega com 8 anos pela integral do tempo próprio e pela transformação de Lorentz de cada trecho, diferença < 10⁻⁹. Na descrição do viajante, razão entre o adiantamento do relógio da Terra na virada e o atraso dele nos trechos retos: números do C3a × forma fechada γ + 1, diferença < 10⁻⁹; a razão tende a 2 quando v → 0 | Mesmos números do C3a; Einstein 1918 ("gerade doppelt") |
| C3b Múons do CERN | Reprodução | \|medido/(γτ) − 1\| ≤ 2 × 10⁻³; média ponderada = 64,378 ± 0,026 µs; aceleração própria ~1,1 × 10¹⁹ m/s²; Monte Carlo a menos de 3 erros | Bailey et al. 1977 via [11]–[13] |
| C3c Relógios ópticos | Ilustração | Ordem de grandeza; o artigo não tabela os pontos | Chou et al. 2010 |
| C3d Múon atmosférico | Ilustração | Duas descrições iguais; Monte Carlo a menos de 3 erros. Números escolhidos, não de experimento | — |

Duas mudanças foram feitas depois da primeira execução, e as duas estão registradas na seção 7:

- correção de um erro de programação no C2a;
- uma segunda leitura do ponto C no C1b.

Nenhum critério foi alterado. O C3a′ foi acrescentado depois da primeira versão do estudo (commit d0a5737), a partir de uma pergunta do Jean sobre a simetria entre os gêmeos; o critério dele foi escrito antes de rodar a parte nova.

## 4. Resultados

### 4.1 Simultaneidade (C1a)

Dois clarões em x = ±1 segundo-luz, simultâneos para a plataforma (t = 0), e um trem a v = 0,6c (γ = 1,25) que passa por x = 0 em t = 0.

| Clarão | Tempo para o trem: Lorentz | Radar | Diferença | Distância para o trem |
|---|---|---|---|---|
| Frente (x = +1) | −0,750000000000 s | −0,750000000000 s | 4,4 × 10⁻¹⁶ | 1,25 segundo-luz |
| Trás (x = −1) | +0,750000000000 s | +0,750000000000 s | 3,3 × 10⁻¹⁶ | 1,25 segundo-luz |

Para o trem, o clarão da frente acontece 1,5 s antes do de trás. No radar, o trem manda luz, recebe o eco e atribui ao evento a média dos dois instantes no próprio relógio, que é o procedimento do §1 de Einstein. Isso dá o mesmo que a transformação de Lorentz, sem usá-la. O relógio do trem foi obtido pela integral do tempo próprio (figura 1, esquerda).

### 4.2 Andrômeda (C1b)

O exemplo, no verbete de Savitt (§3), é de Penrose (1989, p. 303–304):
- Andrômeda está a 2 × 10¹⁹ km, em repouso em relação à Terra.
- Alice e Bob se cruzam na Terra (evento O), andando a 4 km/h em sentidos opostos ao longo da linha Terra–Andrômeda.
- Os planos de simultaneidade deles cortam a linha de universo de Andrômeda em A (Alice) e B (Bob).
- Carol, em Andrômeda no evento A, anda para a Terra a 4 km/h, e o plano dela corta a Terra em C.

| Quantidade | Forma fechada | Matrizes de Lorentz | Verbete |
|---|---|---|---|
| Deslocamento por pedestre, vd/c² | 2,8618 dias | 2,8618 dias | "roughly" 3 dias (§3.2, ponto D de Ted) |
| A − B | 5,7235 dias | 5,7235 dias | "about 5 ¾ days apart" |
| C − O (Carol a 4 km/h em relação a Andrômeda) | 5,7235 dias | 5,7235 dias | "about 11 ½ days after O" |
| C − O (Carol a 4 km/h em relação a Alice) | — | 2,8618 dias | — |

A − B reproduz o verbete. C − O não. O valor do verbete é 4,02 vezes o deslocamento por pedestre e quase o dobro do nosso C − O (11,45 dias). O próprio verbete atribui ±3 dias a cada pedestre, e com esse valor C − O sai 5¾. Na leitura natural, Carol anda a 4 km/h em relação a Andrômeda e à Terra. A outra leitura testada dá 2,9 dias. Nenhuma dá 11½. O livro de Penrose não foi conferido, e não se sabe se o ponto C vem dele ou do verbete. O número não muda o argumento: ajustando as velocidades, qualquer evento futuro de O pode ser alcançado.

### 4.3 Soma de velocidades (C1c)

0,9c somado a 0,9c dá 0,994475c, tanto pela fórmula do §5 quanto pela composição de duas matrizes de Lorentz.

### 4.4 Ordem dos eventos (C2a)

- **Pares.** 4 000 pares sorteados (Δt uniforme em [−1, 1]; Δx com direção uniforme e módulo uniforme em [0, 2]) e mais 200 pares tipo luz construídos.
- **Observadores para cada par.**
  - 200 sorteados, com direção uniforme e velocidade 1 − 10^U, U uniforme em [−6, 0];
  - 242 ao longo de ±Δx, com 121 velocidades de 0 a 0,999999.

| Tipo do par | Pares | Algum observador inverte a ordem |
|---|---|---|
| Tempo | 1 009 | 0 |
| Luz | 200 | 0 |
| Espaço | 2 991 | 2 991 |

O critério fechado concordou em 4 200 de 4 200 pares. O maior desvio relativo do intervalo entre observadores foi 7,3 × 10⁻¹⁰. Esse desvio é arredondamento numérico; os observadores mais rápidos têm γ ≈ 707.

A figura 2, no centro, mostra Δt′ em função da velocidade do observador para três pares. O do tipo espaço cruza o zero na velocidade crítica 0,5c.

### 4.5 Sinal mais rápido que a luz (C2b)

**Montagem.** Usa-se c = 1.
- Um foguete passa pela Terra em t = 0, a v = 0,8.
- A Terra emite em t = 1 um sinal com u = 4, que alcança o foguete em t = 1,25, x = 1.
- O foguete responde com u = 4 no próprio referencial.

| Caminho | Chegada da resposta à Terra |
|---|---|
| Eventos no referencial do foguete, transformados de volta | t = 0,562500000000 |
| Referencial da Terra, com a soma de velocidades | t = 0,562500000000 |

No referencial da Terra, a resposta tem "velocidade" (v − u)/(1 − uv) = +1,4545: vai do evento de recepção (t = 1,25) até a Terra em t = 0,5625, andando para trás no tempo. A chegada antecede a saída se v > 2u/(1 + u²). Em 60 × 99 combinações de u ∈ [1,05; 10] e v ∈ [0,01; 0,99], a conta direta e a forma fechada concordaram em todas (figura 2, direita).

### 4.6 Gêmeos (C3a)

O caso é o de Wortel, Malin e Semon (2007, apêndice II): v = 0,6c, estrela a D = 3 anos-luz, γ = 1,25.

| Caminho | Terra | Viajante |
|---|---|---|
| Integral do tempo próprio (virada instantânea) | 10,000000 anos | 8,000000 anos |
| Sinais anuais traçados como raios de luz, contados ao reencontro | recebe 8 sinais do viajante | recebe 10 sinais da Terra |
| Fórmula de Doppler (Einstein 1905, §7; fator 0,5 na ida e 2 na volta) | 8,0000 | 10,0000 |

**Recepções.**
- O viajante recebe os sinais da Terra nas idades 2, 4, 4,5, 5, …, 8: dois na ida e oito na volta.
- A Terra recebe os do viajante em t = 2, 4, 6, 8, 8,5, 9, 9,5 e 10. Durante oito anos chegam sinais da ida, e a virada só se torna visível da Terra em t = 8.

**Virada suave.** A velocidade varia linearmente de +0,6c a −0,6c. O viajante chega com 8,068, 8,136 e 8,273 anos para viradas de 0,5, 1 e 2 anos (tempo da Terra). O tempo próprio acumula-se em todos os trechos. Nesta família específica de trajetórias, uma virada mais longa reduz um pouco a diferença de idades. A conclusão não vale para toda modificação arbitrária da trajetória.

**O salto na virada.** No evento da virada, o viajante tem 4 anos. O plano de simultaneidade do referencial de ida corta a Terra em t = 3,2. O do referencial de volta corta em t = 6,8. Lorentz e radar concordam a 10⁻⁶. O salto de 3,6 anos é 2vD/c², que é igual a 2γvD_T/c² com D_T = D/γ = 2,4 anos-luz, a distância no referencial do viajante. Wortel et al. escrevem "2γvD/c² = 2(1.8 c-year) = 3.6"; o número confere se D ali é a distância no referencial do viajante.

O salto não é uma alteração física instantânea do relógio distante. Na virada instantânea idealizada, a frequência recebida muda abruptamente de 0,5 para 2 vezes a emitida; numa virada suave, a frequência varia continuamente. O salto é uma mudança da simultaneidade atribuída na troca de referenciais inerciais, não uma mudança de convenção dentro de um mesmo referencial.

### 4.6.1 Simetria e reencontro (C3a′)

Acrescentado depois do commit d0a5737, a partir de uma objeção comum: se o movimento é relativo, por que não é a Terra que envelhece menos?

**Na ida, a situação é simétrica.** Cada gêmeo recebe os sinais do outro a cada 2,000000 anos do próprio relógio. Esse é o fator Doppler 0,5 nos dois sentidos. Enquanto os dois são inerciais, cada um atribui ao relógio do outro o ritmo 1/γ, e não há contradição: os relógios não estão juntos, e a comparação depende da simultaneidade de cada um (4.1).

**A assimetria aparece em quando cada um passa a receber o ritmo rápido.**

| | Muda para o ritmo rápido | Fração da espera em ritmo lento | Sinais lentos + rápidos |
|---|---|---|---|
| Viajante | na virada, idade 4,000000 de 8 | 50% | 2 + 8 = 10 |
| Terra | quando chega a luz da virada, t = 8,000000 de 10 | 80% | 4 + 4 = 8 |

Os ritmos são os mesmos para os dois (0,5 e 2). O que difere é a duração de cada um, e a diferença vem de só o viajante ter trocado de referencial inercial. Esses números não dependem de convenção de simultaneidade.

**Três relógios, todos inerciais.**
- O relógio A passa pela Terra a +0,6c, acertado com o relógio dela em 0, e chega à estrela marcando 4,000000000.
- Ali cruza com o relógio B, que vem a −0,6c e acerta o seu pelo de A.
- B chega à Terra marcando 8,000000000, quando a Terra marca 10.

O resultado sai por dois caminhos, a integral do tempo próprio em cada trecho e a transformação de Lorentz de cada trecho para o referencial do próprio relógio, com diferença 0. Nenhum dos três relógios acelera. A diferença de 2 anos vem da soma dos tempos próprios ao longo do caminho A + B, quebrado no cruzamento, sem termo adicional de aceleração na hipótese do relógio ideal. A leitura é transferida localmente entre dois relógios distintos: não se trata de um único relógio inercial percorrendo a trajetória quebrada. Isso é coerente com a virada suave (4.6), em que uma virada mais longa reduz a diferença, e com a hipótese do relógio (4.7).

**A descrição do próprio viajante (Einstein 1918).** Einstein respondeu a esta objeção num diálogo de 1918 [15]:
- Pela relatividade especial, os dois referenciais "keineswegs gleichberechtigte Systeme sind" ("não são de modo algum sistemas equivalentes"), porque a teoria afirma a equivalência "nur aller galileischen (unbeschleunigten) Koordinatensysteme" ("só de todos os sistemas de coordenadas galileanos, isto é, não acelerados").
- Einstein usa uma descrição em coordenadas aceleradas, com um campo gravitacional inercial durante a virada. A relatividade especial já permite descrever trajetórias aceleradas em Minkowski, por integração do tempo próprio ou coordenadas não inerciais. A introdução de um campo inercial não implica curvatura real nem exige a relatividade geral para resolver o exemplo. A descrição gravitacional histórica não foi derivada aqui.
- Einstein afirma que o adiantamento é "gerade doppelt" ("exatamente o dobro") do atraso, sem mostrar a conta.

Pelos números do C3a, na descrição do viajante o relógio da Terra avança 6,4 anos nos trechos retos, um atraso de 1,6, e 3,6 na virada: 10 no total. A razão adiantamento/atraso é 2,25. Ela é igual a γ + 1 nos dígitos impressos e tende a 2 quando v → 0 (2,005 a 0,1c; 2,0000005 a 0,001c). A razão γ + 1 é a razão do salto de simultaneidade para o atraso atribuído nos trechos inerciais, não uma derivação independente da formulação gravitacional de 1918. Com β = v/c, o salto é 2vD/c² e o atraso de referência é (2D/v)(1/γ)(1 − 1/γ); sua razão é β²γ²/(γ − 1) = γ + 1. Ela tende a 2 para β pequeno. A equivalência entre esse cálculo e o argumento histórico depende da definição do atraso e do protocolo de aceleração; a interpretação do "exatamente o dobro" permanece provisória.

A versão inglesa do Wikisource diz que, na fase 3, é U2 (o viajante) que está no potencial mais alto. A transcrição alemã do Wikisource traz U1 e informa, em nota, que o original de 1918 trazia U2 por engano; a tradução inglesa repete o engano.

### 4.7 Múons no anel do CERN (C3b)

**Dados.** Os números de Bailey et al. (1977) foram lidos em três fontes secundárias:
- **Lobo e Romero (2018):** γ ≈ 29,327, B = 1,472 T, raio 7,00 m, e "tEXP(µ−) ≈ 64.368 µs", "tEXP(µ+) ≈ 64.419 µs". Avisam que os valores "are slightly different from the theoretical values tSR(µ±) predicted by special relativity with a precision of ∼0.1%".
- **Lobo, Pfeifer e Morais (2024):** texp = 64,378 ± 0,026 µs.
- **Wortel et al. (2007):** raio de 7,00 m, v = 0,99942c e a aceleração.

Os erros de µ⁺ e µ⁻, (58) e (29), vieram inicialmente de resumos de busca da web e foram conferidos indiretamente: a média ponderada calculada com eles dá 64,3782 ± 0,0259 µs, que é o valor de Lobo, Pfeifer e Morais. Esses autores atribuem o valor aos "antimuons", mas a conta mostra que ele é compatível com a média ponderada de µ⁺ e µ⁻. Na revisão do ChatGPT, o resumo original de Bailey et al. [10], recuperado por busca no site da Nature e no registro bibliográfico SciX (https://scixplorer.org/abs/1977Natur.268..301B/abstract), confirmou os dois tempos de vida, suas incertezas e γ arredondado de 29,33. O resumo relata concordância da dilatação para µ⁺ com erro fracionário de 2 × 10⁻³ a 95% de confiança. A confirmação do resumo não substitui o exame do artigo completo.

**Comparação.** A previsão usa τ = 2,1969811(22) µs do PDG 2024, o mesmo para µ⁺ e µ⁻ (o PDG dá τ_µ⁺/τ_µ⁻ = 1,00002 ± 0,00008).

| | Medido (µs) | Medido/previsto − 1 | (Medido − previsto)/erro |
|---|---|---|---|
| Previsto γτ | 64,4309 | — | — |
| µ⁺ | 64,419 ± 0,058 | −1,8 × 10⁻⁴ | −0,20 |
| µ⁻ | 64,368 ± 0,029 | −9,8 × 10⁻⁴ | −2,17 |
| Sem dilatação | 2,1970 | — | — |

Os dois valores cumprem o critério de 2 × 10⁻³ fixado antes. O de µ⁻ fica a 2,2 erros estatísticos da previsão. A incerteza de γ não foi incluída, porque não estava nas fontes lidas. Lobo e Romero dão previsões de 64,431 µs (µ⁺) e 64,461 µs (µ⁻), feitas com os tempos de vida usados em Bailey et al. e não com o valor atual do PDG.

**Aceleração.**
- Velocidade: 0,999418c.
- Aceleração no laboratório: v²/R = 1,282 × 10¹⁶ m/s². Wortel et al. dão 1,28 × 10¹⁶ m/s².
- Aceleração própria: γ²v²/R = 1,103 × 10¹⁹ m/s², igual a 1,12 × 10¹⁸ g.
- Conferência: o momento é γβmc = 3,0968 GeV/c, e com B = 1,472 T o raio da órbita sai 7,018 m, 0,3% acima dos 7,00 m citados.

**Segundo caminho.**
- O tempo próprio de uma volta foi integrado por 2 × 10⁶ cordas da órbita circular, √(Δt² − |Δr|²/c²). Isso dá a razão entre o tempo de laboratório e o do múon, 29,327000.
- Foram sorteados 2 × 10⁶ decaimentos em tempo próprio, convertidos em tempo de laboratório. A curva de decaimento entre 30 e 600 µs foi ajustada por uma exponencial, como no experimento.
- O ajuste dá 64,393 ± 0,058 µs, a −0,65 erro do previsto (figura 4, centro).

Esta conta supõe a hipótese do relógio. O experimento a confirma; a conta não.

### 4.8 Relógios ópticos (C3c)

A 10 m/s, o desvio fracionário v²/2c² vale 5,56 × 10⁻¹⁶: 17,6 ns por ano, ou 1 segundo em 57 milhões de anos. Chou et al. (2010) usam δf/f₀ ≈ −⟨v²⟩/2c² (eq. 1) e mostram na figura 2 os pontos medidos sobre a curva teórica. Os valores não são tabelados no texto e não foram digitalizados aqui.

### 4.9 Múon atmosférico (C3d)

O caso tem números escolhidos: um múon criado a 10 km de altura, descendo a 0,998c (γ = 15,819).
- **Descrição do chão:** a descida leva 33,42 µs, e o relógio do múon anda devagar (γτ = 34,75 µs).
- **Descrição do múon:** a distância até o chão é 632 m.

| Descrição | Fração que chega ao chão |
|---|---|
| Chão: relógio lento | 0,382246 |
| Múon: distância menor | 0,382246 |
| Sorteio de 10⁶ decaimentos no referencial do múon, levados ao chão por Lorentz | 0,381972 ± 0,000486 |
| Sem relatividade | 2,47 × 10⁻⁷ |

As duas descrições dão o mesmo número porque "o múon chega ao chão antes de decair" é um fato sobre eventos, que não depende de referencial. Dilatação do tempo e contração do comprimento são o mesmo fato descrito em coordenadas diferentes.

## 5. O que é resultado físico e o que é interpretação

Classificação nos dois eixos da consolidação (seção 1).

| # | Afirmação | Estatuto | Compreensão | Onde |
|---|---|---|---|---|
| 1 | As leis da física têm a mesma forma em todos os referenciais inerciais; nenhum experimento detectou um referencial privilegiado | Estabelecida (testes até 2005, Mattingly; estado posterior não conferido) | Conceitual | 2.1, 2.7 |
| 2 | A velocidade da luz (ida e volta) é a mesma para todos os observadores inerciais | Estabelecida | Conceitual | 2.1 |
| 3 | Dados relatividade, homogeneidade e isotropia, há uma velocidade invariante, infinita (Galileu) ou finita (Einstein) | Demonstrada sob pressupostos (Pal) | Conceitual | 2.3 |
| 4 | Com a sincronia de Einstein, a simultaneidade de eventos distantes depende do referencial | Estabelecida | Técnica | 2.2, 4.1, 4.2 |
| 5 | A sincronia de Einstein é convenção | Questão em aberto (debate não resolvido, segundo Janis) | Conceitual | 2.2 |
| 6 | A ordem temporal de eventos tipo tempo ou tipo luz é a mesma para todos; a de eventos tipo espaço depende do observador | Estabelecida (resultado da teoria) | Técnica | 2.4, 4.4 |
| 7 | A relação "pode afetar" determina o grupo da teoria, a menos de translações e escala | Estabelecida (teorema; só o resumo lido) | Não estudada | 2.4 |
| 8 | Sinais mais rápidos que a luz, emitidos em qualquer referencial, permitem laços causais | Demonstrada sob pressupostos | Técnica | 2.6, 4.5 |
| 9 | O tempo próprio depende do caminho e não do referencial; a dilatação do tempo foi medida | Estabelecida | Técnica | 2.5, 4.6–4.8 |
| 10 | O ritmo de um relógio ideal não depende da aceleração | Estabelecida até ~10¹⁸ g, a 0,1% | Técnica (como pressuposto do cálculo) | 2.5, 4.7 |
| 11 | Não existe um "agora" universal | Hipótese ou interpretação. O estabelecido é mais fraco: a teoria não contém e nenhum experimento detecta um "agora" privilegiado | Conceitual | 5.1 |
| 12 | Passado, presente e futuro existem igualmente (universo-bloco) | Hipótese ou interpretação | Conceitual | 5.2 |
| 13 | O "tornar-se" pode ser definido localmente, pelo cone de luz do passado (Stein) | Hipótese ou interpretação | Conceitual | 5.2 |

### 5.1 O "agora" universal

Savitt (SEP, §3): "The special theory of relativity tells us that there is an infinity of planes of simultaneity passing through any given spacetime point and that no physical test can distinguish one from amongst the lot. What was supposedly metaphysically distinguished is physically indistinguishable."

Duas reações opostas aparecem no verbete:
- **Rucker:** a inexistência de um "agora" objetivo tornaria o universo-bloco "a well-established scientific fact".
- **Prior:** "all that physics has shown to be true or likely is that in some cases we can never know" o que está acontecendo agora.

**Dieks** (2006, citado por Savitt, §3.3) argumenta que escolher um dos planos "is tantamount to augmenting the structure of Minkowski spacetime". Para quem defende um "agora" global, ele vê um dilema:
- "If we are not going to refer to the actual material worldlines in the universe, but only to the spacetime structure itself, we have insufficient resources to fix a unique set of global nows."
- "If we do attempt to rely on the actual material worldlines, however, we will not succeed in defining global nows at all."

**Leitura desta análise.**
- A estrutura de Minkowski, sem elementos adicionais, não seleciona uma folheação de simultaneidade privilegiada. Os testes examinados não detectam um referencial inercial privilegiado. Isso é distinto de uma afirmação ontológica sobre tudo o que pode existir.
- Que um "agora" assim não exista é interpretação. Acrescentá-lo como estrutura oculta é compatível com as mesmas previsões se o acréscimo não modificar a dinâmica observável; uma estrutura adicional com acoplamentos físicos não é automaticamente indetectável.
- Teorias com um referencial privilegiado indetectável, conhecidas como neolorentzianas, são uma forma de fazer isso. Elas não foram lidas neste estudo.

### 5.2 Universo-bloco

**O argumento.** Rietdijk (1966) e Putnam (1967) argumentam, a partir da relatividade da simultaneidade, que todos os eventos são igualmente "reais" ou "fixos". Penrose dá a versão de Andrômeda (seção 4.2). Torretti chama a conclusão de "chronogeometrical determinism", e Savitt prefere "chronogeometrical fatalism" (§3). Na leitura desta análise, o argumento precisa de duas premissas que não são física:
- que o que é simultâneo a um evento real seja real para quem está nele;
- que essa relação seja transitiva entre observadores.

**A resposta de Stein** (1968, 1991; Savitt, §3.2). Stein procura uma relação "y já se tornou para x" com três propriedades:
- transitiva;
- reflexiva;
- não válida entre todos os pares.

A relação que ele encontra na estrutura de Minkowski liga cada ponto aos pontos "in or on its past light cone". Se ela representa o "tornar-se", isso é "a formal refutation of the Rietdijk-Putnam-Penrose argument". O verbete acrescenta logo: "That chronogeometric fatalism (or, the block universe) is refuted is, of course, controversial". A consequência de Stein é que "in Einstein-Minkowski space-time an event's present is constituted by itself alone". Callender recusa essa consequência e, com isso, segundo Savitt, tem de aceitar o fatalismo.

**Leitura desta análise.** A relatividade especial não decide por si só a ontologia do tempo. Ela restringe as concepções de presente ou tornar-se que pretendem preservar as simetrias de Minkowski sem estrutura extra. A proposta local de Stein é um exemplo sob premissas específicas, não uma classificação exaustiva de possibilidades. Isso confirma o item 8 da seção 4 da consolidação ("motiva o bloco, mas não o demonstra").

## 6. Efeito sobre documentos anteriores

- **onde_estamos_linguagem_simples.md, seções 3.3 e 4.**
  - Dizia: "Não há um presente único válido para o universo todo".
  - Listava como estabelecido: "Não existe um 'agora' universal".
  - Pela seção 5.1, o estabelecido é que a física não contém nem detecta um "agora" universal; que ele não exista é interpretação. A redação foi corrigida, com nota.
- **consolidacao_estudos_01_a_09.md, seção 4, item 8.** Dizia que "A relatividade mostra que não há um 'agora' universal". Passou a dizer que ela não contém nem detecta um, com nota. O restante do item ("motiva o bloco, mas não o demonstra") é confirmado pela seção 5.2.
- **hipotese_consistencia_quantica_v0.4.md, seção 6.1.** Lista como estabelecida a "ausência de simultaneidade absoluta na relatividade especial". A frase está correta se "absoluta" quiser dizer definida pela teoria ou detectável. O documento está congelado e não foi alterado.
- **A premissa da pergunta de partida**, "o tempo é uma dimensão como o espaço". Na relatividade especial, o tempo é uma das quatro coordenadas, mas entra no intervalo com sinal oposto ao das três espaciais. Disso vêm:
  - a divisão das separações em tipo tempo, tipo espaço e tipo luz;
  - a ordem invariante ao longo das direções tipo tempo (seção 2.4);
  - o fato de que a geometria lorentziana difere da euclidiana: para trajetórias futuras tipo tempo em Minkowski entre dois eventos fixos, a linha inercial retilínea maximiza o tempo próprio. No referencial em que os extremos têm a mesma posição, τ = ∫dt√(1 − v(t)²/c²) ≤ Δt, com igualdade para a linha em repouso nesse referencial. Comprimentos espaciais também podem depender do caminho; não é essa a distinção.

  Uma curva regular de classe C¹ com tangente tipo tempo em Minkowski não troca de orientação temporal. Com c²(dt/dλ)² > |dx/dλ|², dt/dλ não se anula; por continuidade da tangente, seu sinal não muda num intervalo conexo. A mera continuidade da curva, sem condições sobre a tangente, não basta. A orientação é escolhida inicialmente, não derivada pela métrica. A premissa vale, portanto, só em parte: o tempo é uma dimensão, mas não como as do espaço. Não se tira aqui nenhuma conclusão sobre a hipótese do projeto.

## 7. Métodos numéricos e verificação

Código: calculos_fundamentos_01.py (Python 3.14, NumPy 2.5.5, Matplotlib 3.11.2), com sementes fixas. A execução leva cerca de 11 s, regenera as figuras e imprime os números das tabelas.

| Seção | Caminho 1 | Caminho 2 | Concordância |
|---|---|---|---|
| 4.1 | Matriz de Lorentz | Radar: raios de luz achados por bisseção e relógio pela integral do tempo próprio | 4 × 10⁻¹⁶ |
| 4.2 | Forma fechada vd/c² | Matrizes de Lorentz e bisseção sobre as linhas de universo | Iguais nos dígitos impressos |
| 4.3 | Fórmula do §5 | Produto de matrizes | Iguais a 10⁻⁶ |
| 4.4 | Matrizes aplicadas a cada par (442 observadores por par) | Critério fechado \|Δx\| > c\|Δt\| | 4 200 de 4 200 |
| 4.5 | Eventos no referencial do foguete | Soma de velocidades no referencial da Terra | 10⁻¹² |
| 4.6 | Integral do tempo próprio | Raios de luz contados; fórmula de Doppler; radar para o salto | 10⁻⁶ ano; contagens iguais |
| 4.6.1 | Integral do tempo próprio por trecho (três relógios); números do C3a (razão) | Lorentz por trecho; forma fechada γ + 1 | 0; iguais a 12 casas |
| 4.7 | γτ | Tempo próprio por cordas da órbita + sorteio + ajuste | 29,327000; 0,65 erro |
| 4.9 | Fórmula no chão e no múon | Sorteio levado por Lorentz | 0,6 erro |

**Mudanças depois da primeira execução.**
1. Na primeira execução do C2a, a concordância foi de 4 192 em 4 200. A varredura ao longo de Δx só usava um sentido, e os pares com Δt < 0 dependiam dos observadores sorteados. Com os dois sentidos, a concordância passou a 4 200 em 4 200. Foi um erro de programação; o critério não mudou.
2. No C1b, depois da divergência em C − O, acrescentou-se a segunda leitura (Carol a 4 km/h em relação a Alice) para conferir se alguma leitura dava 11½. Nenhuma dá.
3. Depois do commit d0a5737, acrescentou-se o C3a′ (4.6.1), com critério escrito antes de rodar. A parte nova só acrescenta linhas à saída; as linhas anteriores e as quatro figuras ficaram idênticas.

### 7.1 Revisão do ChatGPT (1º/12/2026)

Revisão conceitual e documental posterior à inclusão da seção 4.6.1, tomando como base o commit 082545f. Os nove itens da nota ao ChatGPT foram examinados.

- **1, 3 e 5 — presente, sincronização e ontologia:** distingue-se a ausência de estrutura privilegiada em Minkowski de uma afirmação metafísica de inexistência. Ressalvam-se as hipóteses do argumento de Rietdijk–Putnam–Penrose, a proposta de Stein e o caráter condicional da indetectabilidade de estrutura adicional. Não se fez uma revisão dos trabalhos filosóficos originais.
- **2 — Andrômeda:** conferido o §3 de Savitt [8]. Em coordenadas do referencial Terra–Andrômeda, com O = (0,0), A = (vd/c²,d); Carol com velocidade −v atribui simultaneidade a C na Terra em t_C = t_A + vd/c² = 2vd/c². Com v = 4 km/h e d = 2 × 10¹⁹ km, são cerca de 5,72 dias, e não os 11,5 do verbete. É uma discrepância para a geometria explicitada, não uma refutação do argumento filosófico; o livro de Penrose não foi consultado.
- **4 — Pal:** o preprint HTML [3] confirma que a derivação admite as versões de Galileu e Einstein. Simetria não exige uma velocidade invariante finita.
- **6 — geometria:** acrescentadas as condições da prova da orientação de uma curva tipo tempo e da maximização do tempo próprio em Minkowski. Corrigida a descrição da superfície e do interior do cone de luz na versão simples.
- **7 — múons:** números e erro fracionário publicados confirmados no resumo de [10]; artigo integral e propagação completa das incertezas não conferidos.
- **8 — profundidade:** acrescentadas as derivações de contração longitudinal e Doppler (§2.6.1), sem novos scripts ou figuras. Quadrivetores, energia-momento e revisão moderna dos testes de Lorentz ficam para aprofundamento conforme necessário.
- **9 — gêmeos:** simetria da ida e contagem de sinais mantidas. Distingue-se a transferência de leitura entre três relógios de uma única trajetória inercial; a relatividade especial trata observadores acelerados. A razão γ + 1 foi explicitada algebricamente; a interpretação da frase de Einstein de 1918 não foi confirmada.

Não foram reexecutadas as simulações nem alterados os resultados numéricos. A conferência externa nesta revisão limitou-se ao texto de Einstein de 1905 (tradução HTML), ao verbete de Savitt, ao preprint de Pal e ao resumo de Bailey et al. Não houve revisão por físico. O escopo de Fundamentos 01 permanece independente da hipótese e dos estudos futuros.

## 8. Limitações

- **Conteúdo de livro-texto.** Nada aqui é novo. Os exemplos são idealizados: virada instantânea, sinais pontuais, órbita perfeitamente circular.
- **Fontes secundárias para o CERN.** O artigo integral de Bailey et al. (1977) não foi lido: a Nature exige assinatura, e o registro do CERN estava protegido contra acesso automático. Os números vêm de Lobo e Romero (2018), de Lobo, Pfeifer e Morais (2024) e de Wortel et al. (2007), e os erros (58) e (29) vêm de resumos de busca. A conferência pela média ponderada (4.7) os apoia. A revisão posterior confirmou os valores no resumo original, mas não substitui a leitura integral. A incerteza de γ não foi incluída.
- **Leitura dos textos clássicos.** Einstein (1905) e Minkowski (1908) foram lidos em traduções inglesas, por uma ferramenta que devolve citações de até 125 caracteres; frases longas aparecem em fragmentos. Na página de Minkowski, o sinal de raiz da fórmula de dτ se perdeu.
- **Filosofia.** Foram lidos só dois verbetes da Stanford Encyclopedia. Putnam, Rietdijk, Stein, Dieks, Callender e Penrose são citados por meio de Savitt. As interpretações neolorentzianas não foram lidas.
- **Resumos apenas.** Zeeman (1964) e Benford et al. (1970).
- **Einstein (1918).** Lido na tradução inglesa do Wikisource e conferido, nos trechos citados, na transcrição alemã do Wikisource, não no fac-símile. A descrição pela relatividade geral (4.6.1) é relatada, não refeita: a relatividade geral não foi estudada.
- **Atualidade.** O estado dos testes de invariância de Lorentz depois de 2005 não foi conferido.
- **Andrômeda.** A divergência no ponto C pode vir de uma leitura errada da geometria do exemplo, embora duas leituras tenham sido testadas e o próprio verbete dê ±3 dias por pedestre.
- **Mesma autoria e sem revisão.** Os dois caminhos de cada cálculo foram feitos pelo mesmo agente, um modelo de linguagem; a concordância entre eles pega erro de programação, mas não erro de montagem comum aos dois. Nenhum físico revisou.

## 9. Conclusões

- A relatividade especial estabelece:
  - a equivalência dos referenciais inerciais;
  - uma velocidade invariante finita na relatividade einsteiniana; as simetrias usadas por Pal admitem também a alternativa galileana, e a escolha e o valor da constante são empíricos;
  - a estrutura de cones de luz, com ordem temporal invariante entre eventos que podem se afetar;
  - o tempo próprio, que depende do caminho e não do referencial.

  A dilatação do tempo foi medida de velocidades inferiores a 10 m/s a cerca de 0,9994c. Os múons dão suporte à hipótese do relógio nas acelerações examinadas (aproximadamente 10¹⁸ g), com concordância da ordem de 10⁻³; o resumo original reporta 2 × 10⁻³ a 95% de confiança para µ⁺. Não é um limite universal para todos os relógios.
- A simultaneidade de eventos distantes depende de um procedimento. Com o de Einstein, ela depende do referencial. Se o procedimento é convenção é debate em aberto.
- Não há na teoria, nem nos experimentos, um "agora" privilegiado. Afirmar que não existe nenhum é interpretação, assim como o universo-bloco e as alternativas a ele.
- Sinais controláveis superluminais disponíveis reciprocamente nos referenciais inerciais permitem construir laços causais nas hipóteses do exemplo. O resultado é condicional.
- Os cálculos reproduzem os números publicados, com uma exceção registrada: o ponto C do exemplo de Andrômeda no verbete de Savitt (4.2).
- Dois documentos do projeto foram corrigidos num ponto: o estatuto da afirmação "não existe um 'agora' universal".

## 10. Referências

Conferidas em 1º/12/2026. Indica-se o que foi lido de cada uma.

- [1] EINSTEIN, A. Zur Elektrodynamik bewegter Körper. Annalen der Physik, 322 (4ª série, vol. 17), 891–921, 1905. https://doi.org/10.1002/andp.19053221004. Tradução inglesa "On the Electrodynamics of Moving Bodies", edição da Fourmilab: https://www.fourmilab.ch/etexts/einstein/specrel/www/ (texto integral da tradução, lido por ferramenta que devolve citações curtas)
- [2] MINKOWSKI, H. Raum und Zeit. Conferência de 21/9/1908, publicada em 1909. Tradução inglesa de M. N. Saha (1920), "Space and Time", no Wikisource: https://en.wikisource.org/wiki/Translation:Space_and_Time (texto integral, lido por ferramenta que devolve citações curtas)
- [3] PAL, P. B. Nothing but relativity. European Journal of Physics, 24, 315–319, 2003. https://doi.org/10.1088/0143-0807/24/3/312 — arXiv:physics/0302045 (v1 lido na íntegra)
- [4] ZEEMAN, E. C. Causality implies the Lorentz group. Journal of Mathematical Physics, 5, 490–493, 1964. https://doi.org/10.1063/1.1704140 (só o resumo, pela base OpenAlex)
- [5] BENFORD, G. A.; BOOK, D. L.; NEWCOMB, W. A. The tachyonic antitelephone. Physical Review D, 2, 263–265, 1970. https://doi.org/10.1103/PhysRevD.2.263 (só o resumo)
- [6] MATTINGLY, D. Modern tests of Lorentz invariance. Living Reviews in Relativity, 8, 5, 2005. https://doi.org/10.12942/lrr-2005-5 — arXiv:gr-qc/0502097v2 (introdução e seção 8 lidas)
- [7] JANIS, A. Conventionality of Simultaneity. Stanford Encyclopedia of Philosophy, revisão de 21/7/2018. https://plato.stanford.edu/entries/spacetime-convensimul/ (lido na íntegra, por ferramenta que devolve citações curtas)
- [8] SAVITT, S. Being and Becoming in Modern Physics. Stanford Encyclopedia of Philosophy, revisão de 6/10/2021. https://plato.stanford.edu/entries/spacetime-bebecome/ (seções 3 a 3.3 lidas no texto integral; seções 1 e 2 em parte)
- [9] CHOU, C. W.; HUME, D. B.; ROSENBAND, T.; WINELAND, D. J. Optical clocks and relativity. Science, 329, 1630–1633, 2010. https://doi.org/10.1126/science.1192720 — cópia do NIST: https://tf.nist.gov/general/pdf/2447.pdf (texto integral; pontos da figura 2 não digitalizados)
- [10] BAILEY, J. et al. Measurements of relativistic time dilatation for positive and negative muons in a circular orbit. Nature, 268, 301–305, 1977. https://doi.org/10.1038/268301a0 (artigo integral não lido; valores inicialmente obtidos por [11] a [13] e resumos de busca, depois confirmados no resumo original, §7.1)
- [11] WORTEL, S.; MALIN, S.; SEMON, M. D. Two examples of circular motion for introductory courses in relativity. American Journal of Physics, 75, 1123–1133, 2007. arXiv:gr-qc/0703090 (texto integral do preprint)
- [12] LOBO, I. P.; ROMERO, C. Experimental constraints on the second clock effect. Preprint submetido à Physics Letters B, 2018. arXiv:1807.07188 (texto integral do preprint; a publicação não foi conferida)
- [13] LOBO, I. P.; PFEIFER, C.; MORAIS, P. H. Experimental bounds on deformed muon lifetime dilation. Preprint submetido à Physics Letters B, 2024 (v3 de 2025). arXiv:2406.05150 (lida a seção com os dados do CERN; a publicação não foi conferida)
- [14] NAVAS, S. et al. (Particle Data Group). Review of Particle Physics. Physical Review D, 110, 030001, 2024. Tabela de léptons: https://pdg.lbl.gov/2024/tables/rpp2024-sum-leptons.pdf (vida média e massa do múon)
- [15] EINSTEIN, A. Dialog über Einwände gegen die Relativitätstheorie. Die Naturwissenschaften, 6 (48), 697–702, 1918. https://doi.org/10.1007/BF01495132. Transcrição alemã: https://de.wikisource.org/wiki/Dialog_über_Einwände_gegen_die_Relativitätstheorie (trecho sobre os relógios lido, com a nota que corrige U2 para U1). Tradução inglesa: https://en.wikisource.org/wiki/Translation:Dialog_about_Objections_against_the_Theory_of_Relativity (lida do início até a discussão sobre o campo gravitacional ser "fictício"). Dados bibliográficos conferidos na base OpenAlex. Acrescentada depois do commit d0a5737.
- Citados por meio de [8], não lidos: RIETDIJK, C. W. A rigorous proof of determinism derived from the special theory of relativity. Philosophy of Science, 33, 341–344, 1966. PUTNAM, H. Time and physical geometry. Journal of Philosophy, 64, 240–247, 1967. STEIN, H. On Einstein–Minkowski space-time. Journal of Philosophy, 65, 5–23, 1968. STEIN, H. On relativity theory and openness of the future. Philosophy of Science, 58, 147–167, 1991. DIEKS, D. Becoming, relativity and locality. In: DIEKS, D. (ed.). The Ontology of Spacetime. Amsterdam: Elsevier, 2006. PENROSE, R. The Emperor's New Mind. Oxford University Press, 1989.
- Citados por meio de [7], não lidos: MALAMENT, D. Causal theories of time and the conventionality of simultaneity. Noûs, 11, 293–300, 1977.
- Citados por meio de [3], não lidos: LÉVY-LEBLOND, J.-M. One more derivation of the Lorentz transformation. American Journal of Physics, 44, 271–277, 1976. MERMIN, N. D. Relativity without light. American Journal of Physics, 52, 119–124, 1984.
- Documentos do projeto: consolidacao_estudos_01_a_09.md (seções 1, 4, 5, 7 e 8), treplica_chatgpt_consolidacao_01_a_09.md (seção 6), onde_estamos_linguagem_simples.md (seções 3.3 e 4).
