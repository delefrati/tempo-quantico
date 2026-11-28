"""Estudo 08 - calculos de apoio: um universo de brinquedo que reune os ingredientes dos
Estudos 03 a 07, para separar o que entra como ingrediente do que sai como consequencia.

Unidades: hbar = 1 e um tique do relogio = 1.

Modelo: relogio C (13 tiques), seta S (um qubit que gira um pouco a cada tique) e caderno M
(tres paginas). Nos tiques 3, 6 e 9, a pagina correspondente copia a seta.
O "universo" e um estado parado: H_prop |Psi> = 0.

A) Tres descricoes, os mesmos numeros: universo parado, historias inteiras e instante a instante.
B) Sem caderno, as historias se misturam e nao tem chance propria; com caderno, tem.
C) A mesma lei admite duas solucoes: caderno em branco no primeiro tique ou no ultimo. O lado
   de que ha lembrancas e o lado da ponta em branco.
D) Uma intervencao muda so o lado oposto ao da ponta em branco.
E) Historias que nao batem com o caderno tem peso zero.

Cada resultado e obtido por dois caminhos independentes e comparado.
"""
import os
import itertools
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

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
def ponto(cor, ms=7):
    return dict(marker="o", ms=ms, mfc=cor, mec="white", mew=1.4)

# ---------- modelo ----------
NC, theta, marcas = 13, np.pi / 9, (3, 6, 9)
nM = len(marcas); dM = 2 ** nM; dSM = 2 * dM          # ordem dos indices: S, M1, M2, M3
I2 = np.eye(2, dtype=complex); SX = np.array([[0, 1], [1, 0]], dtype=complex)
u1 = np.cos(theta / 2) * I2 - 1j * np.sin(theta / 2) * SX           # a seta gira theta por tique
u3 = np.linalg.matrix_power(u1, 3)                                  # tres tiques: de uma marca a seguinte
q = abs(u3[1, 0]) ** 2                                              # chance de a seta virar entre duas marcas

def cnot(i):
    """Copia a seta (cima = 0, baixo = 1) na pagina i."""
    P = np.zeros((dSM, dSM), dtype=complex)
    for a in range(dSM):
        s = (a >> nM) & 1
        P[a ^ (s << (nM - 1 - i)), a] = 1
    return P

def passos(registro=True, vira=None):
    """Lei do modelo: o operador de cada tique. 'vira' = tique em que a seta e invertida a forca."""
    V = {}
    for k in range(1, NC):
        op = np.kron(u1, np.eye(dM))
        if vira == k:
            op = np.kron(SX, np.eye(dM)) @ op
        if registro and k in marcas:
            op = cnot(marcas.index(k)) @ op
        V[k] = op
    return V

def h_prop(V):
    H = np.zeros((NC * dSM, NC * dSM), dtype=complex)
    bl = lambda t: slice(dSM * t, dSM * (t + 1))
    for k in range(1, NC):
        H[bl(k - 1), bl(k - 1)] += 0.5 * np.eye(dSM); H[bl(k), bl(k)] += 0.5 * np.eye(dSM)
        H[bl(k), bl(k - 1)] -= 0.5 * V[k];            H[bl(k - 1), bl(k)] -= 0.5 * V[k].conj().T
    return H

def historia(V, semente, tique):
    """Caminho direto: aplica a lei para a frente e para tras a partir do estado dado no tique."""
    est = [None] * NC; est[tique] = semente
    for k in range(tique + 1, NC):
        est[k] = V[k] @ est[k - 1]
    for k in range(tique, 0, -1):
        est[k - 1] = V[k].conj().T @ est[k]
    return np.concatenate(est) / np.sqrt(NC)

def do_nucleo(nucleo, tique):
    """Caminho pelo vinculo: projeta |tique>|cima>|000> nas solucoes de H_prop |Psi> = 0."""
    sem = np.zeros(NC * dSM, dtype=complex); sem[dSM * tique] = 1
    Psi = nucleo @ (nucleo.conj().T @ sem)
    return Psi / np.linalg.norm(Psi)

def tensor(Psi):
    return Psi.reshape((NC, 2) + (2,) * nM) * np.sqrt(NC)           # [tique, S, M1, M2, M3]

