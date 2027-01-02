import numpy as np
import matplotlib.pyplot as plt

# Estilo de los apuntes: fondo blanco, tipografía Computer Modern y paleta de electrodinamica.tex
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 10, 'axes.edgecolor': '#5B6470',
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'xtick.color': '#5B6470', 'ytick.color': '#5B6470',
                     'xtick.labelcolor': 'black', 'ytick.labelcolor': 'black',
                     'grid.color': '#D5D9DE', 'grid.linewidth': 0.6, 'legend.frameon': False})
azul, ambar = '#1F4E79', '#B45309'

theta = np.linspace(0, 2*np.pi, 400)
# Figura polar, con círculos sin rotular
fig = plt.figure(figsize=(3.6, 3.6))
ax = fig.add_subplot(projection='polar')
ax.set_xticks([j*np.pi/4 for j in range(8)], [r'$%d^\circ$' % (45*j) for j in range(8)])
ax.tick_params(axis='y', labelleft=False)
ax.plot(theta, np.sin(theta)**2, color=azul, lw=1.5)
ax.set_rmax(1)
# Vector aceleración, en theta=0
largo = 0.9
ax.annotate('', xy=(0, largo), xytext=(0, 0),
            arrowprops=dict(arrowstyle='-|>,head_width=0.25,head_length=0.6', color=ambar,
                            lw=2, shrinkA=0, shrinkB=0))
ax.annotate(r'$\vec{a}$', xy=(0, 0.85*largo), xytext=(0, 5), textcoords='offset points',
            color=ambar, fontsize=14, ha='center')
fig.savefig("../fig/fig-Larmor-02.pdf", bbox_inches='tight')
