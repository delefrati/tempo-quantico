# Estudo 08 — Síntese: estatuto da hipótese após os Estudos 01 a 07 e modelo integrador

**Versão técnica.** A versão em linguagem simples está em estudo_08_o_que_sobrou.md.

28 de novembro de 2026 | Documento de estudo, não revisado por pares. Redigido por Claude (Anthropic) dentro do projeto *tempo quântico*; cálculos descritos na seção 9.

## Resumo

Consolidam-se os resultados dos Estudos 01 a 07 e classificam-se a hipótese central H, as proposições H1 a H6 e as questões Q1 a Q7 do documento-base (versão 0.4.1) segundo os critérios da sua seção 8.1. Para verificar a compatibilidade mútua dos resultados e separar pressupostos de consequências, constrói-se um modelo integrador: um estado estacionário de Page e Wootters com relógio de 13 posições, um qubit e três células de memória. Cinco resultados são obtidos, cada um por dois métodos independentes. (i) As probabilidades das oito histórias registradas coincidem nas descrições por estado estacionário, por histórias e sequencial, com diferença máxima de 3,9 × 10⁻¹⁶, e com uma simulação de 10⁶ rodadas. (ii) Com registros, o funcional de decoerência é diagonal; sem registros, o maior termo fora da diagonal é 9/64 e a regra de soma falha (0,4687 contra 0,7500). (iii) O mesmo vínculo admite soluções com a memória em estado padrão no primeiro ou no último tique, com orientações opostas dos registros. (iv) Uma intervenção com a fronteira mantida altera apenas os registros do lado oposto à fronteira. (v) Das 64 combinações de história e conteúdo da memória, as 56 inconsistentes têm peso nulo. No modelo, a evolução condicionada, o caráter definido das histórias, a orientação dos registros e a da intervenção são consequências; a ordenação do relógio, a fronteira, o mecanismo de registro e a medida de probabilidade são pressupostos. Conclusão: a versão mínima de H classifica-se como interpretação empiricamente equivalente à teoria usual; a versão forte permanece em aberto, pois todos os formalismos examinados pressupõem alguma ordem; H6 permanece em aberto.

## 1. Objeto e método

**Objeto.** A hipótese central H, as proposições auxiliares H1 a H6, as questões Q1 a Q7 e as alternativas A, B e C do documento-base (hipotese_consistencia_quantica_v0.4.md, seções 3, 6.3 e 8.2).

**Critérios.** Os da seção 8.1 do documento-base: rejeitar uma versão que implique contradições internas ou previsões incompatíveis com experimentos; restringi-la se depender de condições adicionais; classificá-la como interpretação empiricamente equivalente se não produzir diferenças observáveis; considerá-la em aberto se faltarem definições ou derivações essenciais.

**Método.** (a) Consolidação dos resultados e limitações dos Estudos 01 a 07. (b) Construção de um modelo que reúne o vínculo de Page e Wootters (Estudo 03), os registros e o funcional de decoerência (Estudo 04), a orientação dos registros por fronteira (Estudo 05), a intervenção (Estudo 06) e os pesos de histórias de pontos fixos (Estudo 07). (c) Classificação. Não há literatura nova: as fontes são as dos estudos anteriores.

## 2. Modelo integrador

### 2.1 Definição

Relógio C com N_C = 13 posições |k⟩, k = 0, …, 12; qubit S; memória M de três qubits, M₁, M₂ e M₃. A cada tique, S sofre a rotação u = e^{−iθσ_x/2}, com θ = π/9. Nos tiques 3, 6 e 9, uma porta CNOT copia σ_z de S na célula correspondente:

V_k = u ⊗ 1 para k ∉ {3, 6, 9}; V_k = CNOT_{S→M_j}(u ⊗ 1) para k = 3j.

Hamiltoniano de propagação, como no Estudo 03 (seção 4.4):

H_prop = ½ Σ_{k=1}^{12} [(|k−1⟩⟨k−1| + |k⟩⟨k|) ⊗ 1 − |k⟩⟨k−1| ⊗ V_k − |k−1⟩⟨k| ⊗ V_k†].

O vínculo é H_prop|Ψ⟩ = 0. O núcleo é formado pelos estados de história

|Ψ(φ)⟩ = N_C^{−1/2} Σ_k |k⟩ ⊗ V_k ⋯ V_1 φ, φ ∈ ℋ_S ⊗ ℋ_M.

