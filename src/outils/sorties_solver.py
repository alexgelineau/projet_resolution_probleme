import os
from pathlib import Path
from urllib.parse import quote

import pycsp3


def resoudre(fichier_modele, fichier_donnees, suffixe=""):
    # Séparer les XML par modèle, instance et éventuelle borne testée.
    dossier_xml = Path(__file__).resolve().parent.parent / "resultats" / "xml"
    dossier_xml.mkdir(parents=True, exist_ok=True)
    nom_modele = Path(fichier_modele).stem
    nom_donnees = quote(str(fichier_donnees), safe="")
    nom_suffixe = f"-{quote(str(suffixe), safe='')}" if suffixe else ""
    fichier_xml = dossier_xml / f"{nom_modele}-{nom_donnees}{nom_suffixe}.xml"

    # PyCSP3 utilise le chemin relatif pour lancer ACE depuis le dossier courant.
    ancien_solver = pycsp3.solver()
    try:
        return pycsp3.solve(filename=os.path.relpath(fichier_xml))
    finally:
        solver = pycsp3.solver()
        # Ne supprimer que le log du solveur créé par cet appel, même en cas d'erreur.
        if solver is not None and solver is not ancien_solver and solver.last_log:
            Path(solver.last_log).unlink(missing_ok=True)
