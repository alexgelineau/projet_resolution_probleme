import json
import time
import subprocess
import argparse


with open("stat.json", "r", encoding="utf-8") as f:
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
process = subprocess.Popen(["python3", f"{model}.py", f"-data={data}", f"-variant={variant}"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
resutl = process.communicate()
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py :", end - start, "secondes")
documents[data][model] = {'time': end-start, 'print': resutl[0].strip().split("\n")}
    
with open("stat.json", "w", encoding="utf-8") as f:
    json.dump(documents, f, ensure_ascii=False, indent=2)

print("------------------------------------------------------")

model = "M2_dicotimie"
variant = "Alldiff"
subvariant = "nonsym"
start = time.perf_counter()
process = subprocess.Popen(["python3", f"{model}.py", f"-data={data}", f"-variant={variant}", f"-variant={variant}"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
resutl = process.communicate()
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py {variant} :", end - start, "secondes")
documents[data][model+variant] = {'time': end-start, 'print': resutl[0].strip().split("\n")}

print("------------------------------------------------------")

variant = "nonAlldiff"
start = time.perf_counter()
process = subprocess.Popen(["python3", f"{model}.py", f"-data={data}", f"-variant={variant}", f"-variant={variant}"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
resutl = process.communicate()
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py {variant} :", end - start, "secondes")
documents[data][model+variant] = {'time': end-start, 'print': resutl[0].strip().split("\n")}
    
with open("stat.json", "w", encoding="utf-8") as f:
    json.dump(documents, f, ensure_ascii=False, indent=2)

print("------------------------------------------------------")

model = "M2_k2"
variant = "Alldiff"
subvariant = "nonsym"
start = time.perf_counter()
process = subprocess.Popen(["python3", f"{model}.py", f"-data={data}", f"-variant={variant}", f"-variant={variant}"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
resutl = process.communicate()
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py {variant} :", end - start, "secondes")
documents[data][model+variant] = {'time': end-start, 'print': resutl[0].strip().split("\n")}

print("------------------------------------------------------")

variant = "nonAlldiff"
start = time.perf_counter()
process = subprocess.Popen(["python3", f"{model}.py", f"-data={data}", f"-variant={variant}", f"-variant={variant}"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
resutl = process.communicate()
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py {variant} :", end - start, "secondes")
documents[data][model+variant] = {'time': end-start, 'print': resutl[0].strip().split("\n")}
    
with open("stat.json", "w", encoding="utf-8") as f:
    json.dump(documents, f, ensure_ascii=False, indent=2)

print("------------------------------------------------------")

model = "M2_k1"
variant = "Alldiff"
subvariant = "nonsym"
start = time.perf_counter()
process = subprocess.Popen(["python3", f"{model}.py", f"-data={data}", f"-variant={variant}", f"-variant={variant}"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
resutl = process.communicate()
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py {variant} :", end - start, "secondes")
documents[data][model+variant] = {'time': end-start, 'print': resutl[0].strip().split("\n")}

print("------------------------------------------------------")

variant = "nonAlldiff"
start = time.perf_counter()
process = subprocess.Popen(["python3", f"{model}.py", f"-data={data}", f"-variant={variant}", f"-variant={variant}"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
resutl = process.communicate()
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py {variant} :", end - start, "secondes")
documents[data][model+variant] = {'time': end-start, 'print': resutl[0].strip().split("\n")}
    
with open("stat.json", "w", encoding="utf-8") as f:
    json.dump(documents, f, ensure_ascii=False, indent=2)

print("------------------------------------------------------")

model = "M3_dicotimie"
variant = "--optimisation"
start = time.perf_counter()
process = subprocess.Popen(["python3", f"{model}.py", f"{data}", f"{variant}"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
resutl = process.communicate()
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py :", end - start, "secondes")
documents[data][model] = {'time': end-start, 'print': resutl[0].strip().split("\n")}
    
with open("stat.json", "w", encoding="utf-8") as f:
    json.dump(documents, f, ensure_ascii=False, indent=2)

print("------------------------------------------------------")

model = "M3_k2"
variant = "--optimisation"
start = time.perf_counter()
process = subprocess.Popen(["python3", f"{model}.py", f"{data}", f"{variant}"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
resutl = process.communicate()
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py :", end - start, "secondes")
documents[data][model] = {'time': end-start, 'print': resutl[0].strip().split("\n")}
    
with open("stat.json", "w", encoding="utf-8") as f:
    json.dump(documents, f, ensure_ascii=False, indent=2)

print("------------------------------------------------------")

model = "M3_k1"
variant = "--optimisation"
start = time.perf_counter()
process = subprocess.Popen(["python3", f"{model}.py", f"{data}", f"{variant}"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
resutl = process.communicate()
end = time.perf_counter()
print(f"Temps d'exécution de {model}.py :", end - start, "secondes")
documents[data][model] = {'time': end-start, 'print': resutl[0].strip().split("\n")}
    
with open("stat.json", "w", encoding="utf-8") as f:
    json.dump(documents, f, ensure_ascii=False, indent=2)