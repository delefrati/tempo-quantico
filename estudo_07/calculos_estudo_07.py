"""Estudo 07 - calculos de apoio: a formulacao de pontos fixos (FPF) de Ridley e os
"muitos mundos retrocausais".

A) A regra de Born como produto de uma amplitude de ida (ramo para a frente do contorno de
   Keldysh) por uma de volta (ramo para tras).
B) Tres pontos fixos (comeco, meio, fim): a medida de existencia normalizada reproduz a regra ABL.
C) Um "agora" com dois passados e dois futuros: quatro mundos; a estatistica do passado que o
   modelo da equivale a nao saber nada sobre o que veio antes, e so muda quando um acontecimento
   anterior entra como ponto fixo conhecido.
D) A montagem de Maudlin (fig. 2 e eqs. 32-39 de Ridley e Adlam): as historias incompativeis com
   o que ja ficou registrado recebem medida zero.
E) Um ponto fixo no meio de uma historia muda as chances do fim, como faz um registro.

Cada resultado e obtido por dois caminhos independentes e comparado.
"""
import os
import itertools
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(20261128)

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
def ponto(cor, ms=8):
    return dict(marker="o", ms=ms, mfc=cor, mec="white", mew=1.6, ls="none")

def haar(dim):
    g = (rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))) / np.sqrt(2)
    q, r_ = np.linalg.qr(g); dg = np.diag(r_)
    return q * (dg / np.abs(dg))

def ida_e_volta(segmentos):
    """Medida (nao normalizada) de uma historia de pontos fixos.

    segmentos = lista de (estado_anterior, U, estado_posterior). No ramo para a frente do contorno
    propaga-se cada estado anterior ate o posterior; no ramo para tras, o posterior ate o anterior.
    A medida e o produto de todas as amplitudes de ida pelas de volta."""
    ida = np.prod([np.vdot(depois, U @ antes) for antes, U, depois in segmentos])
    volta = np.prod([np.vdot(antes, U.conj().T @ depois) for antes, U, depois in segmentos])
    return ida * volta

# =====================================================================================
# A) Dois pontos fixos: regra de Born
# =====================================================================================
d = 4
U = haar(d); phi1 = haar(d)[:, 0]; base = np.eye(d, dtype=complex)
med = np.array([ida_e_volta([(phi1, U, base[k])]) for k in range(d)])
born = np.abs(U @ phi1) ** 2                                   # postulado usual: |<k|U|phi1>|^2
print(f"A) parte imaginaria maxima da medida: {np.max(np.abs(med.imag)):.1e}; soma das medidas: {med.real.sum():.12f}")
print(f"A) maior diferenca entre ida x volta e a regra de Born: {np.max(np.abs(med.real - born)):.1e}")
pior = 0.0
for _ in range(2000):                                          # varredura em casos aleatorios, dimensoes 2 a 6
    dd = int(rng.integers(2, 7)); Uu = haar(dd); f1 = haar(dd)[:, 0]; B2 = haar(dd)
    mm = np.array([ida_e_volta([(f1, Uu, B2[:, k])]) for k in range(dd)])
    pior = max(pior, np.max(np.abs(mm - np.abs(B2.conj().T @ Uu @ f1) ** 2)), abs(mm.real.sum() - 1))
print(f"A) 2000 casos aleatorios (dimensoes 2 a 6): maior diferenca {pior:.1e}")

