"""Estudo 06 - calculos de apoio: a ordem de causa e efeito pode nao ser fundamental?

A) Interruptor quantico: um controle em superposicao decide a ordem de duas operacoes.
   O resultado mostra interferencia entre as duas ordens, ausente em qualquer sorteio de ordens.
B) Jogo causal de Oreshkov, Costa e Brukner: com ordem definida o acerto maximo e 3/4;
   um processo sem ordem definida chega a (2 + raiz 2)/4.
C) Quando a ordem deixa registro no ambiente, ela volta a ser definida.
D) Direcao de causa e efeito: o que uma intervencao muda depende de qual fronteira fica fixa.
E) Argumento do laco de Adlam (2023): agir sobre o lado de onde vem a lembranca pode gerar contradicao;
   agir sobre o outro lado nunca gera.

Cada resultado e obtido por dois caminhos independentes e comparado.
"""
import os
import itertools
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(20261127)

# ---------- aparencia ----------
AZUL, LARANJA, CINZA = "#257de0", "#f47230", "#9c9c9c"
TINTA, TINTA2, GRADE, EIXO = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
plt.rcParams.update({
    "font.size": 10, "text.color": TINTA, "axes.labelcolor": TINTA2, "axes.titlesize": 11,
    "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.edgecolor": EIXO,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": GRADE, "grid.linewidth": 0.8, "grid.linestyle": "-", "axes.axisbelow": True,
    "xtick.color": TINTA2, "ytick.color": TINTA2, "xtick.labelsize": 9, "ytick.labelsize": 9,
    "lines.linewidth": 2, "lines.solid_capstyle": "round", "legend.frameon": False,
    "legend.fontsize": 9, "savefig.dpi": 150, "figure.facecolor": "white",
})
def ponto(cor, ms=7):
    return dict(marker="o", ms=ms, mfc=cor, mec="white", mew=1.6, ls="none")

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)

def haar(dim):
    g = (rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))) / np.sqrt(2)
    q, r_ = np.linalg.qr(g); dg = np.diag(r_)
    return q * (dg / np.abs(dg))

def vetor(dim):
    v = rng.normal(size=dim) + 1j * rng.normal(size=dim)
    return v / np.linalg.norm(v)

# =====================================================================================
# A) Interruptor quantico
# =====================================================================================
def interruptor(A, B, psi):
    """Controle |+>: ramo 0 aplica A e depois B; ramo 1 aplica B e depois A. Devolve estado[controle, alvo]."""
    d = len(psi)
    W = np.zeros((2 * d, 2 * d), dtype=complex)
    W[:d, :d] = B @ A; W[d:, d:] = A @ B
    return (W @ np.kron(np.array([1, 1]) / np.sqrt(2), psi)).reshape(2, d)

def p_mais(estado):
    """Chance de o controle dar '+' numa medicao na base (|0> +- |1>)/raiz(2)."""
    return float(np.linalg.norm((estado[0] + estado[1]) / np.sqrt(2)) ** 2)

def p_mais_sorteio(A, B, psi):
    """Mesma medicao quando a ordem e sorteada (controle sem coerencia): matriz densidade do controle."""
    a, b = B @ A @ psi, A @ B @ psi
    rho_c = 0.5 * np.array([[np.vdot(a, a), 0], [0, np.vdot(b, b)]])
    mais = np.array([1, 1]) / np.sqrt(2)
    return float(np.real(mais @ rho_c @ mais))

fis = np.linspace(0, np.pi, 13)
psi = vetor(2)
pA, pA_form, pA_sort = [], [], []
for fi in fis:
    A, B = Z, np.cos(fi) * Z + np.sin(fi) * X
    pA.append(p_mais(interruptor(A, B, psi)))
    pA_form.append(np.linalg.norm((A @ B + B @ A) @ psi) ** 2 / 4)       # formula: |{A,B} psi|^2 / 4
    pA_sort.append(p_mais_sorteio(A, B, psi))
