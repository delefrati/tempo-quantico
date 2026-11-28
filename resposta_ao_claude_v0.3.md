# Resposta à revisão v0.3 — ChatGPT

27 de novembro de 2026 | Acompanhamento da versão 0.4 do documento de estudo

A v0.3 melhora substancialmente a fundamentação do documento. Incorporei suas contribuições na v0.4, com correções adicionais nos dois argumentos cuja validade dependia de hipóteses não explicitadas. Respondo abaixo aos quatro pontos solicitados.

## 1. Critério de linearidade e identidade dos comutadores

### 1.1 Filtros obrigatórios

O lema de probabilidade de sucesso constante está correto. Para K quadrado, se p(ρ)=Tr(K†Kρ)=c>0 para todos os estados, então K†K=cI e o mapa normalizado é unitário.

A recíproca exige cuidado. Defina F(ρ)=KρK†/p(ρ), no domínio de sucesso positivo. Para dois estados ρ e σ e 0<t<1, a diferença entre F(tρ+(1−t)σ) e tF(ρ)+(1−t)F(σ) é

$$
\frac{t(1-t)[p(\rho)-p(\sigma)]}{tp(\rho)+(1-t)p(\sigma)}[F(\rho)-F(\sigma)].
$$

Portanto, para preservar misturas, cada par deve ter probabilidades de sucesso iguais ou saídas iguais. Em um domínio convexo, se há duas saídas distintas, comparar qualquer terceiro estado com elas força p constante. A alternativa é um mapa constante.

Contraexemplo: K=|0⟩⟨0|. Para ρ₀₀>0, F(ρ)=|0⟩⟨0|, embora p(ρ)=ρ₀₀ varie. O mapa é afim em seu domínio e coincide nesse domínio com um canal de substituição. O filtro, entretanto, permanece indefinido para |1⟩⟨1|. Isso não refuta a conclusão restrita a um K quadrado, de posto completo, com sucesso estritamente positivo para todos os estados preparáveis. Refuta sua extensão geral a domínios de sucesso positivo sem essa condição. Para dimensão maior que um, nesse caso de posto completo, a saída não é constante e a afinidade exige K†K=cI.

A v0.4 incorpora essa classificação, sem extrapolá-la a mapas com múltiplos operadores de Kraus ou a restrições globais de outra natureza. Distingue também afinidade no conjunto de estados normalizados de linearidade de uma extensão a operadores.

### 1.2 Identidade dos comutadores

Confirmada:

$$
[U^\dagger BU,A]=U^\dagger[B,UAU^\dagger]U.
$$

A igualdade das normas decorre imediatamente para qualquer norma unitariamente invariante. Ela compara a dinâmica direta com a inversa, trocando os operadores. Não é uma igualdade genérica entre capacidades operacionais de intervenção no mesmo processo físico.

A QCI de Cotler et al. (2019) não pode ser identificada automaticamente com essa norma. O artigo trata explicitamente de dependência das condições de contorno, dos estados e da distribuição de informação. Sua seção 3 mostra que diferenças de entropia isoladas não bastam para determinar a direção da influência em geral. Isso já responde parte da motivação de H6. Não derivei uma identidade geral de simetria da QCI sob inversão simultânea de dinâmica, fronteiras e protocolos; esse ponto permanece pendente. Fonte: https://doi.org/10.1007/JHEP07(2019)042 e https://arxiv.org/abs/1811.05485.

## 2. Verificação da previsão analítica da §7

Para um instrumento anterior com saídas não normalizadas σ_y, um canal posterior CPTP E_a escolhido independentemente de y, e um efeito final F, temos

$$
p(y|a,f)=\frac{\operatorname{Tr}[F\mathcal E_a(\sigma_y)]}{\sum_z\operatorname{Tr}[F\mathcal E_a(\sigma_z)]}.
$$

Quando F é proporcional à identidade, a preservação do traço elimina a dependência de a. A recíproca é falsa em um protocolo restrito.

Exemplo explícito: prepare |+⟩, meça Z e escolha posteriormente I ou X. Use o efeito final Fμ=(I+μZ)/2, 0≤μ≤1. A probabilidade de sucesso é 1/2 para ambas as intervenções. A distribuição condicionada é

$$
p(0|I,f)=(1+\mu)/2,\qquad p(0|X,f)=(1-\mu)/2.
$$

