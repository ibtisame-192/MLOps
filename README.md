# Student Success Prediction

Projet pédagogique de prédiction de la réussite académique à partir de données synthétiques.

## Objectif
Illustrer un cycle simple de Machine Learning :
1. charger les données CSV ;
2. explorer et nettoyer les données ;
3. entraîner un modèle de classification ;
4. évaluer le modèle ;
5. prédire la classe d'un nouvel étudiant.

**Important :** `data/students.csv` contient uniquement des données fictives créées pour ce TP. Le jeu est très petit et ne permet pas de tirer de conclusions fiables sur des étudiants réels. Une prédiction ne doit jamais être utilisée seule pour prendre une décision académique.

## Structure
```text
student-success-prediction/
├── data/
│   └── students.csv
├── notebooks/
├── src/
│   ├── preprocessing.py
│   ├── train.py
│   └── predict.py
├── models/
├── reports/
├── tests/
│   └── test_preprocessing.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation
Python 3.10 ou supérieur recommandé.

```bash
python -m venv .venv
```

Activation sous Windows PowerShell :
```powershell
.venv\Scripts\Activate.ps1
```

Activation sous Git Bash / Linux / macOS :
```bash
source .venv/Scripts/activate
# Linux/macOS : source .venv/bin/activate
```

Installer les dépendances :
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Exécution
Toutes les commandes suivantes sont à lancer depuis la racine du projet.

Explorer les données :
```bash
python -m src.preprocessing
```

Entraîner et évaluer le modèle :
```bash
python -m src.train
```

Faire une prédiction d'exemple :
```bash
python -m src.predict
```

Exécuter les tests :
```bash
pytest -q
```

## Description des colonnes
- `student_id` : identifiant fictif de l'étudiant.
- `average_grade` : moyenne académique sur 20.
- `attendance_rate` : taux de présence en pourcentage.
- `absences` : nombre d'absences.
- `assignments_completed` : nombre de travaux/activités réalisés.
- `success` : cible binaire (1 = réussite, 0 = non-réussite).

## Utilisation avec Git
Le dossier est fourni sans dépôt Git initialisé afin que les étudiants réalisent eux-mêmes :
```bash
git init
git status
git add .
git commit -m "Initialisation du projet"
```
## Contributors
- Hatim
- Hamza
- MED EL IDRISSI
- HASRI Abdelghafour
- Amina
- Ibtissam Achlauchi