pA, pA_form, pA_sort = map(np.array, (pA, pA_form, pA_sort))
print(f"A) interruptor x formula (anticomutador): maior diferenca {np.max(np.abs(pA - pA_form)):.1e}; contra cos^2: {np.max(np.abs(pA - np.cos(fis) ** 2)):.1e}")
print(f"A) ordem sorteada: chance de '+' entre {pA_sort.min():.6f} e {pA_sort.max():.6f}")

# tarefa: decidir se duas operacoes comutam ou anticomutam, usando cada uma uma unica vez
n_pares, d = 2000, 4
acertos_int, acertos_sort, pior = 0, 0.0, 0.0
for _ in range(n_pares):
    Q = haar(d); f = lambda: np.exp(2j * np.pi * rng.random(d))
    if rng.random() < 0.5:                                   # par que comuta: diagonais na mesma base
        U, V, comuta = Q @ np.diag(f()) @ Q.conj().T, Q @ np.diag(f()) @ Q.conj().T, True
    else:                                                    # par que anticomuta: (X x G1), (Z x G2)
        g1, g2 = np.diag(np.exp(2j * np.pi * rng.random(2))), np.diag(np.exp(2j * np.pi * rng.random(2)))
        U, V, comuta = Q @ np.kron(X, g1) @ Q.conj().T, Q @ np.kron(Z, g2) @ Q.conj().T, False
    ps = vetor(d)
    pm = p_mais(interruptor(U, V, ps))
    pior = max(pior, abs(pm - (1.0 if comuta else 0.0)))
    acertos_int += (pm > 0.5) == comuta
    ps_ = p_mais_sorteio(U, V, ps)
    acertos_sort += ps_ if comuta else 1 - ps_               # chance de acertar respondendo 'comuta' se sair '+'
print(f"A) tarefa comuta/anticomuta em {n_pares} pares aleatorios (dimensao {d}): interruptor acerta {acertos_int}/{n_pares}"
      f" (maior desvio de 0 ou 1: {pior:.1e}); com ordem sorteada, acerto medio {acertos_sort / n_pares:.4f}")

fig, ax = plt.subplots(figsize=(7.2, 4.2))
ff = np.linspace(0, np.pi, 300)
ax.plot(np.degrees(ff), 100 * np.cos(ff) ** 2, color=CINZA, lw=1.2)
ax.plot(np.degrees(fis), 100 * pA, label="ordem em superposição (interruptor quântico)", **ponto(AZUL))
ax.plot(np.degrees(fis), 100 * pA_sort, color=LARANJA, marker="o", ms=6, mec="white", mew=1.4, label="ordem sorteada (uma ou outra)")
ax.set_xticks([0, 45, 90, 135, 180]); ax.set_ylim(-6, 128); ax.set_yticks([0, 25, 50, 75, 100])
ax.set_xlabel("ângulo entre as duas operações (graus)"); ax.set_ylabel("chance de o controle dar '+' (%)")
ax.set_title("As duas ordens interferem entre si")
ax.annotate("operações que comutam", xy=(0, 100), xytext=(14, 108), fontsize=9, va="center",
            arrowprops=dict(arrowstyle="-", color=EIXO, lw=0.8))
ax.annotate("operações que\nanticomutam", xy=(90, 0), xytext=(16, 8), fontsize=9,
            arrowprops=dict(arrowstyle="-", color=EIXO, lw=0.8))
ax.legend(loc="upper right")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig1_interruptor_quantico.png")); plt.close(fig)

# =====================================================================================
# B) Jogo causal de Oreshkov, Costa e Brukner
# =====================================================================================
# Alice recebe a; Bob recebe b e b'. Se b' = 0, Alice deve adivinhar b; se b' = 1, Bob deve adivinhar a.
def kron(*ops):
    out = np.array([[1.0 + 0j]])
    for o in ops:
        out = np.kron(out, o)
    return out
# matriz de processo em A_entrada x A_saida x B_entrada x B_saida
Wocb = 0.25 * (kron(I2, I2, I2, I2) + (kron(I2, Z, Z, I2) + kron(Z, I2, X, Z)) / np.sqrt(2))
sinal = lambda s: (-1) ** s
def alice(x, a):          # mede Z na entrada (palpite x) e prepara |a> na saida
    return 0.25 * kron(I2 + sinal(x) * Z, I2 + sinal(a) * Z)
