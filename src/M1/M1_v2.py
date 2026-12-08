import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pycsp3 import *
from outils.bronkerboch import liste_substitutions
from outils.sorties_solver import resoudre

clear()

filename = data
with open("cycles/" + filename, "r") as f:
    lignes = f.readlines()

arretes = []

nbpoints,nbpoints,nbarretes = lignes[1].strip().split();
nbpoints = int(nbpoints)
nbarretes = int(nbarretes)

print("nbarretes = ",nbarretes)
print("nbpoints = ",nbpoints)

for ligne in lignes[2:]:
    u,v = map(int, ligne.strip().split())
    arretes.append((u - 1, v-  1))

points = {}

for i in range(nbpoints):
    points[i] = []

for i, j in arretes:
    points[i].append(j)
    points[j].append(i)

print("liste des substitutions : ")

lsubst = liste_substitutions(points)
print(lsubst)

retur = VarArray(size = nbpoints, dom = range(nbpoints))


satisfy(AllDifferent(retur))

# cassage symmétrie par rotation des nombres
satisfy(retur[0] == 0)

if(len(lsubst) > 0):
    if (lsubst[0][0] == 0):

        # cassage symétrie par axe des nombres (pour tout x appartient à retur x <=n+1-x)
        satisfy(
            retur[lsubst[0][1]] <= (nbpoints // 2)
        )
    else:

        # cassage symétrie par axe des nombres (pour tout x appartient à retur x <=n+1-x)
        satisfy(
            retur[1] <= (nbpoints // 2)
        )
    for subst in lsubst:
        for i in range(len(subst) - 1):
            satisfy(
                retur[subst[i]] < retur[subst[i + 1]]
            )
else:

    # cassage symétrie par axe des nombres (pour tout x appartient à retur x <=n+1-x)
    satisfy(
        retur[1] <= (nbpoints // 2)
    )



minimize(
    Maximum(min(abs(retur[i] - retur[j]),nbpoints-abs(retur[i]-retur[j]))for i,j in arretes)
)

sat = resoudre(__file__, filename, variant() or "")
if  sat is OPTIMUM:
    positions = [value(x)-1 for x in retur]  # positions sur le cycle
    labels = [0] * nbpoints
    for i, pos in enumerate(positions):
        labels[pos] = i + 1

    print("Label optimal pour f :", labels)
    print("Étiquetage optimal f :", [value(x) for x in retur])

    print("Cyclic-bandwidth :", bound())
else:
    print("echec")
