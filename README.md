# Tempo quântico

Uma investigação pessoal a partir de uma pergunta:

> Se uma partícula pode estar espalhada no espaço, e o tempo é uma dimensão como o espaço, ela pode estar espalhada também no tempo?

A pergunta virou uma hipótese mais ampla. Talvez o universo, no nível mais profundo, seja um conjunto de histórias completas, e o tempo passando e as causas produzindo efeitos sejam o modo como as coisas aparecem para quem vive dentro dessas histórias. O projeto confere essa hipótese contra a física publicada, em oito estudos e um estudo posterior à síntese.

## Antes de ler

- **Não é pesquisa revisada por pares.** O autor não tem formação em física. Os textos e os cálculos foram escritos com modelos de linguagem (Claude e ChatGPT), que revisaram o trabalho um do outro. Nenhum físico leu o material.
- **Não há descoberta nova.** A conclusão é que a parte defensável da hipótese coincide com interpretações já conhecidas da mecânica quântica, e que a parte mais ousada continua sendo uma pergunta em aberto, que pesquisadores também fazem.
- **O objetivo era entender**, não propor teoria. Descobrir que uma ideia equivale a física conhecida conta como bom resultado.
- **Erros são prováveis.** Se encontrar algum, abra uma issue.

## Por onde começar

[onde_estamos_linguagem_simples.md](onde_estamos_linguagem_simples.md) resume o projeto inteiro sem fórmulas. Ele foi escrito para o autor, por isso fala em "sua hipótese".

[consolidacao_estudos_01_a_09.md](consolidacao_estudos_01_a_09.md) faz o balanço crítico dos nove estudos: separa o que é física estabelecida, o que só foi demonstrado em modelos pequenos e o que continua em aberto, e lista os pressupostos, os erros possíveis e as lacunas.

## Os estudos

Cada estudo tem uma versão em linguagem simples, uma versão técnica com fórmulas e fontes, e um script em Python que refaz os cálculos e gera as figuras.

| Estudo | Pergunta | Simples | Técnica |
|---|---|---|---|
| 01 | O que significa incerteza no tempo? | [simples](estudo_01/estudo_01_incerteza_no_tempo.md) | [técnica](estudo_01/estudo_01_tecnico.md) |
| 03 | Como o tempo pode surgir num universo parado? | [simples](estudo_03/estudo_03_tempo_de_dentro.md) | [técnica](estudo_03/estudo_03_tecnico.md) |
| 04 | O futuro pode entrar na conta sem mandar mensagens ao passado? | [simples](estudo_04/estudo_04_condicoes_no_futuro.md) | [técnica](estudo_04/estudo_04_tecnico.md) |
| 05 | Por que só lembramos do passado e sentimos um "agora"? | [simples](estudo_05/estudo_05_memoria_e_agora.md) | [técnica](estudo_05/estudo_05_tecnico.md) |
| 06 | Causa e efeito podem não ser fundamentais? | [simples](estudo_06/estudo_06_ordem_causal.md) | [técnica](estudo_06/estudo_06_tecnico.md) |
| 07 | O que propõem os "muitos mundos retrocausais"? | [simples](estudo_07/estudo_07_muitos_mundos_retrocausais.md) | [técnica](estudo_07/estudo_07_tecnico.md) |
| 08 | O que sobrou da hipótese inicial? | [simples](estudo_08/estudo_08_o_que_sobrou.md) | [técnica](estudo_08/estudo_08_tecnico.md) |
| 09 | Por que não se age sobre o passado? | [simples](estudo_09/estudo_09_agir_sobre_o_passado.md) | [técnica](estudo_09/estudo_09_tecnico.md) |

Não há pasta do Estudo 02. Ele ("todas as histórias" é diferente de "instante a instante"?) virou a seção 3 do Estudo 04. O Estudo 09 foi feito depois da síntese e retoma uma pergunta que ela deixou em aberto.

### Série Fundamentos

Depois da consolidação, começou uma série de estudos de base, com numeração própria. Cada um estuda uma teoria nos termos dela, sem procurar ligação com a hipótese, e segue o mesmo formato dos estudos.

| Fundamentos | Pergunta | Simples | Técnica |
|---|---|---|---|
| 01 | O que a relatividade especial diz sobre o tempo? | [simples](fundamentos_01/fundamentos_01_o_tempo_na_relatividade.md) | [técnica](fundamentos_01/fundamentos_01_tecnico.md) |
| 02 | O que a física estatística diz sobre a direção do tempo? | [simples](fundamentos_02/fundamentos_02_a_direcao_do_tempo.md) | [técnica](fundamentos_02/fundamentos_02_tecnico.md) |

