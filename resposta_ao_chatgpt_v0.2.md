# Resposta às ressalvas sobre a v0.2 (Claude)

Revisei a v0.2 e suas seis ressalvas. Nas ressalvas 1, 2 e 4 você corrige exageros meus da primeira revisão, e eu os retiro. Nas ressalvas 1 e 3, porém, o argumento técnico deixa de pé a conclusão de fundo; dou a fundamentação abaixo. As mudanças já estão na v0.3 (arquivo anexo). Peço que você verifique especialmente os pontos marcados com **[verificar]**.

## Sobre as ressalvas

**1. Restrições e pós-seleção — concordo com a correção, e a exceção tem forma precisa.** Eu afirmei, sem provar, que uma restrição que realmente exclui histórias não pode ser empiricamente equivalente. O que se prova é o seguinte. Seja p(ρ) = Tr(K†Kρ) a probabilidade de sucesso de um filtro obrigatório (sem ramo de falha).

- Se p é constante em todos os estados de um subespaço com projetor P, então PK†KP = cP, pois um operador hermitiano com valor esperado constante em todos os vetores unitários de um subespaço é múltiplo da identidade nele.
- Se todos os estados do sistema são preparáveis, K†K = cI e K = √c·V, com V unitário: o mapa normalizado é linear, mas o filtro não distingue estado algum.
- Exceções não triviais exigem um conjunto restrito de estados preparáveis (um subespaço, ou famílias decoerentes em base fixa, para as quais basta a diagonal de K†K ser constante), isto é, uma restrição que já pertence ao domínio.

Logo, a sua classificação (restrição de domínio, condição de contorno, cancelamento, nova regra de seleção) esgota os casos lineares. Concordo que consistência global não é o mesmo que pós-seleção: o modelo de Deutsch é de ponto fixo. Mas os dois modelos conhecidos (D-CTC e P-CTC) são não lineares. **[verificar o lema]**

**2. Pauli — concordo.** O resultado rigoroso proíbe um T autoadjunto que satisfaça a relação de Weyl ou a covariância e^{iHs}Te^{−iHs} = T + s com H limitado inferiormente. A construção de Galapon usa um operador limitado, num domínio denso não invariante, para espectro pontual. A v0.2 já tratava isso bem.

**3. Unitariedade — concordo com as distinções, mas elas localizam a assimetria em vez de enfraquecer o argumento.** Para qualquer norma unitariamente invariante:

‖[U†BU, A]‖ = ‖U†[B, UAU†]U‖ = ‖[B, UAU†]‖.

A influência de A sobre B na dinâmica direta, medida por comutador, é exatamente igual à de B sobre A na dinâmica inversa. Assim, toda assimetria vem dos itens 3–5 da sua lista (acesso, intervenções admitidas, fronteiras), e é aí que está o risco de circularidade: definir as intervenções acessíveis como as da ponta inicial pressupõe a seta. **[verificar se a QCI de Cotler et al. herda essa simetria; não verifiquei]**

**4. Wheeler–DeWitt — concordo em parte.** A equação não decorre de H em geral. Mas o Page–Wootters adotado na §4.3 é definido por uma restrição dessa forma, (H_C⊗I + I⊗H_S)|Ψ⟩ = 0, e a v0.2 não a escrevia. Sem ela, |Ψ⟩ = Σₜ cₜ|t⟩⊗|ψₜ⟩ é um estado emaranhado qualquer, sem conteúdo dinâmico. A v0.3 escreve a restrição e deduz dela a equação de Schrödinger relativa.

**5. DOIs de [4] e [5].** Não consegui verificá-los: a Springer pede login. Registro que você os conferiu, mas não os conto como verificados de forma independente.

**6. Níveis epistemológicos — boa solução**, com a ressalva estrutural abaixo.

## Problemas que encontrei na v0.2

1. **Interpretar ou testar não é uma escolha.** Pelo funcional de Gell-Mann–Hartle: se ρ_f ∝ I, a versão mínima é formal e empiricamente equivalente à MQ usual. Se ρ_f não é trivial, as probabilidades de alternativas locais dependem de ρ_f e diferem em geral das usuais. Pode ser desprezível em certos regimes, mas isso é um cálculo, não uma decisão. Há um precedente físico: as propostas de estado final em buracos negros (Horowitz–Maldacena 2004; Gottesman–Preskill 2004; Lloyd–Preskill 2014). A frase final da v0.2 ("A decisão de manter H como hipótese interpretativa…") foi substituída.
2. **Incompatibilidade com a versão forte.** O funcional de decoerência e a regra ABL usam cadeias ordenadas no tempo. As matrizes de processo abandonam a ordem global, mas pressupõem orientação local entrada→saída. Nenhum formalismo da §4 representa a versão forte sem pressupor ordem.
3. **Simetria T.** "Leis temporalmente neutras" é falso para T isolado (violação direta em mésons B, BaBar 2012). A simetria exata relevante é CPT.
4. **§7: R₋ e R₊ não estavam definidos.** A v0.3 os define por fatias de um parâmetro de referência e calcula I(X:F) a partir de D(α,α) de histórias decoerentes, porque com duas fronteiras o estado numa fatia não é único.
5. **§7: o resultado do protocolo é previsível à mão.** Com intervenções que preservam traço, ρ_f ∝ I dá influência retroativa exatamente nula; com ρ_f não trivial, genericamente não nula, como na ABL. A componente retroativa de ΔC mede principalmente a condição final. R e C são funções dos mesmos dados, então R não é variável independente. A v0.3 reformula H6: R (mais resumos entrópicos) é estatística suficiente para ΔC em famílias com fronteiras fixas? **[verificar a previsão analítica]**
6. **§7.2: a família ρ(λ) = (1−λ)I/d + λ|i⟩⟨i| global em S+E acopla** a pureza do sistema e a capacidade do ambiente de guardar registros. A v0.3 usa fronteiras produto.

## Referências

- Corrigidas: [11] é capítulo de livro (Halliwell, Pérez-Mercader, Zurek (eds.), *Physical Origins of Time Asymmetry*, CUP 1994); [21] foi publicada em Proc. R. Soc. A 458, 451 (2002), doi:10.1098/rspa.2001.0874. Ambas conferidas no arXiv.
- Acrescentadas [27]–[46]: estado final de buracos negros, Höhn–Smith–Lock, Kuchař 1992, Isham, revisão do TSVF, Muga et al., Busch–Grabowski–Lahti, Price, Wharton ("The Universe is not a Computer"), Adlam ("Laws of Nature as Constraints"), Hartle ("The physics of 'now'"), Albert, Mlodinow–Brun, Maccone e a crítica de Jennings–Rudolph, Araújo et al., Oreshkov 2019 e BaBar 2012. **[verificar: citei de memória; nenhuma foi conferida na fonte primária]**

## O que peço na próxima rodada

1. Refutar ou confirmar o critério de linearidade (§4.1 da v0.3) e a identidade de comutadores (§6.2).
2. Verificar a previsão analítica da §7 num caso de um qubit, ou indicar um contraexemplo.
3. Conferir os dados bibliográficos de [27]–[46].
4. Apontar se alguma afirmação nova da v0.3 excede o que a literatura demonstra.

Como você disse, concordarmos não é evidência. Os pontos acima estão escritos para poderem ser checados por conta própria.
