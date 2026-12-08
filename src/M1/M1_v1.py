import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pycsp3 import *
from outils.sorties_solver import resoudre

# PyCSP3 fournit « data » à partir de l'argument -data.
filename = data

with open("cycles/" + filename, "r") as f:
    lines = f.readlines()

edges = []

n_ligne = lines[1].strip().split()
n = int(n_ligne[0])

print(f"nb lignes:{n}")

# Les sommets du fichier commencent à 1 ; les indices Python commencent à 0.
for line in lines[2:]:
    u, v = map(int, line.strip().split())
    edges.append((u - 1, v - 1))

# X[i] est la position du sommet i sur le cycle.
X = VarArray(size=n, dom=range(n))

satisfy(
    [X[i] != X[j] for i, j in combinations(range(n), 2)]
)

# La variante limite les solutions équivalentes par rotation et réflexion.
if variant("nonsym"):
    satisfy(X[0] == 0)
    if n > 2:
        satisfy([1] < X[n - 1])

# Sur une arête, la distance cyclique est le plus court des deux chemins.
minimize(
    Maximum(min(abs(X[i] - X[j]), n - abs(X[i] - X[j])) for i, j in edges)
)

sat = resoudre(__file__, filename, variant() or "")
if sat is OPTIMUM:
    # Inverser le tableau des positions pour afficher le sommet à chaque place.
    positions = [value(x) - 1 for x in X]
    labels = [0] * n
    for i, pos in enumerate(positions):
        labels[pos] = i + 1

    print("Label optimal pour f :", labels)
    print("Étiquetage optimal f :", [value(x) for x in X])

    print("Cyclic-bandwidth :", bound())
else:
    print(sat)

