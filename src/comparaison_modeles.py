import argparse
import json
import subprocess
import sys
import time
from pathlib import Path


project_dir = Path(__file__).resolve().parent.parent
stats_file = project_dir / "src" / "resultats" / "resultats_comparaison.json"

with open(stats_file, "r", encoding="utf-8") as f:
    documents = json.load(f)

parser = argparse.ArgumentParser()
parser.add_argument("filename", help="fichier d'instance dans dossier cycles/")
args = parser.parse_args()
data = args.filename

# Un nouveau lancement remplace les résultats de cette instance uniquement.
documents[data] = {}
print(f"---------------------------{data}---------------------------")


def comparer_modele(model, dossier, arguments, variante=""):
    """Lance un modèle, mesure son temps et sauvegarde sa sortie."""
    chemin = project_dir / "src" / dossier / f"{model}.py"
    start = time.perf_counter()

    # Garder le même interpréteur et la racine du projet pour tous les modèles.
    process = subprocess.Popen(
        [sys.executable, str(chemin), *arguments],
        cwd=project_dir,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    sortie, erreur = process.communicate()
    if process.returncode != 0:
        detail = f" ({variante})" if variante else ""
        raise RuntimeError(f"Erreur lors de l'exécution de {model}.py{detail} :\n{erreur}")

    end = time.perf_counter()
    affichage_variante = f" {variante}" if variante else ""
    print(f"Temps d'exécution de {model}.py{affichage_variante} :", end - start, "secondes")
    documents[data][model + variante] = {
        "time": end - start,
        "print": sortie.strip().split("\n"),
    }

    # Sauvegarder après chaque modèle pour conserver les résultats déjà obtenus.
    with open(stats_file, "w", encoding="utf-8") as f:
        json.dump(documents, f, ensure_ascii=False, indent=2)
    print("------------------------------------------------------")


# Les options dépendent du modèle : M3 utilise un argument positionnel.
for model in ("M1_v1", "M1_v2"):
    comparer_modele(model, "M1", [f"-data={data}", "-variant=nonsym"])

for model in ("M2_v1_dichotomique", "M2_v1_k1", "M2_v1_k2"):
    for variante in ("Alldiff", "nonAlldiff"):
        comparer_modele(
            model, "M2", [f"-data={data}", f"-variant={variante}-nonsym"], variante
        )

for model in ("M2_v2_alldiff", "M2_v2_withoutAllDiff"):
    comparer_modele(model, "M2", [f"-data={data}"])

comparer_modele("M3_v1", "M3", [data, "--optimisation"])
