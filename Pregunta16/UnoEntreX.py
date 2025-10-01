import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 1/x

# Valores de x (evitando el 0)
x_left = np.linspace(-10, -0.1, 400)
x_right = np.linspace(0.1, 10, 400)

plt.figure(figsize=(8,5))
plt.plot(x_left, f(x_left), color="blue")
plt.plot(x_right, f(x_right), color="blue", label=r"$f(x)=\frac{1}{x}$")

# Asíntotas
plt.axhline(0, color="red", linestyle="--", label="Asíntota y=0")
plt.axvline(0, color="green", linestyle="--", label="Asíntota x=0")

plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Gráfica de f(x) = 1/x")
plt.legend()
plt.grid(True)
plt.show()