# =====================================================================================
# B) Tres pontos fixos: regra ABL
# =====================================================================================
d3 = 3
U1, U2 = haar(d3), haar(d3); pre = haar(d3)[:, 0]; pos = haar(d3)[:, 0]; b3 = np.eye(d3, dtype=complex)
m3 = np.array([ida_e_volta([(pre, U1, b3[n]), (b3[n], U2, pos)]).real for n in range(d3)])
fpf_abl = m3 / m3.sum()
abl = np.abs([np.vdot(pos, U2 @ b3[n]) * np.vdot(b3[n], U1 @ pre) for n in range(d3)]) ** 2
abl = abl / abl.sum()                                           # formula ABL
# caminho independente: simulacao rodada a rodada (Born e colapso), com pos-selecao
N_sim = 2_000_000
p_meio = np.abs(U1 @ pre) ** 2
n_sort = rng.choice(d3, size=N_sim, p=p_meio / p_meio.sum())
p_passa = np.abs(pos.conj() @ U2) ** 2                          # chance de terminar em 'pos' partindo de |n>
passou = rng.random(N_sim) < p_passa[n_sort]
freq = np.bincount(n_sort[passou], minlength=d3) / passou.sum()
erro = np.sqrt(abl * (1 - abl) / passou.sum())
print(f"B) medida normalizada x formula ABL: maior diferenca {np.max(np.abs(fpf_abl - abl)):.1e}")
print(f"B) simulacao ({passou.sum()} rodadas pos-selecionadas de {N_sim}): maior desvio {np.max(np.abs(freq - abl) / erro):.2f} erros-padrao")
print("B) resultado do meio | medida normalizada | simulacao")
for n in range(d3):
    print(f"   {n} | {fpf_abl[n]:.4f} | {freq[n]:.4f}")

fig, ax = plt.subplots(1, 2, figsize=(11, 4.0))
xs = np.arange(d)
ax[0].bar(xs, 100 * born, width=0.14, color=CINZA, label="regra de Born usual")
ax[0].plot(xs, 100 * med.real, label="amplitude de ida × amplitude de volta", **ponto(AZUL))
ax[0].set_xticks(xs); ax[0].set_xticklabels([f"resultado {k + 1}" for k in xs]); ax[0].set_title("Começo conhecido: a regra de Born")
x3 = np.arange(d3)
ax[1].bar(x3, 100 * freq, width=0.11, color=CINZA, label="simulação rodada a rodada")
ax[1].plot(x3, 100 * fpf_abl, label="ida × volta, com começo e fim fixados", **ponto(AZUL))
ax[1].set_xticks(x3); ax[1].set_xticklabels([f"resultado {k + 1}" for k in x3]); ax[1].set_title("Começo e fim conhecidos: o que há no meio")
for a in ax:
    a.set_ylim(0, 100 * max(born.max(), freq.max()) * 1.45); a.grid(axis="x", visible=False); a.legend(loc="upper right")
ax[0].set_ylabel("chance (%)")
fig.tight_layout(w_pad=3); fig.savefig(os.path.join(OUT, "fig1_ida_e_volta.png")); plt.close(fig)

# =====================================================================================
# C) Um "agora" com dois passados e dois futuros
# =====================================================================================
th1, th2 = np.arccos(np.sqrt(0.3)), np.arccos(np.sqrt(0.6))
rot = lambda th: np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]], dtype=complex)
V1, V2 = rot(th1), rot(th2)                 # t1 -> t e t -> t2
psi = np.array([1, 0], dtype=complex)       # o "agora"
e2 = np.eye(2, dtype=complex)               # passados {a, b} em t1 e futuros {c, d} em t2
mundos = np.array([[ida_e_volta([(e2[x], V1, psi), (psi, V2, e2[y])]).real for y in (0, 1)] for x in (0, 1)])
A_p = np.abs([np.vdot(psi, V1 @ e2[x]) for x in (0, 1)]) ** 2
A_f = np.abs([np.vdot(e2[y], V2 @ psi) for y in (0, 1)]) ** 2
dec = [A_p.sum() * A_f.sum(), sum(A_p[x] * A_f.sum() for x in (0, 1)), sum(A_p.sum() * A_f[y] for y in (0, 1)), mundos.sum()]
print("C) medida dos quatro mundos (passado, futuro):", {("ab"[x], "cd"[y]): round(float(mundos[x, y]), 4) for x in (0, 1) for y in (0, 1)})
print(f"C) as quatro decomposicoes da medida total (eqs. 42-45 de Ridley): {np.round(dec, 12)}")
p_pass_fpf = mundos.sum(axis=1) / mundos.sum()
p_fut_fpf = mundos.sum(axis=0) / mundos.sum()
# caminho independente: conjunto de rodadas com um sorteio do passado, evolucao e selecao do "agora"
def retrodicao(priori, n_run=2_000_000):
    x = rng.choice(2, size=n_run, p=priori)
    agora_ok = rng.random(n_run) < A_p[x]                       # chance de o sistema estar em psi no instante t
    return np.bincount(x[agora_ok], minlength=2) / agora_ok.sum(), int(agora_ok.sum())