e0 = np.zeros(dSM, dtype=complex); e0[0] = 1                        # seta para cima, caderno em branco
V = passos(); H = h_prop(V)
val, vec = np.linalg.eigh(H); nucleo = vec[:, np.abs(val) < 1e-9]
PsiF = historia(V, e0, 0); PsiB = historia(V, e0, NC - 1)
PsiF_n = do_nucleo(nucleo, 0); PsiB_n = do_nucleo(nucleo, NC - 1)
print(f"Modelo: dimensao {NC * dSM}; solucoes do vinculo: {nucleo.shape[1]} (esperado {dSM}); "
      f"primeira energia acima de zero {val[nucleo.shape[1]]:.4f}; chance de virar entre marcas q = {q:.4f}")

# =====================================================================================
# A) Tres descricoes, os mesmos numeros
# =====================================================================================
hist = list(itertools.product((0, 1), repeat=nM))                   # (a1, a2, a3): seta nas tres marcas
PS = [np.kron(np.diag([1, 0]).astype(complex), np.eye(dM)), np.kron(np.diag([0, 1]).astype(complex), np.eye(dM))]
def trecho(V_, a, b):                                               # produto V_b ... V_a
    M_ = np.eye(dSM, dtype=complex)
    for k in range(a, b + 1):
        M_ = V_[k] @ M_
    return M_
def ramos(V_):
    """Vetor de cada historia: lei, projecao da seta em cada marca, lei, ... ate o ultimo tique."""
    segs = [trecho(V_, 1, 3), trecho(V_, 4, 6), trecho(V_, 7, 9)]; fim = trecho(V_, 10, NC - 1)
    out = {}
    for h in hist:
        v = e0
        for a, seg in zip(h, segs):
            v = PS[a] @ (seg @ v)
        out[h] = fim @ v
    return out
def decoerencia(r):
    return np.array([[np.vdot(r[hb], r[ha]) for hb in hist] for ha in hist])

# 1) universo parado: o que esta escrito no caderno no ultimo tique
TF = tensor(PsiF)
p_parado = np.array([np.sum(np.abs(TF[NC - 1][:, h[0], h[1], h[2]]) ** 2) for h in hist])
# 2) historias inteiras: termos diagonais do funcional de decoerencia; e pesos "ida x volta" (Estudo 07)
r_com = ramos(V); D_com = decoerencia(r_com); p_hist = D_com.diagonal().real
def ida_e_volta(segmentos):
    ida = np.prod([np.vdot(depois, U @ antes) for antes, U, depois in segmentos])
    volta = np.prod([np.vdot(antes, U.conj().T @ depois) for antes, U, depois in segmentos])
    return (ida * volta).real
b2 = np.eye(2, dtype=complex)
p_fpf = np.array([ida_e_volta([(b2[0], u3, b2[h[0]]), (b2[h[0]], u3, b2[h[1]]), (b2[h[1]], u3, b2[h[2]])]) for h in hist])
# 3) instante a instante: regra de Born e colapso em cada marca; conta exata e simulacao
def cadeia(h, f=(q, q, q)):
    p, ant = 1.0, 0
    for a, fj in zip(h, f):
        p *= fj if a != ant else 1 - fj; ant = a
    return p
p_seq = np.array([cadeia(h) for h in hist])
N_sim = 1_000_000
a1 = (rng.random(N_sim) < q).astype(int)
a2 = a1 ^ (rng.random(N_sim) < q); a3 = a2 ^ (rng.random(N_sim) < q)
freq = np.bincount(4 * a1 + 2 * a2 + a3, minlength=8) / N_sim
erro = np.sqrt(p_seq * (1 - p_seq) / N_sim)
print(f"A) |H Psi| = {np.linalg.norm(H @ PsiF):.1e}; caminho direto x caminho pelo vinculo: |<.|.>| = {abs(np.vdot(PsiF, PsiF_n)):.12f}")
print(f"A) maior diferenca: parado x sequencial {np.max(np.abs(p_parado - p_seq)):.1e}; historias x sequencial "
      f"{np.max(np.abs(p_hist - p_seq)):.1e}; ida-e-volta x sequencial {np.max(np.abs(p_fpf - p_seq)):.1e}")
print(f"A) simulacao ({N_sim} rodadas): maior desvio {np.max(np.abs(freq - p_seq) / erro):.2f} erros-padrao")
print("A) historia | universo parado | historias inteiras | instante a instante (simulacao)")
seta = lambda h: "".join("↓" if a else "↑" for a in h)
for i, h in enumerate(hist):
    print(f"   {seta(h)} | {p_parado[i]:.6f} | {p_hist[i]:.6f} | {freq[i]:.6f}")
