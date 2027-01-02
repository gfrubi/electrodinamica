import numpy as np
import matplotlib.pyplot as plt

# Estilo de los apuntes: fondo blanco, tipografía Computer Modern y paleta de electrodinamica.tex
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 10, 'axes.edgecolor': '#5B6470',
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'xtick.color': '#5B6470', 'ytick.color': '#5B6470',
                     'xtick.labelcolor': 'black', 'ytick.labelcolor': 'black',
                     'grid.color': '#D5D9DE', 'grid.linewidth': 0.6, 'legend.frameon': False})
azul, teal, ambar, gris = '#1F4E79', '#0F766E', '#B45309', '#5B6470'

theta = np.linspace(0, 2*np.pi, 600)
# Figura polar, con círculos sin rotular
fig = plt.figure(figsize=(3.6, 3.6))
ax = fig.add_subplot(projection='polar')
ax.set_xticks([j*np.pi/4 for j in range(8)], [r'$%d^\circ$' % (45*j) for j in range(8)])
ax.tick_params(axis='y', labelleft=False)
for b, c in zip([0, 0.3, 0.5, 0.6], [gris, teal, azul, ambar]):
    ax.plot(theta, np.sin(theta)**2/(1-b*np.cos(theta))**5, color=c, lw=1.5, label=r'$\beta=%s$' % b)
ax.set_rmax(10)
# Vector aceleración, en theta=0
largo = 8.5
ax.annotate('', xy=(0, largo), xytext=(0, 0),
            arrowprops=dict(arrowstyle='-|>,head_width=0.25,head_length=0.6', color=ambar,
                            lw=2, shrinkA=0, shrinkB=0))
ax.annotate(r'$\vec{a}$', xy=(0, 0.85*largo), xytext=(0, 5), textcoords='offset points',
            color=ambar, fontsize=14, ha='center')
ax.legend(loc='center left', bbox_to_anchor=(0.02, 0.5))
fig.savefig("../fig/fig-carga-relativista.pdf", bbox_inches='tight')
