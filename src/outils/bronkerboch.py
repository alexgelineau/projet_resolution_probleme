#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Dec  5 18:35:59 2026

@author: tomatofish
"""

import numpy as np


def bron_kerboch(R, P, X, retur, points):
    # R est la clique courante, P les candidats et X les sommets déjà examinés.
    if P == [] and X == []:
        retur.append(R)
        return retur

    # Le pivot réduit le nombre de candidats à explorer récursivement.
    if len(P) > 0:
        pivot = P[0]
    else:
        pivot = X[0]
    Pp = P.copy()
    t = True
    for i in points[pivot]:
        try:
            Pp.remove(i)
        except:
            t = True

    for i in Pp:
        R2 = R.copy()
        R2.append(i)
        P2 = []
        X2 = []

        # Conserver uniquement les voisins de i pour prolonger la clique.
        for j in points[i]:
            for k in P:
                if j == k:
                    P2.append(j)
            for k in X:
                if j == k:
                    X2.append(j)
        retur = (bron_kerboch(R2, P2, X2, retur, points))
        P.remove(i)
        X.append(i)
    return retur


def deletedoublons(liste):
    # Garder la première occurrence de chaque liste de voisins.
    retur = []
    for item in liste:
        if item not in retur:
            retur.append(item)
    return retur


def listetostring(liste):
    # Construire une clé immuable à partir des éléments de la liste.
    retur = ""
    for item in liste:
        retur = retur, item, " "
    return retur


def liste_substitutions(liages):
    # Comparer les voisinages ouverts et fermés pour repérer les substitutions.
    withme = []
    commonlink = []
    for i in liages:
        current = liages[i].copy()
        current.sort()
        commonlink.append(current.copy())
        current.append(i)
        current.sort()
        withme.append(current)
    commonlink = deletedoublons(commonlink)
    withme = deletedoublons(withme)
    substituablescommon = {}

    for i in commonlink:
        substituablescommon[listetostring(i)]=[]
    subsitituableswithme = {}
    for i in withme:
        subsitituableswithme[listetostring(i)]=[]

    # Regrouper les sommets qui partagent un même voisinage.
    lc = liages.copy()
    for i in lc:
        added = False
        current = lc[i].copy()
        current.sort()
        currenttest = listetostring(current)
        for j in substituablescommon:
            if currenttest == j:
                substituablescommon[j].append(i)
                added = True
                break
        current.append(i)
        current.sort()
        currenttest = listetostring(current)
        for j in subsitituableswithme:
            if currenttest == j:
                subsitituableswithme[j].append(i)
                break

    # Les groupes d'un seul sommet ne produisent aucune substitution.
    substituables = []
    for i in substituablescommon:
        substituables.append(substituablescommon[i])

    for i in subsitituableswithme:
        substituables.append(subsitituableswithme[i])
    finalsubstituables = []
    for i in substituables:
        if len(i) > 1:
            finalsubstituables.append(i)
    finalsubstituables.sort(key=lambda row: row[0])
    return finalsubstituables