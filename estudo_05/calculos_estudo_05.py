"""Estudo 05 - calculos de apoio: registros, memoria e o "agora".

A) Universo-diario classico e reversivel: o caderno de anotacoes informa sobre o lado
   em que ele estava em branco. A lei e a mesma nos dois sentidos; o que muda e a fronteira.
B) Um registro so e fiel se a pagina estava em branco; sem apagar, registros novos se perdem.
C) Universo quantico parado com tres registros: cada tique traz o seu caderno; a mesma
   construcao admite a solucao espelhada, com o caderno em branco no ultimo tique.
D) Por que o registro mais recente serve de "presente": acerto de previsao x atraso do dado.

Cada resultado e obtido por dois caminhos independentes e comparado.
"""
import os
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

def h2(q):
    q = np.clip(np.asarray(q, dtype=float), 1e-300, 1 - 1e-16)
    return -(q * np.log2(q) + (1 - q) * np.log2(1 - q))

def entropia(w, *cols):
    """Entropia conjunta (bits) de colunas de inteiros, com pesos w (distribuicao exata)."""
    _, inv = np.unique(np.stack(cols, axis=1), axis=0, return_inverse=True)
    pr = np.bincount(np.ravel(inv), weights=w); pr = pr[pr > 0]
    return float(-np.sum(pr * np.log2(pr)))

def info_mutua(w, x, y):
    return entropia(w, x) + entropia(w, y) - entropia(w, x, y)

# =====================================================================================
# A) Universo-diario: mundo S, acasos e_1..e_N, paginas m_1..m_N
# =====================================================================================
N, p, agora = 8, 0.2, 4
bit_e = lambda k_: 1 << k_                 # k = 1..N
bit_m = lambda k_: 1 << (N + k_)
MASC_OBS = 1 | sum(bit_m(k_) for k_ in range(1, N + 1))     # o que o observador tem: S atual e as paginas

def passo(est, k_):                         # lei para a frente: acaso (S ^= e_k), depois registro (m_k ^= S)
    est = est ^ ((est >> k_) & 1)
    return est ^ ((est & 1) << (N + k_))

def passo_inv(est, k_):                     # a mesma lei ao contrario
    est = est ^ ((est & 1) << (N + k_))
    return est ^ ((est >> k_) & 1)

acasos = np.arange(2 ** N, dtype=np.int64)
conta_uns = np.array([bin(a).count("1") for a in acasos])
peso = p ** conta_uns * (1 - p) ** (N - conta_uns)
fronteira = acasos << 1                    # S = 0, paginas em branco, acasos quaisquer
teste = rng.integers(0, 2 ** (2 * N + 1), 1000)
assert all(np.array_equal(passo_inv(passo(teste, k_), k_), teste) for k_ in range(1, N + 1))

frente = {0: fronteira}                    # caderno em branco no comeco
for k_ in range(1, N + 1):
    frente[k_] = passo(frente[k_ - 1], k_)
tras = {N: fronteira}                      # caderno em branco no fim
for k_ in range(N, 0, -1):
    tras[k_ - 1] = passo_inv(tras[k_], k_)

def fracao(traj, j):
    """Para cada passo k: fracao da incerteza sobre S_k eliminada pelo que o observador tem no passo j."""
    out = []
    for k_ in range(N + 1):
        Hk = entropia(peso, traj[k_] & 1)
        out.append(np.nan if Hk < 1e-12 else info_mutua(peso, traj[j] & MASC_OBS, traj[k_] & 1) / Hk)
    return np.array(out)

Pv = lambda d: (1 - (1 - 2 * p) ** np.asarray(d, dtype=float)) / 2          # chance de S ter mudado em d passos
ks = np.arange(N + 1)
with np.errstate(divide="ignore", invalid="ignore"):
    formula_frente = np.where(ks <= agora, 1.0, 1 - h2(Pv(ks - agora)) / h2(Pv(ks)))
    formula_tras = np.where(ks >= agora, 1.0, 1 - h2(Pv(agora - ks)) / h2(Pv(N - ks)))
formula_frente[0] = np.nan; formula_tras[N] = np.nan
fr_f, fr_t = fracao(frente, agora), fracao(tras, agora)
print(f"A) {2 ** N} historias de acasos; lei reversivel conferida em 1000 estados")
print(f"A) caderno em branco no comeco: maior diferenca enumeracao x formula = {np.nanmax(np.abs(fr_f - formula_frente)):.1e}")
print(f"A) caderno em branco no fim:    maior diferenca enumeracao x formula = {np.nanmax(np.abs(fr_t - formula_tras)):.1e}")
print("A) passo k | em branco no comeco | em branco no fim   (observador no passo", agora, ")")
for k_ in ks:
    print(f"   {k_} | {fr_f[k_]:.4f} | {fr_t[k_]:.4f}")