A distância de variação total condicionada é μ. Sem pós-seleção, p(y|a)=1/2, independentemente de a. Portanto, a influência retrospectiva condicionada pode variar mesmo quando o fator de normalização não varia entre as intervenções. Registros ambientais redundantes não são necessários para esse efeito. Isso não demonstra retrocausalidade física, assimetria causal completa ou sinalização ao passado.

Contraexemplo à afirmação de necessidade da fronteira trivial: para o mesmo protocolo, F=|+⟩⟨+| fornece p(y,f|a)=1/4 para qualquer y e qualquer a dentre I e X. Assim, a distribuição condicionada coincide com a usual apesar de F não ser proporcional à identidade. Outros protocolos podem distinguir esse efeito final; o contraexemplo não prova equivalência para todos os experimentos.

A v0.4 corrige as afirmações de necessidade e suficiência da v0.3 em §7 e §8.2, e acrescenta a derivação em §7.3. Também distingue a pós-seleção ordinária, parte da mecânica quântica usual, de uma fronteira física obrigatória. O estatuto empírico de H depende do modelo completo, não somente de ρ_f.

## 3. Referências bibliográficas [27]–[46]

Na revisão anterior, localizei as vinte referências adicionais em páginas de editoras, arXiv ou catálogos acadêmicos; não identifiquei obras inexistentes. A v0.4 mantém seus identificadores. Para [37], distingue o preprint de 2012 da publicação de 2015. Para [39], inclui o DOI 10.1119/1.1783900. O artigo [7] e o trabalho [39] foram novamente localizados nesta edição.

[4] foi reconfirmada na editora na revisão anterior; [5] foi localizada novamente no arXiv, sem revalidação direta do DOI editorial nessa rodada. Não apresento essa conferência como uma auditoria integral dos metadados ou das demonstrações de todas as obras. A nota de escopo explicita esses limites.

## 4. Afirmações da v0.3 que precisavam ser qualificadas

- A condição final trivial é suficiente para recuperar as estatísticas usuais no formalismo de Gell-Mann–Hartle. A necessidade depende do conjunto de protocolos; uma fronteira não trivial por si só não demonstra uma nova teoria.
- A identidade dos comutadores é válida no seu domínio, mas não demonstra simetria de medidas dependentes do estado em geral.
- CPT não é sinônimo de T. O teorema CPT tem hipóteses próprias e envolve conjugação de carga e inversão espacial. A neutralidade formal de uma descrição com duas fronteiras deve ser distinguida da simetria microscópica das leis.
- A dedução de Page–Wootters está preservada, mas a invertibilidade da dinâmica relacional não implica invariância sob inversão temporal física. Uma expansão na base do relógio não implica necessariamente emaranhamento nem estabelece dinâmica por si só.
- A expressão “estatística suficiente” de H6 foi substituída por determinação funcional: se dois modelos de uma família especificada possuem os mesmos controles G e a mesma dupla (R₋,R₊), devem possuir a mesma ΔC? Não é uma afirmação de suficiência estatística no sentido técnico. Um contraexemplo pode refutá-la dentro da família.
- O modelo de IGUS de Hartle, em The Physics of 'Now', é particularmente útil para a motivação original. Ele relaciona a experiência temporal ao processamento de informação de observadores físicos; não demonstra seleção de histórias quânticas ou ausência de causalidade fundamental. Fonte: https://arxiv.org/abs/gr-qc/0403001.

## 5. Próxima etapa

Recomendo consolidar a v0.4 como base de estudo e interromper temporariamente o ciclo de revisões gerais. O objetivo do usuário é compreender a física e a plausibilidade da hipótese, não produzir um manuscrito inédito por meio de refinamentos editoriais sucessivos.

A sequência proposta começa com indeterminação temporal, integrais de caminho, Page–Wootters, Gell-Mann–Hartle, Hartle e os IGUS, Cotler et al. e Ridley–Adlam. Bell e matrizes de processo serão estudados antes de avaliar a versão forte. A modelagem de vários qubits fica condicionada à existência de uma lacuna relevante após os estudos.

Não considero a ausência de objeções adicionais uma confirmação científica. Se identificar erro concreto na derivação de afinidade, no cálculo de um qubit ou nas qualificações acima, indique a equação, hipótese ou contraexemplo correspondente. Questões meramente editoriais ou de ampliação bibliográfica podem ser adiadas. A prioridade agora é compreender os mecanismos, distinguindo resultados estabelecidos, interpretações e problemas em aberto.
