"""Estudo 04 - calculos de apoio: historias, pre e pos-selecao e condicoes finais.

Unidades: hbar = 1.

A) Somar todas as historias da o mesmo que evoluir passo a passo; historias so tem
   chance propria quando deixam registro.
B) Borracha quantica com escolha atrasada: a escolha posterior nao muda o que ja foi
   registrado; so muda como os registros sao separados.
C) Tres caixas: saber o comeco e o fim permite afirmacoes sobre o meio que o comeco
   sozinho nao permite (regra ABL).
D) Condicao final imposta como lei: quanto uma escolha posterior mudaria um resultado
   anterior, em funcao da mistura com o resto do universo ate o fim.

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
AZUL, LARANJA, AQUA, CINZA = "#257de0", "#f47230", "#00b894", "#9c9c9c"
AZUL_CLARO, AZUL_ESCURO = "#84b9f3", "#0e3d7e"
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

# =====================================================================================
# A) Todas as historias x passo a passo
# =====================================================================================
L, n_passos, meio = 5, 6, 3                     # 5 casas em anel, 6 passos, registro opcional no passo 3
H = np.zeros((L, L))
for x in range(L):
    H[x, (x + 1) % L] = H[(x + 1) % L, x] = -1.0
e, W = np.linalg.eigh(H)
u = W @ np.diag(np.exp(-1j * 0.6 * e)) @ W.conj().T      # evolucao em um passo
psi0 = np.zeros(L, dtype=complex); psi0[0] = 1

# caminho 1: passo a passo
psi_n = np.linalg.matrix_power(u, n_passos) @ psi0
# caminho 2: soma explicita sobre todas as historias (sequencias de casas intermediarias)
amp = np.zeros(L, dtype=complex); n_hist = 0
for b in range(L):
    for meio_caminho in itertools.product(range(L), repeat=n_passos - 1):
        seq = (0,) + meio_caminho + (b,)
        a = 1.0 + 0j
        for i in range(n_passos):
            a *= u[seq[i + 1], seq[i]]
        amp[b] += a; n_hist += 1
print(f"A) historias somadas: {n_hist}")
print(f"A) maior diferenca de amplitude, soma de historias x passo a passo: {np.max(np.abs(amp - psi_n)):.1e}")

# historias de dois tempos: (casa x no passo do meio, casa b no fim)
psi_m = np.linalg.matrix_power(u, meio) @ psi0
resto = np.linalg.matrix_power(u, n_passos - meio)
ramo = resto * psi_m[None, :]                       # ramo[b, x] = amplitude da historia (x, b)
p_sem = np.abs(ramo.sum(axis=1)) ** 2               # sem registro: amplitudes somam
p_soma = np.sum(np.abs(ramo) ** 2, axis=1)          # soma das chances de cada historia
interf = sum(abs(ramo[b, x] * np.conj(ramo[b, y])) for b in range(L) for x in range(L) for y in range(L) if x != y)
# com registro, caminho (i): registrador R copia x; estado final em S x R tem amplitudes ramo[b, x]
p_reg1 = np.sum(np.abs(ramo) ** 2, axis=1)
gram = ramo.conj().T @ ramo                         # <Phi_x|Phi_x'> em S; com o registrador vira delta_xx'
interf_reg = 0.0                                    # ramos com registros ortogonais nao interferem
# com registro, caminho (ii): canal de defasagem no passo do meio e evolucao da matriz densidade
rho_m = np.diag(np.abs(psi_m) ** 2).astype(complex)
p_reg2 = np.real(np.diag(resto @ rho_m @ resto.conj().T))
print(f"A) sem registro: soma das chances das historias difere da chance real em ate {np.max(np.abs(p_soma - p_sem)):.4f}")
print(f"A) peso de interferencia entre historias, sem registro: {interf:.4f}")
print(f"A) com registro: maior diferenca entre os dois caminhos {np.max(np.abs(p_reg1 - p_reg2)):.1e}; contra a soma das chances {np.max(np.abs(p_reg2 - p_soma)):.1e}")
print("A) casa | passo a passo | com registro no passo 3")
for b in range(L):
    print(f"   {b} | {abs(psi_n[b])**2:.4f} | {p_reg2[b]:.4f}")

fig, ax = plt.subplots(1, 2, figsize=(11, 4.0))
casas = np.arange(L)
ax[0].bar(casas, 100 * np.abs(psi_n) ** 2, width=0.15, color=CINZA, label="evoluindo passo a passo")
ax[0].plot(casas, 100 * np.abs(amp) ** 2, label=f"somando as {n_hist // L} histórias de cada chegada", **ponto(AZUL, 8))
ax[0].set_title("Duas contas, o mesmo resultado")
ax[1].bar(casas, 100 * p_sem, width=0.15, color=CINZA, label="sem registro do caminho")
ax[1].plot(casas, 100 * p_reg2, label="com registro da casa no passo 3", **ponto(AZUL, 8))
ax[1].set_title("Um registro no meio muda o resultado")
for a in ax:
    a.set_xticks(casas); a.set_xlabel("casa onde a partícula é encontrada no fim")
    a.set_ylim(0, 62); a.set_yticks([0, 10, 20, 30, 40, 50]); a.grid(axis="x", visible=False)
    a.legend(loc="upper right")
ax[0].set_ylabel("chance (%)")
fig.tight_layout(w_pad=3); fig.savefig(os.path.join(OUT, "fig1_historias.png")); plt.close(fig)

# =====================================================================================
# B) Borracha quantica com escolha atrasada
# =====================================================================================
# Par emaranhado: foton-sinal (fendas E, D) e foton-parceiro (marcas e, d): (|E e> + |D d>)/raiz(2)
Psi = np.eye(2, dtype=complex) / np.sqrt(2)                   # Psi[sinal, parceiro]
def tela(phi):                                                # estado do sinal detectado na fase phi
    return np.array([np.ones_like(phi), np.exp(1j * phi)]) / np.sqrt(2)
BASES = {"borracha": np.array([[1, 1], [1, -1]]) / np.sqrt(2),      # linhas: |+>, |->
         "qual fenda": np.eye(2)}                                     # linhas: |e>, |d>

# caminho 1 (exato): densidade conjunta p(phi, resultado do parceiro | base escolhida)
def conjunta(phi, base):
    x = tela(phi)                                             # x[s, ponto]
    amp_ = np.einsum("sp,si,oi->op", x.conj(), Psi, BASES[base].conj())
    return np.abs(amp_) ** 2 / np.pi                          # por unidade de phi em [-pi, pi)
phi_f = np.linspace(-np.pi, np.pi, 2001)
marg = {b: conjunta(phi_f, b).sum(axis=0) for b in BASES}
print(f"B) exato: todos os fotons, diferenca entre as duas escolhas posteriores: {np.max(np.abs(marg['borracha'] - marg['qual fenda'])):.1e}")
print(f"B) exato: desvio do padrao sem franjas 1/(2 pi): {max(np.max(np.abs(m - 1 / (2 * np.pi))) for m in marg.values()):.1e}")

# caminho 2 (simulacao em ordem): o sinal e detectado e registrado primeiro; so depois se escolhe a base
N_run, n_faixas, larg = 600_000, 36, 1.5                      # tela de -1.5 a 1.5 larguras de franja
xi = rng.uniform(-larg, larg, N_run); phi = 2 * np.pi * xi
rho_s = Psi @ Psi.conj().T
dens = np.real(np.einsum("sp,st,tp->p", tela(phi).conj(), rho_s, tela(phi)))
aceita = rng.random(N_run) < dens / dens.max()                # amostragem por rejeicao a partir do estado do sinal
xi, phi = xi[aceita], phi[aceita]
chi = np.einsum("sp,si->ip", tela(phi).conj(), Psi)           # estado do parceiro apos a deteccao do sinal
chi /= np.linalg.norm(chi, axis=0)
escolha = rng.integers(0, 2, xi.size)                          # 0 = borracha, 1 = qual fenda (decidida depois)
res = np.zeros(xi.size, dtype=int)
for cod, nome in enumerate(BASES):
    sel = escolha == cod
    p0 = np.abs(BASES[nome][0].conj() @ chi[:, sel]) ** 2
    res[sel] = (rng.random(sel.sum()) >= p0).astype(int)
bordas = np.linspace(-larg, larg, n_faixas + 1); centros = 0.5 * (bordas[1:] + bordas[:-1])
cont = {(c, o): np.histogram(xi[(escolha == c) & (res == o)], bordas)[0] for c in (0, 1) for o in (0, 1)}
tot = {c: cont[(c, 0)] + cont[(c, 1)] for c in (0, 1)}
n_c = {c: int((escolha == c).sum()) for c in (0, 1)}
# valores esperados por faixa, a partir do caminho 1
def esperado(base, o):
    out = []
    for lo, hi in zip(bordas[:-1], bordas[1:]):
        g = np.linspace(lo, hi, 201)
        out.append(np.trapezoid(conjunta(2 * np.pi * g, base)[o] * 2 * np.pi, g) / (2 * larg))
    return np.array(out)
esp = {(c, o): esperado(nome, o) for c, nome in enumerate(BASES) for o in (0, 1)}
z = np.concatenate([(cont[k] - n_c[k[0]] * esp[k]) / np.sqrt(np.maximum(n_c[k[0]] * esp[k], 1.0)) for k in cont])
z_tot = (tot[0] / n_c[0] - tot[1] / n_c[1]) / np.sqrt(tot[0] / n_c[0] ** 2 + tot[1] / n_c[1] ** 2)
print(f"B) simulacao: {xi.size} fotons; {n_c[0]} com escolha 'borracha', {n_c[1]} com 'qual fenda'")
print(f"B) simulacao x exato, subconjuntos: maior desvio = {np.max(np.abs(z)):.2f} erros-padrao; qui2/gl = {np.mean(z ** 2):.2f}")
print(f"B) todos os fotons, borracha x qual fenda: maior diferenca = {np.max(np.abs(z_tot)):.2f} erros-padrao")
vis = lambda h: (h.max() - h.min()) / (h.max() + h.min())
print(f"B) contraste das franjas: todos {vis(tot[0]):.3f}; parceiro '+' {vis(cont[(0, 0)]):.3f}; parceiro '-' {vis(cont[(0, 1)]):.3f}; 'qual fenda' {vis(cont[(1, 0)]):.3f}")

fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.1), sharey=True)
pc = lambda h, c: 100 * h / n_c[c]
ax[0].step(centros, pc(tot[1], 1), where="mid", color=CINZA, label="escolha posterior: ver por qual fenda passou")
ax[0].step(centros, pc(tot[0], 0), where="mid", color=AZUL, label="escolha posterior: apagar essa informação")
ax[0].set_title("Todos os fótons: a escolha posterior não muda nada")
xg = np.linspace(-larg, larg, 400)
fx = 100 / n_faixas
ax[1].plot(xg, fx * 0.5 * (1 + np.cos(2 * np.pi * xg)), color=AZUL, lw=1.2)
ax[1].plot(xg, fx * 0.5 * (1 - np.cos(2 * np.pi * xg)), color=LARANJA, lw=1.2)
ax[1].plot(xg, fx + 0 * xg, color=CINZA, lw=1.2)
ax[1].plot(centros, pc(cont[(0, 0)], 0), label="parceiro deu resultado +", **ponto(AZUL, 6))
ax[1].plot(centros, pc(cont[(0, 1)], 0), label="parceiro deu resultado −", **ponto(LARANJA, 6))
ax[1].plot(centros, pc(tot[0], 0), label="os dois juntos", **ponto(CINZA, 6))
ax[1].set_title("Os mesmos fótons, separados pelo resultado do parceiro")
for a in ax:
    a.set_xlim(-larg, larg); a.set_ylim(0, 4.6); a.set_xlabel("posição na tela (em larguras de franja)")
    a.legend(loc="upper center", ncol=1 if a is ax[0] else 3, columnspacing=1.0, handletextpad=0.3)
ax[0].set_ylabel("fótons por faixa da tela (%)")
fig.tight_layout(w_pad=2); fig.savefig(os.path.join(OUT, "fig2_borracha_quantica.png")); plt.close(fig)

# conferencia do teorema: nenhuma operacao posterior (que preserve traco) muda estatisticas anteriores
d = 4
def haar(dim):
    g = (rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))) / np.sqrt(2)
    q, r_ = np.linalg.qr(g); dg = np.diag(r_)
    return q * (dg / np.abs(dg))
v = haar(d)[:, 0]; rho = np.outer(v, v.conj())
Vm = haar(d * 3).reshape(d, 3, d, 3)[:, :, :, 0]            # instrumento com 3 resultados: K_y = Vm[:, y, :]
sig = [Vm[:, y, :] @ rho @ Vm[:, y, :].conj().T for y in range(3)]
p_antes = np.array([np.trace(s).real for s in sig])
pior = 0.0
for _ in range(200):
    Kc = haar(d * 5).reshape(d, 5, d, 5)[:, :, :, 0]         # canal posterior aleatorio (5 operadores de Kraus)
    p_dep = np.array([sum(np.trace(Kc[:, j, :] @ s @ Kc[:, j, :].conj().T) for j in range(5)).real for s in sig])
    pior = max(pior, np.max(np.abs(p_dep - p_antes)))
print(f"B) teorema: 200 operacoes posteriores aleatorias, maior mudanca nas chances anteriores: {pior:.1e}")

# =====================================================================================
# C) Tres caixas
# =====================================================================================
psi_i = np.ones(3) / np.sqrt(3)                               # comeco: (A + B + C)/raiz(3)
psi_f = np.array([1, 1, -1]) / np.sqrt(3)                     # fim:    (A + B - C)/raiz(3)
N_c = 900_000
print("C) caixa aberta | so o comeco | comeco e fim (regra ABL) | simulacao | rodadas que chegam ao fim certo")
abl, sim, so_inicio = [], [], []
for cx in range(3):
    Pc = np.zeros((3, 3)); Pc[cx, cx] = 1; Qc = np.eye(3) - Pc
    # caminho 1: regra ABL
    a_sim, a_nao = abs(psi_f @ Pc @ psi_i) ** 2, abs(psi_f @ Qc @ psi_i) ** 2
    abl.append(a_sim / (a_sim + a_nao))
    # caminho 2: simulacao rodada a rodada (regra de Born e colapso, sem usar a ABL)
    p_sim = float(psi_i @ Pc @ psi_i); so_inicio.append(p_sim)
    achou = rng.random(N_c) < p_sim
    est_sim, est_nao = Pc @ psi_i / np.sqrt(p_sim), Qc @ psi_i / np.sqrt(1 - p_sim)
    passou = rng.random(N_c) < np.where(achou, abs(psi_f @ est_sim) ** 2, abs(psi_f @ est_nao) ** 2)
    sim.append(achou[passou].mean())
    print(f"   {'ABC'[cx]} | {p_sim:.4f} | {abl[-1]:.4f} | {sim[-1]:.4f} | {passou.sum()} de {N_c} ({achou.mean():.4f} acharam, antes de separar)")

fig, ax = plt.subplots(figsize=(6.6, 4.2))
xs = np.arange(3)
ax.bar(xs - 0.05, 100 * np.array(so_inicio), width=0.08, color=CINZA, label="sabendo só como começou")
ax.bar(xs + 0.05, 100 * np.array(abl), width=0.08, color=AZUL, label="sabendo como começou e como terminou")
for xx, vv in zip(xs, abl):
    ax.text(xx + 0.05, 100 * vv + 2.5, f"{100 * vv:.0f}%", ha="center", fontsize=9, color=TINTA)
ax.set_xticks(xs); ax.set_xticklabels(["abrir a caixa A", "abrir a caixa B", "abrir a caixa C"])
ax.set_xlim(-0.5, 2.5); ax.set_ylim(0, 132); ax.set_yticks([0, 25, 50, 75, 100]); ax.grid(axis="x", visible=False)
ax.set_ylabel("chance de achar a partícula na caixa aberta (%)")
ax.set_title("Três caixas: o fim muda o que se pode dizer do meio")
ax.legend(loc="upper center")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig3_tres_caixas.png")); plt.close(fig)

# =====================================================================================
# D) Condicao final imposta como lei
# =====================================================================================
# S (qubit 0) preparado em |+>, medido em Z (resultado y). Em seguida, escolha posterior: nada ou inverter S.
# Depois S se mistura com um ambiente E de n_E qubits (circuito aleatorio) e o universo termina com a
# condicao final F. Efeito = |p(y=0 | nada, F) - p(y=0 | inverter, F)|: o quanto a escolha posterior
# mudaria o resultado anterior. Sem condicao final (F = identidade) o efeito e zero.
def aplica(M, g, q, n):
    """Aplica a porta g (4x4) nos qubits q, q+1, multiplicando a matriz M pela esquerda."""
    D = M.shape[1]
    T = np.tensordot(g.reshape(2, 2, 2, 2), M.reshape((2,) * n + (D,)), axes=([2, 3], [q, q + 1]))
    return np.moveaxis(T, [0, 1], [q, q + 1]).reshape(M.shape[0], D)

def camada(n, paridade):
    return [(q, haar(4)) for q in range(paridade, n - 1, 2)]

def pesos(U, n):
    """w[caso][y] = Tr[F U (|y><y| x rho_E) U^dagger] para os quatro casos (caminho direto)."""
    D = 2 ** n; h = D // 2
    P = np.abs(U) ** 2
    cols = {0: slice(0, h), 1: slice(h, D)}                    # colunas com S = y
    return {
        "parcial, E puro":  [P[:h, 0].sum(), P[:h, h].sum()],
        "parcial, E misto": [P[:h, cols[y]].sum() / h for y in (0, 1)],
        "total, E puro":    [P[0, 0], P[0, h]],
        "total, E misto":   [P[0, cols[y]].sum() / h for y in (0, 1)],
    }

def pesos_heisenberg(camadas, n):
    """Mesmos pesos, levando a condicao final para tras no tempo: F_agora = U^dagger F U."""
    D = 2 ** n; h = D // 2
    out = {}
    for nomeF, F in (("parcial", np.diag(np.r_[np.ones(h), np.zeros(h)]).astype(complex)),
                     ("total", np.diag(np.r_[1, np.zeros(D - 1)]).astype(complex))):
        for cam in reversed(camadas):
            for q, g in cam:
                F = aplica(F, g.conj().T, q, n)
                F = aplica(F.conj().T, g.conj().T, q, n).conj().T
        dg = np.real(np.diag(F))
        out[f"{nomeF}, E puro"] = [dg[0], dg[h]]
        out[f"{nomeF}, E misto"] = [dg[:h].sum() / h, dg[h:].sum() / h]
    return out

efeito = lambda w: abs(w[0] - w[1]) / (w[0] + w[1])
PROFS, N_CIRC, TAM = [0, 1, 2, 3, 4, 6, 8, 12, 16, 24, 40], 60, [2, 4, 6, 8]
CASOS = ["parcial, E puro", "parcial, E misto", "total, E puro", "total, E misto"]
med = {(nE, c): np.zeros(len(PROFS)) for nE in TAM for c in CASOS}
pior_h = 0.0
for nE in TAM:
    n = nE + 1
    for ic in range(N_CIRC):
        U = np.eye(2 ** n, dtype=complex); camadas = []
        for prof in range(max(PROFS) + 1):
            if prof in PROFS:
                w = pesos(U, n)
                for c in CASOS:
                    med[(nE, c)][PROFS.index(prof)] += efeito(w[c]) / N_CIRC
                if ic < 6 and prof in (0, 4, 16):                # conferencia pelo caminho de Heisenberg
                    wh = pesos_heisenberg(camadas, n)
                    pior_h = max(pior_h, max(abs(w[c][y] - wh[c][y]) for c in CASOS for y in (0, 1)))
            cam = camada(n, prof % 2); camadas.append(cam)
            for q, g in cam:
                U = aplica(U, g, q, n)
print(f"D) maior diferenca entre o caminho direto e o de Heisenberg: {pior_h:.1e}")
print("D) efeito medio (0 a 1) por profundidade de mistura:", PROFS)
for nE in TAM:
    for c in CASOS:
        print(f"   n_E={nE} | {c:17s} | " + " ".join(f"{v:.3f}" for v in med[(nE, c)]))
print("D) previsoes para mistura completa (n_E = 2, 4, 6, 8): total/E puro -> 0.500;")
print("   total/E misto ->", " ".join(f"{0.7979 / np.sqrt(2 * 2 ** nE + 1):.3f}" for nE in TAM),
      "; parcial/E puro ->", " ".join(f"{0.5642 / np.sqrt(2 ** (nE + 1) + 1):.3f}" for nE in TAM))

fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.2))
for nE, cor in ((2, AZUL_CLARO), (4, AZUL), (8, AZUL_ESCURO)):
    y = 100 * med[(nE, "parcial, E puro")]
    ax[0].plot(PROFS, y, color=cor, marker="o", ms=5, mec="white", mew=1.2)
    ax[0].annotate(f"resto do universo: {nE} qubits", xy=(PROFS[-1], y[-1]), xytext=(6, 0),
                   textcoords="offset points", va="center", fontsize=9, color=TINTA)
ax[0].set_xlim(-1, 58); ax[0].set_xticks([0, 10, 20, 30, 40]); ax[0].set_ylim(-4, 108)
ax[0].set_yticks([0, 25, 50, 75, 100])
ax[0].set_xlabel("quanto o sistema se mistura com o resto até o fim (camadas)")
ax[0].set_ylabel("efeito sobre o resultado anterior (%)")
ax[0].set_title("Condição final só sobre o sistema")
for c, cor, nome in (("total, E puro", LARANJA, "fixa tudo; universo começou definido"),
                     ("total, E misto", AQUA, "fixa tudo; resto começou desordenado"),
                     ("parcial, E puro", AZUL, "fixa só o sistema")):
    y = [100 * med[(nE, c)][-1] for nE in TAM]
    ax[1].plot(TAM, y, color=cor, marker="o", ms=7, mec="white", mew=1.6, label=nome)
ax[1].set_xticks(TAM); ax[1].set_xlim(1.6, 8.4); ax[1].set_ylim(-4, 108); ax[1].set_yticks([0, 25, 50, 75, 100])
ax[1].set_xlabel("tamanho do resto do universo (qubits)")
ax[1].set_title("Depois de mistura completa")
ax[1].legend(loc="upper right", title="a condição final...", title_fontsize=9, alignment="left")
fig.tight_layout(w_pad=2.5); fig.savefig(os.path.join(OUT, "fig4_condicao_final.png")); plt.close(fig)