compat = (frente[N] & (MASC_OBS & ~1)) == 0
print(f"A) historias compativeis com caderno em branco no comeco E no fim: {int(compat.sum())} de {2 ** N}"
      f" (todos os acasos nulos: {bool(np.all(acasos[compat] == 0))})")

# A2) teste de generalidade (Mlodinow e Brun): no passo "agora", o mundo e perturbado (S invertido),
# o caderno e mantido, e a lei segue para a frente. Os registros continuam valendo?
def segue_perturbado(traj, j):
    """Devolve, para cada passo k > j: a pagina k lida ANTES do passo k e o mundo S_k DEPOIS da perturbacao."""
    est = traj[j] ^ 1
    antes, mundo = {}, {}
    for k_ in range(j + 1, N + 1):
        antes[k_] = (est >> (N + k_)) & 1
        est = passo(est, k_)
        mundo[k_] = est & 1
    return antes, mundo, est
# universo com caderno em branco no comeco: as paginas ja escritas continuam corretas e as novas tambem
_, mundo_f, fim_f = segue_perturbado(frente, agora)
lembr_ok = np.mean([np.sum(peso[((frente[agora] >> (N + k_)) & 1) == (frente[k_] & 1)]) for k_ in range(1, agora + 1)])
novas_ok = np.mean([np.sum(peso[((fim_f >> (N + k_)) & 1) == mundo_f[k_]]) for k_ in range(agora + 1, N + 1)])
# universo com caderno em branco no fim: as paginas "do futuro" ainda batem com o que vai acontecer?
antes_t, mundo_t, fim_t = segue_perturbado(tras, agora)
premon_ok = np.mean([np.sum(peso[antes_t[k_] == mundo_t[k_]]) for k_ in range(agora + 1, N + 1)])
premon_sem = np.mean([np.sum(peso[((tras[agora] >> (N + k_)) & 1) == (tras[k_] & 1)]) for k_ in range(agora + 1, N + 1)])
branco_fim = np.sum(peso[(fim_t & (MASC_OBS & ~1)) == 0])
print(f"A2) em branco no comeco, mundo perturbado no passo {agora}: lembrancas corretas {lembr_ok:.4f}; registros novos corretos {novas_ok:.4f}")
print(f"A2) em branco no fim: 'premonicoes' corretas sem perturbar {premon_sem:.4f}; com o mundo perturbado {premon_ok:.4f};"
      f" chance de o caderno terminar em branco {branco_fim:.4f}")

fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.1), sharey=True)
for a, fr, fo, tit in ((ax[0], fr_f, formula_frente, "Caderno em branco no começo"),
                       (ax[1], fr_t, formula_tras, "Caderno em branco no fim")):
    a.axvline(agora, color=EIXO, lw=1)
    a.plot(ks, 100 * fo, color=CINZA, label="fórmula")
    a.plot(ks, 100 * fr, label="contando todas as histórias", **ponto(AZUL))
    a.text(agora, 121, "agora", ha="center", fontsize=9, color=TINTA)
    a.set_xticks(ks); a.set_xlim(-0.5, N + 0.5); a.set_ylim(-5, 132); a.set_yticks([0, 25, 50, 75, 100])
    a.set_xlabel("passo da história"); a.set_title(tit)
ax[0].set_ylabel("o que o caderno de agora diz\nsobre o mundo naquele passo (%)")
ax[0].text(2, 108, "passos anteriores: sabe tudo", ha="center", fontsize=9)
ax[0].text(6.3, 40, "passos seguintes:\nsó palpites", ha="center", fontsize=9)
ax[1].text(6, 108, "passos seguintes: sabe tudo", ha="center", fontsize=9)
ax[1].text(1.7, 40, "passos anteriores:\nsó palpites", ha="center", fontsize=9)
ax[1].legend(loc="lower right")
fig.tight_layout(w_pad=2); fig.savefig(os.path.join(OUT, "fig1_caderno_e_fronteira.png")); plt.close(fig)

# =====================================================================================
# B) Registro precisa de pagina em branco
# =====================================================================================
# B1) uma pagina que ja vinha rabiscada com chance q
qs = np.linspace(0, 0.5, 11)
qual_enum = []
for q in qs:
    s_, m_ = np.array([0, 0, 1, 1]), np.array([0, 1, 0, 1])       # S (moeda honesta) e pagina antes do registro
    w_ = 0.5 * np.where(m_ == 1, q, 1 - q)
    qual_enum.append(info_mutua(w_, s_, m_ ^ s_))                  # registro: pagina ^= S
