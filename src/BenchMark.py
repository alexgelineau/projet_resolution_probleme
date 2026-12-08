import json
import time
import subprocess
import argparse
import sys
from pathlib import Path


project_dir = Path(__file__).resolve().parent.parent
stats_file = project_dir / "BenchMark_stat.json"

with open(stats_file, "r", encoding="utf-8") as f:
    documents = json.load(f)

# Lecture du graphe
parser = argparse.ArgumentParser()
parser.add_argument("filename", help="fichier d'instance dans dossier Cycles/")
args = parser.parse_args()
data = args.filename
documents[data] = {}

print(f"---------------------------{data}---------------------------")

model = "M1_v1"
variant = "nonsym"
start = time.perf_counter()
process = subprocess.Popen([sys.executable, str(project_dir / "src" / f"{model}.py"), f"-data={data}", f"-variant={variant}"], cwd=project_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
resutl = process.communicate()
if process.returncode != 0:
    raise RuntimeError(f"Erreur lors de l'exécution de {model}.py :\n{resutl[1]}")
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py :", end - start, "secondes")
documents[data][model] = {'time': end-start, 'print': resutl[0].strip().split("\n")}
    
with open(stats_file, "w", encoding="utf-8") as f:
    json.dump(documents, f, ensure_ascii=False, indent=2)

print("------------------------------------------------------")


model = "M1_v2"
start = time.perf_counter()
process = subprocess.Popen([sys.executable, str(project_dir / "src" / f"{model}.py"), f"-data={data}", f"-variant={variant}"], cwd=project_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
resutl = process.communicate()
if process.returncode != 0:
    raise RuntimeError(f"Erreur lors de l'exécution de {model}.py :\n{resutl[1]}")
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py :", end - start, "secondes")
documents[data][model] = {'time': end-start, 'print': resutl[0].strip().split("\n")}
    
with open(stats_file, "w", encoding="utf-8") as f:
    json.dump(documents, f, ensure_ascii=False, indent=2)

print("------------------------------------------------------")


model = "M2_v1"
for variant in ("Alldiff", "nonAlldiff"):
    start = time.perf_counter()
    process = subprocess.Popen(
        [sys.executable, str(project_dir / "src" / f"{model}.py"), f"-data={data}", f"-variant={variant}-nonsym"],
        cwd=project_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
    )
    resutl = process.communicate()
    if process.returncode != 0:
        raise RuntimeError(f"Erreur lors de l'exécution de {model}.py ({variant}) :\n{resutl[1]}")
    end = time.perf_counter()
    print(f"Temps d'exécution de {model}.py {variant} :", end - start, "secondes")
    documents[data][model + variant] = {'time': end-start, 'print': resutl[0].strip().split("\n")}

    with open(stats_file, "w", encoding="utf-8") as f:
        json.dump(documents, f, ensure_ascii=False, indent=2)

    print("------------------------------------------------------")


model = "M3_v1"
start = time.perf_counter()
process = subprocess.Popen(
        [sys.executable, str(project_dir / "src" / f"{model}.py"), data, "--optimisation"],
        cwd=project_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
    )

resutl = process.communicate()
if process.returncode != 0:
    raise RuntimeError(f"Erreur lors de l'exécution de {model}.py :\n{resutl[1]}")
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py :", end - start, "secondes")
documents[data][model] = {'time': end-start, 'print': resutl[0].strip().split("\n")}

with open(stats_file, "w", encoding="utf-8") as f:
    json.dump(documents, f, ensure_ascii=False, indent=2)

print("------------------------------------------------------")