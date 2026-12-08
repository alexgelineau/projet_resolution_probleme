from pycsp3 import *


def allDiff(X):
    # Décomposer l'unicité en une inégalité pour chaque paire de variables.
    for i in range(len(X)):
        for j in range(i + 1, len(X)):
            satisfy(X[i] != X[j])