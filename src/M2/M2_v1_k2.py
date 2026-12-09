import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pycsp3 import *
from outils.sorties_solver import resoudre

filename=data
with open("cycles/"+filename, "r") as f:
    lines = f.readlines()



edges= []

n_ligne = lines[1].strip().split()
n=int(n_ligne[0])


for line in lines[2:]:
    u,v= map(int, line.strip().split())
    edges.append((u-1,v-1))



k = 1
k_max = n // 2
best_position=[]
best_etiquetage=[]

while 1 <= k <= k_max:


    clear()
    # Variable
    X = VarArray(size=n, dom=range(n))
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
            if n>2:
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
            X[0] == 0)  # symétrie par rotation
            if n > 2:
                satisfy(X[1] < X[n - 1])  # symétrie miroire

    else :
        raise ValueError("Variant M2 invalide")





    sat = resoudre(__file__, filename, f"{variant()}-{subvariant()}-k{k}")
    if  sat is UNSAT:
        # Après une solution, l'échec à k - 1 confirme la meilleure borne.
        if best_etiquetage or k == k_max:
            break
        k = min(k + 2, k_max)
        print(k)
    elif sat is SAT:
        k_max=k
        k-=1
        best_position=[value(x)-1 for x in X]
        best_etiquetage=[value(x) for x in X]
    else:
        raise RuntimeError(f"Résolution interrompue pour k={k} : {sat}")



if not best_etiquetage:
    raise ValueError("Aucune solution trouvé")

labels = [0] * n
for i, pos in enumerate(best_position):
    labels[pos] = i + 1

print("Label optimal pour f :", labels)
print("Étiquetage optimal f :", best_etiquetage)

print("Solution trouvée avec CB =", k_max)