Numericamente: dimensão total 208; dim ker H_prop = 16 = dim(ℋ_S ⊗ ℋ_M); primeiro autovalor não nulo 0,0291 = 1 − cos(π/13). A probabilidade de inversão de σ_z entre marcas consecutivas é q = sin²(3θ/2) = 1/4.

### 2.2 Três descrições

Seja h = (a₁, a₂, a₃) o valor de σ_z de S nos tiques 3, 6 e 9.

- **Estacionária.** P(m | k) é a distribuição da memória no estado condicionado à leitura k do relógio, ⟨k|Ψ⟩.
- **Por histórias.** Operadores de classe C_h = F P_{a₃} G₃ P_{a₂} G₂ P_{a₁} G₁, com G_j o produto dos V_k entre marcas, F o produto dos três últimos e P_a projetores sobre S. Funcional de decoerência D(h, h′) = ⟨C_{h′}φ₀|C_hφ₀⟩. Alternativamente, a medida de histórias de pontos fixos do Estudo 07, Π_j |⟨a_j|u³|a_{j−1}⟩|², com a₀ = ↑.
- **Sequencial.** Regra de Born e colapso em cada marca: p(h) = Π_j [q se a_j ≠ a_{j−1}, 1 − q caso contrário].

### 2.3 Fronteiras e intervenção

- **Solução 𝓕:** o estado no tique 0 é |↑⟩|000⟩.
- **Solução 𝓑:** o estado no tique 12 é |↑⟩|000⟩.
- **Intervenção:** substitui-se V₅ por (σ_x ⊗ 1)V₅, mantendo-se o estado de fronteira e recalculando-se a solução.

## 3. Resultados

### 3.1 Equivalência das três descrições

Ver fig1_tres_descricoes.png.

| h | Valor exato | Estacionária (k = 12) | Por histórias, D(h, h) | Simulação sequencial |
|---|---|---|---|---|
| ↑↑↑ | 27/64 | 0,421875 | 0,421875 | 0,421498 |
| ↑↑↓ | 9/64 | 0,140625 | 0,140625 | 0,140209 |
| ↑↓↑ | 3/64 | 0,046875 | 0,046875 | 0,047182 |
| ↑↓↓ | 9/64 | 0,140625 | 0,140625 | 0,141369 |
| ↓↑↑ | 3/64 | 0,046875 | 0,046875 | 0,046817 |
| ↓↑↓ | 1/64 | 0,015625 | 0,015625 | 0,015626 |
| ↓↓↑ | 3/64 | 0,046875 | 0,046875 | 0,046673 |
| ↓↓↓ | 9/64 | 0,140625 | 0,140625 | 0,140626 |

| Grandeza | Valor |
|---|---|
| ‖H_prop\|Ψ_𝓕⟩‖ | 8,2 × 10⁻¹⁷ |
| Sobreposição entre a construção direta e a projeção no núcleo | 1,000000000000 |
| Diferença máxima, estacionária × sequencial | 3,9 × 10⁻¹⁶ |
| Diferença máxima, D(h, h) × sequencial | 3,9 × 10⁻¹⁶ |
| Diferença máxima, medida de pontos fixos × sequencial | 3,3 × 10⁻¹⁶ |
| Simulação (10⁶ rodadas), desvio máximo | 2,14 erros-padrão |
| Distribuição da memória em cada tique × marginais sequenciais | 3,9 × 10⁻¹⁶ |

A última linha é a verificação de dois tempos por registro interno, introduzida no Estudo 03 em resposta à objeção de Kuchař: em cada leitura k, as células já escritas têm a distribuição conjunta das medições sequenciais anteriores.

### 3.2 Registros e decoerência

Ver fig2_caderno_e_historias.png.

| Grandeza | Com registros | Sem registros (V_k = u ⊗ 1) |
|---|---|---|
| Maior \|D(h, h′)\|, h ≠ h′ | 0 | 0,1406 = 9/64 |
| P(σ_z = ↓ em k = 12), cálculo direto | 0,4687 = 15/32 | 0,7500 = sin²(2π/3) |
| Idem, pela soma Σ_h D(h, h) \|⟨↓\|u³\|a₃⟩\|² | 0,4687 | 0,4687 |

