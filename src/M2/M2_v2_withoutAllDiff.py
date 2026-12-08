import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pycsp3 import *
from outils.sorties_solver import resoudre


clear()

# Les arêtes du fichier sont converties en indices commençant à 0.
filename = data
with open("cycles/" + filename, "r") as f:
    lignes = f.readlines()

arretes = []

nbpoints, nbpoints, nbarretes = lignes[1].strip().split()
nbpoints = int(nbpoints)
nbarretes = int(nbarretes)
CB_max = 12  # Limite actuelle de la recherche.

print("nbarretes =", nbarretes)
print("nbpoints =", nbpoints)

for ligne in lignes[2:]:
    u, v = map(int, ligne.strip().split())
    arretes.append((u - 1, v - 1))

print("nbarrete reel =", len(arretes))

etiquetage = None
CB_trouve = None

# La première borne satisfaisable est la plus petite parmi celles testées.
for CB in range(1, CB_max + 1):
    clear()
    retur = VarArray(size=nbpoints, dom=range(nbpoints))

    # Ici, l'unicité est imposée par des différences entre toutes les paires.
    for i in range(len(retur)):
        for j in range(i + 1, len(retur)):
            satisfy(retur[i] != retur[j])

    # Réduire les rotations et réflexions équivalentes.
    satisfy(
        retur[0] == 0,
        retur[1] <= nbpoints // 2
    )

    # Une table liste les positions dont la distance cyclique est au plus CB.
    supports = [
        (a, b)
        for a in range(nbpoints)
        for b in range(nbpoints)
        if min(abs(a - b), nbpoints - abs(a - b)) <= CB
    ]
    for u, v in arretes:
        satisfy(Table(scope=[retur[u], retur[v]], supports=supports))

    sat = resoudre(__file__, filename, f"k{CB}")

    if sat is SAT:
        CB_trouve = CB
        etiquetage = [value(x) for x in retur]
        break

if etiquetage is None:
    raise ValueError("Aucune solution trouvée sans AllDifferent")

# Inverser les positions pour afficher les sommets dans l'ordre du cycle.
labels = [0] * nbpoints
for i, pos in enumerate(etiquetage):
    labels[pos] = i + 1

print("Label optimal pour f :", labels)
print("Étiquetage optimal f :", etiquetage)
print("Solution trouvée avec CB =", CB_trouve)
