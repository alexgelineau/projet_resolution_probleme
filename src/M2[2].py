import tempfile
from pathlib import Path

from pycsp3 import *

clear()

filename="pores_1.mtx.rnd"
with open("Cycles/"+filename, "r") as f:
    lignes = f.readlines()

arretes= []

nbpoints,nbpoints,nbarretes = lignes[1].strip().split();
nbpoints=int(nbpoints)
nbarretes=int(nbarretes)
CB_max = 12

print("nbarretes = ",nbarretes)
print("nbpoints = ",nbpoints)

for ligne in lignes[2:]:
    u,v= map(int, ligne.strip().split())
    arretes.append((u-1,v-1))

print("nbarrete reel = ", len(arretes))

for avec_alldifferent in (True, False):
    nom_modele = "avec AllDifferent" if avec_alldifferent else "sans AllDifferent"
    etiquetage = None
    CB_trouve = None

    for CB in range(1, CB_max + 1):
        clear()
        retur = VarArray(size=nbpoints, dom=range(nbpoints))

        if avec_alldifferent: # avec AllDifferent
            satisfy(AllDifferent(retur))
        else: # sans AllDifferent
            for i in range(len(retur)):
                for j in range(i + 1, len(retur)):
                    satisfy(retur[i] != retur[j])

        satisfy(
            retur[0] == 0,
            retur[1] <= nbpoints // 2
        )

        supports = [
            (a, b)
            for a in range(nbpoints)
            for b in range(nbpoints)
            if min(abs(a - b), nbpoints - abs(a - b)) <= CB
        ]
        for u, v in arretes:
            satisfy(Table(scope=[retur[u], retur[v]], supports=supports))

        with tempfile.TemporaryDirectory() as temp_dir:
            sat = solve(filename=str(Path(temp_dir) / "M2.xml"))

        if sat is SAT:
            CB_trouve = CB
            etiquetage = [value(x) for x in retur]
            break

    if etiquetage is None:
        raise ValueError(f"Aucune solution trouvée pour le modèle {nom_modele}")

    labels = [0] * nbpoints
    for i, pos in enumerate(etiquetage):
        labels[pos] = i + 1

    print(f"Modèle {nom_modele} :")
    print("Label optimal pour f :", labels)
    print("Étiquetage optimal f :", etiquetage)
    print("Solution trouvée avec CB =", CB_trouve)