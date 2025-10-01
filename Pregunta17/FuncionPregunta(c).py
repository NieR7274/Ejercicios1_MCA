import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return (x + 1) / (x + 2)

def finv(y):
    return (1 - 2*y) / (y - 1)

# Dominio para graficar: separar alrededor de la asíntota vertical x=-2
x1 = np.linspace(-10, -2.2, 400)
x2 = np.linspace(-1.8, 10, 400)

y1 = f(x1)
y2 = f(x2)

# Dominio para graficar la inversa (evitar y=1)
y_left = np.linspace(-10, 0.9, 400)
y_right = np.linspace(1.1, 10, 400)
x_inv_left = finv(y_left)
x_inv_right = finv(y_right)

plt.figure(figsize=(9,6))
plt.plot(x1, y1, color='blue', label=r'$f(x)=\frac{x+1}{x+2}$')
plt.plot(x2, y2, color='blue')

# Dibujar la inversa (como comprobación opcional), reflejada respecto a y=x
plt.plot(x_inv_left, y_left, color='green', linestyle=':', label=r'$f^{-1}(y)=\frac{1-2y}{y-1}$ (trazada paramétricamente)')
plt.plot(x_inv_right, y_right, color='green', linestyle=':')

# Asíntotas
plt.axvline(-2, color='red', linestyle='--', label='Asíntota vertical x=-2')
plt.axhline(1, color='magenta', linestyle='--', label='Asíntota horizontal y=1')

# Línea y=x para referencia de simetría función↔inversa
lims = [-10, 10]
plt.plot(lims, lims, color='gray', linestyle='-', linewidth=0.6, label='y = x')

plt.xlim(-10, 10)
plt.ylim(-10, 10)
plt.xlabel('x'); plt.ylabel('y')
plt.title('Gráfica de f(x) = (x+1)/(x+2) con asíntotas e inversa (paramétrica)')
plt.legend()
plt.grid(True)
plt.show()
