import matplotlib.pyplot as plt
import itertools

def f(bitstring):
    return len(bitstring)

# Generamos cadenas de bits hasta longitud 4
bitstrings = []
for n in range(0, 5):
    for bits in itertools.product('01', repeat=n):
        bitstrings.append(''.join(bits))

# Pares (cadena, longitud)
pairs = [(s, f(s)) for s in bitstrings]

# Mostrar pares en consola
for s, val in pairs:
    print(f"{s!r} -> {val}")

# Para graficar: eje x = índice de cadena, eje y = longitud
x = list(range(len(bitstrings)))
y = [f(s) for s in bitstrings]

plt.figure(figsize=(10,4))
plt.scatter(x, y, c='blue')
plt.xticks(x, bitstrings, rotation=90)
plt.xlabel("Cadena de bits")
plt.ylabel("Longitud")
plt.title("Función longitud de cadena de bits")
plt.grid(True)
plt.tight_layout()
plt.show()