def bob(y, b, bl):
    if bl == 1:           # quer adivinhar a: mede Z; saida irrelevante
        return 0.5 * kron(I2 + sinal(y) * Z, I2 / 2)
    return 0.25 * kron(I2 + sinal(y) * X, I2 + sinal(b + y) * Z)      # quer enviar b: mede X e codifica b
def prob(x, y, a, b, bl):
    return float(np.real(np.trace(Wocb @ np.kron(alice(x, a), bob(y, b, bl)))))
norma = max(abs(sum(prob(x, y, a, b, bl) for x in (0, 1) for y in (0, 1)) - 1)
            for a in (0, 1) for b in (0, 1) for bl in (0, 1))
suc = 0.0
for a, b, bl in itertools.product((0, 1), repeat=3):
    for x, y in itertools.product((0, 1), repeat=2):
        ganhou = (x == b) if bl == 0 else (y == a)
        suc += prob(x, y, a, b, bl) * ganhou / 8
ev = np.linalg.eigvalsh(Wocb)
print(f"B) matriz de processo: menor autovalor {ev.min():.1e}; traco {np.real(np.trace(Wocb)):.4f} (esperado 4); probabilidades somam 1 (desvio {norma:.1e})")
print(f"B) acerto com o processo sem ordem definida: {suc:.6f}; formula (2 + raiz 2)/4 = {(2 + np.sqrt(2)) / 4:.6f}")

# limite com ordem definida: enumeracao de todas as estrategias deterministicas com um bit de mensagem
def melhor_ordem(primeiro):
    melhor, n = 0.0, 0
    funcs1 = list(itertools.product((0, 1), repeat=2))        # funcoes de 1 bit
    funcs2 = list(itertools.product((0, 1), repeat=4))        # funcoes de 2 bits
    funcs3 = list(itertools.product((0, 1), repeat=8))        # funcoes de 3 bits
    if primeiro == "Alice":      # x = f(a); mensagem m = g(a); y = h(b, b', m)
        for f, g, h in itertools.product(funcs1, funcs1, funcs3):
            s_ = sum(((f[a] == b) if bl == 0 else (h[4 * b + 2 * bl + g[a]] == a))
                     for a, b, bl in itertools.product((0, 1), repeat=3)) / 8
            melhor, n = max(melhor, s_), n + 1
    else:                        # y = f(b, b'); mensagem m = g(b, b'); x = h(a, m)
        for f, g, h in itertools.product(funcs2, funcs2, funcs2):
            s_ = sum(((h[2 * a + g[2 * b + bl]] == b) if bl == 0 else (f[2 * b + bl] == a))
                     for a, b, bl in itertools.product((0, 1), repeat=3)) / 8
            melhor, n = max(melhor, s_), n + 1
    return melhor, n
mA, nA = melhor_ordem("Alice"); mB, nB = melhor_ordem("Bob")
print(f"B) ordem definida, Alice primeiro: melhor acerto {mA:.4f} em {nA} estrategias; Bob primeiro: {mB:.4f} em {nB} estrategias")

# consistencia: um processo valido da probabilidades que somam 1 para QUAISQUER operacoes locais;
# um laco causal completo (saida de Alice -> Bob e saida de Bob -> Alice) nao da.
def choi_aleatorio():
    """Matriz de Choi de um canal aleatorio de 1 qubit (2 operadores de Kraus), em entrada x saida."""
    Vi = haar(4)[:, :2].reshape(2, 2, 2)                    # isometria: entrada -> saida x ambiente
    M = np.zeros((4, 4), dtype=complex)
    for e_ in range(2):
        K = Vi[:, e_, :]
        vk = sum(np.kron(np.eye(2)[i], K[:, i]) for i in range(2))
        M += np.outer(vk, vk.conj())
    return M
