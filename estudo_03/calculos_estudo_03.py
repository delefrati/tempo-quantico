"""Estudo 03 - calculos de apoio: mecanismo de Page-Wootters em dimensao finita.

Unidades: hbar = 1 e um tique do relogio = 1.

Modelo: "universo" = relogio C (N niveis igualmente espacados) + sistema S (um qubit).
O estado global |Psi> e estacionario: (H_C + H_S - E_tot)|Psi> = 0.

A) O estado parado contem a evolucao: condicionar a leitura do relogio reproduz Schrodinger.
B) Sem emaranhamento entre relogio e sistema, nada muda.
C) Relogio lido com imprecisao: processos rapidos ficam borrados.
D) Perguntas sobre dois instantes: a objecao de Kuchar (1992) e a saida por registros internos.

Cada resultado e obtido por dois caminhos independentes e comparado.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------- aparencia (um destaque azul; cinza para o que e contexto) ----------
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
PONTO = dict(marker="o", ms=7, mfc=AZUL, mec="white", mew=1.6, ls="none")

SX = np.array([[0, 1], [1, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)
CIMA = np.array([1, 0], dtype=complex)                      # autoestado +1 de sigma_z
MAIS, MENOS = np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2)   # autoestados de sigma_x


def relogio(N):
    """Niveis de energia do relogio e estados de tempo |t_k> (colunas, na base de energia)."""
    E = 2 * np.pi * np.arange(N) / N
    T = np.exp(-1j * np.outer(E, np.arange(N))) / np.sqrt(N)
    return E, T


def universo(N, r, psi0):
    """Estado estacionario de relogio + qubit, com H_S = (w/2) sigma_x e w = 2 pi r / N.

    Caminho "sem tempo": diagonaliza H_tot, toma o nucleo (autovalor zero) e nele
    projeta a semente |t_0>|psi0>. Nenhuma equacao de evolucao e usada."""
    E, T = relogio(N)
    w = 2 * np.pi * r / N
    HS = 0.5 * w * SX
    Htot = np.kron(np.diag(E), np.eye(2)) + np.kron(np.eye(N), HS) - 0.5 * w * np.eye(2 * N)
    val, vec = np.linalg.eigh(Htot)
    nucleo = vec[:, np.abs(val) < 1e-9]
    Psi = nucleo @ (nucleo.conj().T @ np.kron(T[:, 0], psi0))
    Psi /= np.linalg.norm(Psi)
    return dict(N=N, E=E, T=T, w=w, HS=HS, Htot=Htot, val=val, vec=vec, dim_nucleo=nucleo.shape[1], Psi=Psi)


def condicionais(U):
    """Probabilidade de cada leitura do relogio e estado do sistema dado cada leitura."""
    M = U["Psi"].reshape(U["N"], 2)                 # M[n, s]
    phi = U["T"].conj().T @ M                       # phi[k, s] = (<t_k| x 1)|Psi>
    p = np.sum(np.abs(phi) ** 2, axis=1)
    return p, phi / np.sqrt(p)[:, None]


def schrodinger(HS, psi0, tempos):
    """Caminho usual: psi(t) = exp(-i H_S t) psi0, sem relogio e sem estado global."""
    e, W = np.linalg.eigh(HS)
    c = W.conj().T @ psi0
    return np.array([W @ (np.exp(-1j * e * t) * c) for t in np.atleast_1d(tempos)])


def media(op, psis):
    return np.real(np.einsum("ks,st,kt->k", psis.conj(), op, psis))


# =====================================================================================
# A) O universo parado que contem um filme
# =====================================================================================
N, r = 32, 2
U = universo(N, r, CIMA)
p, psiPW = condicionais(U)
k = np.arange(N)
psiS = schrodinger(U["HS"], CIMA, k)
fid = np.abs(np.einsum("ks,ks->k", psiPW.conj(), psiS)) ** 2
szPW, szS = media(SZ, psiPW), media(SZ, psiS)

# terceira construcao: "estado de historia" = soma dos quadros do filme, cada um colado a um tique
hist = sum(np.kron(U["T"][:, j], np.exp(1j * 0.5 * U["w"] * j) * psiS[j]) for j in k) / np.sqrt(N)

# visto de fora: evolucao no tempo externo tau
def evolui(vetor, tau):
    return U["vec"] @ (np.exp(-1j * U["val"] * tau) * (U["vec"].conj().T @ vetor))

taus = np.linspace(0, N, 1601)
semente = np.kron(U["T"][:, 0], CIMA)               # universo "comum": relogio em 0, seta para cima
semelh_PW = np.array([np.abs(np.vdot(U["Psi"], evolui(U["Psi"], t))) ** 2 for t in taus])
semelh_comum = np.array([np.abs(np.vdot(semente, evolui(semente, t))) ** 2 for t in taus])
rhoS = np.einsum("ns,nt->st", U["Psi"].reshape(N, 2), U["Psi"].reshape(N, 2).conj())

print("A) dimensao do nucleo de H_tot:", U["dim_nucleo"], "(esperado 2)")
print(f"A) |H_tot Psi| = {np.linalg.norm(U['Htot'] @ U['Psi']):.1e}   (estado estacionario)")
print(f"A) semelhanca minima com o estado inicial, visto de fora: {semelh_PW.min():.15f}")
print(f"A) prob. de cada leitura do relogio: min {p.min():.6f}, max {p.max():.6f}  (1/N = {1/N:.6f})")
print(f"A) fidelidade minima entre os dois caminhos: {fid.min():.15f}")
print(f"A) maior diferenca em <sigma_z>: {np.max(np.abs(szPW - szS)):.1e};  contra cos(w t): {np.max(np.abs(szPW - np.cos(U['w'] * k))):.1e}")
print(f"A) |<historia|Psi>| = {np.abs(np.vdot(hist, U['Psi'])):.15f}")
print(f"A) <sigma_z> sem condicionar: {np.real(np.trace(rhoS @ SZ)):+.1e}")

fig, ax = plt.subplots(1, 2, figsize=(11, 4.1))
ax[0].plot(taus, 100 * semelh_comum, color=CINZA, label="universo comum (relógio em 0, seta para cima)")
ax[0].plot(taus, 100 * semelh_PW, color=AZUL, label="universo de Page–Wootters")
ax[0].set_ylim(-4, 112); ax[0].set_xlim(0, N); ax[0].set_yticks([0, 25, 50, 75, 100])
ax[0].set_xlabel("tempo externo (em tiques), invisível para quem está dentro")
ax[0].set_ylabel("semelhança com o estado inicial (%)")
ax[0].set_title("Visto de fora: nada acontece")
ax[0].annotate("continua idêntico a si mesmo", xy=(16, 100), xytext=(16, 84), ha="center", color=TINTA,
               fontsize=9, arrowprops=dict(arrowstyle="-", color=EIXO, lw=0.8))
ax[0].annotate("muda logo no primeiro tique", xy=(1.2, 3), xytext=(5, 30), color=TINTA, fontsize=9,
               arrowprops=dict(arrowstyle="-", color=EIXO, lw=0.8))
ax[0].legend(loc="center right", bbox_to_anchor=(1.0, 0.56))

tt = np.linspace(0, N - 1, 600)
ax[1].plot(tt, media(SZ, schrodinger(U["HS"], CIMA, tt)), color=CINZA, label="equação de Schrödinger usual")
ax[1].plot(k, szPW, color=AZUL, label="universo parado, dada a leitura do relógio", **PONTO)
ax[1].set_ylim(-1.15, 1.45); ax[1].set_xlim(-0.8, N - 0.2); ax[1].set_yticks([-1, 0, 1])
ax[1].set_yticklabels(["para baixo", "de lado", "para cima"])
ax[1].set_xlabel("leitura do relógio (tique)"); ax[1].set_ylabel("direção da seta do sistema")
ax[1].set_title("Visto de dentro: a seta gira com o relógio")
ax[1].legend(loc="upper right", ncol=1)
fig.tight_layout(w_pad=3); fig.savefig(os.path.join(OUT, "fig1_fora_e_dentro.png")); plt.close(fig)

# =====================================================================================
# B) Sem emaranhamento, sem mudanca
# =====================================================================================
alfas = np.linspace(0, np.pi / 2, 19)
S_num, D_num = [], []
for a in alfas:
    psi0 = np.cos(a) * MAIS + np.sin(a) * MENOS       # mistura de dois autoestados de energia
    Ua = universo(N, r, psi0)
    sv = np.linalg.svd(Ua["Psi"].reshape(N, 2), compute_uv=False) ** 2      # coeficientes de Schmidt
    sv = sv[sv > 1e-15]
    S_num.append(float(-np.sum(sv * np.log2(sv))))
    _, psis = condicionais(Ua)
    D_num.append(np.max(np.sqrt(np.clip(1 - np.abs(psis @ psis[0].conj()) ** 2, 0, None))))
S_num, D_num = np.array(S_num), np.array(D_num)
q = np.cos(alfas) ** 2
with np.errstate(divide="ignore", invalid="ignore"):
    S_an = -np.nan_to_num(q * np.log2(q)) - np.nan_to_num((1 - q) * np.log2(1 - q))
D_an = np.sin(2 * alfas)
print(f"B) maior erro na entropia de emaranhamento: {np.max(np.abs(S_num - S_an)):.1e}")
print(f"B) maior erro na mudanca maxima:            {np.max(np.abs(D_num - D_an)):.1e}")
print("B) angulo (graus) | emaranhamento (bits) | mudanca maxima")
for a, S_, D_ in list(zip(alfas, S_num, D_num))[:10]:
    print(f"   {np.degrees(a):5.0f} | {S_:.4f} | {D_:.4f}")

af = np.linspace(1e-6, np.pi / 4, 400); qf = np.cos(af) ** 2
fig, ax = plt.subplots(figsize=(6.6, 4.4))
ax.plot(-qf * np.log2(qf) - (1 - qf) * np.log2(1 - qf), 100 * np.sin(2 * af), color=CINZA, label="fórmula")
ax.plot(S_num, 100 * D_num, color=AZUL, label="calculado a partir do estado parado", **PONTO)
ax.set_xlim(-0.04, 1.06); ax.set_ylim(-5, 118); ax.set_yticks([0, 25, 50, 75, 100])
ax.set_xlabel("emaranhamento entre o relógio e o sistema (bits)")
ax.set_ylabel("o quanto o sistema chega a mudar (%)")
ax.set_title("Sem emaranhamento, nada muda")
ax.annotate("sem emaranhamento:\no sistema fica parado", xy=(0, 0), xytext=(0.13, 12), fontsize=9,
            arrowprops=dict(arrowstyle="-", color=EIXO, lw=0.8))
ax.annotate("emaranhamento máximo:\na seta chega a inverter", xy=(1, 100), xytext=(0.47, 104), fontsize=9,
            arrowprops=dict(arrowstyle="-", color=EIXO, lw=0.8))
ax.legend(loc="lower right")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig2_emaranhamento_e_mudanca.png")); plt.close(fig)

# =====================================================================================
# C) Relogio lido com imprecisao
# =====================================================================================
N3, s = 240, 8.0            # relogio fino de 240 tiques, lido com imprecisao (desvio padrao) de 8 tiques

def peso(N, s):
    j = np.arange(N); d = np.minimum(j, N - j)
    w = np.exp(-d ** 2 / (2 * s ** 2))
    return w / w.sum()

def leitura_imprecisa(r):
    """<sigma_z> e pureza do sistema dada uma leitura imprecisa T do relogio, por dois caminhos."""
    Ur = universo(N3, r, CIMA)
    M = Ur["Psi"].reshape(N3, 2)
    psis = schrodinger(Ur["HS"], CIMA, np.arange(N3))
    w = peso(N3, s)
    sz1, sz2, pur, dif = [], [], [], 0.0
    for T0 in range(N3):
        wT = np.roll(w, T0)
        # caminho 1: elemento de POVM no espaco do relogio, traco parcial do estado global
        ET = (Ur["T"] * wT) @ Ur["T"].conj().T
        rho1 = np.einsum("mn,ns,mt->st", ET, M, M.conj()); rho1 /= np.trace(rho1)
        # caminho 2: media ponderada dos estados de Schrodinger
        rho2 = np.einsum("k,ks,kt->st", wT, psis, psis.conj())
        dif = max(dif, np.max(np.abs(rho1 - rho2)))
        sz1.append(np.real(np.trace(rho1 @ SZ))); sz2.append(np.real(np.trace(rho2 @ SZ)))
        pur.append(np.real(np.trace(rho1 @ rho1)))
    fator = float(np.sum(w * np.cos(Ur["w"] * np.arange(N3))))       # formula exata (soma discreta)
    return dict(w=Ur["w"], sz=np.array(sz1), sz2=np.array(sz2), pur=np.array(pur), dif=dif, fator=fator,
                ideal=media(SZ, psis))

rs = [1, 2, 3, 4, 5, 6, 8, 10, 12, 16]
res = {rr: leitura_imprecisa(rr) for rr in rs}
print("C) ciclos | imprecisao/ciclo | nitidez numerica | soma exata | gaussiana | pureza min | dif. entre caminhos")
for rr in rs:
    R = res[rr]; x = s * rr / N3
    print(f"   {rr:5d} | {x:6.3f} | {R['sz'].max():.6f} | {R['fator']:.6f} | {np.exp(-2*np.pi**2*x**2):.6f} | {R['pur'].min():.4f} | {R['dif']:.1e}")

fig, ax = plt.subplots(1, 3, figsize=(13, 3.9))
T_eixo = np.arange(N3)
for a, rr, nome in ((ax[0], 2, "Processo lento"), (ax[1], 12, "Processo rápido")):
    a.plot(T_eixo, res[rr]["ideal"], color=CINZA, lw=1.4, label="relógio perfeito")
    a.plot(T_eixo, res[rr]["sz"], color=AZUL, label="relógio impreciso")
    a.set_ylim(-1.15, 1.5); a.set_xlim(0, N3); a.set_yticks([-1, 0, 1]); a.set_xticks([0, 60, 120, 180, 240])
    a.set_yticklabels(["para baixo", "de lado", "para cima"])
    a.set_xlabel("leitura do relógio (tique)")
    a.set_title(f"{nome}: nitidez {100 * res[rr]['sz'].max():.0f}%")
    a.legend(loc="upper right", ncol=2)
ax[0].set_ylabel("direção da seta do sistema")
xf = np.linspace(0, 0.56, 300)
ax[2].plot(xf, 100 * np.exp(-2 * np.pi ** 2 * xf ** 2), color=CINZA, label="fórmula")
ax[2].plot([s * rr / N3 for rr in rs], [100 * res[rr]["sz"].max() for rr in rs], color=AZUL,
           label="calculado a partir do estado parado", **PONTO)
ax[2].set_xlim(-0.02, 0.58); ax[2].set_ylim(-5, 118); ax[2].set_yticks([0, 25, 50, 75, 100])
ax[2].set_xlabel("imprecisão do relógio ÷ duração de um ciclo")
ax[2].set_ylabel("nitidez do movimento visto (%)")
ax[2].set_title("Quanto mais rápido, mais borrado")
ax[2].legend(loc="upper right")
fig.tight_layout(w_pad=2.5); fig.savefig(os.path.join(OUT, "fig3_relogio_impreciso.png")); plt.close(fig)

# =====================================================================================
# D) Perguntas sobre dois instantes
# =====================================================================================
# Pergunta: "se a seta estava para cima no tique j, qual a chance de estar para baixo no tique k?"
BAIXO = np.array([0, 1], dtype=complex)
j = 4                                     # tique da primeira pergunta (w t_j = pi/2: seta "de lado")
Psi = U["Psi"]                            # o mesmo universo da parte A (N = 32, r = 2, seta para cima em t_0)

def projetor(kk, a):
    """|t_k><t_k| x |a><a|: 'o relogio marca k e a seta esta em a'."""
    tk = U["T"][:, kk]
    return np.kron(np.outer(tk, tk.conj()), np.outer(a, a.conj()))

# D1) formula de Page-Wootters aplicada duas vezes, como em Kuchar, eqs. (13.19)-(13.22)
A1 = projetor(j, CIMA)
den = np.vdot(Psi, A1 @ Psi).real
ingenua_vira = np.array([np.vdot(Psi, A1 @ projetor(kk, BAIXO) @ A1 @ Psi).real / den for kk in range(N)])
ingenua_fica = np.array([np.vdot(Psi, A1 @ projetor(kk, CIMA) @ A1 @ Psi).real / den for kk in range(N)])
viola = np.linalg.norm(U["Htot"] @ (A1 @ Psi)) / np.linalg.norm(A1 @ Psi)
padrao_vira = np.sin(0.5 * U["w"] * (k - j)) ** 2          # mecanica quantica usual: |<baixo|U(t_k - t_j)|cima>|^2
print(f"D1) formula aplicada duas vezes: chance de virar, maximo sobre os tiques = {ingenua_vira.max():.1e}")
print(f"D1) chance de continuar para cima: {ingenua_fica[j]:.6f} no proprio tique j; maximo nos outros = {np.delete(ingenua_fica, j).max():.1e}")
print(f"D1) resposta usual para a chance de virar chega a {padrao_vira.max():.6f}")
print(f"D1) |H_tot A1 Psi| / |A1 Psi| = {viola:.4f}   (estado projetado sai do nucleo: viola o vinculo)")

# D2) o mesmo universo com uma memoria interna M que registra a seta no tique j.
# Relogio = registro de posicao k = 0..N-1; o estado global e o autoestado de energia zero do
# Hamiltoniano de propagacao (construcao de Feynman-Kitaev), independente do tempo.
def universo_com_memoria(N, r, psi0, j):
    w = 2 * np.pi * r / N
    e, W = np.linalg.eigh(0.5 * w * SX)
    u = W @ np.diag(np.exp(-1j * e)) @ W.conj().T                 # evolucao da seta em um tique
    CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=complex)  # copia S em M
    passo = np.kron(u, np.eye(2))
    V = {kk: (CNOT @ passo if kk == j else passo) for kk in range(1, N)}
    H = np.zeros((4 * N, 4 * N), dtype=complex)
    b = lambda q: slice(4 * q, 4 * q + 4)
    for kk in range(1, N):
        H[b(kk - 1), b(kk - 1)] += 0.5 * np.eye(4); H[b(kk), b(kk)] += 0.5 * np.eye(4)
        H[b(kk), b(kk - 1)] -= 0.5 * V[kk];         H[b(kk - 1), b(kk)] -= 0.5 * V[kk].conj().T
    val, vec = np.linalg.eigh(H)
    nucleo = vec[:, np.abs(val) < 1e-9]
    semente = np.zeros(4 * N, dtype=complex); semente[:4] = np.kron(psi0, [1, 0])
    PsiM = nucleo @ (nucleo.conj().T @ semente); PsiM /= np.linalg.norm(PsiM)
    return dict(Psi=PsiM.reshape(N, 2, 2), H=H, dim_nucleo=nucleo.shape[1], u=u, lacuna=val[nucleo.shape[1]],
                residuo=np.linalg.norm(H @ PsiM))

UM = universo_com_memoria(N, r, CIMA, j)
PM = UM["Psi"]                                    # PM[k, seta, memoria]
# caminho 1 (sem tempo): no tique k, chance de a seta estar para baixo dado que a memoria diz "cima"
est_vira = np.array([abs(PM[kk, 1, 0]) ** 2 / (abs(PM[kk, 0, 0]) ** 2 + abs(PM[kk, 1, 0]) ** 2) for kk in range(j, N)])
est_conj = np.array([[[N * abs(PM[kk, bb, aa]) ** 2 for bb in (0, 1)] for aa in (0, 1)] for kk in range(j, N)])
# caminho 2 (usual): evolui ate j, mede (colapso), evolui ate k, mede de novo
psi_j = np.linalg.matrix_power(UM["u"], j) @ CIMA
p_a = np.abs(psi_j) ** 2
din_conj = np.array([[[p_a[aa] * abs(np.linalg.matrix_power(UM["u"], kk - j)[bb, aa]) ** 2 for bb in (0, 1)]
                      for aa in (0, 1)] for kk in range(j, N)])
din_vira = din_conj[:, 0, 1] / p_a[0]
antes = max(np.max(np.abs(PM[kk, :, 1])) for kk in range(j))                      # memoria vazia antes de j
antes_S = max(1 - abs(np.vdot(np.linalg.matrix_power(UM["u"], kk) @ CIMA, PM[kk, :, 0] * np.sqrt(N))) ** 2 for kk in range(j))
print(f"D2) dimensao do nucleo: {UM['dim_nucleo']} (esperado 4); |H Psi| = {UM['residuo']:.1e}; primeira energia acima de zero = {UM['lacuna']:.4f}")
print(f"D2) chance de a memoria dizer 'cima' ou 'baixo' no tique j: {p_a[0]:.6f}, {p_a[1]:.6f}")
print(f"D2) antes de j: memoria vazia (maior amplitude {antes:.1e}); seta segue Schrodinger (maior infidelidade {antes_S:.1e})")
print(f"D2) chance de virar, registros internos x mecanica quantica usual: maior diferenca {np.max(np.abs(est_vira - din_vira)):.1e}")
print(f"D2) probabilidades conjuntas (4 combinacoes, todos os tiques): maior diferenca {np.max(np.abs(est_conj - din_conj)):.1e}")
print("D2) tique k | usual | registros internos | formula aplicada duas vezes")
for kk in (4, 6, 8, 12, 16, 20):
    print(f"    {kk:3d} | {din_vira[kk - j]:.6f} | {est_vira[kk - j]:.6f} | {ingenua_vira[kk]:.6f}")

fig, ax = plt.subplots(figsize=(7.6, 4.4))
tt = np.linspace(j, N - 1, 500)
ax.plot(tt, 100 * np.sin(0.5 * U["w"] * (tt - j)) ** 2, color=CINZA, label="física usual (medir, esperar, medir de novo)")
ax.plot(np.arange(j, N), 100 * est_vira, color=AZUL, label="universo parado com memória interna", **PONTO)
ax.plot(np.arange(j, N), 100 * ingenua_vira[j:], color=LARANJA, label="fórmula original aplicada duas vezes")
ax.set_xlim(j - 0.8, N - 0.2); ax.set_ylim(-6, 132); ax.set_yticks([0, 25, 50, 75, 100])
ax.set_xlabel("tique da segunda pergunta")
ax.set_ylabel("chance de a seta ter virado para baixo (%)")
ax.set_title("A seta estava para cima no tique 4. E depois?")
ax.annotate("diz que a seta nunca vira", xy=(12, 0), xytext=(12, 14), ha="center", fontsize=9,
            arrowprops=dict(arrowstyle="-", color=EIXO, lw=0.8))
ax.legend(loc="upper center", ncol=1)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig4_dois_instantes.png")); plt.close(fig)