qual_enum = np.array(qual_enum)
print(f"B1) fidelidade do registro x rabisco previo: maior diferenca enumeracao x formula = {np.max(np.abs(qual_enum - (1 - h2(qs)))):.1e}")

# B2) um observador com UMA pagina de trabalho e um estoque de R paginas em branco
NB, R = 6, 3
bS, bc = 1, 1 << (NB + 1)
be = lambda k_: 1 << k_
br = lambda k_: 1 << (NB + 1 + k_)
def estados_iniciais(R_):
    livres = [be(k_) for k_ in range(1, NB + 1)] + [br(k_) for k_ in range(R_ + 1, NB + 1)]   # bits sorteados
    idx = np.arange(2 ** len(livres), dtype=np.int64)
    est = np.zeros_like(idx)
    for i, b in enumerate(livres):
        est |= ((idx >> i) & 1) * b
    return est, np.full(idx.size, 1 / idx.size)
def troca(est, b1, b2):
    dif = (((est & b1) != 0) ^ ((est & b2) != 0)).astype(np.int64)
    return est ^ (dif * (b1 | b2))
def roda(R_, apaga):
    est, w_ = estados_iniciais(R_)
    masc_r = sum(br(k_) for k_ in range(1, NB + 1))
    qual, lixo = [], [entropia(w_, est & masc_r)]
    for k_ in range(1, NB + 1):
        est = est ^ ((est >> k_) & 1)                               # o mundo muda (moeda honesta)
        if apaga:
            est = troca(est, bc, br(k_))                           # troca a pagina usada pela proxima do estoque
        est = est ^ ((est & 1) * bc)                               # registro
        qual.append(info_mutua(w_, (est & bc) != 0, est & 1))
        lixo.append(entropia(w_, est & masc_r))
    return np.array(qual), np.array(lixo)
q_troca, lixo_troca = roda(R, True)
q_nunca, _ = roda(R, False)
q_sobra, lixo_sobra = roda(NB, True)
prev_troca = np.array([1.0 if k_ <= R else 0.0 for k_ in range(1, NB + 1)])
print(f"B2) estoque de {R} paginas em branco: fidelidade por passo = {np.round(q_troca, 6)} (previsto {prev_troca})")
print(f"B2) sem nunca apagar:                 fidelidade por passo = {np.round(q_nunca, 6)}")
print(f"B2) estoque de {NB} paginas em branco: fidelidade por passo = {np.round(q_sobra, 6)}")
print(f"B2) entropia do estoque (bits), estoque de {NB}: {np.round(lixo_sobra, 6)}")
print(f"B2) entropia do estoque (bits), estoque de {R}:  {np.round(lixo_troca, 6)}")

fig, ax = plt.subplots(1, 2, figsize=(11, 4.0))
qf = np.linspace(0, 0.5, 300)
ax[0].plot(100 * qf, 100 * (1 - h2(qf)), color=CINZA, label="fórmula")
ax[0].plot(100 * qs, 100 * qual_enum, label="contando todos os casos", **ponto(AZUL))
ax[0].set_xlabel("chance de a página já estar rabiscada (%)"); ax[0].set_ylabel("fidelidade do registro (%)")
ax[0].set_title("Página rabiscada registra mal"); ax[0].set_ylim(-5, 112); ax[0].set_yticks([0, 25, 50, 75, 100])
ax[0].legend(loc="upper right")
pk = np.arange(1, NB + 1)
ax[1].plot(pk, 100 * q_troca, color=AZUL, marker="o", ms=7, mec="white", mew=1.6, label=f"troca por página em branco (estoque de {R})")
ax[1].plot(pk, 100 * q_nunca, color=LARANJA, marker="o", ms=7, mec="white", mew=1.6, label="escreve sempre por cima, sem apagar")
ax[1].set_xticks(pk); ax[1].set_xlabel("acontecimento a registrar"); ax[1].set_ylim(-5, 132); ax[1].set_yticks([0, 25, 50, 75, 100])
ax[1].set_title("Lembrar gasta páginas em branco")
ax[1].annotate("o estoque acabou", xy=(R + 1, 0), xytext=(R + 1.2, 30), fontsize=9,
               arrowprops=dict(arrowstyle="-", color=EIXO, lw=0.8))
ax[1].legend(loc="upper right")
fig.tight_layout(w_pad=3); fig.savefig(os.path.join(OUT, "fig2_pagina_em_branco.png")); plt.close(fig)

