from pycsp3 import *

def allDiff(X):  # X : VarArray
    for i in range(len(X)):
        for j in range (i + 1, len(X)):
            satisfy(X[i] != X[j])   