# o caderno em cada tique x medicoes em sequencia
pior = 0.0
for k in range(NC):
    mem = np.sum(np.abs(TF[k]) ** 2, axis=0)
    esperado = np.zeros((2,) * nM)
    for h, p in zip(hist, p_seq):
        esperado[tuple(a if marcas[j] <= k else 0 for j, a in enumerate(h))] += p
    pior = max(pior, np.max(np.abs(mem - esperado)))
print(f"A) caderno em cada tique x medicoes em sequencia: maior diferenca {pior:.1e}")

fig, ax = plt.subplots(figsize=(9.6, 4.2))
xs = np.arange(8)
ax.bar(xs - 0.2, 100 * p_parado, width=0.14, color=AZUL, label="universo parado: o que está no caderno no último tique")
ax.bar(xs, 100 * p_hist, width=0.14, color=LARANJA, label="histórias inteiras: peso de cada história")
ax.bar(xs + 0.2, 100 * freq, width=0.14, color=CINZA, label="instante a instante: simulação de 1 milhão de rodadas")
for xx, vv in zip(xs, p_seq):
    ax.text(xx, 100 * vv + 1.4, f"{100 * vv:.1f}%".replace(".", ","), ha="center", fontsize=9)
ax.set_xticks(xs); ax.set_xticklabels([seta(h) for h in hist], fontsize=12)
ax.set_xlabel("posição da seta nas três marcas"); ax.set_ylabel("chance (%)")
ax.set_ylim(0, 100 * p_seq.max() * 1.5); ax.grid(axis="x", visible=False)
ax.set_title("Três maneiras de fazer a conta, os mesmos números"); ax.legend(loc="upper right")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig1_tres_descricoes.png")); plt.close(fig)

# =====================================================================================
# B) Sem caderno, as historias se misturam
# =====================================================================================
V0 = passos(registro=False); D_sem = decoerencia(ramos(V0))
amp = np.array([u3[h[2], h[1]] * u3[h[1], h[0]] * u3[h[0], 0] for h in hist])       # caminho 2: produto de amplitudes
D_sem2 = np.array([[amp[i] * np.conj(amp[j]) if hist[i][2] == hist[j][2] else 0 for j in range(8)] for i in range(8)])
fora = lambda D: np.max(np.abs(D - np.diag(D.diagonal())))
print(f"B) com caderno: maior termo de mistura {fora(D_com):.1e}; diagonal x chances {np.max(np.abs(D_com.diagonal().real - p_seq)):.1e}")
print(f"B) sem caderno: maior termo de mistura {fora(D_sem):.4f}; dois caminhos: maior diferenca {np.max(np.abs(D_sem - D_sem2)):.1e}")
# teste da soma: chance de a seta estar para baixo no ultimo tique
u_fim = np.linalg.matrix_power(u1, NC - 1 - marcas[-1])
def baixo_pelas_historias(D):
    return float(sum(D[i, i].real * abs(u_fim[1, hist[i][2]]) ** 2 for i in range(8)))
baixo_sem = abs(np.linalg.matrix_power(u1, NC - 1)[1, 0]) ** 2
baixo_com = float(np.sum(np.abs(TF[NC - 1][1]) ** 2))
print(f"B) seta para baixo no ultimo tique, sem caderno: conta direta {baixo_sem:.4f} | soma das historias {baixo_pelas_historias(D_sem):.4f}")
print(f"B) seta para baixo no ultimo tique, com caderno: conta direta {baixo_com:.4f} | soma das historias {baixo_pelas_historias(D_com):.4f}")

mapa = LinearSegmentedColormap.from_list("azul", ["#ffffff", "#bfd9f6", AZUL, "#0f3f7d"])
fig, ax = plt.subplots(1, 2, figsize=(10.4, 6.4), constrained_layout=True)
vmax = max(np.abs(D_sem).max(), np.abs(D_com).max())
for a, D, tit in ((ax[0], D_sem, "Sem caderno: as histórias se misturam"), (ax[1], D_com, "Com caderno: cada história tem a sua chance")):
    im = a.imshow(np.abs(D), cmap=mapa, vmin=0, vmax=vmax)
    a.set_xticks(range(8)); a.set_yticks(range(8))
    a.set_xticklabels([seta(h) for h in hist], fontsize=10); a.set_yticklabels([seta(h) for h in hist], fontsize=10)
    a.set_xticks(np.arange(-0.5, 8), minor=True); a.set_yticks(np.arange(-0.5, 8), minor=True)
    a.grid(False); a.grid(which="minor", color="white", linewidth=2); a.tick_params(which="both", length=0)
    for sp in a.spines.values():
        sp.set_visible(False)
    a.set_title(tit); a.set_xlabel("história")
