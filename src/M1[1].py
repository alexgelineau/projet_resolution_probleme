#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 17:51:14 2026

@author: tomatofish
"""

from pycsp3 import *


clear()

filename="pores_1.mtx.rnd"
with open("data/"+filename, "r") as f:
    lignes = f.readlines()



arretes= []

nbpoints,nbpoints,nbarretes = lignes[1].strip().split();
nbpoints=int(nbpoints)
nbarretes=int(nbarretes)

print("nbarretes = ",nbarretes)
print("nbpoints = ",nbpoints)


for ligne in lignes[2:]:
    u,v= map(int, ligne.strip().split())
    arretes.append((u-1,v-1))

print("nbarrete reel = ", len(arretes))





retur = VarArray(size=nbpoints,dom=range(nbpoints))


satisfy(
        AllDifferent(retur)
)

satisfy(
        retur[0]==0,#cassage symmétrie par rotation des nombres 
        retur[1]<=(nbpoints//2)#cassage symétrie par axe des nombres (pour tout x appartient à retur x <=n+1-x)
)
minimize(
    Maximum(min(abs(retur[i]-retur[j]),nbpoints-abs(retur[i]-retur[j]))for i,j in arretes)
)

sat=solve()
if  sat is OPTIMUM:
    positions = [value(x)-1 for x in retur]  # positions sur le cycle
    labels = [0] * nbpoints
    for i, pos in enumerate(positions):
        labels[pos] = i + 1

    print("Label optimal pour f :", labels)
    print("Étiquetage optimal f :", [value(x) for x in retur])

    print("Cyclic-bandwidth :", bound())
