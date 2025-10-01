import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return np.sqrt(x**2 + 1)

x = np.linspace(-10, 10, 400)
y = f(x)

plt.figure(figsize=(8,5))
plt.plot(x, y, label=r"$f(x)=\sqrt{x^2+1}$", color="blue")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Gráfica de f(x) = √(x²+1)")
plt.legend()
plt.grid(True)
plt.show()
