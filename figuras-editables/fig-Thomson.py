import numpy as np
import matplotlib.pyplot as plt

# Estilo de los apuntes: fondo blanco, tipografía Computer Modern y paleta de electrodinamica.tex
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 10, 'axes.edgecolor': '#5B6470',
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'xtick.color': '#5B6470', 'ytick.color': '#5B6470',
                     'xtick.labelcolor': 'black', 'ytick.labelcolor': 'black',
                     'grid.color': '#D5D9DE', 'grid.linewidth': 0.6, 'legend.frameon': False})
azul = '#1F4E79'

theta = np.linspace(0, 2*np.pi, 400)
# Figura polar, con círculos sin rotular
fig = plt.figure(figsize=(3.6, 3.6))
ax = fig.add_subplot(projection='polar')
ax.set_xticks([j*np.pi/4 for j in range(8)], [r'$%d^\circ$' % (45*j) for j in range(8)])
ax.tick_params(axis='y', labelleft=False)
ax.plot(theta, 0.5*(1+np.cos(theta)**2), color=azul, lw=1.5)
ax.set_rmax(1.02)
ax.text(0.1, 1.22, r'$\theta$', fontsize=16)
ax.set_yticks([0.2, 0.4, 0.6, 0.8, 1])
fig.savefig("../fig/fig-Thomson.pdf", bbox_inches='tight')