f_unif, n_unif = retrodicao([0.5, 0.5]); f_esp, n_esp = retrodicao([0.9, 0.1])
bayes = lambda pr: np.array(pr) * A_p / np.sum(np.array(pr) * A_p)
print(f"C) chance de cada futuro pelo modelo: {np.round(p_fut_fpf, 4)}; regra de Born: {np.round(A_f, 4)}")
print(f"C) chance de cada passado pelo modelo: {np.round(p_pass_fpf, 4)}")
print(f"C) simulacao sem saber nada do passado (50/50): {np.round(f_unif, 4)}  (Bayes: {np.round(bayes([0.5, 0.5]), 4)}; {n_unif} rodadas)")
print(f"C) simulacao com um passado quase certo (90/10): {np.round(f_esp, 4)}  (Bayes: {np.round(bayes([0.9, 0.1]), 4)}; {n_esp} rodadas)")
# o mesmo modelo, agora com um acontecimento anterior (em t0) incluido como ponto fixo conhecido
V0 = rot(np.arccos(np.sqrt(0.9))); ini0 = np.array([1, 0], dtype=complex)   # |<a|V0|ini>|^2 = 0,9
m_com = np.array([ida_e_volta([(ini0, V0, e2[x]), (e2[x], V1, psi)]).real for x in (0, 1)])
p_pass_com = m_com / m_com.sum()
print(f"C) modelo com um ponto fixo anterior em t0: {np.round(p_pass_com, 4)}")

fig, ax = plt.subplots(figsize=(7.6, 4.4))
xs = np.arange(2)
ax.bar(xs - 0.07, 100 * f_unif, width=0.09, color=CINZA, label="simulação: nada se sabe do que veio antes")
ax.bar(xs + 0.07, 100 * f_esp, width=0.09, color=LARANJA, label="simulação: o que veio antes favorecia o passado 1")
ax.plot(np.concatenate([xs - 0.07, xs + 0.07]), 100 * np.concatenate([p_pass_fpf, p_pass_com]),
        label="modelo dos mundos retrocausais, com a mesma informação", **ponto(AZUL))
for xx, vv in zip(np.concatenate([xs - 0.07, xs + 0.07]), np.concatenate([p_pass_fpf, p_pass_com])):
    ax.text(xx, 100 * vv + 4, f"{100 * vv:.0f}%", ha="center", fontsize=9)
ax.set_xticks(xs); ax.set_xticklabels(["passado 1", "passado 2"]); ax.set_xlim(-0.6, 1.6)
ax.set_ylim(0, 138); ax.set_yticks([0, 25, 50, 75, 100]); ax.grid(axis="x", visible=False)
ax.set_ylabel("chance de cada passado, dado o agora (%)"); ax.set_title("De qual passado veio este agora?")
ax.legend(loc="upper right")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig2_dois_passados.png")); plt.close(fig)

# =====================================================================================
# D) Montagem de Maudlin: historias incompativeis com o registro tem medida zero
# =====================================================================================
# Tres qubits: caminho da particula (0 = direita, 1 = esquerda), detector A, detector B.
# t0 -> t1: se a particula vai para a direita, A a detecta (e ela segue adiante).
# t1 -> t2: B a detecta nos dois casos: atras de A, se ela foi para a direita; ou, se A nao
#           disparou, depois de girar para o lado esquerdo.
def idx(p, a, b):
    return 4 * p + 2 * a + b