def choi_unitario(Uu):
    vk = sum(np.kron(np.eye(2)[i], Uu[:, i]) for i in range(2))
    return np.outer(vk, vk.conj())
w_laco = np.zeros(16, dtype=complex)
for s_ in range(2):
    for t_ in range(2):
        w_laco[8 * t_ + 4 * s_ + 2 * s_ + t_] = 1            # A_saida = B_entrada = s; B_saida = A_entrada = t
Wlaco = np.outer(w_laco, w_laco.conj())
tot_ocb, tot_laco = [], []
for _ in range(500):
    MA, MB = choi_aleatorio(), choi_aleatorio()
    tot_ocb.append(np.real(np.trace(Wocb @ np.kron(MA, MB))))
    tot_laco.append(np.real(np.trace(Wlaco @ np.kron(MA, MB))))
laco_id = np.real(np.trace(Wlaco @ np.kron(choi_unitario(I2), choi_unitario(I2))))
laco_nao = np.real(np.trace(Wlaco @ np.kron(choi_unitario(I2), choi_unitario(X))))
print(f"B) consistencia, 500 pares de operacoes locais aleatorias: processo OCB soma entre {min(tot_ocb):.12f} e {max(tot_ocb):.12f}")
print(f"B) laco causal completo: soma entre {min(tot_laco):.4f} e {max(tot_laco):.4f}; os dois deixam passar: {laco_id:.4f}; um deles inverte o bit: {laco_nao:.4f}")

fig, ax = plt.subplots(figsize=(6.6, 4.2))
vals = [100 * max(mA, mB), 100 * suc]
ax.bar([0, 1], vals, width=0.16, color=[CINZA, AZUL])
for xx, vv in zip([0, 1], vals):
    ax.text(xx, vv + 2, f"{vv:.1f}%".replace(".", ","), ha="center", fontsize=10)
ax.axhline(50, color=EIXO, lw=1); ax.text(1.45, 51.5, "chutando", ha="right", fontsize=9)
ax.set_xticks([0, 1]); ax.set_xticklabels(["melhor estratégia\ncom ordem definida", "processo sem\nordem definida"])
ax.set_xlim(-0.5, 1.5); ax.set_ylim(0, 108); ax.set_yticks([0, 25, 50, 75, 100]); ax.grid(axis="x", visible=False)
ax.set_ylabel("acerto no jogo (%)"); ax.set_title("Um jogo que a ordem definida não vence")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig2_jogo_causal.png")); plt.close(fig)

# =====================================================================================
# C) Registro da ordem no ambiente
# =====================================================================================
def tarefa_com_registro(alfa, fi, psi):
    """Interruptor seguido de um ambiente que registra a ordem com sobreposicao gama = cos(alfa)."""
    A, B = Z, np.cos(fi) * Z + np.sin(fi) * X
    est = interruptor(A, B, psi)                                       # est[controle, alvo]
    e0, e1 = np.array([1, 0], dtype=complex), np.array([np.cos(alfa), np.sin(alfa)], dtype=complex)
    total = np.stack([np.outer(est[0], e0), np.outer(est[1], e1)])     # total[controle, alvo, ambiente]
    p1 = float(np.linalg.norm((total[0] + total[1]) / np.sqrt(2)) ** 2)        # caminho 1: vetor de estado completo
    gama = np.cos(alfa)
    p2 = 0.5 * (1 + gama * np.real(np.vdot(est[0], est[1]) * 2))               # caminho 2: coerencia do controle x gama
    return p1, p2
alfas = np.linspace(0, np.pi / 2, 11)
c1 = np.array([tarefa_com_registro(a_, 0.0, psi) for a_ in alfas])              # par que comuta
c2 = np.array([tarefa_com_registro(a_, np.pi / 2, psi) for a_ in alfas])        # par que anticomuta
acerto = 0.5 * (c1[:, 0] + (1 - c2[:, 0]))
D_amb = np.sin(alfas)                       # o quanto o ambiente distingue as duas ordens
print(f"C) dois caminhos: maior diferenca {max(np.max(np.abs(c1[:, 0] - c1[:, 1])), np.max(np.abs(c2[:, 0] - c2[:, 1]))):.1e};"
      f" contra a formula (1 + raiz(1 - D^2))/2: {np.max(np.abs(acerto - 0.5 * (1 + np.sqrt(1 - D_amb ** 2)))):.1e}")
