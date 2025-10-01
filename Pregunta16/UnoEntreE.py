import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 1 / (1 + np.exp(-x))

x = np.linspace(-10, 10, 400)
y = f(x)

plt.figure(figsize=(8,5))
plt.plot(x, y, label=r"$f(x)=\frac{1}{1+e^{-x}}$", color="blue")
plt.axhline(0, color="red", linestyle="--", label="Asíntota y=0")
plt.axhline(1, color="red", linestyle="--", label="Asíntota y=1")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Función Sigmoide")
plt.legend()
plt.grid(True)
plt.show()