Sem registros, D foi calculado também pelo produto de amplitudes, D(h, h′) = δ_{a₃a₃′} A_h A*_{h′}, com A_h = ⟨a₃|u³|a₂⟩⟨a₂|u³|a₁⟩⟨a₁|u³|↑⟩; diferença máxima entre os dois métodos: 5,6 × 10⁻¹⁷. Com registros, os estados da memória associados a histórias distintas são ortogonais, e D é exatamente diagonal.

Sem registros, as histórias não formam uma família consistente, e a regra de soma falha em 28 pontos percentuais. É o resultado da seção 3.1 do Estudo 04 e, na linguagem do Estudo 07, a diferença entre histórias com e sem pontos fixos intermediários.

### 3.3 Fronteira e orientação dos registros

Ver fig3_ponta_em_branco.png, painel esquerdo.

| Grandeza | 𝓕 | 𝓑 |
|---|---|---|
| ‖H_prop\|Ψ⟩‖ | 8,2 × 10⁻¹⁷ | 8,2 × 10⁻¹⁷ |
| Sobreposição, construção direta × projeção no núcleo | 1,000000000000 | 1,000000000000 |
| Células em estado misto, por tique k = 0, …, 12 | 0 0 0 1 1 1 2 2 2 3 3 3 3 | 3 3 3 2 2 2 1 1 1 0 0 0 0 |
| Entropia das células escritas (bits) | 0,8113; 0,9544; 0,9887 em k = 12 | 0,9887; 0,9544; 0,8113 em k = 0 |

|⟨Ψ_𝓕|Ψ_𝓑⟩| = 0,5625 = 9/16. O número de células escritas em 𝓑 no tique k é igual ao de 𝓕 no tique 11 − k. As entropias são h₂(1/4), h₂(3/8) e h₂(7/16), com h₂ a entropia binária.

As duas soluções pertencem ao núcleo do mesmo H_prop. Em 𝓕, o estado condicionado a k contém registros dos tiques menores; em 𝓑, dos tiques maiores. A orientação é fixada pelo vetor escolhido no núcleo. É o resultado da seção 3.3 do Estudo 05, com outros parâmetros.

### 3.4 Intervenção

Ver fig3_ponta_em_branco.png, painel direito. Probabilidade de cada célula registrar ↓, lida no tique em que as três estão escritas (k = 12 em 𝓕, k = 0 em 𝓑):

| Solução | Caso | M₁ (tique 3) | M₂ (tique 6) | M₃ (tique 9) |
|---|---|---|---|---|
| 𝓕 | Sem intervenção | 1/4 | 3/8 | 7/16 |
| 𝓕 | σ_x em k = 5 | 1/4 | 5/8 | 9/16 |
| 𝓑 | Sem intervenção | 7/16 | 3/8 | 1/4 |
| 𝓑 | σ_x em k = 5 | 9/16 | 3/8 | 1/4 |

Segundo método: cadeia de probabilidades p_j = p_{j−1}(1 − f_j) + (1 − p_{j−1})f_j, com f_j = q, ou 1 − q no trecho que contém a intervenção, percorrida a partir da fronteira. Diferença máxima: 4,4 × 10⁻¹⁶.

Em 𝓕 mudam os registros dos tiques posteriores à intervenção; em 𝓑, o do tique anterior. Nos dois casos, mudam os registros do lado oposto à fronteira, que são os ainda não escritos no tique 5. É a versão quântica do resultado da seção 3.4 do Estudo 06. O conteúdo do resultado está na definição de intervenção: o que se mantém fixo é a fronteira.

### 3.5 Histórias e conteúdo da memória

Peso conjunto w(h, m) = ‖(1_S ⊗ P_m) C_h φ₀‖², com m o conteúdo da memória em k = 12. Das 64 combinações, 8 têm peso não nulo, todas com m = h; a soma dos pesos é 1,000000000000. Segundo método: medida de pontos fixos do Estudo 07 com pontos fixos na base completa de S ⊗ M nas três marcas e no último tique; diferença máxima 5,6 × 10⁻¹⁷.

O peso nulo das 56 combinações inconsistentes decorre da dinâmica unitária. Não há regra de seleção adicional.

### 3.6 Balanço do modelo

