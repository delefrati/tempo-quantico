"""Fundamentos 02 - calculos de apoio: reversibilidade, entropia, granulacao grossa, mistura e
condicoes de contorno na fisica estatistica.

Pergunta: o que a fisica estatistica estabelece sobre a direcao do tempo, nos termos da propria teoria?
Nenhuma conta aqui testa hipotese do projeto. Cada uma e reproducao (de um numero ou formula publicada),
ilustracao (de um mecanismo) ou derivacao curta, com classe e criterio escritos antes de rodar
(versao tecnica, secao 3).

C1) Entropia como contagem.
    a) Expansao livre: ln[C(M,N)/C(M/2,N)] (contagem numa rede) x N ln 2; para 1 mol, k_B N_A ln 2 x
       integral de Clausius ao longo de uma expansao isotermica reversivel.
    b) Probabilidade de todas as moleculas na metade esquerda.
    c) Tipicidade: fracao das configuracoes que se afastam mais de 1% da metade.
C2) Anel de Kac (Kac 1956; Gottwald e Oliver 2009).
    a) Conjunto de aneis: media e variancia de Delta(t) x eqs. (17), (19) e (26) de Gottwald e Oliver.
    b) Um anel grande: simulacao passo a passo x formula por paridade de marcadores (eq. 11);
       recorrencia em N e 2N; reversao exata.
C3) Granulacao grossa e mistura.
    a) Rotacao irracional, cisalhamento e mapa do gato no toro: entropia grossa (empurrando pontos e
       puxando pontos com o mapa inverso) e area da imagem (entropia fina).
    b) Reversao do mapa do gato em ponto flutuante: o erro cresce com o expoente de Lyapunov.
    c) Recorrencia exata na rede q x q: periodo pela matriz mod q x periodo de Pisano / 2.
C4) Urna de Ehrenfest (1907).
    a) Tempo medio de recorrencia: 2^N/C(N,k) (Kac 1947) x equacoes de primeiro passo (fracoes exatas)
       x simulacao.
    b) Relaxacao da media: formula x potencia da matriz.
    c) Flutuacoes de equilibrio simetricas no tempo: exato (balanco detalhado) x simulacao.
C5) Retrodicao com e sem condicao no passado (mesma urna): forward-backward exato x trajetorias sorteadas.
C6) Teorema de flutuacao (Seifert 2012, eqs. 64-65): particula num anel com taxas k+ e k-;
    Skellam exato x Gillespie.
"""
import os
import math
import time
from fractions import Fraction
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.dirname(os.path.abspath(__file__))
INICIO = time.time()

# ---------- aparencia (a mesma dos estudos anteriores) ----------
AZUL, LARANJA, CINZA, VERDE = "#257de0", "#f47230", "#9c9c9c", "#2f9e62"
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

K_B = 1.380649e-23        # J/K (exato no SI de 2019)
N_A = 6.02214076e23       # 1/mol (exato no SI de 2019)
ANO = 365.25 * 86400.0    # s (ano juliano)

CRITERIOS = []


def criterio(nome, ok, detalhe):
    CRITERIOS.append((nome, bool(ok)))
    print(f"  [{'OK' if ok else 'FALHOU'}] {nome}: {detalhe}")


def br(x, f):
    """Numero com virgula decimal, para os textos das figuras."""
    return format(x, f).replace(".", ",")


def cabecalho(txt):
    print("\n" + "=" * 78 + "\n" + txt + "\n" + "=" * 78)


def entropia(p):
    p = p[p > 0]
    return float(-(p * np.log(p)).sum())


# =====================================================================================
cabecalho("C1) Entropia como contagem")
# -------------------------------------------------------------------------------------
# C1a. Rede com M celulas e N particulas (no maximo uma por celula). Tirar a parede dobra o
# numero de celulas acessiveis. C(M,N)/C(M/2,N) = prod_{j<N} (M - j)/(M/2 - j), somado em log
# termo a termo para nao perder precisao.
M_C1, N_C1 = 10**16, 10**6
j = np.arange(N_C1, dtype=np.float64)
ln_razao = float(np.sum(np.log(2.0) + np.log1p(-j / M_C1) - np.log1p(-2.0 * j / M_C1)))
ln_esperado = N_C1 * math.log(2.0)
dif_rel = abs(ln_razao - ln_esperado) / ln_esperado
print(f"C1a  rede M = 1e16, N = 1e6: ln[C(M,N)/C(M/2,N)] = {ln_razao:.6f};  N ln 2 = {ln_esperado:.6f}")
criterio("C1a contagem x N ln 2", dif_rel < 1e-6, f"diferenca relativa {dif_rel:.2e}")

# Clausius: 1 mol de gas ideal, expansao isotermica reversivel de V a 2V. dS = dQ/T = p dV / T.
R = K_B * N_A
T_C1 = 300.0
V1, V2, NINT = 1.0, 2.0, 20000          # Simpson composto com NINT intervalos (par)
V = np.linspace(V1, V2, NINT + 1)
p = R * T_C1 / V                         # 1 mol
h = (V2 - V1) / NINT
Q = h / 3.0 * (p[0] + p[-1] + 4.0 * p[1:-1:2].sum() + 2.0 * p[2:-1:2].sum())
dS_clausius = Q / T_C1
dS_contagem = K_B * N_A * math.log(2.0)
dif_rel = abs(dS_clausius - dS_contagem) / dS_contagem
print(f"C1a  1 mol: k_B N_A ln 2 = {dS_contagem:.10f} J/K;  Clausius (quadratura) = {dS_clausius:.10f} J/K")
criterio("C1a contagem x Clausius", dif_rel < 1e-9, f"diferenca relativa {dif_rel:.2e}")

# C1b. Todas na metade esquerda.
for nome, Nn in [("N = 100", 100), ("N = N_A (1 mol)", N_A)]:
    l10 = -Nn * math.log10(2.0)
    if Nn == 100:
        print(f"C1b  {nome}: P = 2^-N = {2.0**-100:.3e}  (log10 = {l10:.3f})")
    else:
        print(f"C1b  {nome}: P = 2^-N = 10^({l10:.4e});  razao de volumes 2^N = 10^({-l10:.4e})")
print("     Lebowitz (1999, sec. 2) escreve 'of order 10^(10^20)' para 1 mol; a conta da 10^(1,81e23).")

# C1c. Tipicidade: P(|n/N - 1/2| > eps), eps = 0,01.
EPS = 0.01
tip = {}
for Nn in [10**2, 10**4, 10**6]:
    n = np.arange(Nn + 1)
    # log C(N,n) por soma acumulada de log((N-n)/(n+1)), ancorada em log C(N,0) = 0
    incr = np.log((Nn - n[:-1]) / (n[:-1] + 1.0))
    logC = np.concatenate([[0.0], np.cumsum(incr)])
    logpmf = logC - Nn * math.log(2.0)
    # conferencia da ancora pelo lgamma no centro
    meio = Nn // 2
    erro_ancora = abs(logC[meio] - (math.lgamma(Nn + 1) - 2 * math.lgamma(meio + 1)))
    fora = np.abs(n - Nn / 2) > EPS * Nn
    mx = logpmf[fora].max()
    log_exato = mx + math.log(np.exp(logpmf[fora] - mx).sum())
    sigma = math.sqrt(Nn) / 2.0
    lim = math.floor(EPS * Nn) + 0.5                   # correcao de continuidade
    p_normal = math.erfc(lim / sigma / math.sqrt(2.0))
    log_normal = math.log(p_normal) if p_normal > 0 else -np.inf
    log_hoeff = math.log(2.0) - 2.0 * Nn * EPS**2
    tip[Nn] = (log_exato, log_normal, log_hoeff, logpmf)
    print(f"C1c  N = {Nn:>7}: P(desvio > 1%) exata = 10^({log_exato / math.log(10):.3f}); normal = "
          f"10^({log_normal / math.log(10):.3f}); cota de Hoeffding = 10^({log_hoeff / math.log(10):.3f})"
          f"  [erro da ancora {erro_ancora:.1e}]")
