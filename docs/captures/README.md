# Captures d'écran des tests et contrôles

Ce dossier regroupe les captures d'écran des tests et contrôles demandés pour les TPs :

| Réf | Commande | Description | Résultat obtenu |
| :--- | :--- | :--- | :--- |
| **TP1 - Q** | `python -m pytest tests/test_cadrage.py -q` | Exécution concise des tests de cadrage | **12 passed** (100%) |
| **TP1 - V** | `python -m pytest tests/test_cadrage.py -v` | Exécution verbeuse et détaillée des 12 tests de cadrage | **12 passed** |
| **C2** | `python src/make_demo.py` | Génération du jeu de démonstration | 290 avis écrits (145 positifs, 145 négatifs) |
| **C3** | `python src/train.py` | Entraînement du modèle de sentiment | Vocabulaire : 316 termes, F1 macro : 0.879 (seuil 0.85) |
| **C3 (git)** | `git status --short` | Vérification de l'exclusion des artefacts | `models/metrics.json` versionné, pas `sentiment.joblib` |
| **C4** | `python src/evaluate.py` | Matrice de confusion et analyse d'erreurs | Matrice [27 2 / 5 24], 7 erreurs sur avis mitigés |
| **C5** | `python src/train.py --allocine` | Entraînement sur le jeu complet Allociné | 20 000 avis, F1 macro : 0.920 |
| **Tests Global Q** | `python -m pytest -q` | Suite complète de tests en mode compact | **42 passed** (100%) |
| **Tests Global V** | `python -m pytest -v` | Suite complète de tests détaillée (cadrage, environnement, git, modèle) | **42 passed** (100%) |

---

### Aperçus des captures

#### 1. Tests de cadrage (-q)
![Test cadrage q](01_test_cadrage_q.png)

#### 2. Tests de cadrage détaillés (-v)
![Test cadrage v](02_test_cadrage_v.png)

#### 3. Contrôle C2 : Génération des avis de démo
![Make demo](03_c2_make_demo.png)

#### 4. Contrôle C3 : Entraînement sur jeu démo
![Train demo](04_c3_train_demo.png)

#### 5. Contrôle C3 : Statut Git (versionnage propre)
![Git status](05_c3_git_status.png)

#### 6. Contrôle C4 : Évaluation et matrice de confusion
![Evaluate](06_c4_evaluate.png)

#### 7. Contrôle C5 : Entraînement Allociné
![Train allocine](07_c5_train_allocine.png)

#### 8. Suite complète de tests (-q)
![Pytest q](08_pytest_global_q.png)

#### 9. Suite complète de tests détaillée (-v)
![Pytest v](09_pytest_global_v.png)
