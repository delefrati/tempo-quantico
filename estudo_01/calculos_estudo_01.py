"""Estudo 01 - calculos de apoio (unidades arbitrarias, hbar = m = 1).

A) Fenda dupla no tempo: duas janelas de tempo -> franjas na energia/frequencia.
B) Tempo de chegada de uma particula livre a um detector.
Cada calculo e feito por dois caminhos independentes e comparado.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------- A) fenda dupla no tempo ----------------
tau, T = 1.0, 10.0                      # largura de cada janela, separacao entre elas
t = np.linspace(-200, 200, 2**16, endpoint=False)
dt = t[1] - t[0]
g = lambda t0: np.exp(-(t - t0) ** 2 / (2 * tau ** 2))
w = 2 * np.pi * np.fft.fftshift(np.fft.fftfreq(t.size, dt))
ft = lambda a: np.abs(np.fft.fftshift(np.fft.fft(np.fft.ifftshift(a))) * dt) ** 2

uma = ft(g(0.0))
duas = ft(g(-T / 2) + g(T / 2))                     # as duas janelas "ao mesmo tempo" (coerente)
sabida = ft(g(-T / 2)) + ft(g(T / 2))               # sabe-se por qual janela passou
# conferência com a formula conhecida: 2*pi*tau^2*exp(-w^2 tau^2)*4cos^2(wT/2)
formula = 2 * np.pi * tau ** 2 * np.exp(-w ** 2 * tau ** 2) * 4 * np.cos(w * T / 2) ** 2
erroA = np.max(np.abs(duas - formula)) / formula.max()
m = np.abs(w) < 4
# mede-se pela distancia entre os pontos escuros (minimos), que a envoltoria nao desloca
picos = w[m][1:-1][(duas[m][1:-1] < duas[m][:-2]) & (duas[m][1:-1] < duas[m][2:])]
esp = np.mean(np.diff(picos))
print(f"A) erro relativo numerico x formula: {erroA:.1e}")
print(f"A) espacamento das franjas: {esp:.4f}  (previsto 2*pi/T = {2*np.pi/T:.4f})")
print(f"A) sem informacao de caminho: minimo/maximo = {duas[m].min()/duas[m].max():.1e}; com informacao: curva = soma das duas janelas")

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].plot(t, g(-T / 2) + g(T / 2), color="#1f5fa8")
ax[0].set_xlim(-15, 15); ax[0].set_xlabel("tempo"); ax[0].set_ylabel("abertura da janela")
ax[0].set_title("Duas janelas no tempo")
ax[1].plot(w[m], duas[m], color="#1f5fa8", label="duas janelas, sem saber qual")
ax[1].plot(w[m], sabida[m], color="#c0392b", ls="--", label="duas janelas, sabendo qual")
ax[1].plot(w[m], uma[m], color="#555555", ls=":", label="uma janela só")
ax[1].set_xlabel("energia (frequência)"); ax[1].set_ylabel("probabilidade (escala arbitrária)")
ax[1].set_title("O que se mede na energia"); ax[1].legend(frameon=False, fontsize=9)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig1_fenda_dupla_no_tempo.png"), dpi=140); plt.close(fig)

# ---------------- B) tempo de chegada ----------------
v, L = 5.0, 100.0                       # velocidade media e distancia ate o detector
ts = np.linspace(0.01, 400, 20000)

def fluxo_formula(sig):
    """Fluxo em x=L pela solucao exata do pacote gaussiano livre."""
    dx = 1e-4
    def psi(x, tt):
        z = 1 + 1j * tt / (2 * sig ** 2)
        return (2 * np.pi * sig ** 2) ** -0.25 * z ** -0.5 * np.exp(
            -(x - v * tt) ** 2 / (4 * sig ** 2 * z) + 1j * v * x - 1j * v ** 2 * tt / 2)
    p = psi(L, ts); d = (psi(L + dx, ts) - psi(L - dx, ts)) / (2 * dx)
    return np.imag(np.conj(p) * d)

def fluxo_numerico(sig, tt_list):
    """Mesmo fluxo, evoluindo o pacote numericamente (FFT), sem usar a formula."""
    x = np.linspace(-1024, 1024, 2**16, endpoint=False); dx = x[1] - x[0]  # x = L cai exatamente na grade; dx = x[1] - x[0]
    k = 2 * np.pi * np.fft.fftfreq(x.size, dx)
    p0 = (2 * np.pi * sig ** 2) ** -0.25 * np.exp(-x ** 2 / (4 * sig ** 2) + 1j * v * x)
    pk = np.fft.fft(p0); out = []
    for tt in tt_list:
        p = np.fft.ifft(pk * np.exp(-1j * k ** 2 * tt / 2))
        d = np.fft.ifft(1j * k * pk * np.exp(-1j * k ** 2 * tt / 2))
        i = np.argmin(np.abs(x - L)); out.append(np.imag(np.conj(p[i]) * d[i]))
    return np.array(out)

fig, ax = plt.subplots(figsize=(7.5, 4.2))
cores = {0.3: "#c0392b", 2.2: "#1f5fa8", 12.0: "#2e8b57"}
nomes = {0.3: "nuvem inicial muito estreita", 2.2: "nuvem inicial média", 12.0: "nuvem inicial larga"}
sig_otimo = np.sqrt(L / (2 * v))      # largura que minimiza a estimativa semiclassica
print("B) sigma | soma das probabilidades | chegada media | espalhamento | diferenca entre os 2 metodos | faixa 80% | estimativa semiclassica")
for sig in (0.3, 2.2, sig_otimo, 12.0):
    J = fluxo_formula(sig)
    dts = ts[1] - ts[0]; norm = J.sum() * dts
    med = (ts * J).sum() * dts / norm
    esp_t = np.sqrt(((ts - med) ** 2 * J).sum() * dts / norm)
    sel = slice(0, 3000, 150); amostra = ts[sel]
    dif = np.max(np.abs(fluxo_numerico(sig, amostra) - J[sel])) / J.max()
    acum = np.cumsum(J) * dts / norm
    t10, t90 = ts[np.searchsorted(acum, 0.10)], ts[np.searchsorted(acum, 0.90)]
    est = np.sqrt((sig / v) ** 2 + (L / (2 * sig * v ** 2)) ** 2)   # sqrt[(sigma/v)^2 + (L sigma_v / v^2)^2]
    print(f"   {sig:5.2f} | {norm:.4f} | {med:6.2f} | {esp_t:5.2f} | {dif:.1e} | {t10:.1f} a {t90:.1f} | {est:5.2f}")
    if sig not in cores:
        continue
    ax.plot(ts, J, color=cores[sig], label=f"{nomes[sig]}: 80% das chegadas entre {t10:.0f} e {t90:.0f}")
ax.axvline(L / v, color="#888888", ls=":", lw=1)
ax.set_ylim(-0.01, 0.46)
ax.annotate("uma bolinha comum\nchegaria aqui", xy=(L / v, 0.43), xytext=(8.5, 0.40), fontsize=9, color="#555555",
            arrowprops=dict(arrowstyle="->", color="#888888"))
ax.set_xlim(5, 45); ax.set_xlabel("instante da chegada ao detector"); ax.set_ylabel("probabilidade de chegar nesse instante")
ax.set_title("Quando a partícula chega?"); ax.legend(frameon=False, fontsize=9, loc="center right")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig2_tempo_de_chegada.png"), dpi=140); plt.close(fig)