| Elemento | Estatuto no modelo | Estudo de origem |
|---|---|---|
| Lei reversível V_k | Pressuposto | 03 |
| Vínculo H_prop\|Ψ⟩ = 0 (ausência de parâmetro temporal externo) | Pressuposto | 03 |
| Ordenação das posições do relógio (estrutura de cadeia de H_prop) | Pressuposto | 03 |
| Estado de fronteira (memória em estado padrão numa extremidade) | Pressuposto | 05 |
| Mecanismo de registro (portas CNOT) | Pressuposto | 04, 05 |
| Medida de probabilidade (norma ao quadrado) | Pressuposto | 07 |
| Evolução de S condicionada à leitura do relógio | Consequência | 03 |
| Equivalência das descrições estacionária, por histórias e sequencial | Consequência | 03, 04 |
| Família de histórias consistente | Consequência dos registros | 04 |
| Registros de um único lado de cada tique | Consequência da fronteira | 05 |
| Efeito de intervenções restrito ao lado oposto à fronteira | Consequência da fronteira, dada a definição de intervenção | 06 |
| Peso nulo de histórias inconsistentes com os registros | Consequência da dinâmica | 07 |
| Origem da fronteira | Não tratada | — |
| Origem da ordenação | Não tratada | — |
| Realização de uma história ou de todas | Não decidida pelo modelo | — |
| Critério físico para o que constitui registro | Não tratado | — |

## 4. Avaliação das proposições

| Proposição | Resultado | Classificação | Estudos |
|---|---|---|---|
| H, versão mínima (descrição global, com ordem causal admitida) | Realizada por construções explícitas, com as estatísticas da teoria usual | Interpretação empiricamente equivalente | 03, 04, 07, 08 |
| H, versão forte (ordem causal não fundamental) | Sem formalismo que não pressuponha alguma ordem | Em aberto | 03, 06, 07 |
| H1, histórias completas | Soma sobre histórias equivalente à evolução sequencial em dimensão finita. Histórias de geometria não foram examinadas | Sustentada no domínio examinado | 04 |
| H2, restrições globais | Formalismo de duas fronteiras com condição final trivial, vínculo de Page e Wootters e formulação de pontos fixos reproduzem a teoria usual. Uma condição final não trivial imposta como lei alteraria as estatísticas | Sustentada como representação; restrita no caso não trivial | 03, 04, 07 |
| H3, observadores internos | Relógios e registros tratados como subsistemas; perguntas de dois tempos respondidas por registros internos | Sustentada nos modelos | 03, 05 |
| H4, consistência | Não é necessário um filtro de histórias: a dinâmica atribui peso nulo às inadmissíveis, e as condições de validade das matrizes de processo excluem laços contraditórios | Reformulada | 04, 06, 07 |
| H5, emergência | Evolução efetiva, orientação dos registros e da intervenção são recuperadas, dadas uma ordenação e uma fronteira. A ordem não é recuperada | Restrita | 03, 05, 06, 08 |
| H6, registros e assimetria causal | Avaliação negativa do Estudo 05 retirada após a leitura integral de Adlam (2023). A formulação de pontos fixos não a resolve | Em aberto | 05, 06, 07 |

Nenhuma versão foi rejeitada pelo primeiro critério: não se encontraram contradições internas nem previsões incompatíveis com experimentos. Duas intuições iniciais já tinham sido retiradas na versão 0.1 do documento-base. A associação com partículas virtuais foi excluída por falta de mecanismo e de evidência. A destruição de universos contraditórios foi substituída pelo peso nulo de histórias inadmissíveis, por não ser necessária e por exigir a definição de um metatempo.

## 5. Estado das questões

