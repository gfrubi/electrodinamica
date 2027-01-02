import numpy as np
import matplotlib.pyplot as plt

# Estilo de los apuntes: fondo blanco, tipografía Computer Modern y paleta de electrodinamica.tex
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 10, 'axes.edgecolor': '#5B6470',
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'xtick.color': '#5B6470', 'ytick.color': '#5B6470',
                     'xtick.labelcolor': 'black', 'ytick.labelcolor': 'black',
                     'grid.color': '#D5D9DE', 'grid.linewidth': 0.6, 'legend.frameon': False})
azul, teal, ambar = '#1F4E79', '#0F766E', '#B45309'

theta = np.linspace(0, 2*np.pi, 400)
r1 = 0.5*(1+np.cos(theta)**2)


def r2(x):
    return r1/(1+x*(1-np.cos(theta)))**2


def r3(x):
    return 0.5*(1+np.cos(theta)**2+(x**2*(1-np.cos(theta))**2)/(1+x*(1-np.cos(theta))))/(1+x*(1-np.cos(theta)))**2


# Figura polar, con círculos sin rotular
fig = plt.figure(figsize=(3.6, 3.6))
ax = fig.add_subplot(projection='polar')
ax.set_xticks([j*np.pi/4 for j in range(8)], [r'$%d^\circ$' % (45*j) for j in range(8)])
ax.tick_params(axis='y', labelleft=False)
ax.plot(theta, r1, color=ambar, lw=1.5, label='Thomson')
ax.plot(theta, r2(0.2), color=azul, lw=1.3, ls='--', label='Thomson+Compton, $x=0.2$')
ax.plot(theta, r2(0.5), color=azul, lw=1.3, label='Thomson+Compton, $x=0.5$')
ax.plot(theta, r3(0.2), color=teal, lw=1.3, ls='--', label='Klein-Nishina, $x=0.2$')
ax.plot(theta, r3(0.5), color=teal, lw=1.3, label='Klein-Nishina, $x=0.5$')
ax.set_rmax(1.02)
ax.text(0.1, 1.22, r'$\theta$', fontsize=16)
ax.set_yticks([0.2, 0.4, 0.6, 0.8, 1])
ax.legend(fontsize=9, loc='center left', bbox_to_anchor=(1.15, 0.5))
fig.savefig("../fig/fig-Thomson-02.pdf", bbox_inches='tight')
