Depuis la racine du projet :

```bash
python3.11 src/M1/M1_v1.py -data=<fichier> -variant=nonsym
python3.11 src/M1/M1_v2.py -data=<fichier>
python3.11 src/M2/M2_v1.py -data=<fichier> -variant=Alldiff-nonsym
python3.11 src/M2/M2_v2_alldiff.py -data=<fichier>
python3.11 src/M2/M2_v2_withoutAllDiff.py -data=<fichier>
python3.11 src/M3/M3_v1.py <fichier> --optimisation
python3.11 src/comparaison_modeles.py <fichier>
```

Les résultats sont enregistrés dans `src/resultats/resultats_comparaison.json`.
La comparaison exécute M1, les variantes de M2_v1, les deux M2_v2 et M3.
Les fichiers XML générés par les modèles sont enregistrés dans `src/resultats/xml/` ;
les fichiers de log du solveur sont supprimés après chaque résolution.
M3 utilise un solveur SAT et ne génère pas de fichier XML. Les fichiers d'instance
se trouvent dans le dossier `cycles/`.

M3 + M2:
pores_1.mtx.rnd
bcspwr01.mtx.rnd

M2:
bcspwr02.mtx.rnd
ibm32.mtx.rnd.rnd
