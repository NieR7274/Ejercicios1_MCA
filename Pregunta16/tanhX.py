import numpy as np
import matplotlib.pyplot as plt

# Definición de la función
def f(x):
    return np.tanh(x)

# Valores de x
x = np.linspace(-5, 5, 400)
y = f(x)

# Graficar
plt.figure(figsize=(8,5))
plt.plot(x, y, label=r"$f(x)=\tanh(x)$", color="blue")
plt.axhline(1, color="red", linestyle="--", label="Asíntota y=1")
plt.axhline(-1, color="red", linestyle="--", label="Asíntota y=-1")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Gráfica de f(x) = tanh(x)")
plt.legend()
plt.grid(True)
plt.show()
