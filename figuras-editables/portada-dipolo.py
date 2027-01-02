# Fondo de la portada de los apuntes: líneas de campo eléctrico de un dipolo de Hertz
# oscilante (vertical), en un instante dado. Las líneas son curvas de nivel de
#   psi = sen^2(theta) [ cos(kr-wt)/(kr) + sen(kr-wt) ].
# Dorado: psi > 0; turquesa: psi < 0.
# El título y los demás textos de la portada están en ../electrodinamica.tex.
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb

noche, azul, claro, oro = [np.array(to_rgb(c)) for c in ('#0E2238', '#1F4E79', '#5CC8BE', '#F2A541')]
W, H = 21.59, 27.94   # página tamaño carta (cm)
x0, y0 = 14.1, 10.4   # posición del dipolo
k = 2*np.pi/5.2       # longitud de onda de 5.2 cm
fase = 0.9            # wt
R = 11.               # alcance del desvanecimiento

def campo(nx, ny):
    x, y = np.meshgrid(np.linspace(0, W, nx), np.linspace(0, H, ny))
    r = np.hypot(x-x0, y-y0) + 1e-6
    psi = ((x-x0)/r)**2*(np.cos(k*r-fase)/(k*r) + np.sin(k*r-fase))
    return x, y, r, psi

fig = plt.figure(figsize=(W/2.54, H/2.54))
ax = fig.add_axes([0, 0, 1, 1])
ax.axis('off')

# Fondo: degradado vertical y color según el signo y la magnitud de psi
x, y, r, psi = campo(900, 1165)
s = (y/H)[..., None]
fondo = s*noche + (1-s)*0.55*noche
peso = (np.exp(-(r/R)**4)*np.clip(np.abs(psi), 0, 1)**0.8)[..., None]
color = np.where((psi > 0)[..., None], oro, claro)
ax.imshow(fondo*(1-0.55*peso) + 0.55*peso*(0.75*color+0.25*azul), extent=(0, W, 0, H),
          origin='lower', interpolation='bilinear')

# Líneas de campo, que se desvanecen con la distancia
x, y, r, psi = campo(1400, 1800)
niveles = np.array([0.08, 0.22, 0.4, 0.6, 0.8, 1.1, 1.6, 2.5])
for signo, c in ((1, oro), (-1, claro)):
    anillos = np.arange(0.35, R+3, 0.5)
    for r1, r2 in zip(anillos[:-1], anillos[1:]):
        alfa = 0.95*np.exp(-(r1/R)**4)
        if alfa < 0.02:
            continue
        zona = np.ma.masked_where((r < r1-0.02) | (r > r2+0.02), signo*psi)
        ax.contour(x, y, zona, levels=niveles, colors=[0.8*c+0.2], linewidths=0.9, alpha=alfa)

# Velo sobre las zonas con texto (arriba y abajo de la página)
yy = np.linspace(0, H, 1165)
velo = np.maximum(1/(1+np.exp((yy-3.6)/0.45)), 1/(1+np.exp((19.9-yy)/0.45)))
s1 = (yy/H)[:, None]
capa = np.dstack([np.hstack([s1*noche + (1-s1)*0.55*noche, 0.93*velo[:, None]])]).reshape(-1, 1, 4)
ax.imshow(capa, extent=(0, W, 0, H), origin='lower', interpolation='bilinear', zorder=5)

ax.plot([x0, x0], [y0-0.3, y0+0.3], color='white', lw=3, solid_capstyle='round')
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.set_aspect('auto')
fig.savefig('../fig/portada-dipolo.pdf', dpi=150)