ax[0].set_ylabel("história")
cb = fig.colorbar(im, ax=ax, location="bottom", shrink=0.55, aspect=40, pad=0.04)
cb.set_label("na diagonal: peso da história; fora dela: mistura entre duas histórias"); cb.outline.set_visible(False)
fig.savefig(os.path.join(OUT, "fig2_caderno_e_historias.png"), bbox_inches="tight", pad_inches=0.2); plt.close(fig)

# =====================================================================================
# C) Duas solucoes da mesma lei: a ponta em branco decide o lado das lembrancas
# =====================================================================================
def paginas(Psi):
    """Por tique: quantas paginas ja nao estao em branco, e a entropia (bits) de cada pagina."""
    T = tensor(Psi); escritas, ent = [], []
    for k in range(NC):
        linha = []
        for i in range(nM):
            g = np.moveaxis(T[k], 1 + i, 0).reshape(2, -1); rho = g @ g.conj().T
            ev = np.linalg.eigvalsh(rho); ev = ev[ev > 1e-14]
            linha.append(float(-np.sum(ev * np.log2(ev))))
        ent.append(linha); escritas.append(sum(1 for x in linha if x > 1e-9))
    return np.array(escritas), np.array(ent)
escF, entF = paginas(PsiF); escB, entB = paginas(PsiB)
print(f"C) |H Psi|: branco no inicio {np.linalg.norm(H @ PsiF):.1e}; branco no fim {np.linalg.norm(H @ PsiB):.1e}")
print(f"C) caminho direto x caminho pelo vinculo: inicio {abs(np.vdot(PsiF, PsiF_n)):.12f}; fim {abs(np.vdot(PsiB, PsiB_n)):.12f}; |<F|B>| = {abs(np.vdot(PsiF, PsiB)):.4f}")
print("C) paginas escritas por tique, branco no inicio:", " ".join(str(x) for x in escF))
print("C) paginas escritas por tique, branco no fim:   ", " ".join(str(x) for x in escB))
print(f"C) entropia das paginas (bits) quando escritas: inicio {np.round(entF[NC - 1], 4)}; fim {np.round(entB[0], 4)}")
print(f"C) espelhamento: fim[k] = inicio[{NC - 2}-k] em todos os tiques? {bool(np.all(escB[:NC - 1] == escF[NC - 2::-1]))}")

# =====================================================================================
# D) Uma intervencao muda so o lado oposto ao da ponta em branco
# =====================================================================================
TQ = 5                                                              # entre a primeira e a segunda marca
Vx = passos(vira=TQ)
def p_paginas(Psi, tique):
    T = tensor(Psi)[tique]; P = np.sum(np.abs(T) ** 2, axis=0)
    return np.array([P.sum(axis=tuple(j for j in range(nM) if j != i))[1] for i in range(nM)])
pF0, pFx = p_paginas(PsiF, NC - 1), p_paginas(historia(Vx, e0, 0), NC - 1)
pB0, pBx = p_paginas(PsiB, 0), p_paginas(historia(Vx, e0, NC - 1), 0)
def cadeia_marg(f):                                                 # caminho 2: cadeia de chances, pagina a pagina
    p, out = 0.0, []
    for fj in f:
        p = p * (1 - fj) + (1 - p) * fj; out.append(p)
    return np.array(out)
cF0, cFx = cadeia_marg((q, q, q)), cadeia_marg((q, 1 - q, q))        # para a frente: paginas 1, 2, 3
cB0, cBx = cadeia_marg((q, q, q))[::-1], cadeia_marg((q, q, 1 - q))[::-1]   # para tras: paginas 3, 2, 1
print(f"D) dois caminhos, maior diferenca: {max(np.max(np.abs(pF0 - cF0)), np.max(np.abs(pFx - cFx)), np.max(np.abs(pB0 - cB0)), np.max(np.abs(pBx - cBx))):.1e}")
print(f"D) branco no inicio: chance de cada pagina marcar 'baixo' sem intervencao {np.round(pF0, 4)}; com {np.round(pFx, 4)}")
print(f"D) branco no fim:    chance de cada pagina marcar 'baixo' sem intervencao {np.round(pB0, 4)}; com {np.round(pBx, 4)}")
print(f"D) mudanca por pagina (pontos percentuais): inicio {np.round(100 * np.abs(pFx - pF0), 2)}; fim {np.round(100 * np.abs(pBx - pB0), 2)}")

