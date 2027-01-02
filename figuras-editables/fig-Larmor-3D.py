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

fig = plt.figure(figsize=(5, 5))
ax = fig.add_subplot(projection='3d', computed_zorder=False)
ax.set_axis_off()  # desactiva ejes

t = np.linspace(0, np.pi, 100)
p = np.linspace(0, 2*np.pi-np.pi/2, 100)
theta, phi = np.meshgrid(t, p)

r = (np.sin(theta))**2
x = r * np.sin(theta) * np.cos(phi)
y = r * np.sin(theta) * np.sin(phi)
z = r * np.cos(theta)

ax.plot_surface(x, y, z, rstride=4, cstride=4, color=azul, alpha=0.5, edgecolor='white', linewidth=0.3)
ax.quiver(0, 0, 0, 0, 0, 1, length=1.15, arrow_length_ratio=0.12, pivot='tail', color=ambar, linewidth=4)
ax.text(0.1, 0.08, 0.95, r'$\vec{a}$', fontsize=25, color=ambar)
ax.set(xlim=(-0.8, 0.8), ylim=(-0.8, 0.8), zlim=(-0.45, 1.15))
ax.set_aspect('equal')
ax.set_position([-0.1, -0.13, 1.2, 1.2])
fig.savefig('../fig/fig-Larmor.pdf')