P1 = np.zeros((8, 8)); P2 = np.zeros((8, 8))
for p, a, b in itertools.product((0, 1), repeat=3):
    P1[idx(p, a ^ (1 - p), b), idx(p, a, b)] = 1               # A dispara se p = direita
    P2[idx(p, a, b ^ (a ^ p)), idx(p, a, b)] = 1                # B dispara se (A, direita) ou (nao A, esquerda)
assert np.allclose(P1 @ P1.T, np.eye(8)) and np.allclose(P2 @ P2.T, np.eye(8))   # sao permutacoes (unitarias)
ini = np.zeros(8, dtype=complex); ini[idx(0, 0, 0)] = ini[idx(1, 0, 0)] = 1 / np.sqrt(2)
e8 = np.eye(8, dtype=complex)
rot_ab = lambda a, b: ("A" if a else "¬A") + " ∧ " + ("B" if b else "¬B")
med_h = {}
for k1 in range(8):
    for k2 in range(8):
        m_ = ida_e_volta([(ini, P1.astype(complex), e8[k1]), (e8[k1], P2.astype(complex), e8[k2])]).real
        chave = ((k1 >> 1) & 1, k1 & 1, (k2 >> 1) & 1, k2 & 1)   # (A, B) em t1 e (A, B) em t2
        med_h[chave] = med_h.get(chave, 0.0) + m_
# caminho independente: simulacao rodada a rodada com medicoes em t1 e t2
n_d = 400_000
cont = {}
est1 = P1 @ ini; pr1 = np.abs(est1) ** 2
k1s = rng.choice(8, size=n_d, p=pr1 / pr1.sum())
for k1 in np.unique(k1s):
    est2 = P2 @ e8[k1]; pr2 = np.abs(est2) ** 2
    k2s = rng.choice(8, size=int((k1s == k1).sum()), p=pr2 / pr2.sum())
    for k2, c in zip(*np.unique(k2s, return_counts=True)):
        chave = ((k1 >> 1) & 1, k1 & 1, (k2 >> 1) & 1, k2 & 1)
        cont[chave] = cont.get(chave, 0) + c
H = {"h1": (1, 0, 1, 1), "h2": (1, 0, 0, 1), "h3": (0, 0, 1, 1), "h4": (0, 0, 0, 1)}   # eqs. 32-35 de Ridley e Adlam
print("D) historia (em t1 -> em t2) | medida | frequencia na simulacao")
for nome, chave in H.items():
    print(f"   {nome}: {rot_ab(chave[0], chave[1])} -> {rot_ab(chave[2], chave[3])} | {med_h[chave]:.4f} | {cont.get(chave, 0) / n_d:.4f}")
print(f"D) soma das medidas: {sum(med_h.values()):.12f}; historias com medida nula: {sum(1 for v in med_h.values() if v < 1e-12)} de {len(med_h)}")

nomes = [("A dispara;\ndepois B também", H["h1"]), ("A não dispara;\nB gira e dispara", H["h4"]),
         ("A dispara e depois\nconsta como não disparado", H["h2"]), ("A não dispara e depois\nconsta como disparado", H["h3"])]
fig, ax = plt.subplots(figsize=(9.2, 4.2))
xs = np.arange(len(nomes)); vals = [100 * med_h[c] for _, c in nomes]
ax.bar(xs, vals, width=0.1, color=AZUL)
for xx, vv in zip(xs, vals):
    ax.text(xx, vv + 2, f"{vv:.0f}%", ha="center", fontsize=10)
ax.set_xticks(xs); ax.set_xticklabels([n for n, _ in nomes]); ax.set_xlim(-0.6, 3.6)
ax.set_ylim(0, 72); ax.set_yticks([0, 25, 50]); ax.grid(axis="x", visible=False)
ax.set_ylabel("peso da história no modelo (%)"); ax.set_title("Histórias incompatíveis com o que ficou registrado têm peso zero")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig3_peso_das_historias.png")); plt.close(fig)