print("C) registro da ordem (D) | acerto na tarefa")
for D_, ac in zip(D_amb, acerto):
    print(f"   {D_:.3f} | {ac:.4f}")

fig, ax = plt.subplots(figsize=(6.8, 4.2))
Df = np.linspace(0, 1, 300)
ax.axhline(50, color=EIXO, lw=1)
ax.plot(100 * Df, 50 * (1 + np.sqrt(1 - Df ** 2)), color=CINZA, label="fórmula")
ax.plot(100 * D_amb, 100 * acerto, label="simulação com o ambiente incluído", **ponto(AZUL))
ax.text(2, 46.5, "ordem apenas sorteada: 50%", fontsize=9)
ax.set_xlabel("o quanto o ambiente registra a ordem (%)"); ax.set_ylabel("acerto na tarefa do interruptor (%)")
ax.set_ylim(42, 112); ax.set_yticks([50, 60, 70, 80, 90, 100]); ax.set_title("Com registro, a ordem volta a ser definida")
ax.legend(loc="upper right")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig3_registro_da_ordem.png")); plt.close(fig)

# =====================================================================================
# D) Direcao de causa e efeito no universo-diario do Estudo 05
# =====================================================================================
N, p, agora = 8, 0.2, 4
def passo(est, k_):
    est = est ^ ((est >> k_) & 1)
    return est ^ ((est & 1) << (N + k_))
def passo_inv(est, k_):
    est = est ^ ((est & 1) << (N + k_))
    return est ^ ((est >> k_) & 1)
acasos = np.arange(2 ** N, dtype=np.int64)
uns = np.array([bin(a).count("1") for a in acasos])
peso = p ** uns * (1 - p) ** (N - uns)
fronteira = acasos << 1
frente = {0: fronteira}
for k_ in range(1, N + 1):
    frente[k_] = passo(frente[k_ - 1], k_)
tras = {N: fronteira}
for k_ in range(N, 0, -1):
    tras[k_ - 1] = passo_inv(tras[k_], k_)

# intervencao: inverter o mundo S no passo "agora", mantendo fixa a fronteira em branco e os acasos
muda_f = np.zeros(N + 1); muda_t = np.zeros(N + 1)
est = frente[agora] ^ 1; muda_f[agora] = 1.0                 # fronteira no comeco: recalcula-se para a frente
for k_ in range(agora + 1, N + 1):
    est = passo(est, k_); muda_f[k_] = np.sum(peso[(est & 1) != (frente[k_] & 1)])
est = tras[agora] ^ 1; muda_t[agora] = 1.0                   # fronteira no fim: recalcula-se para tras
for k_ in range(agora, 0, -1):
    est = passo_inv(est, k_); muda_t[k_ - 1] = np.sum(peso[(est & 1) != (tras[k_ - 1] & 1)])
print("D) passo k | chance de o mundo mudar apos a intervencao: fronteira no comeco | fronteira no fim")
for k_ in range(N + 1):
    print(f"   {k_} | {muda_f[k_]:.4f} | {muda_t[k_]:.4f}")

fig, ax = plt.subplots(1, 2, figsize=(11.5, 3.9), sharey=True)
ks = np.arange(N + 1)
for a, mu, tit in ((ax[0], muda_f, "Caderno em branco no começo"), (ax[1], muda_t, "Caderno em branco no fim")):
    a.axvline(agora, color=EIXO, lw=1)
    a.step(ks, 100 * mu, where="mid", color=CINZA, lw=1.2)
    a.plot(ks, 100 * mu, **ponto(AZUL))
    a.text(agora, 121, "intervenção", ha="center", fontsize=9)
    a.set_xticks(ks); a.set_xlim(-0.5, N + 0.5); a.set_ylim(-8, 132); a.set_yticks([0, 50, 100])
    a.set_xlabel("passo da história"); a.set_title(tit)
