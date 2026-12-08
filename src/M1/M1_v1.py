import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pycsp3 import *
from outils.sorties_solver import resoudre

filename = data

with open("cycles/" + filename, "r") as f:
    lines = f.readlines()

edges= []

n_ligne = lines[1].strip().split()
n = int(n_ligne[0])

print(f"nb lignes:{n}")

for line in lines[2:]:
    u,v = map(int, line.strip().split())
    edges.append((u - 1, v - 1))

X = VarArray(size = n, dom = range(n))

satisfy(
    [X[i] != X[j] for i, j in combinations(range(n), 2)]  # AllDiff
)

if variant("nonsym"): # variante sans symétrie
    satisfy(X[0] == 0)  # symétrie par rotation
    if n > 2:
        satisfy([1] < X[n - 1]) # symétrie miroire

minimize(
    Maximum(min(abs(X[i] - X[j]), n - abs(X[i] - X[j])) for i, j in edges)
)


sat = resoudre(__file__, filename, variant() or "")
if  sat is OPTIMUM:
    positions = [value(x) - 1 for x in X]  # positions sur le cycle
    labels = [0] * n
    for i, pos in enumerate(positions):
        labels[pos] = i + 1

    print("Label optimal pour f :", labels)
    print("Étiquetage optimal f :", [value(x) for x in X])

    print("Cyclic-bandwidth :", bound())
else : print(sat)

