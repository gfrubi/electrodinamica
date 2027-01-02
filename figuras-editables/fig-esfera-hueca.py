# Densidad, campo y potencial de un cascarón esférico cargado (radios a y b).
# Versión con el estilo de los apuntes de los gráficos de ../notebooks/esfera-cargada.ipynb
import numpy as np
import matplotlib.pyplot as plt

# Estilo de los apuntes: fondo blanco, tipografía Computer Modern y paleta de electrodinamica.tex
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 10, 'axes.edgecolor': '#5B6470',
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'xtick.color': '#5B6470', 'ytick.color': '#5B6470',
                     'xtick.labelcolor': 'black', 'ytick.labelcolor': 'black',
                     'grid.color': '#D5D9DE', 'grid.linewidth': 0.6, 'legend.frameon': False})
azul, gris = '#1F4E79', '#5B6470'

a, b, rmax = 1, 2, 5
r = np.linspace(1e-10, rmax, 1000)
d = b**3-a**3
rhoi = 3/(4*np.pi)/d
phi0 = 3*(b**2-a**2)/(2*d)

rho = rhoi*(r >= a)*(r <= b)
E = np.where(r < a, 0, np.where(r <= b, (r**3-a**3)/(r**2*d), 1/r**2))
phi = np.where(r < a, phi0, np.where(r <= b, 3*b**2/(2*d)-(2*a**3+r**3)/(2*r*d), 1/r))

for nombre, y, ymax, etiqueta, valor in (
        ('densidad', rho, rhoi, r'$\rho(r)$', r'$\frac{Q}{4\pi}\frac{3}{(b^3-a^3)}$'),
        ('campo', E, 1/b**2, r'$E(r)$', r'$\frac{Q}{4\pi\varepsilon_0 b^2}$'),
        ('potencial', phi, phi0, r'$\phi(r)$', r'$\frac{Q}{4\pi\varepsilon_0}\frac{3(b^2-a^2)}{2(b^3-a^3)}$')):
    fig, ax = plt.subplots(figsize=(4.6, 3.1))
    for x in (a, b):
        ax.axvline(x, color=gris, lw=0.6, ls=':')
    ax.axhline(ymax, color=gris, lw=0.6, ls=':')
    ax.plot(r, y, color=azul, lw=1.5, clip_on=False)
    ax.set_xlim(0, rmax)
    ax.set_ylim(0, 1.2*ymax)
    ax.set_xticks([0, a, b], ['$0$', '$a$', '$b$'], fontsize=12)
    ax.set_yticks([0, ymax], ['$0$', valor], fontsize=13)
    ax.set_xlabel('$r$', fontsize=12)
    ax.set_ylabel(etiqueta, fontsize=12)
    fig.savefig('../fig/fig-esfera-hueca-%s.pdf' % nombre, bbox_inches='tight')