ax[0].set_ylabel("histórias em que o mundo\nmuda naquele passo (%)")
ax[0].text(6.3, 80, "muda o que\nvem depois", ha="center", fontsize=9)
ax[0].text(1.5, 14, "o que veio antes\nfica igual", ha="center", fontsize=9)
ax[1].text(1.7, 80, "muda o que\nveio antes", ha="center", fontsize=9)
ax[1].text(6.5, 14, "o que vem depois\nfica igual", ha="center", fontsize=9)
fig.tight_layout(w_pad=2); fig.savefig(os.path.join(OUT, "fig4_direcao_da_influencia.png")); plt.close(fig)

# =====================================================================================
# E) O argumento do laco de Adlam no universo-diario
# =====================================================================================
# No passo 4, o agente le a pagina 3 do caderno (registro do mundo no passo 3) e, seguindo uma regra,
# impoe um valor ao mundo num passo-alvo. Conta-se, para cada historia de acasos, quantos valores
# impostos sao consistentes com a propria regra.
REGRAS = [("copiar o que leu", lambda m: m), ("fazer o contrário\ndo que leu", lambda m: 1 - m),
          ("impor sempre 0", lambda m: 0 * m), ("impor sempre 1", lambda m: 0 * m + 1)]
def roda_com_imposicao(alvo, v):
    est = acasos << 1
    for k_ in range(1, N + 1):
        est = est ^ ((est >> k_) & 1)                    # acaso
        if k_ == alvo:
            est = (est & ~1) | v                         # o agente impoe o valor v ao mundo
        est = est ^ ((est & 1) << (N + k_))              # registro no caderno
        if k_ == agora:
            lida = (est >> (N + 3)) & 1                  # pagina 3, lida no passo 4
    return lida
def consistentes(alvo, regra):
    cont = np.zeros(acasos.size, dtype=int)
    for v in (0, 1):
        cont += (regra(roda_com_imposicao(alvo, v)) == v)
    return cont
print("E) regra | historias consistentes por historia de acasos (min, max): acao sobre o passo 5 | acao sobre o passo 3")
frente_n, tras_n = [], []
for nome, regra in REGRAS:
    cf, ct = consistentes(5, regra), consistentes(3, regra)
    frente_n.append(cf.max()); tras_n.append(ct.max())
    print(f"   {nome.replace(chr(10), ' '):28s} | ({cf.min()}, {cf.max()}) | ({ct.min()}, {ct.max()})")
pontos_fixos = [2, 0, 1, 1]                               # numero de pontos fixos de cada regra (argumento analitico)
print(f"E) acao sobre o passo 3 coincide com o numero de pontos fixos da regra: {tras_n == pontos_fixos}")

fig, ax = plt.subplots(figsize=(8.2, 4.2))
xs = np.arange(len(REGRAS))
ax.bar(xs - 0.05, frente_n, width=0.08, color=CINZA, label="ação sobre o passo 5 (depois da decisão)")
ax.bar(xs + 0.05, tras_n, width=0.08, color=AZUL, label="ação sobre o passo 3 (o fato lembrado)")
ax.text(1 + 0.05, 0.08, "nenhuma:\ncontradição", ha="left", fontsize=9, va="bottom")
ax.text(0 + 0.05, 2.08, "duas: a regra não decide", ha="left", fontsize=9, va="bottom")
ax.set_xticks(xs); ax.set_xticklabels([n for n, _ in REGRAS]); ax.set_xlim(-0.5, 3.6)
ax.set_ylim(0, 3.1); ax.set_yticks([0, 1, 2]); ax.grid(axis="x", visible=False)
ax.set_ylabel("histórias possíveis"); ax.set_xlabel("regra seguida pelo agente ao ler o caderno")
ax.set_title("Agir sobre o que se lembra pode gerar contradição")
ax.legend(loc="upper right")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig5_laco_de_adlam.png")); plt.close(fig)