# =====================================================================================
# E) Um ponto fixo no meio funciona como um registro
# =====================================================================================
# Mesmo comeco e mesmas evolucoes da parte B. Compara-se a chance de cada resultado final
# (i) em historias com dois pontos fixos (comeco e fim) e (ii) em historias com tres (comeco, meio, fim).
amp = np.array([[np.vdot(b3[k], U2 @ b3[n]) * np.vdot(b3[n], U1 @ pre) for n in range(d3)] for k in range(d3)])
p_fim_sem = np.array([ida_e_volta([(pre, U2 @ U1, b3[k])]).real for k in range(d3)])          # dois pontos fixos
p_fim_com = np.array([sum(ida_e_volta([(pre, U1, b3[n]), (b3[n], U2, b3[k])]).real for n in range(d3)) for k in range(d3)])
print(f"E) sem ponto fixo no meio: ida x volta {np.round(p_fim_sem, 4)}; soma das amplitudes ao quadrado {np.round(np.abs(amp.sum(axis=1)) ** 2, 4)}")
print(f"E) com ponto fixo no meio: ida x volta {np.round(p_fim_com, 4)}; soma dos quadrados {np.round((np.abs(amp) ** 2).sum(axis=1), 4)}")
# caminho independente: simulacao rodada a rodada, com e sem medicao no meio
N_e = 1_000_000
n_meio = rng.choice(d3, size=N_e, p=p_meio / p_meio.sum())
p_k_dado_n = np.abs(U2) ** 2                                   # [k, n] = |<k|U2|n>|^2
u = rng.random(N_e); acum = np.cumsum(p_k_dado_n[:, n_meio], axis=0)
k_com = (u[None, :] > acum).sum(axis=0).clip(max=d3 - 1)
f_com = np.bincount(k_com, minlength=d3) / N_e
pb = np.abs(U2 @ U1 @ pre) ** 2
f_sem = np.bincount(rng.choice(d3, size=N_e, p=pb / pb.sum()), minlength=d3) / N_e
print(f"E) simulacao sem medicao no meio: {np.round(f_sem, 4)}; com medicao no meio: {np.round(f_com, 4)}")
print(f"E) maior desvio da simulacao: {np.max(np.abs(f_sem - p_fim_sem) / np.sqrt(p_fim_sem * (1 - p_fim_sem) / N_e)):.2f} e "
      f"{np.max(np.abs(f_com - p_fim_com) / np.sqrt(p_fim_com * (1 - p_fim_com) / N_e)):.2f} erros-padrao")
print(f"E) maior diferenca entre os dois casos: {100 * np.max(np.abs(p_fim_com - p_fim_sem)):.1f} pontos percentuais")

fig, ax = plt.subplots(figsize=(7.6, 4.4))
xs = np.arange(d3)
ax.bar(xs - 0.07, 100 * f_sem, width=0.09, color=CINZA, label="simulação: nada acontece no meio")
ax.bar(xs + 0.07, 100 * f_com, width=0.09, color=LARANJA, label="simulação: o meio fica registrado")
ax.plot(np.concatenate([xs - 0.07, xs + 0.07]), 100 * np.concatenate([p_fim_sem, p_fim_com]),
        label="modelo: sem e com ponto fixo no meio", **ponto(AZUL))
for xx, vv in zip(np.concatenate([xs - 0.07, xs + 0.07]), np.concatenate([p_fim_sem, p_fim_com])):
    ax.text(xx, 100 * vv + 4, f"{100 * vv:.0f}%", ha="center", fontsize=9)
ax.set_xticks(xs); ax.set_xticklabels([f"resultado final {k + 1}" for k in xs]); ax.set_xlim(-0.6, d3 - 0.4)
ax.set_ylim(0, 100 * max(p_fim_sem.max(), p_fim_com.max()) * 1.75); ax.grid(axis="x", visible=False)
ax.set_ylabel("chance de cada resultado final (%)"); ax.set_title("Um ponto fixo no meio muda as chances do fim")
ax.legend(loc="upper right")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig4_ponto_fixo_no_meio.png")); plt.close(fig)