# =====================================================================================
# C) Universo quantico parado com tres registros
# =====================================================================================
NC, theta, marcas = 21, np.pi / 12, (6, 10, 14)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
u1 = np.cos(theta / 2) * np.eye(2) - 1j * np.sin(theta / 2) * SX      # seta gira theta por tique
nM = len(marcas); dSM = 2 * 2 ** nM
def cnot(i):
    """Copia sigma_z de S na pagina i (ordem dos indices: S, M1, M2, M3)."""
    P = np.zeros((dSM, dSM))
    for a in range(dSM):
        s = (a >> nM) & 1
        P[a ^ (s << (nM - 1 - i)), a] = 1
    return P
passo_u = np.kron(u1, np.eye(2 ** nM))
V = {k_: (cnot(marcas.index(k_)) @ passo_u if k_ in marcas else passo_u) for k_ in range(1, NC)}
Hp = np.zeros((NC * dSM, NC * dSM), dtype=complex)
bl = lambda q: slice(dSM * q, dSM * (q + 1))
for k_ in range(1, NC):
    Hp[bl(k_ - 1), bl(k_ - 1)] += 0.5 * np.eye(dSM); Hp[bl(k_), bl(k_)] += 0.5 * np.eye(dSM)
    Hp[bl(k_), bl(k_ - 1)] -= 0.5 * V[k_];           Hp[bl(k_ - 1), bl(k_)] -= 0.5 * V[k_].conj().T
val, vec = np.linalg.eigh(Hp)
nucleo = vec[:, np.abs(val) < 1e-9]
def solucao(tique):
    """Estado de energia zero com seta para cima e caderno em branco no tique dado."""
    sem = np.zeros(NC * dSM, dtype=complex); sem[dSM * tique] = 1          # |tique> |cima> |000>
    Psi = nucleo @ (nucleo.conj().T @ sem)
    return Psi / np.linalg.norm(Psi)
def paginas(Psi):
    """Para cada tique: chance do tique e entropia (bits) de cada pagina."""
    T = Psi.reshape((NC, 2) + (2,) * nM)
    prob, ent = [], []
    for k_ in range(NC):
        prob.append(np.sum(np.abs(T[k_]) ** 2)); f = T[k_] / np.sqrt(prob[-1]); linha = []
        for i in range(nM):
            g = np.moveaxis(f, 1 + i, 0).reshape(2, -1)
            ev = np.linalg.eigvalsh(g @ g.conj().T); ev = ev[ev > 1e-14]
            linha.append(float(-np.sum(ev * np.log2(ev))))
        ent.append(linha)
    return np.array(prob), np.array(ent)
PsiF, PsiB = solucao(0), solucao(NC - 1)
pF, eF = paginas(PsiF); pB, eB = paginas(PsiB)
print(f"C) dimensao do nucleo: {nucleo.shape[1]} (esperado {dSM}); primeira energia acima de zero: {val[nucleo.shape[1]]:.4f}")
print(f"C) |H Psi|: branco no inicio {np.linalg.norm(Hp @ PsiF):.1e}; branco no fim {np.linalg.norm(Hp @ PsiB):.1e}; |<F|B>| = {abs(np.vdot(PsiF, PsiB)):.3f}")
print(f"C) chance de cada tique: inicio [{pF.min():.6f}, {pF.max():.6f}]; fim [{pB.min():.6f}, {pB.max():.6f}]; 1/N = {1 / NC:.6f}")
# caminho 2: medicoes em sequencia com colapso (mecanica quantica usual)
up = lambda n_: np.linalg.matrix_power(u1, n_)
seq = np.zeros((2,) * nM)
for a1 in (0, 1):
    for a2 in (0, 1):
        for a3 in (0, 1):
            seq[a1, a2, a3] = (abs(up(marcas[0])[a1, 0]) ** 2 * abs(up(marcas[1] - marcas[0])[a2, a1]) ** 2
                               * abs(up(marcas[2] - marcas[1])[a3, a2]) ** 2)
TF = PsiF.reshape((NC, 2) + (2,) * nM) * np.sqrt(NC)
pior = 0.0
for k_ in range(NC):
    mem = np.sum(np.abs(TF[k_]) ** 2, axis=0)                     # distribuicao do caderno no tique k
    esperado = np.zeros_like(seq); escritas = [i for i, j_ in enumerate(marcas) if j_ <= k_]
    marg = seq.sum(axis=tuple(i for i in range(nM) if i not in escritas), keepdims=True)
    idx = tuple(slice(None) if i in escritas else slice(0, 1) for i in range(nM))
    esperado[idx] = marg
    pior = max(pior, np.max(np.abs(mem - esperado)))
