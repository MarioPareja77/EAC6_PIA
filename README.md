# EAC6 PIA S2 2025-2026

**Estudiant:** Mario Pareja Nieto
**Projecte:** Anàlisi estadística i model de clústers de LaLiga

---

## Estructura del projecte

```
EAC6/
├── src/
│   ├── main.py                  # Punt d'entrada principal
│   └── exercises/
│       ├── ex1.py               # Exercici 1 - Càrrega i EDA
│       ├── ex2.py               # Exercici 2 - Partits totals
│       ├── ex3.py               # Exercici 3 - Distribució de gols
│       ├── ex4.py               # Exercici 4 - Resultats finals
│       ├── ex5.py               # Exercici 5 - Classificació global
│       ├── ex6.py               # Exercici 6 - Resum i estadis
│       └── ex7.py               # Exercici 7 - Model de clústers
├── data/                        # Dataset LaLiga_Matches.csv descarregat d'Internet
├── img/                         # Gràfiques generades automàticament en executar els exercicis
├── model/                       # Models KMeans guardats
├── tests/
│   └── tests_ex6.py             # Tests unitaris Exercici 6
├── doc/                         # Documentació generada amb pydoc
├── screenshots/                 # Captures de pantalla demanades a l'enunciat
├── Config.py                    # Variables globals
├── requirements.txt             # Llibreries que s'han d'instal·lar prèviament
├── README.md                    # Aquest mateix fitxer
└── LICENSE
```

---

## Instal·lació

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

---

## Execució

```bash
python src/main.py
```

---

## Anàlisi estàtic de codi amb Pylint (Ex9)

```bash
pylint Config.py src/main.py tests/tests_ex6.py src/exercises
```

---

## Generació de document amb Pydoc (Ex10)

```bash
python -m pydoc -w Config
python -m pydoc -w src.main
python -m pydoc -w src.exercises.ex1
python -m pydoc -w src.exercises.ex2
python -m pydoc -w src.exercises.ex3
python -m pydoc -w src.exercises.ex4
python -m pydoc -w src.exercises.ex5
python -m pydoc -w src.exercises.ex6
python -m pydoc -w src.exercises.ex7
python -m pydoc -w .\tests\tests_ex6.py
```

Els fitxers HTML s’han de moure tot seguir a la carpeta `doc/`.

---

## Tests

```bash
pytest tests/tests_ex6.py -v
```

---

## Comandes per pujar el projecte a GitHub

### Primera vegada (inicialització del repositori)

```bash
git init
git add .
git commit -m "Inicialització del projecte EAC6 PIA"
git branch -M main
git remote add origin https://github.com/MarioPareja77/EAC6_PIA.git
git push -u origin main
```

### Actualitzacions posteriors

```bash
git add .
git commit -m "Actualització del projecte"
git push
```

---

## Notes

* El projecte Python s'anomena EAC6_Pareja_N
* Tot el codi inclou docstrings
* Pylint configurat amb `.pylintrc` (exclusions)
* Documentació generada amb pydoc
