import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate
from scipy.special import jv

# Estilo de los apuntes: fondo blanco, tipografía Computer Modern y paleta de electrodinamica.tex
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 10, 'axes.edgecolor': '#5B6470',
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'xtick.color': '#5B6470', 'ytick.color': '#5B6470',
                     'xtick.labelcolor': 'black', 'ytick.labelcolor': 'black',
                     'grid.color': '#D5D9DE', 'grid.linewidth': 0.6, 'legend.frameon': False})
azul, ambar = '#1F4E79', '#B45309'

m = np.arange(1, 6)


def P(m, b):
    # integral para cada m, usando el método de cuadraturas
    f = lambda theta: (b**2)*m**2*(np.tan(theta)**2)*jv(m, b*m*np.cos(theta))**2*np.sin(theta)
    return integrate.quad(f, 0, np.pi)[0]


for escala, nombre in (('linear', ''), ('log', '-logy')):
    fig, ax = plt.subplots(figsize=(4, 3))
    for b, c, marca in ((0.5, ambar, 'o'), (0.1, azul, 's')):
        y = np.array([P(j, b) for j in m])
        # normaliza la integral, dividiendo por la suma sobre todos los m's
        ax.plot(m, y/np.sum(y), marca, color=c, markersize=4.5, label=r'$\beta=%s$' % b, clip_on=False)
    ax.set_xlim(0.8, 5.2)
    ax.set_xticks(m)
    ax.set_yscale(escala)
    if escala == 'linear':
        ax.set_ylim(0, 1.2)
    ax.grid(True)
    ax.set_axisbelow(True)
    ax.legend()
    ax.set_xlabel('$m$')
    ax.set_ylabel(r'$\langle P_m\rangle/\langle P\rangle$')
    fig.savefig("../fig/fig-mas-potencia-total-comparacion%s.pdf" % nombre, bbox_inches='tight')
