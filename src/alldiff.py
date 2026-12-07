from pycsp3 import *

def allDiff(X):  # X : VarArray
    return [
        X[i] != X[j]
        for i in range(len(X))
        for j in range(i + 1, len(X))
    ]  # Retourne une liste de contraintes Xi ≠ Xj, équivalente à AllDifferent(X)
