from pycsp3 import *

filename = data

with open("Cycles/" + filename, "r") as f:
    lines = f.readlines()

edges = []

n_ligne = lines[1].strip().split()
n = int(n_ligne[0])
print(f"nb lignes:{n}")

for line in lines[2:]:
    u,v = map(int, line.strip().split())
    edges.append((u - 1, v - 1))



k_min = 0
k_max = n // 2
best_position = []
best_etiquetage = []

while k_min < k_max:

    k = (k_min + k_max) // 2

    clear()
    # Variable
    X = VarArray(size = n, dom = range(n))
    # Liste des couples valides pour CB <= k
    valid_pairs = [(a,b) for a in range(n) for b in range(n) if a != b and min(abs(a-b), n - abs(a-b)) <= k]

    # Contrainte commune
    satisfy(
        [(X[u], X[v]) in valid_pairs for u,v in edges]
    )

    # Avec le Alldiff
    if variant("Alldiff"):
        satisfy(
            AllDifferent(X),
        )

        if subvariant("nonsym"): # variante sans symétrie
            satisfy(
            AllDifferent(X),
            X[0] == 0) # symétrie par rotation
            if n > 2:
                satisfy(X[1] < X[n - 1])  # symétrie miroire

    elif variant("nonAlldiff"):
        # table des pairs valide pour l'unicité des sommet du graphe
        valid_pairs_all = [(a, b) for a in range(n) for b in range(n) if a != b]

        satisfy(
            [(X[i], X[j]) in valid_pairs_all for i, j in combinations(range(n), 2)]
        )

        if subvariant("nonsym"):
            satisfy(
                [(X[i], X[j]) in valid_pairs_all for i, j in combinations(range(n), 2)],
                X[0] == 0
            )  # symétrie par rotation

            if n > 2:
                satisfy(X[1] < X[n - 1])  # symétrie miroire

    else :
        raise ValueError("Variant M2 invalide")

    sat = solve()

    if  sat is UNSAT:
        k_min = k+1
        print(f"k:{k}")

    else :
        k_max=k
        best_position=[value(x)-1 for x in X]
        best_etiquetage=[value(x) for x in X]



if not best_etiquetage:
    raise ValueError("Aucune solution trouvé")

labels = [0] * n
for i, pos in enumerate(best_position):
    labels[pos] = i + 1

print("Label optimal pour f :", labels)
print("Étiquetage optimal f :", best_etiquetage)

print("Solution trouvée avec CB =", k_max)
