# Cyclic Bandwidth

Ce projet compare plusieurs façons de placer les sommets d'un graphe sur un cycle. Le but est de réduire la plus grande distance cyclique entre deux sommets reliés par une arête.

Les modèles utilisent soit la programmation par contraintes avec **PyCSP3**, soit la résolution **SAT** avec PySAT. Un script commun permet de comparer leurs résultats et leurs temps d'exécution.

## Sommaire

- [Installation](#installation)
- [Première comparaison](#première-comparaison)
- [Les modèles](#les-modèles)
- [Lancer un modèle seul](#lancer-un-modèle-seul)
- [Résultats et fichiers générés](#résultats-et-fichiers-générés)
- [Format des instances](#format-des-instances)
- [Dépannage](#dépannage)

## Installation

### 1. Prérequis

- **Python 3.11**, avec `pip` et `venv`.
- **Java**, nécessaire au solveur ACE utilisé par PyCSP3. Le projet a été testé avec OpenJDK 21.
- **Git**, pour récupérer le projet.

Vérifier leur disponibilité :

```bash
python3.11 --version
java -version
git --version
```

Sur macOS, si Python ou Java manque, ils peuvent être installés avec [Homebrew](https://brew.sh/) :

```bash
brew install python@3.11 openjdk@21
export PATH="$(brew --prefix openjdk@21)/bin:$PATH"
```

La commande `export` est à relancer dans chaque nouveau terminal, sauf si elle est ajoutée à la configuration de votre shell. Vérifiez ensuite `java -version`.

### 2. Récupérer le projet

```bash
git clone https://github.com/alexgelineau/projet_resolution_probleme.git
cd projet_resolution_probleme
```

### 3. Créer un environnement Python et installer les dépendances

Sur macOS ou Linux :

```bash
python3.11 -m venv "$HOME/.venvs/resolution-probleme"
source "$HOME/.venvs/resolution-probleme/bin/activate"
python -m pip install "pycsp3==2.6.1" "numpy==2.4.6" "python-sat==1.9.dev26"
```

Ces versions ont été testées avec Python 3.11. Le paquet **`python-sat`** fournit le module `pysat` et le solveur Glucose3 ; il est différent du paquet nommé `pysat`. PyCSP3 installe ses propres dépendances, dont `lxml`.

> **Conseil :** choisissez un chemin d'environnement virtuel sans espaces. Le solveur ACE fourni par PyCSP3 peut rencontrer des difficultés avec des espaces dans son chemin d'installation.

Pour les sessions suivantes, activez de nouveau l'environnement avec la commande `source` ci-dessus. La commande `deactivate` permet d'en sortir. Les commandes suivantes supposent que l'environnement est activé et que le terminal se trouve à la **racine du projet**.

## Première comparaison

```bash
python src/comparaison_modeles.py pores_1.mtx.rnd
```

Le nom fourni correspond à un fichier présent dans [`cycles/`](cycles/), sans ajouter le préfixe `cycles/`. Le script lance, dans l'ordre :

1. `M1_v1` et `M1_v2` ;
2. `M2_v1_dichotomique`, `M2_v1_k1` et `M2_v1_k2`, chacun avec `Alldiff` et `nonAlldiff` ;
3. `M2_v2_alldiff` et `M2_v2_withoutAllDiff` ;
4. `M3_v1` avec `--optimisation`.

Il affiche le temps de chaque programme dans le terminal et enregistre ses résultats dans [`src/resultats/resultats_comparaison.json`](src/resultats/resultats_comparaison.json). Le temps comprend le lancement du processus et la préparation du modèle, pas seulement la résolution.

> Selon la taille du graphe, la comparaison peut prendre beaucoup de temps. Les deux modèles M2_v2 cherchent actuellement une solution pour des valeurs de bande passante de **1 à 12** ; ils signalent une erreur si aucune solution n'est trouvée dans cette plage.

## Les modèles

| Modèle | Approche | Variantes ou particularités |
|---|---|---|
| `M1_v1` | Optimisation avec PyCSP3 | Contraintes de différence entre paires ; variante `nonsym` |
| `M1_v2` | Optimisation avec PyCSP3 | `AllDifferent` et substitutions de sommets |
| `M2_v1_dichotomique` | Recherche dichotomique avec PyCSP3 | `Alldiff` ou `nonAlldiff`, avec sous-variante `nonsym` |
| `M2_v1_k1` | Recherche progressive par pas de 1 avec PyCSP3 | `Alldiff` ou `nonAlldiff`, avec sous-variante `nonsym` |
| `M2_v1_k2` | Recherche par pas de 2 avec PyCSP3 | `Alldiff` ou `nonAlldiff`, avec sous-variante `nonsym` |
| `M2_v2_alldiff` | Recherche progressive avec PyCSP3 | Contrainte `AllDifferent` |
| `M2_v2_withoutAllDiff` | Recherche progressive avec PyCSP3 | Différences entre paires, sans `AllDifferent` |
| `M3_v1` | Recherche dichotomique avec PySAT / Glucose3 | Option `--optimisation` pour les contraintes de symétrie |

## Lancer un modèle seul

Les exemples ci-dessous utilisent l'instance `pores_1.mtx.rnd` :

```bash
# M1
python src/M1/M1_v1.py -data=pores_1.mtx.rnd -variant=nonsym
python src/M1/M1_v2.py -data=pores_1.mtx.rnd

# M2_v1 : chaque modèle accepte les variantes Alldiff et nonAlldiff
python src/M2/M2_v1_dichotomique.py -data=pores_1.mtx.rnd -variant=Alldiff-nonsym
python src/M2/M2_v1_dichotomique.py -data=pores_1.mtx.rnd -variant=nonAlldiff-nonsym
python src/M2/M2_v1_k1.py -data=pores_1.mtx.rnd -variant=Alldiff-nonsym
python src/M2/M2_v1_k2.py -data=pores_1.mtx.rnd -variant=Alldiff-nonsym

# M2_v2
python src/M2/M2_v2_alldiff.py -data=pores_1.mtx.rnd
python src/M2/M2_v2_withoutAllDiff.py -data=pores_1.mtx.rnd

# M3 : l'optimisation est facultative
python src/M3/M3_v1.py pores_1.mtx.rnd --optimisation
```

La sous-variante de M2_v1 s'écrit dans la **même option**, après un tiret : `-variant=Alldiff-nonsym`. L'option séparée `-subvariant=nonsym` n'est pas reconnue par PyCSP3.

## Résultats et fichiers générés

```text
cycles/                             Instances de graphes
src/
├── M1/                             Modèles M1
├── M2/                             Modèles M2
├── M3/                             Modèle M3
├── outils/                         Fonctions communes
├── comparaison_modeles.py          Lancement de la comparaison
└── resultats/
    ├── resultats_comparaison.json  Temps et sorties des programmes
    └── xml/                        Modèles XML générés à l'exécution
```

Dans le JSON, chaque instance contient une entrée par modèle. Chaque entrée possède `time` (en secondes) et `print` (la sortie standard, ligne par ligne).

**Attention :** relancer la comparaison pour une instance remplace ses résultats précédents. Les autres instances restent dans le fichier. Les résultats sont sauvegardés au fil de l'exécution : si un modèle échoue, ceux déjà calculés restent disponibles. Faites une copie du JSON avant un nouveau lancement si vous souhaitez conserver les mesures précédentes.

Les modèles PyCSP3 créent leurs fichiers XML dans `src/resultats/xml/` et suppriment les logs du solveur après chaque résolution. Des fichiers XML portant le même nom peuvent être remplacés lors d'un nouveau lancement. **M3 ne crée pas de XML** : il construit les clauses et les transmet directement à Glucose3.

## Format des instances

Les graphes sont lus dans `cycles/`. Le format attendu est celui des fichiers fournis : une première ligne descriptive, une deuxième ligne avec le nombre de sommets deux fois puis le nombre d'arêtes, suivie d'une paire de sommets par ligne. Les sommets sont numérotés à partir de **1**.

Par exemple, début de `pores_1.mtx.rnd` :

```text
Nombre del problema: pores_1.mtx.rnd
30 30 103
7 11
7 26
```

Les lignes suivantes contiennent les autres arêtes. Vous pouvez ajouter une instance du même format dans `cycles/` et utiliser son nom dans les commandes.

## Dépannage

| Problème | Vérification |
|---|---|
| `No module named 'pycsp3'`, `numpy` ou `pysat` | Activez l'environnement, puis relancez la commande d'installation avec `python -m pip`. Pour `pysat`, installez **`python-sat`**. |
| Python 3.9 ou erreur de syntaxe lors de l'import de PyCSP3 | Utilisez Python 3.11 et vérifiez `python --version` après activation de l'environnement. |
| `java` introuvable ou erreur de lancement d'ACE | Vérifiez `java -version`, le `PATH` et l'absence d'espaces dans le chemin de l'environnement virtuel. |
| `FileNotFoundError` pour une instance | Lancez le programme depuis la racine du projet et vérifiez le nom du fichier dans `cycles/`. |
| `JSONDecodeError` au lancement de la comparaison | Vérifiez que `src/resultats/resultats_comparaison.json` contient un JSON valide. Un objet vide `{}` convient pour repartir de zéro : sauvegardez d'abord vos résultats si nécessaire. |
| Aucun fichier XML pour M3 | C'est normal : M3 utilise directement un solveur SAT. |
