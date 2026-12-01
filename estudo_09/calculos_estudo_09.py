"""Estudo 09 - calculos de apoio: por que nao se age sobre o passado (H6).

Pergunta: a direcao da influencia de uma acao pode sair da conta, em vez de entrar pela
definicao de "agir"? Nos Estudos 06 e 08, agir era mudar algo mantendo fixa UMA ponta da
historia, e por isso o efeito so podia aparecer do outro lado. Aqui se usam duas definicoes
que nao escolhem a ponta:

- Schulman (2000): mantem fixas as DUAS pontas e compara o comportamento macroscopico com e
  sem uma perturbacao no meio. Modelo: gas de "mapa do gato" (x' = x + y, y' = x + 2y, mod 1)
  com graos de 0,1 x 0,1. Perturbacao: no passo t0 -> t0+1 aplica-se outro mapa
  (x' = 2x + 3y, y' = x + 2y, mod 1), tambem reversivel e que preserva area.
- Cotler, Han, Qi e Yang (2019): influencia causal quantica media (aQCI). Insere-se uma
  operacao unitaria U num ponto x e mede-se quanto as correlacoes num instante m dependem de U.
  As duas pontas entram como operadores de fronteira: estado inicial rho_i e operador final
  rho_f (rho_f = identidade quer dizer "sem condicao no fim").

A) Duas pontas fixas: perturbando perto do comeco, o efeito macroscopico fica depois; perto do
   fim, fica antes. Tres caminhos: contagem exata numa rede finita, sorteio continuo e a
   formula de fatoracao de Schulman (evolucao a partir de uma ponta so).
B) Uma ponta so: o lado da ponta fixa nao muda nada (identidade). Contraste com A.
C) O resto do "lado errado" diminui quando a outra ponta se afasta.
D) No nivel fino, os conjuntos de solucoes com e sem perturbacao quase nao se sobrepoem,
   antes e depois; nao ha correspondencia individual entre as solucoes.
E) Versao quantica: a influencia corre a partir da ponta com condicao; com condicao so numa
   ponta, para tras e zero exato; com condicao nas duas, vai para os dois lados.

Cada resultado e obtido por dois caminhos independentes e comparado.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------- aparencia (a mesma dos estudos anteriores) ----------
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

# =====================================================================================
# Parte classica: gas de mapa do gato com condicoes nas duas pontas (Schulman 2000)
# =====================================================================================
MG = 10                 # graos por lado
G = MG * MG             # numero de graos
E0, ET = (2, 3), (6, 1)  # grao exigido no inicio e no fim: x em [0,2;0,3), y em [0,3;0,4) etc.
T_PADRAO = 16
NREDE = 30000           # rede N x N; o grao inicial tem (N/10)^2 = 9 milhoes de pontos
NSORTEIO = 9_000_000


def passo_rede(i, j, N, perturbado):
    if perturbado:
        return (2 * i + 3 * j) % N, (i + 2 * j) % N
    return (i + j) % N, (i + 2 * j) % N


def passo_cont(x, y, perturbado):
    if perturbado:
        return (2 * x + 3 * y) % 1.0, (x + 2 * y) % 1.0
    return (x + y) % 1.0, (x + 2 * y) % 1.0


def rede(N, T, t0, so_inicio=False):
    """Contagem exata: todos os pontos da rede N x N no grao inicial; ficam os que caem no
    grao final no tempo T. Devolve a distribuicao nos graos em cada t (linhas t = 0..T),
    o numero de solucoes e os pontos iniciais das solucoes (codificados i*N + j)."""
    s = N // MG
    I, J = np.meshgrid(np.arange(E0[0] * s, (E0[0] + 1) * s, dtype=np.int64),
                       np.arange(E0[1] * s, (E0[1] + 1) * s, dtype=np.int64), indexing="ij")
    I, J = I.ravel(), J.ravel()
    i, j = I.copy(), J.copy()
    for t in range(T):
        i, j = passo_rede(i, j, N, t == t0)
    fica = np.ones(I.size, bool) if so_inicio else ((i // s == ET[0]) & (j // s == ET[1]))
    i, j = I[fica], J[fica]
    P = np.zeros((T + 1, G))
    for t in range(T + 1):
        P[t] = np.bincount((i // s) * MG + (j // s), minlength=G) / i.size
        if t < T:
            i, j = passo_rede(i, j, N, t == t0)
    return P, int(fica.sum()), I[fica] * N + J[fica]


def rede_so_fim(N, T, t0):
    """Contagem exata com condicao so no fim: parte-se de todos os pontos do grao final no
    tempo T e volta-se com os mapas inversos."""
    s = N // MG
    I, J = np.meshgrid(np.arange(ET[0] * s, (ET[0] + 1) * s, dtype=np.int64),
                       np.arange(ET[1] * s, (ET[1] + 1) * s, dtype=np.int64), indexing="ij")
    i, j = I.ravel(), J.ravel()
    P = np.zeros((T + 1, G))
    for t in range(T, -1, -1):
        P[t] = np.bincount((i // s) * MG + (j // s), minlength=G) / i.size
        if t > 0:  # desfaz o passo t-1 -> t
            if t - 1 == t0:   # inverso de (2 3; 1 2) e (2 -3; -1 2)
                i, j = (2 * i - 3 * j) % N, (-i + 2 * j) % N
            else:             # inverso de (1 1; 1 2) e (2 -1; -1 1)
                i, j = (2 * i - j) % N, (-i + j) % N
    return P


def sorteio(n, T, t0, rng, so_inicio=False):
    """Caminho independente: pontos sorteados ao acaso no grao inicial, mapa continuo em
    ponto flutuante; ficam os que caem no grao final (o metodo de Schulman)."""
    x = (E0[0] + rng.random(n)) / MG
    y = (E0[1] + rng.random(n)) / MG
    X, Y = x.copy(), y.copy()
    for t in range(T):
        x, y = passo_cont(x, y, t == t0)
    fica = np.ones(n, bool) if so_inicio else ((np.floor(x * MG) == ET[0]) & (np.floor(y * MG) == ET[1]))
    x, y = X[fica], Y[fica]
    P = np.zeros((T + 1, G))
    for t in range(T + 1):
        P[t] = np.bincount((np.floor(x * MG) * MG + np.floor(y * MG)).astype(int), minlength=G) / x.size
        if t < T:
            x, y = passo_cont(x, y, t == t0)
    return P, int(fica.sum())


def desordem(P):
    """Entropia de Shannon da distribuicao nos graos (nats): 0 = tudo num grao,
    log 100 = 4,61 = espalhado por igual. E a entropia de Schulman somada a log G."""
    out = []
    for p in P:
        p = p[p > 0]
        out.append(float(-(p * np.log(p)).sum()))
    return np.array(out)


def dif(P, Q):
    """Diferenca macroscopica: distancia de variacao total entre as distribuicoes nos graos."""
    return 0.5 * np.abs(P - Q).sum(axis=1)


rng = np.random.default_rng(20261130)
print("=" * 78)
print("PARTE CLASSICA - mapa do gato, graos 10 x 10, pontas: grao", E0, "em t = 0 e", ET, "em t = T")

# ---------- A) duas pontas fixas ----------
T = T_PADRAO
A_rede, nA, idA = rede(NREDE, T, -1)
A_sort, nA_s = sorteio(NSORTEIO, T, -1, rng)
A_sort2, _ = sorteio(NSORTEIO, T, -1, rng)
print(f"\nA) T = {T}. Solucoes: rede {nA} de {(NREDE // MG) ** 2}; sorteio {nA_s} de {NSORTEIO}")
print("A) rede x sorteio, sem perturbacao: maior diferenca por grao "
      f"{np.abs(A_rede - A_sort).max():.4f}; distancia por instante ate {dif(A_rede, A_sort).max():.3f}"
      f" (dois sorteios independentes entre si: ate {dif(A_sort, A_sort2).max():.3f})")
# terceiro caminho: formula de Schulman - longe do fim, igual a evolucao so com a condicao inicial;
# longe do comeco, igual a evolucao para tras so com a condicao final
U_ini, _, _ = rede(NREDE, T, -1, so_inicio=True)
U_fim = rede_so_fim(NREDE, T, -1)
print("A) formula de Schulman: duas pontas x so o comeco, t = 0..6: distancia ate "
      f"{dif(A_rede[:7], U_ini[:7]).max():.4f}; duas pontas x so o fim, t = 10..16: ate "
      f"{dif(A_rede[10:], U_fim[10:]).max():.4f}")
resA = {}
for t0 in (3, 12):
    B_rede, nB, idB = rede(NREDE, T, t0)
    B_sort, _ = sorteio(NSORTEIO, T, t0, rng)
    Dr, Ds = dif(A_rede, B_rede), dif(A_sort, B_sort)
    antes, depois = slice(0, t0 + 1), slice(t0 + 1, T + 1)
    resA[t0] = dict(B=B_rede, D=Dr, idB=idB)
    print(f"A) perturbacao no passo {t0} -> {t0 + 1}:")
    print(f"   rede:    maior diferenca antes (t <= {t0}) {Dr[antes].max():.4f}; depois {Dr[depois].max():.3f}")
    print(f"   sorteio: maior diferenca antes {Ds[antes].max():.4f}; depois {Ds[depois].max():.3f}")
    print("   rede, diferenca por instante:", " ".join(f"{v:.3f}" for v in Dr))
print("A) nivel de ruido do sorteio (dois sorteios do mesmo conjunto), por instante:",
      " ".join(f"{v:.3f}" for v in dif(A_sort, A_sort2)))

# ---------- B) uma ponta so ----------
print("\nB) Uma ponta so (a definicao dos Estudos 06 e 08):")
for t0 in (3, 12):
    Bi, _, _ = rede(NREDE, T, t0, so_inicio=True)
    Bf = rede_so_fim(NREDE, T, t0)
    Di, Df = dif(U_ini, Bi), dif(U_fim, Bf)
    Bi_s, _ = sorteio(2_000_000, T, t0, np.random.default_rng(7), so_inicio=True)
    Ui_s, _ = sorteio(2_000_000, T, -1, np.random.default_rng(7), so_inicio=True)
    Dis = dif(Ui_s, Bi_s)
    print(f"   passo {t0}: so o comeco fixo -> antes {Di[:t0 + 1].max():.1e} (sorteio {Dis[:t0 + 1].max():.1e}),"
          f" depois {Di[t0 + 1:].max():.3f} (sorteio {Dis[t0 + 1:].max():.3f});"
          f" so o fim fixo -> antes {Df[:t0 + 1].max():.3f}, depois {Df[t0 + 1:].max():.1e}")

# ---------- C) o resto do lado errado conforme a outra ponta se afasta ----------
print("\nC) Perturbacao no passo 2 -> 3; varia a distancia T entre as pontas:")
Ts = [4, 5, 6, 7, 8, 9, 10, 12, 14, 16]
T0C = 2
errado_r, certo_r, errado_s, ruido = [], [], [], []
for Tc in Ts:
    Ar, _, _ = rede(NREDE, Tc, -1)
    Br, _, _ = rede(NREDE, Tc, T0C)
    Dr = dif(Ar, Br)
    As, _ = sorteio(NSORTEIO, Tc, -1, rng)
    Bs, _ = sorteio(NSORTEIO, Tc, T0C, rng)
    Ds = dif(As, Bs)
    A2, _, _ = rede(NREDE + 10, Tc, -1)   # outra rede finita, mesmo conjunto: nivel de ruido da rede
    errado_r.append(Dr[:T0C + 1].max()); certo_r.append(Dr[T0C + 1:].max())
    errado_s.append(Ds[:T0C + 1].max()); ruido.append(dif(Ar, A2)[:T0C + 1].max())
    print(f"   T = {Tc:2d}: lado da ponta proxima (t <= 2) rede {errado_r[-1]:.4f} sorteio {errado_s[-1]:.4f}"
          f" | lado oposto rede {certo_r[-1]:.3f} | ruido da rede {ruido[-1]:.4f}")

# ---------- D) nivel fino: micro-estados individuais ----------
print("\nD) Nivel fino (T = 16, perturbacao no passo 3 -> 4):")
idB = resA[3]["idB"]
comum = np.intersect1d(idA, idB).size
# segundo caminho: pega as solucoes sem perturbacao e testa, uma a uma, a condicao com perturbacao
s = NREDE // MG
i, j = idA // NREDE, idA % NREDE
for t in range(T):
    i, j = passo_rede(i, j, NREDE, t == 3)
tambem = ((i // s == ET[0]) & (j // s == ET[1])).mean()
print(f"   solucoes comuns (intersecao dos conjuntos): {comum} de {nA} = {comum / nA:.4f};"
      f" testando uma a uma: {tambem:.4f}; previsao por mistura completa = area do grao final = 0,01")
# diferenca fina por instante: as duas distribuicoes sao uniformes sobre conjuntos de pontos
iA, jA = idA // NREDE, idA % NREDE
iB, jB = idB // NREDE, idB % NREDE
fino = []
for t in range(T + 1):
    ca, cb = iA * NREDE + jA, iB * NREDE + jB
    fino.append(1 - np.intersect1d(ca, cb).size / max(ca.size, cb.size))
    if t < T:
        iA, jA = passo_rede(iA, jA, NREDE, False)
        iB, jB = passo_rede(iB, jB, NREDE, t == 3)
fino = np.array(fino)
print("   diferenca fina por instante:", " ".join(f"{v:.3f}" for v in fino))
print("   diferenca macroscopica:     ", " ".join(f"{v:.3f}" for v in resA[3]["D"]))

# =====================================================================================
# Parte quantica: influencia causal quantica (Cotler et al. 2019) num circuito pequeno
# =====================================================================================
NQ, L, QX = 6, 12, 2        # qubits, camadas, qubit onde se age
d = 2 ** NQ
DD = d * d                  # dimensao do espaco dos operadores O (esfera unitaria em C^(d^2))
rq = np.random.default_rng(20261201)


def haar(k, r):
    z = (r.normal(size=(k, k)) + 1j * r.normal(size=(k, k))) / np.sqrt(2)
    Q, R = np.linalg.qr(z)
    return Q * (np.diag(R) / np.abs(np.diag(R)))


def no_qubit(u, a):
    return np.kron(np.kron(np.eye(2 ** a), u), np.eye(2 ** (NQ - a - 1)))


def no_par(g, a):
    return np.kron(np.kron(np.eye(2 ** a), g), np.eye(2 ** (NQ - a - 2)))


CAMADAS = []
for l in range(1, L + 1):
    W = np.eye(d, dtype=complex)
    for a in ((0, 2, 4) if l % 2 == 1 else (1, 3)):
        W = no_par(haar(4, rq), a) @ W
    CAMADAS.append(W)


def evol(a, b):
    V = np.eye(d, dtype=complex)
    for s_ in range(a, b):
        V = CAMADAS[s_] @ V
    return V


def proj0(qs):
    P = np.eye(d, dtype=complex)
    for a in qs:
        P = no_qubit(np.diag([1.0, 0.0]).astype(complex), a) @ P
    return P


PURO = proj0(range(NQ))
MIST = np.eye(d, dtype=complex) / d
IDEN = np.eye(d, dtype=complex)
INI_PARCIAL = proj0([0, 1]) / np.trace(proj0([0, 1])).real   # qubits 0 e 1 em 0, o resto misturado
CASOS = {
    "so o comeco com condicao": (PURO, IDEN),
    "so o fim com condicao": (MIST, PURO),
    "nenhuma condicao": (MIST, IDEN),
    "condicao parcial nas duas": (INI_PARCIAL, proj0([4, 5])),   # no fim: qubits 4 e 5 em 0
}


def para_frente(rho_i):
    S = [rho_i]
    for W in CAMADAS:
        S.append(W @ S[-1] @ W.conj().T)
    return S


def para_tras(rho_f):
    B = [None] * (L + 1)
    B[L] = rho_f
    for s_ in range(L - 1, -1, -1):
        B[s_] = CAMADAS[s_].conj().T @ B[s_ + 1] @ CAMADAS[s_]
    return B


def clifford1():
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    S_ = np.diag([1, 1j])
    grupo, fila = [np.eye(2, dtype=complex)], [np.eye(2, dtype=complex)]

    def igual(a, b):
        k = np.argmax(np.abs(b))
        f = a.flat[k] / b.flat[k]
        return abs(abs(f) - 1) < 1e-9 and np.allclose(a, f * b)
    while fila:
        g = fila.pop()
        for h in (H, S_):
            n_ = h @ g
            if not any(igual(n_, x) for x in grupo):
                grupo.append(n_); fila.append(n_)
    return grupo


CLIFF = clifford1()   # 24 elementos: 2-design unitario, media exata de grau (2,2) em U


def influencia_semi(rho_i, rho_f, k, Us):
    """Caminho 2 (semi-analitico). Para O na fatia inteira, M'(U:O) = Tr[F O R O^dag]/Z(U).
    A media sobre O na esfera unitaria e feita exatamente:
    E_O[(o^dag K o)^2] = (Tr K^2 + (Tr K)^2) / (D (D + 1)), K = F (x) R^T / Z - media em U.
    A media em U e sobre a lista Us (Clifford = exata quando Z nao depende de U; Haar = sorteio).
    Devolve a influencia de x = (QX, fatia k) sobre cada fatia m (lista de L+1, com None em k)."""
    S = para_frente(rho_i)
    Bk = para_tras(rho_f)
    Ue = [no_qubit(u, QX) for u in Us]
    n = len(Ue)
    Z = np.array([np.trace(Bk[k] @ u @ S[k] @ u.conj().T).real for u in Ue])
    a = 1 / Z
    # para frente: R_s = V U_s rho_k U_s^dag V^dag; o Gram Tr[R_s R_t] nao depende de V
    Rk = np.array([u @ S[k] @ u.conj().T for u in Ue]).reshape(n, -1)
    G0 = (Rk.conj() @ Rk.T).real
    # para tras: F_s = V^dag U_s^dag B_k U_s V; o Gram Tr[F_s F_t] nao depende de V
    Fk = np.array([u.conj().T @ Bk[k] @ u for u in Ue]).reshape(n, -1)
    G1 = (Fk.conj() @ Fk.T).real
    out = [None] * (L + 1)
    for m in range(L + 1):
        if m == k:
            continue
        if m > k:
            trF2, trF, trR = np.trace(Bk[m] @ Bk[m]).real, np.trace(Bk[m]).real, np.trace(S[k]).real
            H = a[:, None] * a[None, :] * trF2 * G0
            trK = a * trF * trR
        else:
            trR2, trR, trF = np.trace(S[m] @ S[m]).real, np.trace(S[m]).real, np.trace(Bk[k]).real
            H = a[:, None] * a[None, :] * trR2 * G1
            trK = a * trF * trR
        out[m] = (np.mean(np.diag(H)) - H.mean() + trK.var()) / (DD * (DD + 1))
    return out


def influencia_literal(rho_i, rho_f, k, m, nU, nO, r):
    """Caminho 1 (literal): sorteia U (Haar) e O (esfera unitaria), contrai o circuito inteiro
    com as insercoes e a fronteira final, e calcula a definicao (eq. 92 de Cotler et al.)."""
    Os = []
    for _ in range(nO):
        g = r.normal(size=(d, d)) + 1j * r.normal(size=(d, d))
        Os.append(g / np.linalg.norm(g))
    Us = [no_qubit(haar(2, r), QX) for _ in range(nU)]

    def contrai(U, O):
        rho = rho_i
        for s_ in range(L + 1):
            if s_ == k:
                rho = U @ rho @ U.conj().T
            if s_ == m and O is not None:
                rho = O @ rho @ O.conj().T
            if s_ < L:
                rho = CAMADAS[s_] @ rho @ CAMADAS[s_].conj().T
        return np.trace(rho_f @ rho).real
    Zs = np.array([contrai(U, None) for U in Us])
    Mv = np.array([[contrai(U, O) / z for U, z in zip(Us, Zs)] for O in Os])
    return Mv.var(axis=1).mean(), Mv.var(axis=1).std() / np.sqrt(nO)


print("\n" + "=" * 78)
print(f"PARTE QUANTICA - {NQ} qubits, {L} camadas de portas aleatorias de 2 qubits; age-se no qubit {QX}")
print(f"Grupo de Clifford de 1 qubit: {len(CLIFF)} elementos")
rh = np.random.default_rng(31)
HAAR = [haar(2, rh) for _ in range(900)]

# escala: influencia para frente no caso "so o comeco", agindo no meio (k = 6)
ref = np.mean([v for v in influencia_semi(*CASOS["so o comeco com condicao"], 6, CLIFF)[7:]])
print(f"Unidade de influencia (caso 'so o comeco', k = 6, media para frente): {ref:.4e}")

print("\nE) Influencia relativa media para frente (fatias m > k) e para tras (m < k):")
resE = {}
for nome, (ri, rf) in CASOS.items():
    lista = CLIFF if nome != "condicao parcial nas duas" else HAAR
    linha = []
    for k in range(1, L):
        v = influencia_semi(ri, rf, k, lista)
        fr = np.mean([v[m] for m in range(k + 1, L + 1)]) / ref
        tr = np.mean([v[m] for m in range(0, k)]) / ref
        linha.append((k, fr, tr))
    resE[nome] = linha
    fr_ = [x[1] for x in linha]; tr_ = [x[2] for x in linha]
    print(f"   {nome:28s} para frente {min(fr_):.3g} a {max(fr_):.3g} | para tras {min(tr_):.3g} a {max(tr_):.3g}")
print("   medias sobre k = 1..11 (usadas na figura 4):",
      "; ".join(f"{n}: frente {np.mean([x[1] for x in resE[n]]):.3f}, tras {np.mean([x[2] for x in resE[n]]):.3f}"
                for n in resE))
print("   caso parcial, por posicao k (frente, tras):",
      " ".join(f"k{k}:({max(fr, 0):.3f}, {max(tr, 0):.3f})" for k, fr, tr in resE["condicao parcial nas duas"]))
razoes = [tr / fr for k, fr, tr in resE["condicao parcial nas duas"] if 2 <= k <= 10]
print(f"   caso parcial, k = 2..10: razao para tras / para frente entre {min(razoes):.2f} e {max(razoes):.2f}")

# conferencia Clifford (exata) x Haar (sorteio) num caso de regiao unitaria
v_c = influencia_semi(*CASOS["so o comeco com condicao"], 6, CLIFF)
v_h = influencia_semi(*CASOS["so o comeco com condicao"], 6, HAAR)
print(f"E) conferencia da media em U, caso 'so o comeco', k = 6, m = 10: Clifford {v_c[10] / ref:.4f}"
      f" x Haar ({len(HAAR)} sorteios) {v_h[10] / ref:.4f}")
# conferencia literal x semi-analitico
print("E) caminho literal (sorteio de U e O, circuito inteiro) x semi-analitico:")
rl = np.random.default_rng(99)
for nome, k, m in (("so o comeco com condicao", 3, 9), ("so o comeco com condicao", 9, 3),
                   ("so o fim com condicao", 9, 3), ("so o fim com condicao", 3, 9),
                   ("condicao parcial nas duas", 3, 9), ("condicao parcial nas duas", 9, 3)):
    ri, rf = CASOS[nome]
    lit, ep = influencia_literal(ri, rf, k, m, 120, 40, rl)
    sem = influencia_semi(ri, rf, k, CLIFF if nome != "condicao parcial nas duas" else HAAR)[m]
    print(f"   {nome:28s} k={k} m={m}: literal {lit / ref:.4f} (+- {ep / ref:.4f}) | semi {sem / ref:.4f}")

# condicao final de forca crescente, com o comeco puro
print("\nE) Comeco puro; no fim, operador (1 - lam) * 1 + lam * P (P: qubits 4 e 5 em 0); k = 6:")
lams = [0.0, 0.25, 0.5, 0.75, 1.0]
resLam = []
for lam in lams:
    rf = (1 - lam) * IDEN + lam * proj0([4, 5])
    v = influencia_semi(PURO, rf, 6, CLIFF if lam == 0 else HAAR)
    fr = np.mean([v[m] for m in range(7, L + 1)]) / ref
    tr = np.mean([v[m] for m in range(0, 6)]) / ref
    resLam.append((lam, fr, tr))
    print(f"   lam = {lam:.2f}: para frente {fr:.3f} | para tras {tr:.3g} | razao tras/frente {max(tr, 0) / fr:.3f}")

# =====================================================================================
# Figuras
# =====================================================================================
tt = np.arange(T + 1)

# fig1: duas pontas, perturbacao perto do comeco e perto do fim
fig, ax = plt.subplots(2, 2, figsize=(11.2, 6.4), sharex=True, gridspec_kw={"height_ratios": [1.4, 1]})
for c, t0 in enumerate((3, 12)):
    a0, a1 = ax[0, c], ax[1, c]
    for a_ in (a0, a1):
        a_.axvspan(t0, t0 + 1, color=GRADE, lw=0)
    a0.plot(tt, desordem(A_rede), color=AZUL, marker="o", ms=4, label="sem perturbação")
    a0.plot(tt, desordem(resA[t0]["B"]), color=LARANJA, marker="o", ms=4, label="com perturbação")
    a0.set_ylim(-0.2, 4.9); a0.set_ylabel("desordem (0 = tudo num quadradinho)")
    a0.set_title(("Perturbação perto do começo (passo 3→4)" if t0 == 3 else "Perturbação perto do fim (passo 12→13)"))
    a0.text(0, 4.55, "ponta\nfixa", ha="left", va="top", fontsize=8.5, color=TINTA2)
    a0.text(T, 4.55, "ponta\nfixa", ha="right", va="top", fontsize=8.5, color=TINTA2)
    a1.bar(tt, resA[t0]["D"], width=0.55, color=CINZA)
    a1.set_ylim(0, 0.55); a1.set_ylabel("diferença entre os dois")
    a1.set_xlabel("instante t"); a1.set_xticks(range(0, T + 1, 2))
    lado = "depois" if t0 == 3 else "antes"
    xm = t0 + 1 if t0 == 3 else t0
    a1.annotate(f"o efeito fica {lado}\nda perturbação", xy=(xm, resA[t0]["D"][xm]), xytext=(8 if t0 == 3 else 4.5, 0.40),
                fontsize=9, color=TINTA, arrowprops=dict(arrowstyle="-", color=TINTA2, lw=0.8))
ax[0, 0].legend(loc="center right")
fig.tight_layout(h_pad=1.2, w_pad=2.5)
fig.savefig(os.path.join(OUT, "fig1_duas_pontas.png")); plt.close(fig)

# fig2: o resto do lado errado
fig, ax = plt.subplots(figsize=(8.4, 4.4))
ax.fill_between(Ts, 1e-5, np.maximum(ruido, 1e-5), color=GRADE, lw=0, label="nível de ruído da conta")
ax.plot(Ts, certo_r, color=AZUL, marker="o", ms=5, label="lado oposto à ponta próxima")
ax.plot(Ts, errado_r, color=LARANJA, marker="o", ms=5, label="lado da ponta próxima")
ax.plot(Ts, np.maximum(errado_s, 1e-5), ls="none", marker="o", ms=8, mfc="none", mec=TINTA2, mew=1.2,
        label="conferência por sorteio")
ax.set_yscale("log"); ax.set_ylim(1e-4, 2)
ax.set_xlabel("distância entre as duas pontas (passos); a perturbação é sempre no passo 2→3")
ax.set_ylabel("maior diferença (escala logarítmica)")
ax.set_title("Com a outra ponta longe, o lado da ponta próxima quase não muda")
ax.legend(loc="lower left")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig2_outra_ponta_longe.png")); plt.close(fig)

# fig3: nivel fino x nivel grosso
fig, ax = plt.subplots(figsize=(8.4, 4.2))
ax.axvspan(3, 4, color=GRADE, lw=0)
ax.plot(tt, fino, color=LARANJA, marker="o", ms=4, label="nível fino: os dois conjuntos de soluções, ponto a ponto")
ax.plot(tt, resA[3]["D"], color=AZUL, marker="o", ms=4, label="nível grosso: quantos pontos em cada quadradinho")
ax.set_ylim(-0.03, 1.08); ax.set_xticks(range(0, T + 1, 2)); ax.set_xlabel("instante t"); ax.set_ylabel("diferença entre com e sem perturbação")
ax.set_title("Ponto a ponto, quase nada em comum; por quadradinhos, diferença só de um lado")
ax.legend(loc="center right")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig3_fino_e_grosso.png")); plt.close(fig)

# fig4: versao quantica
fig, ax = plt.subplots(1, 2, figsize=(11.6, 4.4), gridspec_kw={"width_ratios": [1.25, 1]})
nomes = list(CASOS)
rot = ["só o começo\ncom condição", "só o fim\ncom condição", "nenhuma\ncondição", "condição parcial\nnas duas pontas"]
xs = np.arange(len(nomes))
fr = [np.mean([x[1] for x in resE[n]]) for n in nomes]
tr = [np.mean([x[2] for x in resE[n]]) for n in nomes]
ax[0].bar(xs - 0.17, fr, width=0.3, color=AZUL, label="para frente (instantes depois)")
ax[0].bar(xs + 0.17, tr, width=0.3, color=LARANJA, label="para trás (instantes antes)")
for x, f_, t_ in zip(xs, fr, tr):
    for dx, v in ((-0.17, f_), (0.17, t_)):
        ax[0].text(x + dx, max(v, 0) + 0.02, "zero\nexato" if v < 1e-9 else f"{v:.2f}", ha="center", va="bottom", fontsize=8)
ax[0].set_xticks(xs, rot); ax[0].set_ylim(0, 1.35); ax[0].grid(axis="x", visible=False)
ax[0].set_ylabel("influência (1 = caso 'só o começo', no meio)")
ax[0].set_title("Para onde vai a influência de uma ação no meio")
ax[0].legend(loc="upper right")
raz = [max(x[2], 0) / x[1] for x in resLam]
ax[1].plot([x[0] for x in resLam], raz, color=LARANJA, marker="o", ms=6)
for x_, r_ in zip([x[0] for x in resLam], raz):
    ax[1].text(x_, r_ + 0.04, "zero exato" if r_ < 1e-9 else f"{r_:.2f}", ha="center", va="bottom", fontsize=8.5)
ax[1].set_xlim(-0.08, 1.08); ax[1].set_ylim(-0.03, 1.05)
ax[1].set_xlabel("força da condição no fim (0 = nenhuma, 1 = total)")
ax[1].set_ylabel("influência para trás ÷ para frente")
ax[1].set_title("Começo fixo; condição no fim cada vez mais forte")
fig.tight_layout(w_pad=3); fig.savefig(os.path.join(OUT, "fig4_versao_quantica.png")); plt.close(fig)
print("\nFiguras gravadas em", OUT)