fig, ax = plt.subplots(1, 2, figsize=(11.6, 4.2))
tq = np.arange(NC)
ax[0].step(tq, escF, where="post", color=AZUL, lw=1.2)
ax[0].step(tq, escB, where="post", color=LARANJA, lw=1.2)
ax[0].plot(tq, escF, ls="none", label="caderno em branco no primeiro tique", **ponto(AZUL))
ax[0].plot(tq, escB, ls="none", label="caderno em branco no último tique", **ponto(LARANJA))
ax[0].legend(loc="upper center")
ax[0].set_xticks(range(0, NC, 3)); ax[0].set_xlim(-0.6, NC - 0.4); ax[0].set_ylim(-0.25, 4.5); ax[0].set_yticks([0, 1, 2, 3])
ax[0].set_xlabel("leitura do relógio (tique)"); ax[0].set_ylabel("páginas escritas no caderno")
ax[0].set_title("A mesma lei, duas soluções")
xs = np.arange(nM)
ax[1].bar(xs - 0.08, 100 * np.abs(pFx - pF0), width=0.11, color=AZUL, label="caderno em branco no primeiro tique")
ax[1].bar(xs + 0.08, 100 * np.abs(pBx - pB0), width=0.11, color=LARANJA, label="caderno em branco no último tique")
for xx, vv in zip(np.concatenate([xs - 0.08, xs + 0.08]), 100 * np.concatenate([np.abs(pFx - pF0), np.abs(pBx - pB0)])):
    ax[1].text(xx, vv + 0.9, f"{vv:.1f}".replace(".", ","), ha="center", fontsize=9)
ax[1].set_xticks(xs); ax[1].set_xticklabels([f"página {i + 1}\n(tique {m})" for i, m in enumerate(marcas)])
ax[1].set_xlim(-0.6, nM - 0.4); ax[1].set_ylim(0, 40); ax[1].grid(axis="x", visible=False)
ax[1].set_ylabel("mudança no registro (pontos percentuais)")
ax[1].set_title(f"Seta invertida à força no tique {TQ}: o que muda"); ax[1].legend(loc="upper right")
fig.tight_layout(w_pad=3); fig.savefig(os.path.join(OUT, "fig3_ponta_em_branco.png")); plt.close(fig)

# =====================================================================================
# E) Historias que nao batem com o caderno tem peso zero
# =====================================================================================
PM = []
for m in hist:
    d = np.zeros(dM); d[4 * m[0] + 2 * m[1] + m[2]] = 1
    PM.append(np.kron(np.eye(2), np.diag(d)))
peso = np.array([[np.linalg.norm(PM[j] @ r_com[h]) ** 2 for j in range(8)] for h in hist])       # [historia, caderno]
# caminho 2: pesos ida x volta com pontos fixos na base completa (seta e caderno) nas marcas e no fim
segs = [trecho(V, 1, 3), trecho(V, 4, 6), trecho(V, 7, 9), trecho(V, 10, NC - 1)]
peso2 = np.zeros((8, 8)); eb = np.eye(dSM, dtype=complex)
amp1 = segs[0] @ e0
for k1 in np.flatnonzero(np.abs(amp1) > 1e-14):
    c2 = segs[1][:, k1]
    for k2 in np.flatnonzero(np.abs(c2) > 1e-14):
        c3 = segs[2][:, k2]
        for k3 in np.flatnonzero(np.abs(c3) > 1e-14):
            c4 = segs[3][:, k3]
            for k4 in np.flatnonzero(np.abs(c4) > 1e-14):
                w = ida_e_volta([(e0, segs[0], eb[k1]), (eb[k1], segs[1], eb[k2]), (eb[k2], segs[2], eb[k3]), (eb[k3], segs[3], eb[k4])])
                peso2[4 * (k1 >> nM) + 2 * (k2 >> nM) + (k3 >> nM), k4 & (dM - 1)] += w
print(f"E) combinacoes de historia e caderno com peso: {int(np.sum(peso > 1e-12))} de {peso.size}; todas na diagonal? "
      f"{bool(np.allclose(peso, np.diag(peso.diagonal())))}")
print(f"E) dois caminhos: maior diferenca {np.max(np.abs(peso - peso2)):.1e}; soma dos pesos {peso.sum():.12f}")