- **Q1, distribuição de eventos no tempo.** Existem distribuições operacionais de tempo de chegada e de leitura de relógios, e interferência entre alternativas temporais foi observada. Não há uma distribuição universal de presença no tempo. O análogo temporal da posição de uma partícula é a leitura de um relógio (Estudos 01 e 03).
- **Q2, descrição global e dinâmica sequencial.** Nos formalismos examinados, as estatísticas coincidem (Estudos 03, 04 e 07; seção 3.1). Uma condição final não trivial imposta como lei daria diferenças, sem evidência (Estudo 04). A questão ontológica não é decidida por esses resultados.
- **Q3, noção de consistência.** Quatro noções distintas foram identificadas: amplitude nula pela dinâmica (Estudo 07); consistência de famílias de histórias, assegurada por registros (Estudo 04); validade de matrizes de processo (Estudo 06); e restrição sobre a estrutura modal, em Adlam (Estudo 06). Nenhuma requer um filtro adicional de histórias.
- **Q4, relógios e registros internos.** Relógio ideal no mecanismo de Page e Wootters; registros a partir de um estado padrão e de uma fronteira (Estudos 03 e 05). Relógios realistas e o contexto cosmológico permanecem em aberto.
- **Q5, causalidade emergente e pressuposta.** Recuperados nos modelos: evolução efetiva, caráter definido de histórias e de ordens por registro, orientação dos registros e da intervenção. Pressupostos: a ordenação temporal ou causal em algum nível, a fronteira e a medida de probabilidade (seção 3.6).
- **Q6, sinalização retroativa e seta termodinâmica.** A ausência de sinalização retroativa é teorema para operações que preservam o traço (Estudo 04). A seta termodinâmica entra por uma condição de contorno, a Hipótese do Passado (Estudo 05). A formulação de pontos fixos não a deriva (Estudo 07).
- **Q7, distinção empírica.** Não há distinção entre as alternativas A e B. As condições que alterariam o quadro estão na seção 7.

## 6. Alternativas A, B e C

A seção 6.3 do documento-base distingue: (A) dinâmica sequencial fundamental; (B) descrição global com relações causais internas fundamentais; (C) estrutura global em que a própria ordem causal é derivada.

- A e B são empiricamente equivalentes nos formalismos examinados. Os resultados sustentam B como representação e não a favorecem sobre A.
- C não foi demonstrada nem refutada. A literatura examinada dispensa a ordem global e mantém a ordem local (Estudo 06). A sugestão mais concreta encontrada é a de uma teoria que admita todos os processos livres de contradição e na qual apenas os causais sobrevivam num limite apropriado (Adlam, Estudo 06).
- Dentro de B, a leitura em que todas as histórias são realizadas tem formulação publicada e herda o problema da probabilidade das teorias de muitos mundos. A leitura em que uma história se realiza não tem esse problema e conserva o problema usual da medição (Estudo 07).

## 7. Condições que alterariam as conclusões

Nenhuma foi observada.

- Desvios das estatísticas quânticas atribuíveis a uma condição final não trivial (Estudo 04).
- Violação de uma desigualdade causal por um processo físico (Estudo 06).
- Ordem temporal indefinida entre eventos na presença de massas em superposição (Estudo 06).
- Decoerência atribuível a relógios de resolução finita ou em interação (Estudo 03).
- Influência sobre o passado, mesmo estatisticamente pequena, que a tese de Adlam exclui (Estudo 06).

## 8. Registro de correções ao longo do projeto

- **Primeira avaliação do documento-base.** Três afirmações excessivas, retiradas na resposta à versão 0.2: que uma restrição que exclui histórias nunca seria empiricamente equivalente (o resultado demonstrável é mais restrito); o enunciado do teorema de Pauli; e a relação entre H e a equação de Wheeler–DeWitt.
- **Versão 0.3, seção 7.** A condição ρ_f ∝ I foi apresentada como necessária e suficiente para recuperar as estatísticas usuais, com um mecanismo incorreto. Um contraexemplo apontado pelo ChatGPT mostrou que é apenas suficiente. Corrigido na versão 0.4; o critério exato de invisibilidade da fronteira foi acrescentado na 0.4.1.
- **Influência causal quântica.** A medida de Cotler et al. [14] foi associada a comutadores. Ela é definida por média de Haar e depende do estado, e não herda a identidade de simetria dos comutadores. Corrigido nas versões 0.4 e 0.4.1.
- **Estudo 01.** O período das franjas foi medido inicialmente por máximos, deslocados pela envoltória. E a versão simples indicava σ = 2,2 como largura ótima, quando o ótimo é σ = 3,16. Ambos corrigidos.
- **Estudo 05.** A conclusão de que H6 podia ser retirada apoiava-se na leitura de resumos. Foi retirada depois da leitura integral de Adlam (2023), no Estudo 06.
- **Estudo 06.** Uma premissa sobre o artigo de Chiribella (2012) e o postulado de purificação estava parcialmente errada e foi corrigida antes da redação. O limite de ordem fixa de 0,9288 não equivale ao valor de 50% da ordem sorteada, e a legenda do gráfico foi ajustada. Duas citações inexatas foram corrigidas.
- **Estudo 05, referência.** A réplica de Maccone existe apenas como preprint.
- **Estudo 07.** O primeiro cálculo da montagem de Maudlin usava uma variante simplificada, diferente da do artigo. Foi substituído pela montagem de Ridley e Adlam antes da redação.
- **Versões simples, após a revisão do ChatGPT (revisao_chatgpt_pos_estudo_08.md).** Quatro formulações diziam mais do que os cálculos sustentam e foram corrigidas: "a passagem do tempo aparece sozinha" (o modelo recupera a evolução condicionada à leitura do relógio, não a experiência de passagem); "uma história só existe como fato quando deixa registro" (registros ortogonais são condição suficiente no modelo, não necessária em geral, e o resultado não é ontológico); "a ordem volta a ser definida quando deixa registro" (o registro suprime a coerência entre as ordens, sem selecionar uma); e "dois caminhos independentes" nas versões simples dos Estudos 01 e 03 a 08 (são duas implementações sobre o mesmo modelo, do mesmo autor). Nos textos técnicos, "métodos independentes" deve ser lido nesse sentido.
- **Versões simples, 30 de novembro de 2026.** A seção 4.6 da versão simples deste estudo e a seção 5 de onde_estamos_linguagem_simples.md listavam a direção das ações entre as coisas que "aparecem sozinhas". No modelo, a intervenção substitui V_5 mantendo o estado de fronteira φ, de modo que o estado condicionado a k < 5 não depende de V_5, com ou sem portas de registro (ver resposta_ao_chatgpt_pos_estudo_08.md, seção 4). A direção do efeito é fixada pela fronteira e pela definição de intervenção, e não é um resultado emergente. As duas versões simples foram corrigidas.

