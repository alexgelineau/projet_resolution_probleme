from pysat.solvers import Glucose3
from itertools import combinations
import argparse


# M3 reçoit le nom de l'instance comme argument positionnel.
parser = argparse.ArgumentParser()
parser.add_argument("filename", help="fichier d'instance dans dossier cycles/")
parser.add_argument("--optimisation", action="store_true", help="ajouter contrainte miroir X[1] < X[n-1]")
args = parser.parse_args()

filename = args.filename
edges = []
with open("cycles/"+filename, "r") as f:
    lines = f.readlines()
n = int(lines[1].strip().split()[0])

# Convertir les sommets numérotés à partir de 1 en indices Python.
for line in lines[2:]:
    u, v = map(int, line.strip().split())
    edges.append((u-1, v-1))

# Une variable SAT positive représente « le sommet v occupe la position i ».
def var_id(v, i, n):
    return v * n + i + 1


def allowed_labels(i, n, k):
    """Positions à distance cyclique au plus k de la position i."""
    return set((i + d) % n for d in range(-k, k + 1))


# Recherche dichotomique de la plus petite borne k satisfaisable.
best_labels = None
best_etiquetage = None
k_max = n // 2
k_min = 1
k = None

while k_min < k_max:
    k = (k_min + k_max) // 2

    solver = Glucose3()

    # Chaque sommet reçoit exactement une position : au moins une, puis au plus une.
    for v in range(n):
        solver.add_clause([var_id(v, i, n) for i in range(n)])
        for i in range(n):
            for j in range(i + 1, n):
                solver.add_clause([-var_id(v, i, n), -var_id(v, j, n)])

    # Deux sommets distincts ne peuvent pas occuper la même position.
    for i in range(n):
        for u, v in combinations(range(n), 2):
            solver.add_clause([-var_id(u, i, n), -var_id(v, i, n)])

    # Interdire les paires de positions trop éloignées pour chaque arête.
    for u, v in edges:
        for i in range(n):
            allowed = allowed_labels(i, n, k)
            for j in range(n):
                if j not in allowed:
                    solver.add_clause([-var_id(u, i, n), -var_id(v, j, n)])
    if args.optimisation:
        # Fixer une origine, puis choisir un seul sens de parcours.
        solver.add_clause([var_id(0, 0, n)])

        if n > 2:
            for i in range(n):
                for j in range(i + 1, n):
                    solver.add_clause([-var_id(1, j, n), -var_id(n - 1, i, n)])

    sat = solver.solve()
    print(f"k={k}, SAT={sat}")

    if sat:
        model = solver.get_model()
        # Une variable positive du modèle donne la position de son sommet.
        best_etiquetage = [next(i for i in range(n) if var_id(v, i, n) in model) for v in range(n)]
        best_labels = [0] * n
        for idx, val in enumerate(best_etiquetage):
            best_labels[val] = idx + 1
        k_max = k
        solver.delete()
    else:
        k_min = k + 1
        solver.delete()

if best_labels:
    print("Etiquetage optimal :", best_etiquetage)
    print("Label optimal f :", best_labels)
    print("Cyclic-bandwidth optimal :", k)
else:
    print("Aucune solution trouvée")

