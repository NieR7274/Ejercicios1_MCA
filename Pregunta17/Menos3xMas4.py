import numpy as np
import matplotlib.pyplot as plt

# Definir la función
def f(x):
    return -3*x + 4

# Crear un rango de valores para x
x = np.linspace(-10, 10, 400)
y = f(x)

# Graficar
plt.plot(x, y, label="f(x) = -3x + 4")
plt.title("Gráfica de f(x) = -3x + 4")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.legend()
plt.show()
