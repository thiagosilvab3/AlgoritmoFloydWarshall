import math

# Número de vértices
n = 3  

# Matriz inicial (D^0)
# Usamos math.inf para representar "infinito"
D = [
    [2,   8,   math.inf],
    [3,   0,   5],
    [math.inf, 2,   0]
]

def print_matrix(M, k):
    print(f"\nMatriz D^{k}:")
    for row in M:
        print(["∞" if x == math.inf else x for x in row])

# Estado inicial
print_matrix(D, 0)

# Algoritmo de Floyd-Warshall
for k in range(n):  # nó intermediário
    for i in range(n):
        for j in range(n):
            if D[i][k] + D[k][j] < D[i][j]:
                D[i][j] = D[i][k] + D[k][j]
    print_matrix(D, k+1)

print("\n✅ Resultado final (menores distâncias):")
print_matrix(D, "final")
