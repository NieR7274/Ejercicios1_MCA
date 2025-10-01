import matplotlib.pyplot as plt

def f(m, n):
    return m

# Generamos pares (m,n) con m,n hasta 6
pairs = [(m, n) for m in range(1, 7) for n in range(1, 7)]
values = [f(m, n) for (m, n) in pairs]

# Separar coordenadas
x = [m for (m, n) in pairs]
y = [n for (m, n) in pairs]

plt.figure(figsize=(6,6))
scatter = plt.scatter(x, y, c=values, cmap="viridis", s=200)

plt.xlabel("m (primer entero)")
plt.ylabel("n (segundo entero)")
plt.title("Función f(m,n) = m")
plt.colorbar(scatter, label="Valor de f(m,n)")
plt.grid(True)
plt.show()
