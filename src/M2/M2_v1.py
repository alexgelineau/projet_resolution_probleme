import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pycsp3 import *
from outils.sorties_solver import resoudre

# PyCSP3 lit le nom du fichier depuis l'argument -data.
filename = data

with open("cycles/" + filename, "r") as f:
    lines = f.readlines()

edges = []

n_ligne = lines[1].strip().split()
n = int(n_ligne[0])
print(f"nb lignes:{n}")

# Les indices du modèle commencent à 0, ceux du fichier à 1.
for line in lines[2:]:
    u, v = map(int, line.strip().split())
    edges.append((u - 1, v - 1))

# La plus grande distance possible sur un cycle de n positions est n // 2.
k_min = 0
k_max = n // 2
best_position = []
best_etiquetage = []

while k_min < k_max:
    # Tester la borne au milieu de l'intervalle de recherche.
    k = (k_min + k_max) // 2

    # Chaque valeur de k nécessite un nouveau modèle.
    clear()
    X = VarArray(size=n, dom=range(n))

    # Sur chaque arête, les positions doivent être distinctes et proches.
    valid_pairs = [
        (a, b)
        for a in range(n)
        for b in range(n)
        if a != b and min(abs(a - b), n - abs(a - b)) <= k
    ]

    satisfy(
        [(X[u], X[v]) in valid_pairs for u, v in edges]
    )

    # Les deux variantes assurent l'unicité de toutes les positions.
    if variant("Alldiff"):
        satisfy(AllDifferent(X))

        if subvariant("nonsym"):
            # Fixer une origine et un sens limite les symétries du cycle.
            satisfy(
                AllDifferent(X),
                X[0] == 0
            )
            if n > 2:
                satisfy(X[1] < X[n - 1])

    elif variant("nonAlldiff"):
        # Sans AllDifferent, une table impose l'unicité pour chaque paire.
        valid_pairs_all = [(a, b) for a in range(n) for b in range(n) if a != b]

        satisfy(
            [(X[i], X[j]) in valid_pairs_all for i, j in combinations(range(n), 2)]
        )

        if subvariant("nonsym"):
            satisfy(
                [(X[i], X[j]) in valid_pairs_all for i, j in combinations(range(n), 2)],
                X[0] == 0
            )

            if n > 2:
                satisfy(X[1] < X[n - 1])  # symétrie miroire

    else:
        raise ValueError("Variant M2 invalide")

    sat = resoudre(__file__, filename, f"{variant()}-{subvariant()}-k{k}")

    if sat is UNSAT:
        # Une borne impossible doit être augmentée.
        k_min = k + 1
        print(f"k:{k}")

    else :
        # Conserver la solution et chercher une borne plus petite.
        k_max = k
        best_position = [value(x) - 1 for x in X]
        best_etiquetage = [value(x) for x in X]

if not best_etiquetage:
    raise ValueError("Aucune solution trouvé")

# Inverser les positions pour obtenir la liste des sommets sur le cycle.
labels = [0] * n
for i, pos in enumerate(best_position):
    labels[pos] = i + 1

print("Label optimal pour f :", labels)
print("Étiquetage optimal f :", best_etiquetage)

print("Solution trouvée avec CB =", k_max)