ok_h = all(tip[Nn][0] <= tip[Nn][2] + 1e-12 for Nn in tip)
criterio("C1c exata <= Hoeffding", ok_h, "N = 1e2, 1e4, 1e6")
d4 = abs(tip[10**4][0] - tip[10**4][1]) / math.log(10)
d6 = abs(tip[10**6][0] - tip[10**6][1]) / math.log(10)
criterio("C1c exata x normal (N >= 1e4)", max(d4, d6) < 0.1, f"|delta log10| = {d4:.4f} (1e4), {d6:.4f} (1e6)")

# =====================================================================================
cabecalho("C2) Anel de Kac")
# -------------------------------------------------------------------------------------
# Convencao de Gottwald e Oliver (eq. 10): chi_{i+1}(t+1) = m_i chi_i(t), com m_i = -1 se a aresta
# (i, i+1) tem marcador e +1 se nao tem. Todas as bolas pretas: chi = +1, Delta(0) = N.


def var_kac(t, N, mu):
    """Eq. (26) de Gottwald e Oliver (igualdade quando |Delta(0)| = N), valida para 0 <= t <= N/2."""
    a = (1.0 - 2.0 * mu) ** (2 * t)
    return N * ((1.0 - a) / (2.0 * mu * (1.0 - mu)) - 1.0 - (2 * t - 1) * a)


def media_kac(t, N, mu):
    """Eqs. (17) e (19)."""
    t = np.asarray(t)
    return np.where(t < N, (1.0 - 2.0 * mu) ** t, (1.0 - 2.0 * mu) ** (2 * N - t))


# C2a. Conjunto: N = 500, mu = 0,009 (montagem da fig. 3 de Gottwald e Oliver), M = 20 000 aneis.
rng = np.random.default_rng(2026)
NK, MUK, MK = 500, 0.009, 20000
mk = np.where(rng.random((MK, NK)) < MUK, -1, 1).astype(np.int8)
chi = np.ones((MK, NK), dtype=np.int8)
DK = np.empty((2 * NK + 1, MK), dtype=np.int32)
DK[0] = chi.sum(axis=1, dtype=np.int32)
for t in range(1, 2 * NK + 1):
    chi = np.roll(mk * chi, 1, axis=1)
    DK[t] = chi.sum(axis=1, dtype=np.int32)
tK = np.arange(2 * NK + 1)
media = DK.mean(axis=1) / NK
ep = DK.std(axis=1, ddof=1) / NK / math.sqrt(MK)
prev = media_kac(tK, NK, MUK)
tem_ep = ep > 0
z = np.zeros_like(media)
z[tem_ep] = (media[tem_ep] - prev[tem_ep]) / ep[tem_ep]
frac3 = float(np.mean(np.abs(z[tem_ep]) > 3))
print(f"C2a  N = {NK}, mu = {MUK}, {MK} aneis. Media de Delta/N x eqs. (17)/(19): max |z| = {np.abs(z).max():.2f}; "
      f"fracao com |z| > 3 = {frac3:.4f} ({tem_ep.sum()} instantes com erro padrao > 0)")
print(f"     instantes sem dispersao (todos os aneis iguais): t = {tK[~tem_ep].tolist()}")
for tt in [0, 50, 100, 250, 499, 500, 501, 750, 1000]:
    print(f"     t = {tt:4d}: media = {media[tt]:+.5f} +- {ep[tt]:.5f}; previsto = {prev[tt]:+.5f}")
criterio("C2a media x eqs. (17)/(19)", frac3 < 0.01 and np.abs(z).max() < 5,
         f"fracao |z|>3 = {frac3:.4f}, max |z| = {np.abs(z).max():.2f}")
criterio("C2a recorrencia em 2N em todos os aneis", np.all(DK[2 * NK] == NK), f"Delta(2N) = N em {np.sum(DK[2 * NK] == NK)} de {MK}")
nmarc = (mk == -1).sum(axis=1)
ok_meia = np.all(DK[NK] == np.where(nmarc % 2 == 0, NK, -NK))
criterio("C2a meia recorrencia Delta(N) = (-1)^n N", ok_meia, f"{MK} aneis")
razoes = []
for tt in [10, 50, 100, 200, 250]:
    vs = DK[tt].astype(np.float64).var(ddof=1)
    vt = var_kac(tt, NK, MUK)
    razoes.append(vs / vt)
    print(f"     variancia em t = {tt:3d}: amostral = {vs:9.3f}; eq. (26) = {vt:9.3f}; razao = {vs / vt:.4f}")
lim_var = 4 * math.sqrt(2.0 / MK)
criterio("C2a variancia x eq. (26)", max(abs(r - 1) for r in razoes) < lim_var,
         f"max |razao - 1| = {max(abs(r - 1) for r in razoes):.4f} (limite {lim_var:.4f})")
# Conferencia acrescentada depois da primeira execucao, sem criterio: as cinco razoes acima ficaram todas
# abaixo de 1. Repete-se a variancia com 12 outras sementes (mesmos N, mu e M), pela formula de paridade
# (eq. 11), para ver se o desvio e sistematico ou flutuacao da amostra (as cinco razoes usam os mesmos aneis).
TS_VAR = [10, 50, 100, 200, 250]
raz_sem = []
for semente in range(12):
    rs = np.random.default_rng(1000 + semente)
    bb = (rs.random((MK, NK)) < MUK).astype(np.int8)
    PP = np.concatenate([np.zeros((MK, 1), np.int64), np.cumsum(np.tile(bb, 2), axis=1) % 2], axis=1)
    sk = np.arange(NK)
    raz_sem.append([(1 - 2 * (PP[:, sk + t] ^ PP[:, sk])).sum(axis=1).astype(np.float64).var(ddof=1) / var_kac(t, NK, MUK)
                    for t in TS_VAR])
raz_sem = np.array(raz_sem)
print("     conferencia com 12 outras sementes: razao media por t = "
      + ", ".join(f"{t}: {m:.4f}" for t, m in zip(TS_VAR, raz_sem.mean(axis=0)))
      + f"; desvio padrao entre sementes de {raz_sem.std(axis=0, ddof=1).min():.4f} a {raz_sem.std(axis=0, ddof=1).max():.4f}")

# C2b. Um anel grande.
rng = np.random.default_rng(56)
NG, MUG = 20000, 0.01
mg = np.where(rng.random(NG) < MUG, -1, 1).astype(np.int8)
n_marc = int((mg == -1).sum())
chi0 = np.ones(NG, dtype=np.int8)
chi = chi0.copy()
D_sim = np.empty(2 * NG + 1, dtype=np.int64)
D_sim[0] = chi.sum()
for t in range(1, 2 * NG + 1):
    chi = np.roll(mg * chi, 1)
    D_sim[t] = chi.sum()