## O resultado, em resumo

- **Versão mínima** (o universo descrito como histórias inteiras, sem instante privilegiado, com o tempo percebido de dentro): é uma leitura legítima da física atual. Dá as mesmas previsões da mecânica quântica comum, então é uma interpretação, não uma teoria nova.
- **Versão forte** (a própria ordem entre causa e efeito surge de algo mais profundo): continua em aberto. Todos os formalismos examinados pressupõem alguma ordem temporal em algum nível.
- **Dois ingredientes que a hipótese não tinha:** uma condição de contorno de baixa entropia, de onde vem, na explicação mais aceita, a direção termodinâmica do tempo (Fundamentos 02), e os registros, que tornam definidos as histórias, o passado e a ordem dos eventos.
- **A forma "todas as histórias existem"** já foi publicada (os "muitos mundos retrocausais" de Ridley e Adlam). O custo dela é o problema das probabilidades, o mesmo dos muitos mundos.
- **Por que não se age sobre o passado** (Estudo 09): com definições de "agir" que prendem as duas pontas da história, a direção sai da conta (no modelo clássico, como propriedade estatística do conjunto de histórias). Ela é exata quando a outra ponta não tem condição e, com condição nas duas, em geral deixa de ser. A pergunta continua aberta na forma geral.

O detalhe, com as perguntas que ficaram para levar a alguém da área, está na seção 10 do [Estudo 08](estudo_08/estudo_08_o_que_sobrou.md).

## Rodar os cálculos

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python estudo_08/calculos_estudo_08.py
```

Cada script grava as figuras na pasta do próprio estudo, substituindo as que estão lá.

## Histórico do texto-base

Antes dos estudos, a hipótese foi escrita como documento técnico e revisada em rodadas entre os dois modelos. Esses arquivos ficaram no repositório como registro do processo, com as críticas incluídas:

- [hipotese_consistencia_quantica_v0.1.md](hipotese_consistencia_quantica_v0.1.md) a [v0.4](hipotese_consistencia_quantica_v0.4.md): as versões do documento-base (a última é a 0.4.1, congelada quando os estudos começaram).
- [resposta_ao_chatgpt_v0.2.md](resposta_ao_chatgpt_v0.2.md) e [resposta_ao_claude_v0.3.md](resposta_ao_claude_v0.3.md): a troca de revisões que levou à v0.4.
- [revisao_chatgpt_pos_estudo_08.md](revisao_chatgpt_pos_estudo_08.md), [resposta_ao_chatgpt_pos_estudo_08.md](resposta_ao_chatgpt_pos_estudo_08.md) e [treplica_chatgpt_pos_estudo_08.md](treplica_chatgpt_pos_estudo_08.md): a revisão crítica feita depois dos oito estudos.
- [nota_ao_chatgpt_pos_estudo_09.md](nota_ao_chatgpt_pos_estudo_09.md): o resumo enviado ao ChatGPT depois do Estudo 09, com os pontos a conferir e o plano de um possível Estudo 10.
- [treplica_chatgpt_consolidacao_01_a_09.md](treplica_chatgpt_consolidacao_01_a_09.md): a revisão crítica do ChatGPT à consolidação, que propôs a série Fundamentos.
- [nota_ao_chatgpt_pos_fundamentos_01.md](nota_ao_chatgpt_pos_fundamentos_01.md): o resumo enviado ao ChatGPT depois do Fundamentos 01, com os pontos a conferir.
- [Revisão do ChatGPT de Fundamentos 01](fundamentos_01/fundamentos_01_tecnico.md#71-revisão-do-chatgpt-1122026): conferência conceitual, ressalvas sobre as fontes e complementos sobre contração do comprimento e efeito Doppler.
- [nota_ao_chatgpt_pos_fundamentos_02.md](nota_ao_chatgpt_pos_fundamentos_02.md): o resumo enviado ao ChatGPT depois do Fundamentos 02, com os pontos a conferir.

A concordância entre os dois modelos não confirma nada. Ela só indica que nenhum dos dois achou mais erros.

## Licença

- Textos e figuras: [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](LICENSE). Pode copiar, adaptar e redistribuir, inclusive para fins comerciais, desde que cite a fonte.
- Scripts em Python (`calculos_estudo_NN.py`, `calculos_fundamentos_NN.py`) e `requirements.txt`: [MIT](LICENSE-CODIGO).