## 9. Métodos numéricos e verificação

Código: calculos_estudo_08.py (Python 3, NumPy 2.5, Matplotlib 3.11), com semente fixa. Executar `python calculos_estudo_08.py` na pasta; as figuras são regeneradas e os números das tabelas, impressos.

| Seção | Método 1 | Método 2 |
|---|---|---|
| 2.1 | Estado de história construído aplicando V_k e V_k† a partir da fronteira | Projeção do vetor de fronteira no núcleo de H_prop, obtido por diagonalização |
| 3.1 | Distribuição da memória em ⟨12\|Ψ⟩; D(h, h); medida de pontos fixos | Probabilidades sequenciais exatas; simulação de 10⁶ rodadas |
| 3.2 | D(h, h′) por operadores de classe em ℋ_S ⊗ ℋ_M | Produto de amplitudes em ℋ_S; evolução direta para a regra de soma |
| 3.3 | Entropias das células a partir das duas soluções construídas | Mesmas soluções obtidas pelo núcleo; relação de espelhamento |
| 3.4 | Marginais das células nas soluções com V₅ modificado | Cadeia de probabilidades a partir da fronteira |
| 3.5 | Norma de (1 ⊗ P_m)C_hφ₀ | Medida de pontos fixos na base completa de S ⊗ M |

## 10. Limitações

- **Modelo idealizado.** Relógio ideal, sem interação com o sistema; cópia perfeita; memória de três células; sem ambiente além da memória. Não há granulação grossa, e por isso o modelo não representa a explicação termodinâmica da assimetria causal em sua forma usual.
- **Sobreposição com estudos anteriores.** Os resultados das seções 3.1 a 3.5 repetem, num único modelo, resultados dos Estudos 03 a 07. O que a seção 3 acrescenta é a compatibilidade conjunta e o balanço da seção 3.6.
- **Balanço.** A separação entre pressupostos e consequências vale para este modelo. A ordenação do relógio é pressuposta pela estrutura de cadeia de H_prop; não se examinou se outra construção a tornaria derivada.
- **Intervenção.** O resultado da seção 3.4 depende de manter fixa a fronteira, como no Estudo 06.
- **Cobertura.** O modelo não inclui os temas do Estudo 01 (distribuições de tempo de chegada) nem a ordem causal indefinida do Estudo 06.
- **Classificações.** As das seções 4 a 6 são avaliações desta análise a partir dos estudos, e herdam as limitações de cada um.
- **Mesma autoria.** Cálculos feitos e conferidos pelo mesmo agente, um modelo de linguagem.
- **Sem revisão humana.** Nenhum físico revisou este documento nem os anteriores.

## 11. Conclusões