# caminho 2: eq. (11). A bola que esta no sitio j em t veio do sitio j - t e cruzou as arestas
# j - t, ..., j - 1. Com bits b_e (1 = marcador) e paridade acumulada P sobre o anel repetido,
# a paridade da janela [s, s + t - 1] e P[s + t] xor P[s].
b = (mg == -1).astype(np.int64)
P = np.concatenate([[0], np.cumsum(np.tile(b, 3)) % 2])
s = np.arange(NG)
D_par = np.array([int(np.sum(1 - 2 * (P[s + t] ^ P[s]))) for t in range(2 * NG + 1)], dtype=np.int64)
print(f"C2b  N = {NG}, mu = {MUG}: {n_marc} marcadores ({'par' if n_marc % 2 == 0 else 'impar'}).")
criterio("C2b simulacao x paridade (eq. 11)", np.array_equal(D_sim, D_par), "iguais como inteiros em t = 0..2N")
criterio("C2b Delta(N) = (-1)^n N e Delta(2N) = N",
         D_sim[NG] == (-1) ** n_marc * NG and D_sim[2 * NG] == NG, f"Delta(N) = {D_sim[NG]}, Delta(2N) = {D_sim[2 * NG]}")
tt = np.arange(NG // 2 + 1)
sig = np.sqrt(np.array([var_kac(int(x), NG, MUG) for x in tt]))
desvio = np.abs(D_sim[: NG // 2 + 1] - NG * media_kac(tt, NG, MUG))
zz = np.where(sig > 0, desvio / np.where(sig > 0, sig, 1.0), 0.0)
criterio("C2b um anel dentro de 5 sigma (t <= N/2)", zz.max() <= 5.0, f"max |desvio|/sigma = {zz.max():.2f}")
# Reversao apos T passos: chi_i(t) = m_i chi_{i+1}(t+1).
T_REV = 3000
chi = chi0.copy()
D_rev = [int(chi.sum())]
for t in range(T_REV):
    chi = np.roll(mg * chi, 1)
    D_rev.append(int(chi.sum()))
for t in range(T_REV):
    chi = mg * np.roll(chi, -1)
    D_rev.append(int(chi.sum()))
criterio("C2b reversao exata", np.array_equal(chi, chi0), f"configuracao apos {T_REV} passos para frente e {T_REV} para tras")
D_rev = np.array(D_rev)


def s_boltz_por_bola(D, N):
    B = (N + np.asarray(D)) // 2
    return np.array([(math.lgamma(N + 1) - math.lgamma(int(x) + 1) - math.lgamma(N - int(x) + 1)) / N for x in B])


s_rev = s_boltz_por_bola(D_rev, NG)
print(f"     entropia por bola (ln C(N,B)/N): inicio {s_rev[0]:.4f}; apos {T_REV} passos {s_rev[T_REV]:.4f} "
      f"(ln 2 = {math.log(2):.4f}); de volta: {s_rev[-1]:.4f}")
print(f"     Delta/N em t = 100, 500, 2000: {D_sim[100] / NG:+.4f}, {D_sim[500] / NG:+.4f}, {D_sim[2000] / NG:+.4f}; "
      f"(1-2mu)^t = {0.98**100:+.4f}, {0.98**500:+.4f}, {0.98**2000:+.2e}")

# ---------- Figura 2: anel de Kac ----------
fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
a = ax[0]
for r in range(60):
    a.plot(tK, DK[:, r] / NK, color=CINZA, lw=0.6, alpha=0.5, label="60 anéis individuais" if r == 0 else None)
a.plot(tK, media, color=LARANJA, lw=2.2, label=f"média de {MK} anéis")
a.plot(tK, prev, color=AZUL, lw=1.4, ls="--", label="fórmula de Kac (eqs. 17 e 19)")
a.set_xlabel("passos"); a.set_ylabel("(pretas − brancas) / total")
a.set_title(f"Muitos anéis de {NK} bolas")
a.legend(loc="lower left", fontsize=8, bbox_to_anchor=(0.0, 0.03)); a.set_ylim(-1.25, 1.05)
a = ax[1]
tG = np.arange(2 * NG + 1)
a.plot(tG, D_sim / NG, color=LARANJA, lw=1.0, label="um anel de 20 000 bolas")
a.plot(tG, media_kac(tG, NG, MUG), color=AZUL, lw=1.2, ls="--", label="fórmula de Kac")
a.annotate(f"t = N: todas {'pretas' if n_marc % 2 == 0 else 'brancas'}", xy=(NG, D_sim[NG] / NG),
           xytext=(NG * 0.55, -0.55 if D_sim[NG] < 0 else 0.55), fontsize=8.5,
           arrowprops=dict(arrowstyle="->", color=TINTA2))
a.annotate("t = 2N: de volta ao início", xy=(2 * NG, 1), xytext=(NG * 1.15, 0.75), fontsize=8.5,
           arrowprops=dict(arrowstyle="->", color=TINTA2))
a.set_xlabel("passos"); a.set_ylabel("(pretas − brancas) / total"); a.set_ylim(-1.1, 1.1)
a.set_title("Um anel grande: recorrência"); a.legend(loc="lower left", fontsize=8)
a = ax[2]
tR = np.arange(2 * T_REV + 1)
a.plot(tR, s_rev / math.log(2), color=VERDE, lw=1.8)
a.axvline(T_REV, color=CINZA, lw=1, ls=":")
a.text(T_REV * 0.5, 0.45, "para frente", ha="center", fontsize=9)
a.text(T_REV * 1.5, 0.45, "regra invertida", ha="center", fontsize=9)
a.set_xlabel("passos"); a.set_ylabel("entropia por bola (fração do máximo)"); a.set_ylim(-0.03, 1.05)
a.set_title("Inverter a regra desfaz a mistura")
fig.tight_layout(w_pad=2.5); fig.savefig(os.path.join(OUT, "fig2_anel_de_kac.png")); plt.close(fig)

# =====================================================================================
cabecalho("C3) Granulacao grossa e mistura")
# -------------------------------------------------------------------------------------
ALFA, BETA = (math.sqrt(5) - 1) / 2, math.sqrt(2) - 1
G = 20                                       # grade 20 x 20, celulas de 0,05
Q0, Q1 = 0.1, 0.2                            # quadrado inicial [0,1; 0,2)^2


def mapa(nome, x, y, inv=False):
    if nome == "rotacao":
        return ((x - ALFA) % 1.0, (y - BETA) % 1.0) if inv else ((x + ALFA) % 1.0, (y + BETA) % 1.0)
    if nome == "cisalhamento":
        return ((x - y) % 1.0, y) if inv else ((x + y) % 1.0, y)
    if nome == "gato":
        return ((x - y) % 1.0, (-x + 2.0 * y) % 1.0) if inv else ((2.0 * x + y) % 1.0, (x + y) % 1.0)
    raise ValueError(nome)


def ocupacao(x, y):
    i = np.minimum((x * G).astype(np.int64), G - 1)
    k = np.minimum((y * G).astype(np.int64), G - 1)
    return np.bincount(i * G + k, minlength=G * G) / len(x)


def no_quadrado(x, y):
    return (x >= Q0) & (x < Q1) & (y >= Q0) & (y < Q1)


rng = np.random.default_rng(3)
NPT = 200_000
x0 = Q0 + (Q1 - Q0) * rng.random(NPT)
y0 = Q0 + (Q1 - Q0) * rng.random(NPT)
TMAX = {"rotacao": 200, "cisalhamento": 200, "gato": 25}
# pontos para o caminho de tras: 2000 por celula (estratificado) e 400 000 uniformes no toro
NPC = 2000
ci, ck = np.meshgrid(np.arange(G), np.arange(G), indexing="ij")
ci, ck = np.repeat(ci.ravel(), NPC), np.repeat(ck.ravel(), NPC)
NU = 400_000
S_fwd, S_bwd, area, area_ep, snaps = {}, {}, {}, {}, {}
for nome, tmax in TMAX.items():
    x, y = x0.copy(), y0.copy()
    Sf = [entropia(ocupacao(x, y))]
    for t in range(1, tmax + 1):
        x, y = mapa(nome, x, y)
        Sf.append(entropia(ocupacao(x, y)))
        if (nome == "gato" and t == 4) or (nome != "gato" and t == 20):
            snaps[nome] = (x[:25000].copy(), y[:25000].copy(), t)
    S_fwd[nome] = np.array(Sf)
    # caminho 2: P_c(t) = mu(C) Pr_{u em C}[T^-t u em Q] / mu(Q)
    u = (ci + rng.random(len(ci))) / G
    v = (ck + rng.random(len(ck))) / G
    uu, vv = rng.random(NU), rng.random(NU)
    Sb, ar = [], []
    for t in range(0, tmax + 1):
        if t > 0:
            u, v = mapa(nome, u, v, inv=True)
            uu, vv = mapa(nome, uu, vv, inv=True)
        dentro = no_quadrado(u, v).reshape(G * G, NPC).mean(axis=1)
        Pc = dentro / (G * G) / (Q1 - Q0) ** 2
        Sb.append(entropia(Pc / Pc.sum()))
        ar.append(no_quadrado(uu, vv).mean())
    S_bwd[nome] = np.array(Sb)
    area[nome] = np.array(ar)
    area_ep[nome] = math.sqrt(0.01 * 0.99 / NU)
    dmax = np.abs(S_fwd[nome] - S_bwd[nome]).max()
    za = np.abs(area[nome] - 0.01).max() / area_ep[nome]
    print(f"C3a  {nome:12s}: S_grossa(0) = {S_fwd[nome][0]:.4f}; S_grossa({tmax}) = {S_fwd[nome][-1]:.4f}; "
          f"max |empurrar - puxar| = {dmax:.4f}; area: max |a - 0,01| = {za:.2f} erros padrao")
    criterio(f"C3a {nome}: empurrar x puxar", dmax < 0.05, f"max diferenca {dmax:.4f} nat")
    criterio(f"C3a {nome}: area constante", za < 4, f"max {za:.2f} erros padrao")
criterio("C3a gato em t = 25 perto de ln 400", abs(S_fwd["gato"][25] - math.log(400)) < 0.02,
         f"{S_fwd['gato'][25]:.4f} x ln 400 = {math.log(400):.4f}")
criterio("C3a cisalhamento em t = 200 perto de ln 40", abs(S_fwd["cisalhamento"][200] - math.log(40)) < 0.02,
         f"{S_fwd['cisalhamento'][200]:.4f} x ln 40 = {math.log(40):.4f}")
criterio("C3a rotacao sempre <= ln 9", S_fwd["rotacao"].max() <= math.log(9) + 1e-12,
         f"max {S_fwd['rotacao'].max():.4f} x ln 9 = {math.log(9):.4f}")
print(f"     entropia fina (ln da area): ln 0,01 = {math.log(0.01):.4f}, a mesma para os tres mapas (determinante 1)")
# ergodicidade da rotacao: media temporal da ocupacao do centro do quadrado
NT_ERG = 100_000
k = np.arange(NT_ERG)
xc = (0.15 + k * ALFA) % 1.0
yc = (0.15 + k * BETA) % 1.0
occ = ocupacao(xc, yc) * NT_ERG
dev_erg = np.abs(occ / (NT_ERG / (G * G)) - 1).max()
criterio("C3a rotacao ergodica (media temporal uniforme)", dev_erg < 0.10, f"desvio relativo maximo por celula {dev_erg:.4f}")

# C3b. Reversao do gato com uma perturbacao de 1e-12 no instante da reversao.
# Mudanca depois da primeira execucao: sem a perturbacao, a volta em ponto flutuante e quase exata
# (mediana do erro 4e-16 em todo t), porque para a maioria dos pontos o mapa em ponto flutuante age como
# uma permutacao exata de uma rede binaria. O criterio (inclinacao a 5% de lambda) foi mantido.
LAMBDA = math.log((3 + math.sqrt(5)) / 2)
DELTA = 1e-12
rng = np.random.default_rng(4)
xr0, yr0 = rng.random(1000), rng.random(1000)
ang = 2 * np.pi * rng.random(1000)
erros = []
for t in range(1, 46):
    x, y = xr0.copy(), yr0.copy()
    for _ in range(t):
        x, y = mapa("gato", x, y)
    x, y = (x + DELTA * np.cos(ang)) % 1.0, (y + DELTA * np.sin(ang)) % 1.0
    for _ in range(t):
        x, y = mapa("gato", x, y, inv=True)
    dx = np.abs(x - xr0); dx = np.minimum(dx, 1 - dx)
    dy = np.abs(y - yr0); dy = np.minimum(dy, 1 - dy)
    erros.append(float(np.median(np.hypot(dx, dy))))
erros = np.array(erros)
tt = np.arange(1, 46)
sel = (erros > 1e-14) & (erros < 1e-2)
incl = np.polyfit(tt[sel], np.log(erros[sel]), 1)[0]
print(f"C3b  erro mediano de retorno: t = 5: {erros[4]:.1e}; t = 20: {erros[19]:.1e}; t = 35: {erros[34]:.1e}; "
      f"t = 45: {erros[44]:.1e}")
print(f"     inclinacao ajustada = {incl:.4f} (t de {tt[sel].min()} a {tt[sel].max()}); lambda = ln((3+sqrt5)/2) = {LAMBDA:.4f}")
criterio("C3b inclinacao x lambda", abs(incl / LAMBDA - 1) < 0.05, f"{incl:.4f} x {LAMBDA:.4f}")
# na rede inteira, retorno exato
q = 10007
xi, yi = rng.integers(0, q, 1000), rng.integers(0, q, 1000)
x, y = xi.copy(), yi.copy()
for _ in range(45):
    x, y = (2 * x + y) % q, (x + y) % q
for _ in range(45):
    x, y = (x - y) % q, (-x + 2 * y) % q
criterio("C3b rede inteira: retorno exato", np.array_equal(x, xi) and np.array_equal(y, yi), "45 passos para frente e para tras, q = 10007")


# C3c. Recorrencia exata na rede q x q.
def periodo_gato(q):
    a, b_, c, d = 2 % q, 1 % q, 1 % q, 1 % q
    A = (a, b_, c, d)
    M_ = A
    n = 1
    while M_ != (1 % q, 0, 0, 1 % q):
        a2, b2, c2, d2 = M_
        M_ = ((a2 * a + b2 * c) % q, (a2 * b_ + b2 * d) % q, (c2 * a + d2 * c) % q, (c2 * b_ + d2 * d) % q)
        n += 1
    return n


def pisano(q):
    if q == 1:
        return 1
    a, b_ = 0, 1
    n = 0
    while True:
        a, b_ = b_, (a + b_) % q
        n += 1
        if a == 0 and b_ == 1:
            return n


tabela_wiki = [1, 3, 8, 6, 20, 24, 16, 12, 24, 60, 10, 24]
criterio("C3c Pisano x tabela da Wikipedia", [pisano(q) for q in range(1, 13)] == tabela_wiki, "pi(1)..pi(12)")
ok_pis = all(periodo_gato(q) == pisano(q) // 2 for q in range(3, 401))
ok_df = all(periodo_gato(q) <= 3 * q for q in range(2, 401))
criterio("C3c periodo = pi(q)/2 (q de 3 a 400)", ok_pis, f"periodo_gato(2) = {periodo_gato(2)}, pisano(2) = {pisano(2)}")
criterio("C3c periodo <= 3q (Dyson e Falk)", ok_df, "q de 2 a 400")
QL = 1000
PER = periodo_gato(QL)
xs, ys = np.meshgrid(np.arange(100, 200), np.arange(100, 200), indexing="ij")
xs, ys = xs.ravel(), ys.ravel()
S_red = []
x, y = xs.copy(), ys.copy()
for t in range(PER + 11):
    S_red.append(entropia(ocupacao(x / QL, y / QL)))
    x, y = (2 * x + y) % QL, (x + y) % QL
S_red = np.array(S_red)
print(f"C3c  rede {QL} x {QL}: periodo = {PER} (pisano/2 = {pisano(QL) // 2}); S_grossa(0) = {S_red[0]:.4f}; "
      f"max = {S_red.max():.4f}; S_grossa({PER}) = {S_red[PER]:.4f}")

# ---------- Figura 3: mistura ----------
fig = plt.figure(figsize=(15, 9))
gs = fig.add_gridspec(2, 3, height_ratios=[1, 1])
titulos = {"rotacao": "Rotação: só se desloca", "cisalhamento": "Cisalhamento: estica em faixas",
           "gato": "Mapa do gato: espalha"}
cores = {"rotacao": AZUL, "cisalhamento": VERDE, "gato": LARANJA}
for i, nome in enumerate(["rotacao", "cisalhamento", "gato"]):
    a = fig.add_subplot(gs[0, i])
    xs_, ys_, tsn = snaps[nome]
    a.add_patch(plt.Rectangle((Q0, Q0), Q1 - Q0, Q1 - Q0, fill=False, ec=TINTA, lw=1.2, ls="--"))
    a.scatter(xs_, ys_, s=0.3, color=cores[nome], alpha=0.5, rasterized=True)
    a.set_xlim(0, 1); a.set_ylim(0, 1); a.set_aspect("equal")
    a.set_xticks(np.arange(0, 1.01, 0.25)); a.set_yticks(np.arange(0, 1.01, 0.25))
    a.set_title(f"{titulos[nome]} (passo {tsn})")
    a.text(0.02, -0.14, "tracejado: o quadrado inicial", transform=a.transAxes, fontsize=8, color=TINTA2)
a = fig.add_subplot(gs[1, 0])
for nome in ["rotacao", "cisalhamento", "gato"]:
    tm = np.arange(len(S_fwd[nome]))
    a.plot(tm, S_fwd[nome], color=cores[nome], lw=1.8, label=nome.replace("rotacao", "rotação"))
    pas = 1 if nome == "gato" else 10
    a.plot(tm[::pas], S_bwd[nome][::pas], ls="none", marker="o", ms=3, color=cores[nome], mfc="white")
for val, txt in [(math.log(400), "ln 400: espalhado por tudo"), (math.log(40), "ln 40: faixa de 2 linhas"),
                 (math.log(9), "ln 9: no máximo 9 células")]:
    a.axhline(val, color=CINZA, lw=0.8, ls=":")
    a.text(200, val + 0.06, txt, ha="right", fontsize=7.5, color=TINTA2)
a.axhline(math.log(0.01), color=TINTA, lw=1.2, ls="--")
a.text(200, math.log(0.01) + 0.12, "entropia fina (área): não muda", ha="right", fontsize=8)
a.set_xlim(0, 200); a.set_ylim(-5.2, 6.6)
a.set_xlabel("passos"); a.set_ylabel("entropia (nat)")
a.set_title("Entropia grossa x entropia fina"); a.legend(loc="upper right", bbox_to_anchor=(1.0, 0.42), fontsize=8)
a.text(0.03, 0.30, "linhas: pontos empurrados\ncírculos: pontos puxados de volta", transform=a.transAxes, fontsize=7.5, color=TINTA2)
a = fig.add_subplot(gs[1, 1])
a.semilogy(tt, erros, ls="none", marker="o", ms=4, color=LARANJA, label="erro de retorno (empurrão de 10⁻¹² na volta)")
a.semilogy(tt, erros[sel][0] * np.exp(LAMBDA * (tt - tt[sel][0])), color=AZUL, lw=1.2, ls="--",
           label=f"crescimento e^(λt), λ = {br(LAMBDA, '.4f')}")
a.axhline(0.05, color=CINZA, lw=0.8, ls=":")
a.text(1, 0.07, "tamanho de uma célula", fontsize=7.5, color=TINTA2)
a.set_ylim(1e-17, 3); a.set_xlabel("passos para frente (e depois o mesmo número para trás)")
a.set_ylabel("distância até o ponto de partida")
a.set_title("Voltar exige precisão total"); a.legend(loc="lower right", fontsize=8)
a = fig.add_subplot(gs[1, 2])
a.plot(np.arange(len(S_red)), S_red, color=LARANJA, lw=1.2)
a.axvline(PER, color=CINZA, lw=1, ls=":")
a.annotate(f"passo {PER}: o quadrado reaparece", xy=(PER, S_red[PER]), xytext=(PER * 0.35, 2.2), fontsize=8.5,
           arrowprops=dict(arrowstyle="->", color=TINTA2))
a.set_xlabel("passos"); a.set_ylabel("entropia grossa (nat)"); a.set_ylim(0, 6.6)
a.set_title(f"Gato numa rede {QL} × {QL}: recorrência")
fig.tight_layout(h_pad=2.5, w_pad=2.5); fig.savefig(os.path.join(OUT, "fig3_mistura.png")); plt.close(fig)

# =====================================================================================
cabecalho("C4) Urna de Ehrenfest")
# -------------------------------------------------------------------------------------


def matriz_ehrenfest(N):
    Pm = np.zeros((N + 1, N + 1))
    for kk in range(N + 1):
        if kk > 0:
            Pm[kk, kk - 1] = kk / N
        if kk < N:
            Pm[kk, kk + 1] = (N - kk) / N
    return Pm


def recorrencia_primeiro_passo(N, kk):
    """Tempo medio de retorno a kk pelas equacoes de primeiro passo, em fracoes exatas.
    e_i: tempo medio para ir de i a i+1; d_i: de i a i-1 (cadeia de nascimento e morte)."""
    p = [Fraction(N - i, N) for i in range(N + 1)]      # subir
    qd = [Fraction(i, N) for i in range(N + 1)]         # descer
    e = [None] * (N + 1)
    for i in range(0, kk):
        e[i] = 1 / p[i] if i == 0 else 1 / p[i] + qd[i] / p[i] * e[i - 1]
    d = [None] * (N + 2)
    for i in range(N, kk, -1):
        d[i] = 1 / qd[i] if i == N else 1 / qd[i] + p[i] / qd[i] * d[i + 1]
    tot = Fraction(1)
    if kk < N:
        tot += p[kk] * d[kk + 1]
    if kk > 0:
        tot += qd[kk] * e[kk - 1]
    return tot


ok_kac = True
for Nn in [10, 20, 100]:
    for kk in range(Nn + 1):
        if recorrencia_primeiro_passo(Nn, kk) != Fraction(2**Nn, math.comb(Nn, kk)):
            ok_kac = False
criterio("C4a 2^N/C(N,k) x primeiro passo (exato)", ok_kac, "N = 10, 20, 100, todos os k")
# simulacao, N = 10
rng = np.random.default_rng(5)


def tempos_retorno(N, kk, cadeias, retornos):
    X = np.full(cadeias, kk, dtype=np.int64)
    ultimo = np.zeros(cadeias, dtype=np.int64)
    feitos = np.zeros(cadeias, dtype=np.int64)
    soma = np.zeros(cadeias, dtype=np.float64)
    soma2 = np.zeros(cadeias, dtype=np.float64)
    t = 0
    while feitos.min() < retornos:
        t += 1
        desce = rng.random(cadeias) < X / N
        X = X + np.where(desce, -1, 1)
        volta = (X == kk) & (feitos < retornos)
        dt = (t - ultimo[volta]).astype(np.float64)
        soma[volta] += dt; soma2[volta] += dt * dt
        feitos[volta] += 1
        ultimo[volta] = t
    n = cadeias * retornos
    m = soma.sum() / n
    v = soma2.sum() / n - m * m
    return m, math.sqrt(v / n)


for kk in [0, 5]:
    m, e_ = tempos_retorno(10, kk, 2000, 10)
    exato = 2**10 / math.comb(10, kk)
    print(f"C4a  N = 10, k = {kk}: simulacao {m:.3f} +- {e_:.3f}; 2^N/C(N,k) = {exato:.3f}")
    criterio(f"C4a simulacao N = 10, k = {kk}", abs(m - exato) < 4 * e_, f"{abs(m - exato) / e_:.2f} erros padrao")
t50 = 2**100 / math.comb(100, 50)
t0 = 2.0**100
print(f"C4a  N = 100, um passo por segundo: retorno ao meio a meio = {t50:.2f} s; a 'todas numa urna' = {t0:.4e} s "
      f"= {t0 / ANO:.3e} anos")
criterio("C4a '13 seconds' e '4·10^22 years'", round(t50) == 13 and round(t0 / ANO / 1e22) == 4,
         f"{t50:.2f} s; {t0 / ANO:.3e} anos")

# C4b. Relaxacao da media
NE = 50
PE = matriz_ehrenfest(NE)
estados = np.arange(NE + 1)
lin = np.zeros(NE + 1); lin[0] = 1.0
erro_rel = 0.0
for t in range(201):
    medm = lin @ estados
    form = (0 - NE / 2) * (1 - 2 / NE) ** t + NE / 2
    erro_rel = max(erro_rel, abs(medm - form) / (NE / 2))
    lin = lin @ PE
criterio("C4b relaxacao (X0 - N/2)(1 - 2/N)^t x matriz", erro_rel < 1e-9, f"max diferenca relativa {erro_rel:.1e}")

# C4c. Flutuacoes de equilibrio simetricas
pi = np.array([math.comb(NE, kk) for kk in range(NE + 1)], dtype=np.float64) / 2.0**NE
fluxo = pi[:, None] * PE
db = np.abs(fluxo - fluxo.T).max()
criterio("C4c balanco detalhado", db < 1e-15, f"max |pi_i P_ij - pi_j P_ji| = {db:.1e}")
KF, SMAX = 15, 60
Pstar = (PE.T * pi[None, :]) / pi[:, None]           # nucleo invertido: P*_ij = pi_j P_ji / pi_i
fut_ex, pas_ex = [], []
vf = np.zeros(NE + 1); vf[KF] = 1.0
vp = vf.copy()
for s_ in range(SMAX + 1):
    fut_ex.append(vf @ estados); pas_ex.append(vp @ estados)
    vf = vf @ PE; vp = vp @ Pstar
fut_ex, pas_ex = np.array(fut_ex), np.array(pas_ex)
print(f"C4c  N = {NE}, X0 = {KF}: max |E[X_s] - E[X_-s]| exato = {np.abs(fut_ex - pas_ex).max():.1e}")
rng = np.random.default_rng(6)
CAD, L = 20000, 600
Xs = np.empty((CAD, L), dtype=np.int16)
Xs[:, 0] = rng.binomial(NE, 0.5, CAD)
for t in range(1, L):
    desce = rng.random(CAD) < Xs[:, t - 1] / NE
    Xs[:, t] = Xs[:, t - 1] + np.where(desce, -1, 1)


def media_condicional(Xs, kk, desloc, t_ini, t_fim):
    """E[X_{t+desloc} | X_t = kk] sobre t em [t_ini, t_fim), com erro padrao agrupado por cadeia."""
    janela = Xs[:, t_ini:t_fim]
    alvo = Xs[:, t_ini + desloc:t_fim + desloc].astype(np.float64)
    marca = (janela == kk)
    n_c = marca.sum(axis=1).astype(np.float64)
    S_c = (alvo * marca).sum(axis=1)
    r = S_c.sum() / n_c.sum()
    resid = S_c - r * n_c
    ep_ = math.sqrt(resid.var(ddof=1) * len(n_c)) / n_c.sum()
    return r, ep_


fut_mc, pas_mc, ep_f, ep_p = [], [], [], []
for s_ in range(1, SMAX + 1):
    r1, e1 = media_condicional(Xs, KF, s_, SMAX, L - SMAX)
    r2, e2 = media_condicional(Xs, KF, -s_, SMAX, L - SMAX)
    fut_mc.append(r1); ep_f.append(e1); pas_mc.append(r2); ep_p.append(e2)
fut_mc, pas_mc, ep_f, ep_p = map(np.array, (fut_mc, pas_mc, ep_f, ep_p))
zf = np.abs(fut_mc - fut_ex[1:]) / ep_f
zp = np.abs(pas_mc - pas_ex[1:]) / ep_p
nvis = int((Xs[:, SMAX:L - SMAX] == KF).sum())
print(f"     simulacao estacionaria: {nvis} visitas a X = {KF}; max z futuro = {zf.max():.2f}; max z passado = {zp.max():.2f}")
criterio("C4c simulacao x exato (futuro e passado)", max(zf.max(), zp.max()) < 4, f"max {max(zf.max(), zp.max()):.2f} erros padrao")

# =====================================================================================
cabecalho("C5) Retrodicao com e sem condicao no passado")
# -------------------------------------------------------------------------------------
# Mudanca depois da primeira execucao: T5 era 22. A urna muda uma bola por passo, entao de X_0 = 0 so se
# chega a numeros pares em 22 passos, e o caso (b) era impossivel. O criterio nao mudou.
T5, K5, FUT = 23, 15, 30
Pt = [np.eye(NE + 1)]
for t in range(max(T5, FUT) + 1):
    Pt.append(Pt[-1] @ PE)
# (a) sem condicao no passado: estado estacionario ate T5, presente X_T = K5
pas_a = []
for s_ in range(T5 + 1):            # tempo T5 - s_
    w = pi * Pt[s_][:, K5]
    pas_a.append((w / w.sum()) @ estados)
pas_a = np.array(pas_a)[::-1]       # indexado por t = 0..T5
# (b) com X_0 = 0
pas_b = []
for t in range(T5 + 1):
    w = Pt[t][0, :] * Pt[T5 - t][:, K5]
    pas_b.append((w / w.sum()) @ estados)
pas_b = np.array(pas_b)
fut_a = np.array([Pt[s_][K5, :] @ estados for s_ in range(FUT + 1)])
# (b) futuro calculado pela distribuicao conjunta condicionada nas duas pontas
fut_b = []
for s_ in range(FUT + 1):
    w = Pt[T5][0, K5] * Pt[s_][K5, :]
    fut_b.append((w / w.sum()) @ estados)
fut_b = np.array(fut_b)
dfut = np.abs(fut_a - fut_b).max()
p_retro = pi[0] * Pt[T5][0, K5] / pi[K5]
print(f"C5   presente X_{T5} = {K5}. Passado em t = 0: (a) sem condicao {pas_a[0]:.3f}; (b) com X_0 = 0: {pas_b[0]:.3f}")
print(f"     (a) P(X_0 = 0 | X_{T5} = {K5}) sem condicao no passado = {p_retro:.2e}")
print(f"     futuro em s = 10, 30: {fut_a[10]:.4f}, {fut_a[30]:.4f} (iguais em a e b; max diferenca {dfut:.1e})")
criterio("C5 previsao futura igual em (a) e (b), exato", dfut < 1e-12, f"{dfut:.1e}")
# sorteio (a): cadeias estacionarias, todas as visitas a K5 (erro padrao agrupado por cadeia)
pa_mc, pa_ep, fa_mc, fa_ep = [], [], [], []
for s_ in range(T5, -1, -1):
    r, e_ = media_condicional(Xs, K5, -s_, SMAX, L - SMAX)
    pa_mc.append(r); pa_ep.append(e_)
for s_ in range(FUT + 1):
    r, e_ = media_condicional(Xs, K5, s_, SMAX, L - SMAX)
    fa_mc.append(r); fa_ep.append(e_)
pa_mc, pa_ep, fa_mc, fa_ep = map(np.array, (pa_mc, pa_ep, fa_mc, fa_ep))
# sorteio (b): cadeias que comecam em 0, filtradas por X_T5 = K5
rng = np.random.default_rng(7)
CB = 200_000
Xb = np.empty((CB, T5 + FUT + 1), dtype=np.int16)
Xb[:, 0] = 0
for t in range(1, T5 + FUT + 1):
    desce = rng.random(CB) < Xb[:, t - 1] / NE
    Xb[:, t] = Xb[:, t - 1] + np.where(desce, -1, 1)
ok_b = Xb[:, T5] == K5
Xk = Xb[ok_b].astype(np.float64)
pb_mc = Xk[:, : T5 + 1].mean(axis=0)
pb_ep = Xk[:, : T5 + 1].std(axis=0, ddof=1) / math.sqrt(len(Xk))
fb_mc = Xk[:, T5:].mean(axis=0)
fb_ep = Xk[:, T5:].std(axis=0, ddof=1) / math.sqrt(len(Xk))
print(f"     sorteio (b): {ok_b.sum()} de {CB} cadeias com X_{T5} = {K5}")
z_a = np.concatenate([np.abs(pa_mc - pas_a) / np.where(pa_ep > 0, pa_ep, np.inf),
                      np.abs(fa_mc - fut_a) / np.where(fa_ep > 0, fa_ep, np.inf)])
z_b = np.concatenate([np.abs(pb_mc - pas_b) / np.where(pb_ep > 0, pb_ep, np.inf),
                      np.abs(fb_mc - fut_b) / np.where(fb_ep > 0, fb_ep, np.inf)])
criterio("C5 sorteio (a) x exato", z_a.max() < 4, f"max {z_a.max():.2f} erros padrao")
criterio("C5 sorteio (b) x exato", z_b.max() < 4, f"max {z_b.max():.2f} erros padrao")
zfut = np.abs(fa_mc - fb_mc) / np.sqrt(fa_ep**2 + fb_ep**2 + 1e-300)
zfut = zfut[1:]                                  # em s = 0 os dois valem exatamente K5
criterio("C5 previsao futura igual em (a) e (b), sorteio", zfut.max() < 4, f"max {zfut.max():.2f} erros padrao")

# ---------- Figura 4: Ehrenfest ----------
fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
a = ax[0]
ks = np.arange(101)
rec = np.array([2**100 / math.comb(100, int(kk)) for kk in ks])
a.semilogy(ks, rec, color=AZUL, lw=2)
a.annotate("meio a meio: 13 passos", xy=(50, t50), xytext=(55, 1e6), fontsize=8.5, arrowprops=dict(arrowstyle="->", color=TINTA2))
a.annotate(f"todas numa urna: {br(t0, '.2e')} passos\n(a um por segundo, {br(t0 / ANO, '.1e')} anos)",
           xy=(0, t0), xytext=(14, 1e24), fontsize=8.5, arrowprops=dict(arrowstyle="->", color=TINTA2))
a.set_xlabel("bolas na urna A (de 100)"); a.set_ylabel("tempo médio até voltar (passos)")
a.set_title("Quanto demora para voltar")
a = ax[1]
sgrid = np.arange(-SMAX, SMAX + 1)
curva = np.concatenate([pas_ex[::-1], fut_ex[1:]])
a.plot(sgrid, curva, color=AZUL, lw=2, label="exato")
a.errorbar(np.arange(1, SMAX + 1), fut_mc, yerr=2 * ep_f, fmt="o", ms=3, color=LARANJA, lw=0.8, label="sorteio (±2 erros)")
a.errorbar(-np.arange(1, SMAX + 1), pas_mc, yerr=2 * ep_p, fmt="o", ms=3, color=LARANJA, lw=0.8)
a.axhline(NE / 2, color=CINZA, lw=0.8, ls=":")
a.text(-58, NE / 2 + 0.4, "equilíbrio (25)", fontsize=8, color=TINTA2)
a.set_xlabel("passos antes (−) e depois (+) de ver 15 bolas na urna A")
a.set_ylabel("número médio de bolas na urna A"); a.set_ylim(13, 27)
a.set_title("Sem condição de contorno: simétrico"); a.legend(loc="lower center", fontsize=8)
a = ax[2]
ta = np.arange(T5 + 1)
tf = np.arange(T5, T5 + FUT + 1)
a.plot(ta, pas_a, color=AZUL, lw=2, label="(a) sem condição no passado")
a.plot(ta, pas_b, color=LARANJA, lw=2, label="(b) com todas em B no passo 0")
a.plot(tf, fut_a, color=TINTA, lw=2, label="futuro: igual nos dois casos")
a.errorbar(ta, pa_mc, yerr=2 * pa_ep, fmt="o", ms=3, color=AZUL, lw=0.8, mfc="white")
a.errorbar(ta, pb_mc, yerr=2 * pb_ep, fmt="o", ms=3, color=LARANJA, lw=0.8, mfc="white")
a.axvline(T5, color=CINZA, lw=1, ls=":")
a.text(T5 + 0.5, 25.6, "agora", fontsize=9)
a.axhline(NE / 2, color=CINZA, lw=0.8, ls=":")
a.set_xlabel("passos"); a.set_ylabel("número médio de bolas na urna A"); a.set_ylim(0, 27)
a.set_title("O que o presente diz sobre o passado"); a.legend(loc="lower right", fontsize=8)
fig.tight_layout(w_pad=2.5); fig.savefig(os.path.join(OUT, "fig4_ehrenfest.png")); plt.close(fig)

# =====================================================================================
cabecalho("C6) Teorema de flutuacao")
# -------------------------------------------------------------------------------------
KP, KM = 2.0, 1.0
SIGMA_SALTO = math.log(KP / KM)
TAUS = [0.5, 2.0, 8.0]
NTR = 1_000_000
rng = np.random.default_rng(8)


def poisson_pmf(lam, kmax):
    k_ = np.arange(kmax + 1)
    return np.exp(k_ * math.log(lam) - lam - np.array([math.lgamma(x + 1) for x in k_]))


res6 = {}
for tau in TAUS:
    KMAX = 120
    pp, pm = poisson_pmf(KP * tau, KMAX), poisson_pmf(KM * tau, KMAX)
    ns = np.arange(-KMAX, KMAX + 1)
    pn = np.array([np.sum(pp[max(n, 0):KMAX + 1 + min(n, 0)] * pm[max(-n, 0):KMAX + 1 - max(n, 0)]) if abs(n) <= KMAX else 0.0
                   for n in ns])
    idx = {n: i for i, n in enumerate(ns)}
    razao_err = max(abs(pn[idx[n]] / pn[idx[-n]] / 2.0**n - 1) for n in range(1, 9))
    ift = float(np.sum(pn * 2.0 ** (-ns.astype(float))))
    p_neg = float(pn[ns < 0].sum())
    # Gillespie: tempos de espera exponenciais (taxa total 3), direcao sorteada a cada salto
    t_ = np.zeros(NTR); nliq = np.zeros(NTR, dtype=np.int64)
    ativo = np.ones(NTR, dtype=bool)
    while ativo.any():
        t_[ativo] += rng.exponential(1.0 / (KP + KM), ativo.sum())
        ativo &= t_ < tau
        frente = rng.random(ativo.sum()) < KP / (KP + KM)
        nliq[ativo] += np.where(frente, 1, -1)
    cont = {n: int(np.sum(nliq == n)) for n in range(-12, 13)}
    zs = []
    for n in range(1, 5):
        if cont[n] >= 100 and cont[-n] >= 100:
            est = math.log(cont[n] / cont[-n])
            e_ = math.sqrt(1 / cont[n] + 1 / cont[-n])
            zs.append(abs(est - n * SIGMA_SALTO) / e_)
    w = 2.0 ** (-nliq.astype(float))
    ift_mc, ift_ep = w.mean(), w.std(ddof=1) / math.sqrt(NTR)
    p_neg_mc = float(np.mean(nliq < 0))
    res6[tau] = dict(ns=ns, pn=pn, cont=cont, p_neg=p_neg, p_neg_mc=p_neg_mc, nliq=nliq)
    print(f"C6   tau = {tau}: exato: max |P(n)/P(-n)/2^n - 1| = {razao_err:.1e} (n = 1..8); <e^-ds> = {ift:.12f}; "
          f"P(ds < 0) = {p_neg:.4f}; media de ds = {(KP - KM) * tau * SIGMA_SALTO:.3f}")
    print(f"           Gillespie: P(ds < 0) = {p_neg_mc:.4f}; <e^-ds> = {ift_mc:.4f} +- {ift_ep:.4f}; "
          f"z das razoes (n com >= 100 contagens) = {[round(x, 2) for x in zs]}")
    criterio(f"C6 tau = {tau}: P(n)/P(-n) = 2^n (exato)", razao_err < 1e-10, f"{razao_err:.1e}")
    criterio(f"C6 tau = {tau}: <e^-ds> = 1 (exato)", abs(ift - 1) < 1e-10, f"{abs(ift - 1):.1e}")
    criterio(f"C6 tau = {tau}: razoes do Gillespie", len(zs) > 0 and max(zs) < 4, f"max z = {max(zs):.2f} em {len(zs)} valores de n")
    criterio(f"C6 tau = {tau}: <e^-ds> do Gillespie", abs(ift_mc - 1) < 4 * ift_ep, f"{abs(ift_mc - 1) / ift_ep:.2f} erros padrao")

# ---------- Figura 5: teorema de flutuacao ----------
fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
a = ax[0]
for tau, cor in zip(TAUS, [LARANJA, VERDE, AZUL]):
    r = res6[tau]
    sel = np.abs(r["ns"]) <= 40
    a.plot(r["ns"][sel] * SIGMA_SALTO, r["pn"][sel], color=cor, lw=1.6, marker="o", ms=2.5, label=f"duração {br(tau, 'g')}")
a.axvline(0, color=TINTA, lw=1)
a.text(-1.2, 0.22, "← entropia\ndiminui", ha="right", fontsize=8.5)
a.text(3.0, 0.22, "entropia →\naumenta", ha="left", fontsize=8.5)
a.set_xlim(-8, 25)
a.set_xlabel("entropia produzida na trajetória (unidades de k_B)"); a.set_ylabel("probabilidade")
a.set_title("Trajetórias de uma partícula empurrada"); a.legend(loc="upper right", fontsize=8)
a = ax[1]
for tau, cor in zip(TAUS, [LARANJA, VERDE, AZUL]):
    c = res6[tau]["cont"]
    nn = [n for n in range(1, 9) if c[n] >= 30 and c[-n] >= 30]
    a.errorbar([n * SIGMA_SALTO for n in nn], [math.log(c[n] / c[-n]) for n in nn],
               yerr=[2 * math.sqrt(1 / c[n] + 1 / c[-n]) for n in nn], fmt="o", ms=4, color=cor, lw=0.9,
               label=f"sorteio, duração {br(tau, 'g')}")
xx = np.linspace(0, 6, 10)
a.plot(xx, xx, color=TINTA, lw=1.2, ls="--", label="teorema: ln[P(+s)/P(−s)] = s")
a.set_xlabel("entropia produzida s (unidades de k_B)"); a.set_ylabel("ln[P(+s) / P(−s)]")
a.set_title("A razão entre os dois sentidos"); a.legend(loc="upper left", fontsize=8)
a = ax[2]
taus_c = np.geomspace(0.05, 40, 60)
pneg = []
for tau in taus_c:
    pp, pm = poisson_pmf(KP * tau, 250), poisson_pmf(KM * tau, 250)
    tot = 0.0
    for n in range(1, 250):
        tot += np.sum(pp[: 251 - n] * pm[n:])
    pneg.append(tot)
a.loglog(taus_c, pneg, color=AZUL, lw=2, label="exato")
a.loglog(TAUS, [res6[t]["p_neg_mc"] for t in TAUS], ls="none", marker="o", ms=6, color=LARANJA, label="sorteio")
a.set_xlabel("duração da trajetória"); a.set_ylabel("fração com entropia que diminui")
a.set_title("Com o tempo, diminuir fica raro"); a.legend(loc="lower left", fontsize=8)
fig.tight_layout(w_pad=2.5); fig.savefig(os.path.join(OUT, "fig5_flutuacoes.png")); plt.close(fig)

# ---------- Figura 1: contagem ----------
fig, ax = plt.subplots(1, 2, figsize=(11, 4.4))
a = ax[0]
for Nn, cor in zip([10**2, 10**4, 10**6], [LARANJA, VERDE, AZUL]):
    logpmf = tip[Nn][3]
    n = np.arange(Nn + 1)
    frac = n / Nn
    dens = np.exp(logpmf) * Nn          # densidade em termos da fracao n/N
    sel = np.abs(frac - 0.5) < 0.2
    a.plot(frac[sel], dens[sel], color=cor, lw=1.8, label=f"{Nn:,} moléculas".replace(",", "."))
a.axvspan(0.49, 0.51, color=GRADE, zorder=0)
a.set_yscale("log"); a.set_ylim(1e-2, 2e3); a.set_xlim(0.3, 0.7)
a.set_xlabel("fração das moléculas na metade esquerda"); a.set_ylabel("quantidade relativa de arranjos")
a.set_title("Quase todos os arranjos são meio a meio"); a.legend(loc="upper right", fontsize=8)
a.text(0.31, 1e3, "faixa cinza: ±1%", ha="left", fontsize=8, color=TINTA2)
a = ax[1]
Ns = [10**2, 10**4, 10**6]
a.loglog(Ns, [math.exp(tip[Nn][0]) for Nn in Ns], marker="o", color=AZUL, lw=2, label="conta exata")
a.loglog(Ns, [math.exp(tip[Nn][1]) for Nn in Ns], marker="s", ls="--", color=LARANJA, lw=1.2, ms=5, label="aproximação normal")
a.loglog(Ns, [min(1.0, math.exp(tip[Nn][2])) for Nn in Ns], marker="^", ls=":", color=CINZA, lw=1.2, ms=5,
         label="cota de Hoeffding")
a.set_xlabel("número de moléculas"); a.set_ylabel("fração dos arranjos fora da faixa de ±1%")
a.set_title("A exceção some depressa"); a.legend(loc="lower left", fontsize=8)
fig.tight_layout(w_pad=3); fig.savefig(os.path.join(OUT, "fig1_contagem.png")); plt.close(fig)

# =====================================================================================
cabecalho("Resumo dos criterios")
falhas = [n for n, ok in CRITERIOS if not ok]
print(f"{len(CRITERIOS) - len(falhas)} de {len(CRITERIOS)} criterios cumpridos.")
for n in falhas:
    print("  FALHOU:", n)
print(f"\nFiguras gravadas em {OUT}. Tempo total: {time.time() - INICIO:.0f} s")
