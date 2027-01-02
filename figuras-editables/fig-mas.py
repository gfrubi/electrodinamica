import numpy as np
import matplotlib.pyplot as plt
from scipy.special import jv

# Estilo de los apuntes: fondo blanco, tipografía Computer Modern y paleta de electrodinamica.tex
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 10, 'axes.edgecolor': '#5B6470',
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'xtick.color': '#5B6470', 'ytick.color': '#5B6470',
                     'xtick.labelcolor': 'black', 'ytick.labelcolor': 'black',
                     'grid.color': '#D5D9DE', 'grid.linewidth': 0.6, 'legend.frameon': False})
azul, teal, ambar, gris, oro = '#1F4E79', '#0F766E', '#B45309', '#5B6470', '#F2A541'

b = 0.5
theta = np.linspace(0, 2*np.pi, 800)
# Figura polar, con círculos sin rotular
fig = plt.figure(figsize=(3.6, 3.6))
ax = fig.add_subplot(projection='polar')
ax.set_xticks([j*np.pi/4 for j in range(8)], [r'$%d^\circ$' % (45*j) for j in range(8)])
ax.tick_params(axis='y', labelleft=False)
for m, c in zip(range(1, 6), [azul, ambar, teal, oro, gris]):
    r = (b**2)*(m**2)*(np.tan(theta)**2)*jv(m, b*m*np.cos(theta))**2
    ax.plot(theta, r, color=c, lw=1.5, label='$m=%d$' % m)
rmax = ax.get_ylim()[1]  # valor máximo de r en el gráfico
# Vector aceleración, en theta=0
largo = 0.9*rmax
ax.annotate('', xy=(0, largo), xytext=(0, 0),
            arrowprops=dict(arrowstyle='-|>,head_width=0.25,head_length=0.6', color=ambar,
                            lw=2, shrinkA=0, shrinkB=0))
ax.annotate(r'$\vec{a}$', xy=(0, 0.85*largo), xytext=(0, 5), textcoords='offset points',
            color=ambar, fontsize=14, ha='center')
ax.legend(loc='center left', bbox_to_anchor=(1.12, 0.5))
fig.savefig("../fig/fig-mas.pdf", bbox_inches='tight')