print(f"C) caderno em cada tique x medicoes em sequencia: maior diferenca {pior:.1e}")
print("C) historias registradas no ultimo tique (pagina1, pagina2, pagina3): chance")
memf = np.sum(np.abs(TF[NC - 1]) ** 2, axis=0)
for a in np.ndindex(*seq.shape):
    print(f"   {a}: universo parado {memf[a]:.6f} | sequencia {seq[a]:.6f}")
print("C) paginas escritas por tique (soma das entropias, bits):")
print("   branco no inicio:", " ".join(f"{v:.2f}" for v in eF.sum(axis=1)))
print("   branco no fim:   ", " ".join(f"{v:.2f}" for v in eB.sum(axis=1)))
print(f"C) espelhamento: maior diferenca entre fim[k] e inicio[{NC - 2}-k] = {np.max(np.abs(eB.sum(axis=1)[:NC - 1] - eF.sum(axis=1)[NC - 2::-1])):.1e}")

fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.0), sharey=True)
tq = np.arange(NC)
for a, e_, tit in ((ax[0], eF, "Caderno em branco no primeiro tique"), (ax[1], eB, "Caderno em branco no último tique")):
    a.step(tq, e_.sum(axis=1), where="post", color=CINZA, lw=1.2)
    a.plot(tq, e_.sum(axis=1), **ponto(AZUL, 6))
    a.set_xticks([0, 5, 10, 15, 20]); a.set_xlim(-0.8, NC - 0.2); a.set_ylim(-0.25, 3.7); a.set_yticks([0, 1, 2, 3])
    a.set_xlabel("leitura do relógio (tique)"); a.set_title(tit)
ax[0].set_ylabel("páginas escritas no caderno")
ax[0].text(0.3, 3.3, "em cada tique, o caderno guarda\no que aconteceu nos tiques anteriores", fontsize=9, va="center")
ax[1].text(20.3, 3.3, "em cada tique, o caderno guarda\no que vai acontecer nos tiques seguintes", fontsize=9, va="center", ha="right")
fig.tight_layout(w_pad=2); fig.savefig(os.path.join(OUT, "fig3_cada_tique_seu_caderno.png")); plt.close(fig)

# =====================================================================================
# D) Por que o dado mais recente serve de "presente"
# =====================================================================================
# Mundo: S muda com chance p a cada passo. O agente precisa adivinhar S no passo seguinte
# usando o registro de L passos atras (L = 0: o registro mais recente).
t_ag = N - 1
atrasos = np.arange(0, 7)
acerto_enum = np.array([np.sum(peso[(frente[t_ag + 1] & 1) == (frente[t_ag - L] & 1)]) for L in atrasos])
n_mc = 2_000_000
Smc = np.cumsum(rng.random(n_mc) < p) % 2
acerto_mc = np.array([np.mean(Smc[L + 1:] == Smc[:n_mc - L - 1]) for L in atrasos])
acerto_form = 1 - Pv(atrasos + 1)
print(f"D) acerto x atraso: maior diferenca enumeracao x formula {np.max(np.abs(acerto_enum - acerto_form)):.1e};"
      f" simulacao x formula {np.max(np.abs(acerto_mc - acerto_form)):.1e} (erro-padrao ~ {0.5 / np.sqrt(n_mc):.1e})")
print("D) atraso | acerto exato | simulacao")
for L in atrasos:
    print(f"   {L} | {acerto_enum[L]:.4f} | {acerto_mc[L]:.4f}")

fig, ax = plt.subplots(figsize=(6.8, 4.2))
Lf = np.linspace(0, 6, 200)
ax.axhline(50, color=EIXO, lw=1)
ax.plot(Lf, 100 * (1 - Pv(Lf + 1)), color=CINZA, label="fórmula")
ax.plot(atrasos, 100 * acerto_enum, label="contando todas as histórias", **ponto(AZUL))
ax.text(6, 46.6, "acerto por puro acaso: 50%", ha="right", fontsize=9)
ax.annotate("usando o registro\nmais recente", xy=(0, 80), xytext=(0.9, 88), fontsize=9,
            arrowprops=dict(arrowstyle="-", color=EIXO, lw=0.8))
ax.set_xticks(atrasos); ax.set_ylim(44, 96); ax.set_yticks([50, 60, 70, 80, 90])
ax.set_xlabel("idade do registro usado para decidir (passos)"); ax.set_ylabel("acerto ao prever o passo seguinte (%)")
ax.set_title("Dado velho ajuda menos a agir"); ax.legend(loc="upper right")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig4_dado_recente.png")); plt.close(fig)
