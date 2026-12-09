#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 17:51:14 2026

@author: tomatofish
"""

from pycsp3 import *
from bronkerboch import *


from pysat.formula import CNF
from pysat.solvers import Solver
clear()

filename="pores_1.mtx.rnd"
with open("data/"+filename, "r") as f:
    lignes = f.readlines()

cnf= CNF()

arretes= []

nbpoints,nbpoints,nbarretes = lignes[1].strip().split();
nbpoints=int(nbpoints)
nbarretes=int(nbarretes)

print("nbarretes = ",nbarretes)
print("nbpoints = ",nbpoints)


for ligne in lignes[2:]:
    u,v= map(int, ligne.strip().split())
    arretes.append((u-1,v-1))





       
         
    
points={}
for i in range(nbpoints):
    points[i]=[]
for i,j in arretes:
    points[i].append(j)
    points[j].append(i)

print("liste des substitutions : ")
lsubst = liste_substitutions(points)
print(lsubst)

affich = []
for h in points:
        #all different and one number each
        g = []
        for i in points:
            ligne0 = []
            ligne1 = []
            for j in points:
                for k in points:
                    if (j!=k):
                        g.append([-(i*nbpoints+j+1),-(i*nbpoints+k+1)])
                        g.append([-(j*nbpoints+i+1),-(k*nbpoints+i+1)])
                ligne0.append(i*nbpoints+j+1)
                ligne1.append(j*nbpoints+i+1)
            g.append(ligne0)
            g.append(ligne1)
            

        
        #cassage symmétrie par rotation des nombres 
        
        g.append([1])
        
        #lsubst = []
        if(len(lsubst)>0):
            if (lsubst[0][0]==0):
                ligne = []
                for i in range(1,(nbpoints//2)+1):
                    ligne.append(lsubst[0][1]*nbpoints+i)
                g.append(ligne)
            else:
                ligne = []
                for i in range(1,(nbpoints//2)+1):
                    ligne.append(nbpoints+i)
                g.append(ligne)
            test=0
            
            #système de substitution dans sa forme non implémentée
            '''
            for subst in lsubst:
                for i in range(len(subst)-1):
                    for j in range(1,nbpoints+1):
                        ligne = [-(nbpoints*subst[i]+j)]
                        for k in range(1,j+1):
                            ligne.append(nbpoints*subst[i+1]+k)
                        
                        g.append(ligne)
            '''
        else:
            ligne = []
            for i in range(1,(nbpoints//2)+1):
                ligne.append(nbpoints+i)
            g.append(ligne)
        
        
        
        #respect de l'ecart maximal entre 2 points connectes
        
        for i in points :
            for j in points[i]:
                for k in range(1,nbpoints):
                    ligne0=[-(nbpoints*i+k)]
                    ligne1=[-(nbpoints*j+k)]
                    for d in range(1,h+1):
                        md=k-d
                        pd=k+d
                        if(md<1):
                            md=nbpoints-md
                        if(pd>nbpoints):
                            pd=pd-nbpoints
                        ligne0.append((nbpoints*j+md))
                        ligne0.append((nbpoints*j+pd))
                        ligne1.append((nbpoints*i+md))
                        ligne1.append((nbpoints*i+pd))
                    g.append(ligne0)
                    g.append(ligne1)
            
        
        #print(g)
        cnf = CNF(from_clauses=g)
        with Solver(bootstrap_with=cnf.clauses) as s:
            if s.solve():
                retur =  s.get_model()
                print("SAT pour k=",h)
                for i in range(0,nbpoints):
                    test = True
                    for j in range(0,nbpoints):
                        if (retur[i*nbpoints+j]>0):
                            test=False
                            affich.append(j)
                            break
                    if test:
                        affich.append(0)
                print(affich)
                break
            else:
                print("UNSAT for k=",h)
    

    


