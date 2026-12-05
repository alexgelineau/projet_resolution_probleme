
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





retur = VarArray(size=nbpoints,dom=range(nbpoints))
best_position=[]
best_etiquetage=[]


for CB in range(1,CB_max+1):
    clear()
    retur = VarArray(size=nbpoints,dom=range(nbpoints))
    satisfy(
        AllDifferent(retur)
    )
    satisfy(
        retur[0]==0,#cassage symmétrie par rotation des nombres 
        retur[1]<=(nbpoints//2)#cassage symétrie par axe des nombres (pour tout x appartient à retur x <=n+1-x)
    )
    satisfy(
        (min(abs(retur[i]-retur[j]),nbpoints-abs(retur[i]-retur[j]))for i,j in arretes)
    )


    sat=solve()
    if sat is SAT:
        CB_max=CB
        best_position=[value(x)-1 for x in retur]
        best_etiquetage=[value(x) for x in retur]
        break






if best_etiquetage ==[]:
    raise ValueError("aucune solution valide")



labels = [0] * nbpoints
for i, pos in enumerate(best_position):
    labels[pos] = i + 1

print("Label optimal pour f :", labels)
print("Étiquetage optimal f :", best_etiquetage)

print("Solution trouvée avec CB =", k_max)
    
