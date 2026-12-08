Depuis la racine du projet :

```bash
python3.11 src/M1_v1.py -data=<fichier> -variant=nonsym
python3.11 src/M1_v2.py -data=<fichier>
python3.11 src/M2_v1.py -data=<fichier> -variant=Alldiff-nonsym
python3.11 src/M2_v2_alldiff.py -data=<fichier>
python3.11 src/M2_v2_withoutAllDiff.py -data=<fichier>
python3.11 src/M3_v1.py <fichier> --optimisation
python3.11 src/BenchMark.py <fichier>
```


M3 + M2:
pores_1.mtx.rnd
bcspwr01.mtx.rnd

M2:
bcspwr02.mtx.rnd
ibm32.mtx.rnd.rnd