- A versão mínima de H é realizável por construções explícitas e não produz diferenças observáveis em relação à teoria usual. Classifica-se como interpretação empiricamente equivalente.
- A versão forte permanece em aberto. Nos três formalismos em que poderia ter sido representada, a ordem é pressuposta: no relógio de Page e Wootters, na ordem local das matrizes de processo e na ordenação global da formulação de pontos fixos.
- A orientação temporal não decorre das leis nem do vínculo. Entra por uma condição de fronteira.
- Os registros são o elemento recorrente: conferem caráter definido a histórias, ao passado, à ordem e aos eventos.
- A exclusão de histórias inadmissíveis não requer um mecanismo próprio. Como regra adicional, equivaleria a uma condição final e alteraria as estatísticas.
- A leitura em que todas as histórias são realizadas tem formulação publicada, e o seu custo é o problema da probabilidade.
- H6 permanece em aberto, na forma: a impossibilidade de agir sobre o lado registrado é redutível à condição de fronteira ou exige uma restrição de consistência independente?
- O projeto não produziu resultado novo. Os cálculos reproduzem resultados conhecidos em modelos mínimos.

## 12. Referências

As referências de cada afirmação estão nas listas dos Estudos 01 a 07, com a data de conferência e a indicação do que foi lido. Principais, com o estudo em que foram conferidas:

- [1] FEYNMAN, R. P. Space-Time Approach to Non-Relativistic Quantum Mechanics. Reviews of Modern Physics, 20, 367–387, 1948. https://doi.org/10.1103/RevModPhys.20.367 (Estudo 04)
- [2] PAGE, D. N.; WOOTTERS, W. K. Evolution without evolution: Dynamics described by stationary observables. Physical Review D, 27, 2885–2892, 1983. https://doi.org/10.1103/PhysRevD.27.2885 (Estudo 03)
- [3] KUCHAŘ, K. V. Time and interpretations of quantum gravity. International Journal of Modern Physics D, 20 (supp01), 3–86, 2011; reimpressão do original de 1992. https://doi.org/10.1142/S0218271811019347 (Estudo 03)
- [4] GELL-MANN, M.; HARTLE, J. B. Time Symmetry and Asymmetry in Quantum Mechanics and Quantum Cosmology. arXiv:gr-qc/9304023, 1993. (Estudo 04)
- [5] AHARONOV, Y.; BERGMANN, P. G.; LEBOWITZ, J. L. Time Symmetry in the Quantum Process of Measurement. Physical Review, 134, B1410–B1416, 1964. https://doi.org/10.1103/PhysRev.134.B1410 (Estudo 04)
- [6] HARTLE, J. B. The physics of now. American Journal of Physics, 73, 101–109, 2005. https://doi.org/10.1119/1.1783900 (Estudo 05)
- [7] CALLENDER, C. Thermodynamic Asymmetry in Time. Stanford Encyclopedia of Philosophy. https://plato.stanford.edu/entries/time-thermo/ (Estudo 05)
- [8] ORESHKOV, O.; COSTA, F.; BRUKNER, Č. Quantum correlations with no causal order. Nature Communications, 3, 1092, 2012. https://doi.org/10.1038/ncomms2076 (Estudo 06)
- [9] ADLAM, E. The Temporal Asymmetry of Influence Is Not Statistical. Philosophy of Science, 90, 855–879, 2023. https://doi.org/10.1017/psa.2023.55 (Estudo 06)
- [10] ISMAEL, J. Reflections on the asymmetry of causation. Interface Focus, 13, 20220081, 2023. https://doi.org/10.1098/rsfs.2022.0081 (Estudo 06)
- [11] RIDLEY, M.; ADLAM, E. Time and event symmetry in quantum mechanics. Quantum Studies: Mathematics and Foundations, 12(1), 9, 2025. https://doi.org/10.1007/s40509-024-00358-z (Estudo 07)
- [12] RIDLEY, M. Many retrocausal worlds: A foundation for quantum probability. European Journal for Philosophy of Science, 15(4), 70, 2025. https://doi.org/10.1007/s13194-025-00696-8 (Estudo 07)
- [13] ADLAM, E.; BARANDES, J. A. Against Many Worlds. arXiv:2607.17086, 2026. (Estudo 07)
- [14] COTLER, J.; HAN, X.; QI, X.-L.; YANG, Z. Quantum causal influence. Journal of High Energy Physics, 07, 042, 2019. https://doi.org/10.1007/JHEP07(2019)042 (documento-base, referência [7])
