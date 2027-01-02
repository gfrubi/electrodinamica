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

theta = np.linspace(0, 2*np.pi, 400)[1:-1]
# Figura polar, con círculos sin rotular
fig = plt.figure(figsize=(3.6, 3.6))
ax = fig.add_subplot(projection='polar')
ax.set_xticks([j*np.pi/4 for j in range(8)], [r'$%d^\circ$' % (45*j) for j in range(8)])
ax.tick_params(axis='y', labelleft=False)
ax.plot(theta, (np.cos(np.pi*np.cos(theta)/2)/np.sin(theta))**2, color=azul, lw=1.5, label=r'antena $\lambda/2$')
ax.plot(theta, np.sin(theta)**2, color=ambar, lw=1.5, label=r'$\sin^2\theta$')
ax.set_rmax(1)
ax.legend(loc='center left', bbox_to_anchor=(1.12, 0.5))
fig.savefig("../fig/fig-antena-media-onda.pdf", bbox_inches='tight')
