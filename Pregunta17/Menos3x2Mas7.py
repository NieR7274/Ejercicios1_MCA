import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3, 3, 400)
y = -3*x**2 + 7

plt.plot(x, y, label=r'$f(x)=-3x^2+7$')
plt.axhline(0, color='black', linewidth=1)
plt.axvline(0, color='black', linewidth=1)
plt.title("Gráfica de f(x) = -3x^2 + 7")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.legend()
plt.show()
