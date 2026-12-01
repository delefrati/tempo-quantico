"""Fundamentos 01 - calculos de apoio: espaco, tempo e causalidade na relatividade especial.

Pergunta: o que a relatividade especial estabelece sobre o tempo, nos termos da propria teoria?
Nenhuma conta aqui testa hipotese do projeto. Cada uma e reproducao (de um numero publicado) ou
ilustracao (de um mecanismo), com classe e criterio escritos antes de rodar (versao tecnica, secao 3).

C1) Simultaneidade.
    a) Dois claroes simultaneos para a plataforma nao o sao para o trem. Dois caminhos: transformacao
       de Lorentz e o procedimento de radar de Einstein (1905, secao 1), executado tracando raios de luz
       e lendo o relogio do observador pelo tempo proprio integrado.
    b) Exemplo de Andromeda (Penrose 1989, na versao do verbete de Savitt na Stanford Encyclopedia).
C2) Ordem causal.
    a) Pares de eventos e observadores sorteados: o intervalo nao muda; a ordem de pares "tipo tempo"
       nunca se inverte; a de pares "tipo espaco" se inverte para algum observador. Dois caminhos:
       matrizes de Lorentz e criterio em forma fechada.
    b) Um sinal mais rapido que a luz, respondido por um foguete, chega antes de sair
       (paradoxo de Tolman; Benford, Book e Newcomb 1970).
C3) Tempo proprio.
    a) Gemeos de Wortel, Malin e Semon (2007): v = 0,6c, D = 3 anos-luz. Tres caminhos: integral do
       tempo proprio, contagem de sinais de luz tracados como raios, formula de Doppler de Einstein.
    a') Acrescentado depois do commit d0a5737: simetria dos sinais na ida; quando cada gemeo passa a
       receber o ritmo rapido; variante dos tres relogios, todos inerciais (integral e Lorentz); razao
       entre adiantamento e atraso na descricao do viajante, comparada com Einstein (1918).
    b) Muons no anel do CERN (Bailey et al. 1977): tempo de vida no laboratorio e aceleracao propria.
       Dois caminhos: formula gama*tau e sorteio de decaimentos com o tempo proprio integrado na orbita.
    c) Relogios opticos a 10 m/s (Chou et al. 2010): ordem de grandeza.
    d) Muon atmosferico em duas descricoes (chao e muon): numeros escolhidos, nao de experimento.

Unidades: nas partes C1a, C2 e C3a, c = 1 (tempo em anos ou segundos, distancia em anos-luz ou
segundos-luz). Nas partes C1b, C3b a C3d, unidades SI.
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

C_SI = 299_792_458.0          # m/s (exato, por definicao do metro)
DIA = 86_400.0                # s
TAU_MU = 2.1969811e-6         # s, vida media do muon em repouso (PDG 2024)
M_MU_MEV = 105.6583755        # MeV, massa do muon (PDG 2024)


def br(x, f):
    """Numero com virgula decimal, para os textos das figuras."""
    return format(x, f).replace(".", ",")


def gama(b):
    return 1.0 / np.sqrt(1.0 - b * b)


def lorentz(beta_vec):
    """Matriz 4x4 de Lorentz (c = 1) para um observador com velocidade beta_vec.
    Age em (t, x, y, z) e da as coordenadas desse observador."""
    b = np.asarray(beta_vec, dtype=float)
    b2 = b @ b
    g = 1.0 / np.sqrt(1.0 - b2)
    L = np.eye(4)
    L[0, 0] = g
    L[0, 1:] = -g * b
    L[1:, 0] = -g * b
    if b2 > 0:
        L[1:, 1:] += (g - 1.0) * np.outer(b, b) / b2
    return L


def bissecao(f, a, b, tol=1e-15, maxit=400):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("raiz nao isolada")
    for _ in range(maxit):
        m = 0.5 * (a + b)
        fm = f(m)
        if fa * fm <= 0:
            b, fb = m, fm
        else:
            a, fa = m, fm
        if b - a < tol * max(1.0, abs(a)):
            break
    return 0.5 * (a + b)


def tempo_proprio(vel, t0, t1, n=20001):
    """Integral de sqrt(1 - v(t)^2) dt de t0 a t1 (c = 1), regra do trapezio."""
    if t1 == t0:
        return 0.0
    t = np.linspace(t0, t1, n)
    return np.trapezoid(np.sqrt(1.0 - vel(t) ** 2), t)


def radar(tE, xE, X, relogio, t_ini, t_fim):
    """Procedimento de Einstein (1905, secao 1) para um observador de linha de universo X(t) e
    relogio relogio(t): manda luz em t1, recebe o eco do evento (tE, xE) em t2.
    Devolve (tempo atribuido, distancia atribuida) = ((tau1 + tau2)/2, (tau2 - tau1)/2)."""
    t1 = bissecao(lambda t: (tE - t) - abs(xE - X(t)), t_ini, tE)
    t2 = bissecao(lambda t: (t - tE) - abs(xE - X(t)), tE, t_fim)
    tau1, tau2 = relogio(t1), relogio(t2)
    return 0.5 * (tau1 + tau2), 0.5 * (tau2 - tau1), (t1, t2)


print("=" * 78)
print("C1a) DOIS CLAROES SIMULTANEOS PARA A PLATAFORMA, VISTOS DO TREM")
B_TREM, L_CL = 0.6, 1.0     # trem a 0,6c; claroes a +-1 segundo-luz, no instante 0 da plataforma
g_trem = gama(B_TREM)
claroes = {"frente (x = +1)": (0.0, +L_CL), "tras (x = -1)": (0.0, -L_CL)}
X_trem = lambda t: B_TREM * t
rel_trem = lambda t: np.sign(t) * tempo_proprio(lambda s: B_TREM * np.ones_like(s), 0.0, abs(t))
res_c1a = {}
for nome, (tE, xE) in claroes.items():
    t_lor = lorentz([B_TREM, 0, 0]) @ np.array([tE, xE, 0, 0])
    t_rad, d_rad, (t1, t2) = radar(tE, xE, X_trem, rel_trem, -20.0, 20.0)
    res_c1a[nome] = (t_lor[0], t_rad, t1, t2)
    print(f"   claroes {nome:16s}: tempo para o trem, Lorentz {t_lor[0]:+.12f} | radar {t_rad:+.12f}"
          f" | diferenca {abs(t_lor[0] - t_rad):.1e} | distancia: Lorentz {t_lor[1]:+.6f}, radar {np.sign(t_lor[1]) * d_rad:+.6f}")
print(f"   gama = {g_trem:.4f}; para o trem, o claro da frente vem {abs(2 * g_trem * B_TREM * L_CL):.4f} s antes do de tras")

print("\nC1b) EXEMPLO DE ANDROMEDA (Penrose 1989; Savitt, SEP 2021, secao 3)")
V_PED = 4000.0 / 3600.0           # 4 km/h, em m/s
D_AND = 2e19 * 1e3                 # 2 x 10^19 km, em m
b_ped = V_PED / C_SI
d_ls = D_AND / C_SI                # distancia em segundos-luz (c = 1)
# caminho 1: forma fechada
tA1 = V_PED * D_AND / C_SI**2
tB1 = -tA1
tC1 = tA1 + V_PED * D_AND / C_SI**2
# caminho 2: matrizes de Lorentz e bissecao sobre a linha de universo de Andromeda (x = d) e da Terra (x = 0)
def t_obs(beta, t, x):
    return (lorentz([beta, 0, 0]) @ np.array([t, x, 0, 0]))[0]
tA2 = bissecao(lambda t: t_obs(+b_ped, t, d_ls) - t_obs(+b_ped, 0.0, 0.0), -1e7, 1e7, tol=1e-16)
tB2 = bissecao(lambda t: t_obs(-b_ped, t, d_ls) - t_obs(-b_ped, 0.0, 0.0), -1e7, 1e7, tol=1e-16)
tC2 = bissecao(lambda t: t_obs(-b_ped, t, 0.0) - t_obs(-b_ped, tA2, d_ls), -1e7, 1e7, tol=1e-16)
print(f"   Alice: o plano dela corta Andromeda em t = {tA1 / DIA:+.4f} dias (fechada) | {tA2 / DIA:+.4f} (Lorentz)")
print(f"   Bob:   o plano dele corta Andromeda em t = {tB1 / DIA:+.4f} dias (fechada) | {tB2 / DIA:+.4f} (Lorentz)")
print(f"   A - B = {(tA1 - tB1) / DIA:.4f} dias (fechada) | {(tA2 - tB2) / DIA:.4f} (Lorentz).  Verbete: 'about 5 3/4 days apart'")
print(f"   Carol (em A, andando para a Terra a 4 km/h): o plano dela corta a Terra em C = O + {tC1 / DIA:.4f} dias (fechada)"
      f" | {tC2 / DIA:.4f} (Lorentz).  Verbete: 'about 11 1/2 days after O'")
print(f"   arredondado ao quarto de dia: A - B = {round(4 * (tA1 - tB1) / DIA) / 4}, C - O = {round(4 * tC1 / DIA) / 4};"
      f" o dobro de C - O seria {2 * tC1 / DIA:.2f} dias")
# outra leitura: Carol a 4 km/h em relacao a Alice (e nao a Andromeda); velocidade de Carol na Terra pela soma relativistica
w_carol = (b_ped - b_ped) / (1 - b_ped * b_ped)
tC_alt = bissecao(lambda t: t_obs(w_carol, t, 0.0) - t_obs(w_carol, tA2, d_ls), -1e7, 1e7, tol=1e-16)
print(f"   outra leitura (Carol a 4 km/h em relacao a Alice): velocidade na Terra {w_carol:.1e}c; C = O + {tC_alt / DIA:.4f} dias")
print(f"   o proprio verbete (secao 3.2) atribui a cada pedestre cerca de 3 dias; a conta da {tA1 / DIA:.4f} por pedestre;"
      f" 11 1/2 seria {11.5 / (tA1 / DIA):.2f} vezes esse valor")

print("\nC1c) SOMA DE VELOCIDADES (Einstein 1905, secao 5)")
w_form = (0.9 + 0.9) / (1 + 0.9 * 0.9)
Lc = lorentz([0.9, 0, 0]) @ lorentz([0.9, 0, 0])
w_mat = -Lc[0, 1] / Lc[0, 0]
print(f"   0,9c somado a 0,9c: formula {w_form:.6f}c | composicao de duas matrizes {w_mat:.6f}c")

# =====================================================================================
print("\n" + "=" * 78)
print("C2a) ORDEM DOS EVENTOS VISTA POR OBSERVADORES DIFERENTES")
rng = np.random.default_rng(1)
NPAR = 4000
dt = rng.uniform(-1, 1, NPAR)
nd = rng.normal(size=(NPAR, 3)); nd /= np.linalg.norm(nd, axis=1)[:, None]
dr = rng.uniform(0, 2, NPAR)
dx = nd * dr[:, None]
# pares exatamente "tipo luz"
NLUZ = 200
nl = rng.normal(size=(NLUZ, 3)); nl /= np.linalg.norm(nl, axis=1)[:, None]
rl = rng.uniform(0.1, 1.5, NLUZ)
dt = np.concatenate([dt, rl * rng.choice([-1, 1], NLUZ)])
dx = np.concatenate([dx, nl * rl[:, None]])
s2 = dt**2 - np.sum(dx**2, axis=1)
r = np.linalg.norm(dx, axis=1)
tipo = np.where(np.abs(dt) == r, "luz", np.where(s2 > 0, "tempo", "espaco"))
for k in range(NPAR, NPAR + NLUZ):
    tipo[k] = "luz"
# observadores sorteados (direcao qualquer, velocidade de 0 a 0,999999) + varredura nos dois sentidos de dx
NOBS = 200
no = rng.normal(size=(NOBS, 3)); no /= np.linalg.norm(no, axis=1)[:, None]
vo = 1 - 10 ** rng.uniform(-6, 0, NOBS)
OBS = [lorentz(n * v) for n, v in zip(no, vo)]
VARR = 1 - np.logspace(0, -6, 121)          # 0 ... 0,999999
inverte = np.zeros(len(dt), bool)
max_desvio_s2 = 0.0
for i in range(len(dt)):
    ev = np.concatenate([[dt[i]], dx[i]])
    n_i = dx[i] / r[i]
    mats = OBS + [lorentz(s * n_i * v) for v in VARR for s in (1, -1)]
    linha = np.array([M @ ev for M in mats])
    s2l = linha[:, 0] ** 2 - np.sum(linha[:, 1:] ** 2, axis=1)
    escala = max(dt[i] ** 2 + r[i] ** 2, 1e-12)
    max_desvio_s2 = max(max_desvio_s2, np.max(np.abs(s2l - s2[i])) / escala)
    inverte[i] = np.any(np.sign(linha[:, 0]) == -np.sign(dt[i]))
# caminho 2: criterio fechado. Invertivel se |dx| > |dt|; velocidade critica |dt|/|dx|
critica = np.abs(dt) / r
pode = (tipo == "espaco") & (critica < VARR[-1])
for tp in ("tempo", "luz", "espaco"):
    m = tipo == tp
    print(f"   pares tipo {tp:6s}: {m.sum():5d} | algum observador inverte a ordem: {inverte[m].sum():5d}")
print(f"   concordancia com o criterio fechado (inverte se e so se |dx| > c|dt|): "
      f"{np.sum(inverte == pode)} de {len(dt)} pares; tipo espaco com velocidade critica acima de 0,999999: "
      f"{np.sum((tipo == 'espaco') & (critica >= VARR[-1]))}")
print(f"   maior desvio relativo do intervalo entre observadores: {max_desvio_s2:.1e}")

print("\nC2b) SINAL MAIS RAPIDO QUE A LUZ, RESPONDIDO POR UM FOGUETE (paradoxo de Tolman)")
U_SIN, V_FOG, T_SAI = 4.0, 0.8, 1.0   # sinal a 4c no referencial de quem emite; foguete a 0,8c; saida em t = 1
# eventos no referencial da Terra: foguete passa pela Terra em t = 0
tR = U_SIN * T_SAI / (U_SIN - V_FOG); xR = V_FOG * tR          # o foguete recebe
# caminho 1: resposta calculada no referencial do foguete e trazida de volta
Lf = lorentz([V_FOG, 0, 0])
tRf = (Lf @ np.array([tR, xR, 0, 0]))[0]                         # no foguete, a recepcao esta em x' = 0
t_cheg_f = U_SIN * tRf / (U_SIN - V_FOG)                          # resposta x' = -u (t' - tRf) encontra a Terra x' = -v t'
ev_cheg = np.linalg.inv(Lf) @ np.array([t_cheg_f, -V_FOG * t_cheg_f, 0, 0])
# caminho 2: tudo no referencial da Terra, com a soma relativistica de velocidades
w_resp = (V_FOG - U_SIN) / (1 - U_SIN * V_FOG)
t_cheg_t = tR - xR / w_resp
print(f"   saida da Terra em t = {T_SAI}; o foguete recebe em t = {tR:.4f}, x = {xR:.4f}")
print(f"   a resposta chega a Terra em t = {ev_cheg[0]:.12f} (via foguete) | {t_cheg_t:.12f} (soma de velocidades);"
      f" posicao {ev_cheg[1]:.1e}")
print(f"   no referencial da Terra, a resposta tem 'velocidade' {w_resp:+.4f}c e anda para tras no tempo")
# condicao de chegada antes da saida: numerica x fechada (v > 2u / (1 + u^2))
us = np.linspace(1.05, 10, 60); vs = np.linspace(0.01, 0.99, 99)
dis = 0
for u in us:
    for v in vs:
        tr_ = u * T_SAI / (u - v)
        tch = tr_ - v * tr_ / ((v - u) / (1 - u * v))
        dis += (tch < T_SAI) != (v > 2 * u / (1 + u * u))
print(f"   condicao 'chega antes de sair': conta direta x forma fechada v > 2u/(1+u^2): {dis} discordancias em {len(us) * len(vs)}")

# =====================================================================================
print("\n" + "=" * 78)
print("C3a) GEMEOS (Wortel, Malin e Semon 2007, apendice II): v = 0,6c, D = 3 anos-luz")
VG, DG = 0.6, 3.0
TG = DG / VG
gG = gama(VG)
X_viaj = lambda t: np.where(t <= TG, VG * t, 2 * DG - VG * t)
vel_viaj = lambda t: np.where(t <= TG, VG, -VG)
tau_viaj = lambda t: tempo_proprio(vel_viaj, 0.0, t, n=200001)
idade_T, idade_V = 2 * TG, tau_viaj(2 * TG)
print(f"   caminho 1 (integral do tempo proprio): Terra {idade_T:.6f} anos | viajante {idade_V:.6f} anos"
      f" (formula 2D/(gama v) = {2 * DG / (gG * VG):.6f})")
# virada suave: velocidade varia linearmente de +v a -v em [T - delta, T + delta]
for delta in (0.25, 0.5, 1.0):
    vs_ = lambda t, d=delta: np.clip(VG * (TG - t) / d, -VG, VG)
    print(f"   virada suave de {2 * delta:.1f} ano(s) (tempo da Terra): viajante {tempo_proprio(vs_, 0, 2 * TG, n=400001):.4f} anos")
# caminho 2: sinais anuais tracados como raios de luz
rec_viaj = []        # (k, tempo proprio do viajante na recepcao)
for k in range(1, int(round(idade_T)) + 1):
    tk = float(k)
    t_rec = bissecao(lambda t: (t - tk) - float(X_viaj(t)), tk, 2 * TG)
    rec_viaj.append((k, tau_viaj(t_rec)))
rec_terra = []       # (j, tempo da Terra na recepcao)
tg = np.linspace(0, 2 * TG, 200001)
tau_g = np.concatenate([[0], np.cumsum(np.sqrt(1 - vel_viaj(tg[1:]) ** 2) * np.diff(tg))])
for j in range(1, int(round(idade_V)) + 1):
    te = float(np.interp(j, tau_g, tg))
    rec_terra.append((j, te + float(X_viaj(te))))
print(f"   caminho 2 (raios de luz): o viajante recebe {len(rec_viaj)} sinais da Terra, em idades "
      + ", ".join(f"{t:.3f}" for _, t in rec_viaj))
print(f"                             a Terra recebe {len(rec_terra)} sinais do viajante, em t = "
      + ", ".join(f"{t:.3f}" for _, t in rec_terra))
kD = np.sqrt((1 - VG) / (1 + VG))
print(f"   caminho 3 (Doppler, Einstein 1905, secao 7): fator {kD:.4f} na ida e {1 / kD:.4f} na volta;"
      f" viajante recebe {kD * TG / gG + (TG / gG) / kD:.4f} sinais; Terra recebe {kD * (TG + DG) + (2 * TG - TG - DG) / kD:.4f}")
# o salto da leitura do relogio da Terra na virada
t_antes_L = TG - VG * DG        # plano de simultaneidade do referencial de ida, pelo evento da virada
t_depois_L = TG + VG * DG
def leitura_radar(b):
    X = lambda t: DG + b * (t - TG)
    rel = lambda t: TG / gG + np.sign(t - TG) * tempo_proprio(lambda s: b * np.ones_like(s), 0.0, abs(t - TG))
    alvo = TG / gG
    return bissecao(lambda t: radar(t, 0.0, X, rel, -60.0, 60.0)[0] - alvo, -5.0, 15.0, tol=1e-13)
t_antes_R, t_depois_R = leitura_radar(+VG), leitura_radar(-VG)
print(f"   na virada (viajante com {TG / gG:.3f} anos), o relogio da Terra 'agora' le: antes {t_antes_L:.6f} (Lorentz) |"
      f" {t_antes_R:.6f} (radar); depois {t_depois_L:.6f} (Lorentz) | {t_depois_R:.6f} (radar);"
      f" salto {t_depois_L - t_antes_L:.4f} | formula 2vD = 2 gama v D_T (D_T = D/gama) = {2 * VG * DG:.4f}")

print("\nC3a') GEMEOS: SIMETRIA NA IDA E VARIANTE DOS TRES RELOGIOS (acrescentado depois do commit d0a5737)")
# (i) na ida, o espacamento dos sinais recebidos, cada um no proprio relogio
ida_viaj = [t for _, t in rec_viaj if t <= TG / gG + 1e-9]
ida_terra = [t for j, t in rec_terra if j <= TG / gG + 1e-9]     # sinais que o viajante mandou na ida
print(f"   na ida: viajante recebe da Terra a cada {', '.join(f'{d:.6f}' for d in np.diff([0.0] + ida_viaj))} anos (relogio dele);"
      f" Terra recebe do viajante a cada {', '.join(f'{d:.6f}' for d in np.diff([0.0] + ida_terra))} anos (relogio dela)")
# (ii) quando cada um passa a receber o ritmo rapido: o viajante, ao virar; a Terra, quando chega a luz da virada
troca_viaj = TG / gG
troca_terra = TG + DG
lentos_viaj = sum(1 for _, t in rec_viaj if t <= troca_viaj + 1e-9)
lentos_terra = sum(1 for _, t in rec_terra if t <= troca_terra + 1e-9)
print(f"   ritmo rapido comeca: viajante na idade {troca_viaj:.6f} de {idade_V:.6f} ({troca_viaj / idade_V:.0%} da espera, "
      f"{lentos_viaj} sinais lentos + {len(rec_viaj) - lentos_viaj} rapidos);"
      f" Terra em t = {troca_terra:.6f} de {idade_T:.6f} ({troca_terra / idade_T:.0%}, "
      f"{lentos_terra} lentos + {len(rec_terra) - lentos_terra} rapidos)")
# (iii) tres relogios, todos inerciais: A passa pela Terra (t = 0, x = 0) a +v, acertado em 0; na estrela (t = TG, x = DG) cruza
# com B, que vem a -v e acerta o relogio pelo de A; B chega a Terra em t = 2 TG
ida_A = tempo_proprio(lambda s: VG * np.ones_like(s), 0.0, TG)
volta_B = tempo_proprio(lambda s: -VG * np.ones_like(s), TG, 2 * TG)
evA = lorentz([VG, 0, 0]) @ np.array([TG, DG, 0, 0])                 # cruzamento no referencial de A
evB = lorentz([-VG, 0, 0]) @ np.array([2 * TG - TG, 0 - DG, 0, 0])   # trecho de B, no referencial de B
print(f"   tres relogios, caminho 1 (integral): A le {ida_A:.9f} no cruzamento; B chega com {ida_A + volta_B:.9f}")
print(f"   tres relogios, caminho 2 (Lorentz):  A le {evA[0]:.9f} (posicao de A no proprio referencial: {evA[1]:.1e});"
      f" trecho de B dura {evB[0]:.9f} (deslocamento de B no proprio referencial: {evB[1]:.1e}); B chega com {evA[0] + evB[0]:.9f}")
print(f"   diferenca entre os caminhos: {abs((ida_A + volta_B) - (evA[0] + evB[0])):.1e}; Terra: {idade_T:.6f}")
# (iv) descricao do viajante (Einstein 1918): nos trechos retos, o relogio da Terra avanca idade_V/gama (atraso
# idade_V - idade_V/gama); na virada, avanca o salto. Einstein: o adiantamento e "gerade doppelt" o atraso.
atraso = idade_V - idade_V / gG
salto = t_depois_L - t_antes_L
print(f"   descricao do viajante: Terra avanca {idade_V / gG:.6f} nos trechos retos (atraso {atraso:.6f}) e {salto:.6f} na virada;"
      f" total {idade_V / gG + salto:.6f}")
print(f"   razao adiantamento/atraso: {salto / atraso:.12f} (numeros acima) | gama + 1 = {gG + 1:.12f} (forma fechada)")
for vp in (0.1, 0.01, 0.001):
    gp, Tp = gama(vp), DG / vp
    tau_p = 2 * Tp / gp
    print(f"      v = {vp}c: razao {2 * vp * DG / (tau_p - tau_p / gp):.9f} | gama + 1 = {gp + 1:.9f}")

print("\nC3b) MUONS NO ANEL DO CERN (Bailey et al. 1977)")
G_CERN, R_ANEL, B_CAMPO = 29.327, 7.00, 1.472
MED = {"mu+": (64.419, 0.058), "mu-": (64.368, 0.029)}     # microssegundos
t_prev = G_CERN * TAU_MU * 1e6
print(f"   previsto gama * tau = {G_CERN} x {TAU_MU * 1e6:.7f} us = {t_prev:.4f} us; sem dilatacao: {TAU_MU * 1e6:.4f} us")
for k, (val, err) in MED.items():
    print(f"   {k}: medido {val} +- {err} us | medido/previsto - 1 = {val / t_prev - 1:+.2e} | (medido - previsto)/erro = {(val - t_prev) / err:+.2f}")
w = np.array([1 / e**2 for _, e in MED.values()])
mp = np.sum(w * np.array([v for v, _ in MED.values()])) / w.sum()
print(f"   media ponderada de mu+ e mu-: {mp:.4f} +- {1 / np.sqrt(w.sum()):.4f} us (Lobo, Pfeifer e Morais 2024: 64,378 +- 0,026)")
b_cern = np.sqrt(1 - 1 / G_CERN**2)
a_lab = (b_cern * C_SI) ** 2 / R_ANEL
a_prop = G_CERN**2 * a_lab
p_gev = G_CERN * b_cern * M_MU_MEV / 1000
print(f"   velocidade {b_cern:.6f}c; aceleracao no laboratorio {a_lab:.3e} m/s^2; aceleracao propria {a_prop:.3e} m/s^2"
      f" = {a_prop / 9.80665:.2e} g")
print(f"   conferencia: momento {p_gev:.4f} GeV/c; raio da orbita com B = {B_CAMPO} T: {p_gev / (0.299792458 * B_CAMPO):.3f} m")
# caminho 2: tempo proprio de uma volta integrado por cordas; sorteio de decaimentos e ajuste exponencial
NCORDAS = 2_000_000
T_VOLTA = 2 * np.pi * R_ANEL / (b_cern * C_SI)
tc = np.linspace(0, T_VOLTA, NCORDAS + 1)
xc, yc = R_ANEL * np.cos(2 * np.pi * tc / T_VOLTA), R_ANEL * np.sin(2 * np.pi * tc / T_VOLTA)
dtc = np.diff(tc); drc = np.hypot(np.diff(xc), np.diff(yc))
tau_volta = np.sum(np.sqrt(dtc**2 - (drc / C_SI) ** 2))
fator = T_VOLTA / tau_volta
print(f"   tempo proprio de uma volta, por {NCORDAS} cordas: fator laboratorio/muon = {fator:.6f} (gama = {G_CERN})")
rngm = np.random.default_rng(7)
NMU = 2_000_000
tau_dec = rngm.exponential(TAU_MU, NMU)           # tempo proprio de cada decaimento
t_lab = tau_dec * fator * 1e6                      # us
bordas = np.arange(30, 601, 5.0)
cont, _ = np.histogram(t_lab, bordas)
centros = 0.5 * (bordas[1:] + bordas[:-1])
ok = cont > 0
A_ = np.vstack([np.ones(ok.sum()), centros[ok]]).T
Wt = np.sqrt(cont[ok])
coef, *_ = np.linalg.lstsq(A_ * Wt[:, None], np.log(cont[ok]) * Wt, rcond=None)
cov = np.linalg.inv((A_ * Wt[:, None]).T @ (A_ * Wt[:, None]))
tau_fit = -1 / coef[1]
err_fit = np.sqrt(cov[1, 1]) / coef[1] ** 2
print(f"   sorteio de {NMU} decaimentos, ajuste exponencial entre 30 e 600 us: {tau_fit:.3f} +- {err_fit:.3f} us"
      f" | gama*tau = {t_prev:.3f} us | diferenca em erros: {(tau_fit - G_CERN * TAU_MU * 1e6) / err_fit:+.2f}")

print("\nC3c) RELOGIOS OPTICOS A 10 m/s (Chou et al. 2010)")
v_ch = 10.0
desv = v_ch**2 / (2 * C_SI**2)
ano = 365.25 * DIA
print(f"   desvio fracionario v^2/2c^2 = {desv:.2e}; atraso de {desv * ano * 1e9:.1f} ns por ano;"
      f" 1 segundo de atraso em {1 / (desv * ano) / 1e6:.0f} milhoes de anos")

print("\nC3d) MUON ATMOSFERICO EM DUAS DESCRICOES (numeros escolhidos)")
H_ATM, B_ATM = 10_000.0, 0.998
g_atm = gama(B_ATM)
t_chao = H_ATM / (B_ATM * C_SI)
f_chao = np.exp(-t_chao / (g_atm * TAU_MU))           # chao: o relogio do muon anda devagar
h_muon = H_ATM / g_atm
f_muon = np.exp(-(h_muon / (B_ATM * C_SI)) / TAU_MU)  # muon: a distancia ate o chao encolhe
f_sem = np.exp(-t_chao / TAU_MU)
# sorteio: decaimento no referencial do muon (t' = tau, x' = 0), levado ao chao por Lorentz
NATM = 1_000_000
tau_a = rngm.exponential(TAU_MU, NATM)
La = np.linalg.inv(lorentz([-B_ATM, 0, 0]))            # muon desce (velocidade -v no eixo x, x = altura)
ev = La @ np.vstack([tau_a * C_SI, np.zeros(NATM), np.zeros(NATM), np.zeros(NATM)])   # (ct, x) em metros
altura = H_ATM + ev[1]
f_sorteio = np.mean(altura <= 0)
print(f"   gama = {g_atm:.3f}; descida de {H_ATM / 1000:.0f} km leva {t_chao * 1e6:.2f} us para o chao; para o muon, a distancia e {h_muon:.0f} m")
print(f"   fracao que chega: descricao do chao {f_chao:.6f} | descricao do muon {f_muon:.6f} | sorteio {f_sorteio:.6f}"
      f" (+- {np.sqrt(f_sorteio * (1 - f_sorteio) / NATM):.6f}) | sem relatividade {f_sem:.2e}")

# =====================================================================================
# Figuras
# =====================================================================================

# fig1: simultaneidade
fig, ax = plt.subplots(1, 2, figsize=(11.6, 5.0))
a = ax[0]
lim = 1.7
a.plot([-lim, lim], [-lim, lim], color=CINZA, lw=1, ls="--"); a.plot([-lim, lim], [lim, -lim], color=CINZA, lw=1, ls="--")
a.plot([-lim, lim], [0, 0], color=AZUL, lw=2, label="'ao mesmo tempo' para a plataforma")
a.plot([-lim, lim], [-lim * B_TREM, lim * B_TREM], color=LARANJA, lw=2, ls=(0, (5, 3)), label="'ao mesmo tempo' para o trem")
a.plot([-lim / 1.0 * B_TREM, lim * B_TREM], [-lim, lim], color=LARANJA, lw=2.4, label="trajetória do trem")
for nome, (tl, tr, t1, t2) in res_c1a.items():
    xE = claroes[nome][1]
    a.plot([X_trem(t1), xE, X_trem(t2)], [t1, 0, t2], color=LARANJA, lw=0.9, alpha=0.8)
    a.plot([xE], [0], marker="*", ms=15, color=TINTA, zorder=5)
a.text(1.0, 0.12, "clarão\nda frente", ha="center", va="bottom", fontsize=8.5)
a.text(-1.0, 0.12, "clarão\nde trás", ha="center", va="bottom", fontsize=8.5)
a.text(0.05, 1.55, "luz", color=CINZA, fontsize=8.5)
a.annotate("radar do trem: luz que sai,\nbate no clarão e volta", xy=(X_trem(res_c1a["frente (x = +1)"][3]), res_c1a["frente (x = +1)"][3]),
           xytext=(-1.62, 1.25), fontsize=8.5, color=TINTA2, arrowprops=dict(arrowstyle="-", color=TINTA2, lw=0.8))
a.set_xlim(-lim, lim); a.set_ylim(-lim, lim); a.set_aspect("equal")
a.set_xlabel("posição na plataforma (segundos-luz)"); a.set_ylabel("tempo da plataforma (s)")
a.set_title("Trem a 0,6c: o clarão da frente vem 1,5 s antes")
a.legend(loc="lower right", fontsize=8)
a = ax[1]
inc = 0.18   # inclinacao exagerada, fora de escala
a.axvline(0, color=TINTA2, lw=2); a.axvline(1, color=TINTA2, lw=2)
a.text(0.0, 1.05, "Terra", ha="center", fontsize=9); a.text(1.0, 1.05, "Andrômeda", ha="center", fontsize=9)
xs_ = np.array([0, 1])
a.plot(xs_, inc * xs_, color=AZUL, lw=2, label="'agora' de Alice (anda para Andrômeda)")
a.plot(xs_, -inc * xs_, color=LARANJA, lw=2, label="'agora' de Bob (anda para longe)")
a.plot(xs_, inc + inc * (1 - xs_), color=AZUL, lw=1.6, ls=(0, (5, 3)), label="'agora' de Carol (em A, anda para a Terra)")
for (xp, yp, s) in ((0, 0, "O"), (1, inc, "A"), (1, -inc, "B"), (0, 2 * inc, "C")):
    a.plot([xp], [yp], "o", color=TINTA, ms=6, zorder=5)
    a.text(xp + (0.04 if xp == 0 else -0.04), yp, s, ha="left" if xp == 0 else "right", va="center", fontsize=10, fontweight="bold")
a.annotate("", xy=(1.08, inc), xytext=(1.08, -inc), arrowprops=dict(arrowstyle="<->", color=TINTA2, lw=1))
a.text(1.11, 0, f"{br((tA1 - tB1) / DIA, '.1f')}\ndias", va="center", fontsize=9)
a.annotate("", xy=(-0.08, 2 * inc), xytext=(-0.08, 0), arrowprops=dict(arrowstyle="<->", color=TINTA2, lw=1))
a.text(-0.11, inc, f"{br(tC1 / DIA, '.1f')}\ndias", va="center", ha="right", fontsize=9)
a.set_xlim(-0.35, 1.35); a.set_ylim(-0.6, 1.15); a.set_xticks([]); a.set_yticks([])
a.set_xlabel("distância (fora de escala: 2 × 10¹⁹ km, cerca de 2 milhões de anos-luz)"); a.set_ylabel("tempo (fora de escala)")
a.set_title("Pedestres a 4 km/h e o 'agora' em Andrômeda")
a.legend(loc="lower left", fontsize=8)
fig.tight_layout(w_pad=3); fig.savefig(os.path.join(OUT, "fig1_simultaneidade.png")); plt.close(fig)

# fig2: cones de luz e ordem causal
fig, ax = plt.subplots(1, 3, figsize=(14.2, 4.7), gridspec_kw={"width_ratios": [1, 1.15, 1]})
a = ax[0]
xx = np.linspace(-1.6, 1.6, 50)
a.fill_between(xx, np.abs(xx), 1.6, color=AZUL, alpha=0.18, lw=0)
a.fill_between(xx, -1.6, -np.abs(xx), color=LARANJA, alpha=0.18, lw=0)
a.plot(xx, np.abs(xx), color=TINTA2, lw=1.2); a.plot(xx, -np.abs(xx), color=TINTA2, lw=1.2)
a.plot([0], [0], "o", color=TINTA, ms=7)
a.text(0, 1.05, "futuro de E\n(depois, para todos)", ha="center", fontsize=9)
a.text(0, -1.25, "passado de E\n(antes, para todos)", ha="center", fontsize=9)
for sx in (-1, 1):
    a.text(sx * 1.08, 0.02, "fora do cone:\nnem antes\nnem depois;\ndepende do\nobservador", ha="center", va="center", fontsize=8.2, color=TINTA2)
a.text(0.08, -0.12, "E", fontsize=10, fontweight="bold")
a.set_xlim(-1.6, 1.6); a.set_ylim(-1.6, 1.6); a.set_aspect("equal"); a.set_xticks([]); a.set_yticks([])
a.set_xlabel("espaço"); a.set_ylabel("tempo"); a.set_title("O cone de luz de um evento E")
a = ax[1]
bb = np.linspace(-0.98, 0.98, 400)
for (d_t, d_x, cor, rot) in ((1.0, 0.5, AZUL, "par tipo tempo (cabe um sinal mais lento que a luz)"),
                             (1.0, 1.0, CINZA, "par tipo luz (só a luz liga os dois)"),
                             (0.5, 1.0, LARANJA, "par tipo espaço (nem a luz chega a tempo)")):
    a.plot(bb, gama(bb) * (d_t - bb * d_x), color=cor, label=rot)
a.axhline(0, color=TINTA2, lw=0.8)
a.annotate("aqui a ordem se inverte", xy=(0.5, 0), xytext=(0.12, -1.6), fontsize=8.5, color=TINTA2,
           arrowprops=dict(arrowstyle="-", color=TINTA2, lw=0.8))
a.set_ylim(-3, 4); a.set_xlabel("velocidade do observador (fração de c)")
a.set_ylabel("tempo entre os dois eventos, para ele")
a.set_title("O mesmo par visto por observadores diferentes"); a.legend(loc="lower left", fontsize=8)
a = ax[2]
a.axvline(0, color=AZUL, lw=2.4)
tt_ = np.linspace(0, 1.8, 10)
a.plot(V_FOG * tt_, tt_, color=LARANJA, lw=2.4)
a.plot([0, xR], [T_SAI, tR], color=TINTA, lw=1.6)
a.plot([xR, 0], [tR, t_cheg_t], color=TINTA, lw=1.6, ls=(0, (5, 3)))
a.plot([0, 1.4], [0, 1.4], color=CINZA, lw=1, ls="--")
a.plot([0], [T_SAI], "o", color=AZUL, ms=7); a.plot([xR], [tR], "o", color=LARANJA, ms=7); a.plot([0], [t_cheg_t], "o", color=TINTA, ms=7)
a.text(0.04, T_SAI + 0.13, "Terra envia (t = 1)", fontsize=8.5, va="bottom")
a.text(xR + 0.04, tR, "foguete recebe\ne responde", fontsize=8.5, va="center")
a.text(0.04, t_cheg_t - 0.05, f"resposta chega (t = {br(t_cheg_t, '.2f')})", fontsize=8.5, va="top")
a.text(0.02, 1.72, "Terra", color=AZUL, fontsize=9); a.text(1.25, 1.62, "foguete\n(0,8c)", color=LARANJA, fontsize=9)
a.text(1.05, 0.88, "luz", color=CINZA, fontsize=8.5)
a.set_xlim(-0.1, 1.6); a.set_ylim(0, 1.9); a.set_xlabel("distância da Terra"); a.set_ylabel("tempo da Terra")
a.set_title("Sinal a 4c: resposta antes da pergunta")
fig.tight_layout(w_pad=2.5); fig.savefig(os.path.join(OUT, "fig2_ordem_causal.png")); plt.close(fig)

# fig3: gemeos
fig, ax = plt.subplots(1, 2, figsize=(11.6, 5.2), gridspec_kw={"width_ratios": [1, 1.1]})
a = ax[0]
tl = np.linspace(0, 2 * TG, 300)
a.plot(np.zeros_like(tl), tl, color=AZUL, lw=2.6, label="gêmeo que fica")
a.plot(X_viaj(tl), tl, color=LARANJA, lw=2.6, label="gêmeo que viaja (0,6c)")
for k, tau_r in rec_viaj:
    t_r = bissecao(lambda t: (t - k) - float(X_viaj(t)), float(k), 2 * TG)
    a.plot([0, float(X_viaj(t_r))], [k, t_r], color=AZUL, lw=0.7, alpha=0.7)
a.plot([0, DG], [t_antes_L, TG], color=LARANJA, lw=1.2, ls=(0, (4, 3)))
a.plot([0, DG], [t_depois_L, TG], color=LARANJA, lw=1.2, ls=(0, (4, 3)))
a.text(-0.08, t_antes_L, br(t_antes_L, ".1f"), ha="right", va="center", fontsize=9)
a.text(-0.08, t_depois_L, br(t_depois_L, ".1f"), ha="right", va="center", fontsize=9)
a.text(DG + 0.1, TG, "virada", va="center", fontsize=9)
a.text(3.1, 8.9, "'agora' do\nviajante antes\ne depois\nda virada", fontsize=8.5, color=LARANJA, va="top")
a.text(0.12, 0.35, "sinais anuais\nda Terra", fontsize=8.5, color=AZUL)
a.set_xlim(-0.5, 4.2); a.set_ylim(0, 10.3); a.set_xlabel("distância (anos-luz)"); a.set_ylabel("tempo da Terra (anos)")
a.set_title("Ida e volta a uma estrela a 3 anos-luz"); a.legend(loc="upper right", fontsize=8.5)
a = ax[1]
tv = np.array([0] + [t for _, t in rec_viaj]); a.step(tv, np.arange(len(tv)), where="post", color=AZUL, lw=2,
                                                       label=f"sinais da Terra recebidos pelo viajante: {len(rec_viaj)}")
tt2 = np.array([0] + [t for _, t in rec_terra]); a.step(tt2, np.arange(len(tt2)), where="post", color=LARANJA, lw=2,
                                                         label=f"sinais do viajante recebidos na Terra: {len(rec_terra)}")
a.axvline(idade_V, color=LARANJA, lw=0.8, ls=":"); a.axvline(idade_T, color=AZUL, lw=0.8, ls=":")
a.text(idade_V - 0.1, 0.4, "viajante\nchega com 8", ha="right", fontsize=8.5, color=LARANJA)
a.text(idade_T - 0.1, 0.4, "Terra:\n10", ha="right", fontsize=8.5, color=AZUL)
a.set_xlim(0, 10.5); a.set_ylim(0, 10.8); a.set_xlabel("idade de quem recebe (anos do próprio relógio)")
a.set_ylabel("sinais recebidos (um por ano de quem envia)"); a.set_title("Cada um conta os 'aniversários' do outro")
a.legend(loc="upper left", fontsize=8.5)
fig.tight_layout(w_pad=3); fig.savefig(os.path.join(OUT, "fig3_gemeos.png")); plt.close(fig)

# fig4: muons
fig, ax = plt.subplots(1, 3, figsize=(14.2, 4.6), gridspec_kw={"width_ratios": [0.9, 1.15, 0.95]})
a = ax[0]
a.axhspan(t_prev * (1 - 2e-3), t_prev * (1 + 2e-3), color=GRADE, lw=0)
a.axhline(t_prev, color=AZUL, lw=2, label=f"previsto pela relatividade: {br(t_prev, '.2f')} µs")
for i, (k, (val, err)) in enumerate(MED.items()):
    a.errorbar([i], [val], yerr=[err], fmt="o", color=LARANJA, ms=7, capsize=5, lw=1.6)
    a.text(i + 0.12, val, f"{br(val, '.3f')} ± {br(err, '.3f')}", va="center", fontsize=8.5)
a.set_xticks([0, 1], ["múons\npositivos", "múons\nnegativos"]); a.set_xlim(-0.5, 1.9)
a.set_ylim(64.15, 64.75); a.set_ylabel("tempo de vida no laboratório (µs)"); a.grid(axis="x", visible=False)
a.set_title("CERN, 1977: medido x previsto")
a.legend(loc="upper left", fontsize=8)
a.text(-0.45, 64.18, "faixa cinza: ±0,2%.  Sem a dilatação do tempo,\no valor seria 2,20 µs, muito abaixo do gráfico.", fontsize=7.8, color=TINTA2)
a = ax[1]
dens = cont / (NMU * 5.0)
a.semilogy(centros, dens, ls="none", marker="o", ms=2.5, color=LARANJA, label="sorteio: decaimentos por intervalo")
a.semilogy(centros, np.exp(coef[0] + coef[1] * centros) / (NMU * 5.0), color=AZUL, lw=1.6,
           label=f"ajuste: tempo de vida {br(tau_fit, '.2f')} ± {br(err_fit, '.2f')} µs")
tt3 = np.linspace(0, 60, 200)
a.semilogy(tt3, np.exp(-tt3 / (TAU_MU * 1e6)) / (TAU_MU * 1e6), color=CINZA, lw=1.4, ls="--",
           label="se o relógio do múon andasse como o do laboratório")
a.set_ylim(1e-7, 1e0); a.set_xlim(0, 600); a.set_xlabel("tempo no laboratório (µs)"); a.set_ylabel("fração que decai por µs")
a.set_title("Múons dando voltas a 0,9994c"); a.legend(loc="upper right", fontsize=8)
a = ax[2]
rot3 = ["chão:\nrelógio lento", "múon:\ndistância\nmenor", "sorteio\n(Lorentz)", "sem\nrelatividade"]
val3 = [f_chao, f_muon, f_sorteio, f_sem]
cor3 = [AZUL, AZUL, LARANJA, CINZA]
a.bar(range(4), val3, color=cor3, width=0.6)
a.set_yscale("log"); a.set_ylim(1e-8, 3)
for i, v in enumerate(val3):
    a.text(i, v * 1.4, br(v, ".3f") if v > 1e-3 else br(v, ".1e"), ha="center", fontsize=8.5)
a.set_xticks(range(4), rot3); a.grid(axis="x", visible=False)
a.set_ylabel("fração que chega ao chão (escala log)")
a.set_title("Múon que desce 10 km a 0,998c")
fig.tight_layout(w_pad=2.5); fig.savefig(os.path.join(OUT, "fig4_muons.png")); plt.close(fig)
print("\nFiguras gravadas em", OUT)
