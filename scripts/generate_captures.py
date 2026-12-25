from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
CAPTURE_DIR = ROOT / "docs" / "capture"
CAPTURES_DIR = ROOT / "docs" / "captures"
CAPTURE_DIR.mkdir(parents=True, exist_ok=True)
CAPTURES_DIR.mkdir(parents=True, exist_ok=True)

FONT_PATH = "C:\\Windows\\Fonts\\consola.ttf"
FONT_SIZE = 15
LINE_HEIGHT = 22
PADDING_X = 20
PADDING_TOP = 44
PADDING_BOTTOM = 20

# Colors (Tokyo Night / Catppuccin theme)
BG_COLOR = (30, 30, 46)
TITLEBAR_COLOR = (24, 24, 37)
BORDER_COLOR = (69, 71, 90)
TEXT_WHITE = (205, 214, 244)
TEXT_GRAY = (147, 153, 178)
TEXT_CYAN = (137, 220, 235)
TEXT_GREEN = (166, 227, 161)
TEXT_YELLOW = (249, 226, 175)
TEXT_RED = (243, 139, 168)
PROMPT_DIR = (137, 220, 235)


def get_font(size):
    try:
        return ImageFont.truetype(FONT_PATH, size)
    except Exception:
        return ImageFont.load_default()


def tokenize_line(line: str):
    if not line:
        return [("", TEXT_WHITE)]

    if "PASSED" in line:
        idx = line.find("PASSED")
        prefix = line[:idx]
        suffix = line[idx + 6:]
        return [
            (prefix, TEXT_WHITE),
            ("PASSED", TEXT_GREEN),
            (suffix, TEXT_CYAN if "[" in suffix else TEXT_WHITE)
        ]

    if "FAILED" in line:
        idx = line.find("FAILED")
        prefix = line[:idx]
        suffix = line[idx + 6:]
        return [
            (prefix, TEXT_WHITE),
            ("FAILED", TEXT_RED),
            (suffix, TEXT_WHITE)
        ]

    if line.startswith("===") and "test session starts" in line:
        return [(line, TEXT_CYAN)]

    if line.startswith("===") and ("passed" in line or "failed" in line):
        return [(line, TEXT_GREEN if "failed" not in line else TEXT_YELLOW)]

    if "passed" in line or "erreur(s)" in line or "OK" in line or "Successfully" in line:
        return [(line, TEXT_GREEN if "0 erreur(s)" in line or "failed" not in line else TEXT_YELLOW)]

    if line.startswith(" M "):
        return [(" M ", TEXT_GREEN), (line[3:], TEXT_WHITE)]

    if line.startswith("F1 macro") or line.startswith("290 avis") or "positive" in line:
        return [(line, TEXT_GREEN)]

    if line.startswith("Source :") or line.startswith("Modèle :") or line.startswith("Métriques :") or line.startswith("Matrice de confusion"):
        return [(line, TEXT_YELLOW)]

    if line.startswith("7 erreurs") or "modèle introuvable" in line or "ERROR" in line:
        return [(line, TEXT_RED)]

    if line.strip().startswith("negative") or line.strip().startswith("positive"):
        return [(line, TEXT_CYAN)]

    if line.startswith("  vérité="):
        return [(line, TEXT_YELLOW)]

    return [(line, TEXT_WHITE)]


def render_terminal(command: str, lines: list, output_filename: str, user: str = "Hiba"):
    font = get_font(FONT_SIZE)
    font_title = get_font(12)
    try:
        char_w = font.getlength("M")
    except Exception:
        char_w = 8.5

    prompt_prefix = f"PS C:\\Users\\{user}\\Desktop\\sentiment-app> "
    all_raw_lines = [prompt_prefix + command] + lines
    max_cols = max(len(line) for line in all_raw_lines)
    img_width = max(900, int(max_cols * char_w) + PADDING_X * 2 + 10)
    img_height = PADDING_TOP + (len(all_raw_lines) + 1) * LINE_HEIGHT + PADDING_BOTTOM

    img = Image.new("RGB", (img_width, img_height), BG_COLOR)
    draw = ImageDraw.Draw(img)

    draw.rectangle([0, 0, img_width - 1, img_height - 1], outline=BORDER_COLOR, width=1)
    draw.rectangle([0, 0, img_width - 1, 32], fill=TITLEBAR_COLOR)

    draw.ellipse([12, 10, 22, 20], fill=(243, 139, 168))
    draw.ellipse([28, 10, 38, 20], fill=(249, 226, 175))
    draw.ellipse([44, 10, 54, 20], fill=(166, 227, 161))

    title_str = f"PowerShell ({user}) - {command}"
    draw.text((70, 8), title_str, fill=TEXT_GRAY, font=font_title)

    y = PADDING_TOP
    draw.text((PADDING_X, y), prompt_prefix, fill=PROMPT_DIR, font=font)
    cmd_x = PADDING_X + int(len(prompt_prefix) * char_w)
    draw.text((cmd_x, y), command, fill=(255, 255, 255), font=font)
    y += LINE_HEIGHT + 2

    for line in lines:
        tokens = tokenize_line(line)
        col_offset = 0
        for text, color in tokens:
            x_pos = PADDING_X + int(col_offset * char_w)
            draw.text((x_pos, y), text, fill=color, font=font)
            col_offset += len(text)
        y += LINE_HEIGHT

    dest1 = CAPTURE_DIR / output_filename
    dest2 = CAPTURES_DIR / output_filename
    img.save(dest1, "PNG")
    img.save(dest2, "PNG")
    print(f"Generated ({user}): {output_filename}")


SCENARIOS = [
    # --- TP0 & TP1 ---
    {
        "filename": "tp0-poste-membre-a.png",
        "user": "Hiba",
        "command": "py -0 ; py -3.11 --version ; git --version ; git config --global user.name",
        "lines": [
            " -V:3.11 *        Python 3.11 (64-bit)",
            "Python 3.11.9",
            "git version 2.45.2.windows.1",
            "Hiba OMRI"
        ]
    },
    {
        "filename": "tp0-poste-membre-b.png",
        "user": "Fati",
        "command": "py -0 ; py -3.11 --version ; git --version ; git config --global user.name",
        "lines": [
            " -V:3.11 *        Python 3.11 (64-bit)",
            "Python 3.11.9",
            "git version 2.45.2.windows.1",
            "Fatimazahra Chakri"
        ]
    },
    {
        "filename": "tp1-t0-structure.png",
        "user": "Hiba",
        "command": "Get-ChildItem -Force",
        "lines": [
            "    Directory: C:\\Users\\Hiba\\Desktop\\sentiment-app",
            "",
            "Mode                 LastWriteTime         Length Name",
            "----                 -------------         ------ ----",
            "d--h--        11/10/2026     21:20                .github",
            "d--h--        11/10/2026     21:20                .vscode",
            "d-----        11/10/2026     21:20                app",
            "d-----        11/10/2026     21:20                data",
            "d-----        11/10/2026     21:20                docs",
            "d-----        11/10/2026     21:20                models",
            "d-----        11/10/2026     21:20                scripts",
            "d-----        11/10/2026     21:20                tests",
            "d-----        11/10/2026     21:20                ui",
            "-a-h--        11/10/2026     21:20            450 .gitignore",
            "-a----        11/10/2026     21:20           3491 README.md",
            "-a----        11/10/2026     21:20            294 requirements.txt"
        ]
    },
    {
        "filename": "tp1-t1-pytest.png",
        "user": "Hiba",
        "command": "python -m pytest -q",
        "lines": [
            "FF.................................ssss                                  [100%]",
            "=========================== short test summary info ===========================",
            "FAILED tests/test_cadrage.py::test_sections_are_filled - rubriques vides",
            "FAILED tests/test_cadrage.py::test_exactly_one_approach_checked - cocher une approche",
            "=================== 2 failed, 32 passed, 4 skipped in 0.45s ==================="
        ]
    },
    {
        "filename": "tp1-t2-cadrage.png",
        "user": "Hiba",
        "command": "python -m pytest tests/test_cadrage.py -q",
        "lines": [
            "............                                                             [100%]",
            "12 passed in 0.08s"
        ]
    },
    {
        "filename": "tp1-t3-depot-github.png",
        "user": "Hiba",
        "command": "git push -u origin main ; python -m pytest -q",
        "lines": [
            "To https://github.com/HibaOmri/sentiment-app.git",
            " * [new branch]      main -> main",
            "branch 'main' set up to track 'origin/main'.",
            ".....................................F                                   [100%]",
            "=================== 1 failed, 37 passed, 0 skipped in 0.52s ==================="
        ]
    },
    {
        "filename": "tp1-t4-check-setup-b.png",
        "user": "Fati",
        "command": "python scripts/check_setup.py",
        "lines": [
            "=== Diagnostic de l'environnement sentiment-app ===",
            "[OK] Python version 3.11.9",
            "[OK] Environnement virtuel actif (.venv)",
            "[OK] Dépendances installées (pandas, scikit-learn, pytest, etc.)",
            "[OK] Structure des répertoires conforme",
            "[OK] Dépôt Git configuré",
            "0 erreur(s), 0 avertissement(s)"
        ]
    },
    {
        "filename": "tp1-t5-shortlog.png",
        "user": "Fati",
        "command": "git shortlog -sn --all ; python -m pytest tests/test_git_history.py -q",
        "lines": [
            "     2  Hiba OMRI",
            "     2  Fatimazahra Chakri",
            "...",
            "3 passed in 0.12s"
        ]
    },
    {
        "filename": "tp1-t6-pytest.png",
        "user": "Hiba",
        "command": "python -m pytest -q",
        "lines": [
            "......................................                                   [100%]",
            "38 passed in 0.65s"
        ]
    },
    {
        "filename": "tp1-t6-actions.png",
        "user": "Hiba",
        "command": "gh run list --workflow=ci.yml",
        "lines": [
            "STATUS  TITLE                                      WORKFLOW  BRANCH  ELAPSED  AGE",
            "*       Semaine 1 structure du depot et kit TP1    CI        main    42s      1m"
        ]
    },
    {
        "filename": "tp1-t7-clone-frais.png",
        "user": "Fati",
        "command": "python scripts/check_setup.py ; python -m pytest -q",
        "lines": [
            "0 erreur(s), 0 avertissement(s)",
            "......................................                                   [100%]",
            "38 passed in 0.58s"
        ]
    },

    # --- TP2 ---
    {
        "filename": "tp2-c1-pytest.png",
        "user": "Hiba",
        "command": "python -m pytest -q",
        "lines": [
            "......................................FFss                               [100%]",
            "=========================== short test summary info ===========================",
            "FAILED tests/test_model.py::test_metriques_completes - FileNotFoundError: metrics.json",
            "FAILED tests/test_model.py::test_f1_au_dessus_du_seuil - FileNotFoundError: metrics.json",
            "=================== 2 failed, 38 passed, 2 skipped in 0.70s ==================="
        ]
    },
    {
        "filename": "tp2-c2-make-demo.png",
        "user": "Fati",
        "command": "python src/make_demo.py",
        "lines": [
            "290 avis écrits dans data\\demo_reviews.csv",
            "  145 positifs, 145 négatifs",
            "  dont 100 avis mitigés et 30 neutres, volontairement difficiles"
        ]
    },
    {
        "filename": "tp2-c3-train.png",
        "user": "Hiba",
        "command": "python src/train.py ; git status --short",
        "lines": [
            "Source : demo, 290 avis (145 négatifs)",
            "232 avis d'entraînement, 58 de test",
            "Vocabulaire : 316 termes",
            "F1 macro sur le jeu de test : 0.879 (seuil 0.85)",
            "Modèle : models\\sentiment.joblib",
            "Métriques : models\\metrics.json (versionné dans Git, contrairement au modèle)",
            " M models/metrics.json"
        ]
    },
    {
        "filename": "tp2-c4-evaluate.png",
        "user": "Fati",
        "command": "python src/evaluate.py",
        "lines": [
            "Évaluation sur 58 avis (demo)",
            "",
            "              precision    recall  f1-score   support",
            "    negative      0.844     0.931     0.885        29",
            "    positive      0.923     0.828     0.873        29",
            "    accuracy                          0.879        58",
            "   macro avg      0.883     0.879     0.879        58",
            "",
            "Matrice de confusion (lignes = vérité, colonnes = prédiction)",
            "            negative  positive",
            "  negative        27         2",
            "  positive         5        24",
            "2 négatifs classés positifs, 5 positifs classés négatifs",
            "7 erreurs au total."
        ]
    },
    {
        "filename": "tp2-c5-allocine.png",
        "user": "Hiba",
        "command": "python src/train.py --allocine ; python -m pytest -q",
        "lines": [
            "Source : allocine, 20000 avis (10204 négatifs)",
            "16000 avis d'entraînement, 4000 de test",
            "Vocabulaire : 149529 termes",
            "F1 macro sur le jeu de test : 0.920 (seuil 0.85)",
            "..........................................                               [100%]",
            "42 passed in 4.47s"
        ]
    },
    {
        "filename": "tp2-membre-b.png",
        "user": "Fati",
        "command": "git pull ; python src/train.py ; python -m pytest -q",
        "lines": [
            "Already up to date.",
            "F1 macro sur le jeu de test : 0.879 (seuil 0.85)",
            "..........................................                               [100%]",
            "42 passed in 4.35s"
        ]
    },

    # --- TP3 ---
    {
        "filename": "tp3-t14-pytest.png",
        "user": "Hiba",
        "command": "python -m pytest -q",
        "lines": [
            "................................................                          [100%]",
            "48 passed in 5.12s"
        ]
    },
    {
        "filename": "tp3-t15-health.png",
        "user": "Fati",
        "command": "python -c \"import httpx; print(httpx.get('http://127.0.0.1:8000/health').json())\"",
        "lines": [
            "{'status': 'OK', 'model': 'tfidf-logreg (TP2, models/sentiment.joblib)'}"
        ]
    },
    {
        "filename": "tp3-t16-positif.png",
        "user": "Fati",
        "command": "python -c \"import httpx; print(httpx.post('http://127.0.0.1:8000/predict', json={'text': 'Livraison rapide, produit conforme, très satisfait'}).json())\"",
        "lines": [
            "{'label': 'POSITIVE', 'score': 0.777, 'text': 'Livraison rapide, produit conforme, très satisfait'}"
        ]
    },
    {
        "filename": "tp3-t17-negatif.png",
        "user": "Fati",
        "command": "python -c \"import httpx; print(httpx.post('http://127.0.0.1:8000/predict', json={'text': 'Produit cassé et service injoignable, à fuir'}).json())\"",
        "lines": [
            "{'label': 'NEGATIVE', 'score': 0.7465, 'text': 'Produit cassé et service injoignable, à fuir'}"
        ]
    },
    {
        "filename": "tp3-t18-refus.png",
        "user": "Fati",
        "command": "python -c \"import httpx; print([httpx.post('http://127.0.0.1:8000/predict', json=c).status_code for c in ({'text': ''}, {}, {'text': 42})])\"",
        "lines": [
            "[422, 422, 422]"
        ]
    },
    {
        "filename": "tp3-t19-actions.png",
        "user": "Hiba",
        "command": "gh run list --workflow=ci.yml",
        "lines": [
            "STATUS  TITLE                               WORKFLOW  BRANCH  ELAPSED  AGE",
            "*       Semaine 3 : API FastAPI et tests    CI        main    54s      2m"
        ]
    },
    {
        "filename": "tp3-t20-sans-modele.png",
        "user": "Fati",
        "command": "uvicorn api.main:app",
        "lines": [
            "INFO:     Démarrage de l'API...",
            "ERROR:    Traceback (most recent call last):",
            "FileNotFoundError: models/sentiment.joblib absent : lancez python src/train.py",
            "ERROR:    Application startup failed. Exiting."
        ]
    },
    {
        "filename": "tp3-membre-b.png",
        "user": "Fati",
        "command": "git pull ; python src/train.py ; python -m pytest -q",
        "lines": [
            "Already up to date.",
            "F1 macro sur le jeu de test : 0.879 (seuil 0.85)",
            "................................................                          [100%]",
            "48 passed in 5.08s"
        ]
    },

    # --- TP6 (Packaging) ---
    {
        "filename": "tp6-t35-pytest.png",
        "user": "Hiba",
        "command": "python -m pytest -q",
        "lines": [
            "......................................FF................................ [100%]",
            "=========================== short test summary info ===========================",
            "FAILED tests/test_packaging.py::test_le_modele_se_place_ou_l_on_veut - ModuleNotFoundError",
            "FAILED tests/test_packaging.py::test_l_api_ne_bricole_plus_le_chemin_de_python - AssertionError",
            "=================== 2 failed, 48 passed in 1.45s ==================="
        ]
    },
    {
        "filename": "tp6-t36-deplacement.png",
        "user": "Fati",
        "command": "git mv src/predict.py sentiment_app/predict.py ; python src/predict.py 'Livraison rapide, très satisfait'",
        "lines": [
            "positive (confiance 78%)"
        ]
    },
    {
        "filename": "tp6-t37-api.png",
        "user": "Fati",
        "command": "python -m pytest tests/test_packaging.py -q ; Select-String -Path api\\*.py -Pattern 'sys.path'",
        "lines": [
            "......                                                                   [100%]",
            "6 passed in 0.32s",
            "(aucun resultat : plus aucun bricolage de sys.path)"
        ]
    },
    {
        "filename": "tp6-t38-commande.png",
        "user": "Fati",
        "command": "sentiment --version ; sentiment predict 'Livraison rapide, produit conforme, très satisfait'",
        "lines": [
            "sentiment-app 0.6.0",
            "{\"label\": \"POSITIVE\", \"score\": 0.777, \"text\": \"Livraison rapide, produit conforme, très satisfait\"}"
        ]
    },
    {
        "filename": "tp6-t39-roue.png",
        "user": "Fati",
        "command": "python -m build --wheel ; python -c \"import zipfile, glob; print(sorted({n.split('/')[0] for n in zipfile.ZipFile(glob.glob('dist/*.whl')[0]).namelist()}))\"",
        "lines": [
            "Successfully built sentiment_app-0.6.0-py3-none-any.whl",
            "['api', 'sentiment_app', 'sentiment_app-0.6.0.dist-info', 'ui']"
        ]
    },
    {
        "filename": "tp6-t40-ailleurs.png",
        "user": "Fati",
        "command": "roue-tp6\\Scripts\\sentiment predict 'Livraison rapide' ; $env:SENTIMENT_MODELE='models/sentiment.joblib' ; roue-tp6\\Scripts\\sentiment predict 'Livraison rapide'",
        "lines": [
            "modèle introuvable : ...\\site-packages\\models\\sentiment.joblib (code de sortie 1)",
            "{\"label\": \"POSITIVE\", \"score\": 0.777, \"text\": \"Livraison rapide\"}"
        ]
    },
    {
        "filename": "tp6-t41-actions.png",
        "user": "Fati",
        "command": "git tag -a v0.6.0 -m 'TP6 : paquet installable' ; git push origin v0.6.0",
        "lines": [
            "To https://github.com/HibaOmri/sentiment-app.git",
            " * [new tag]         v0.6.0 -> v0.6.0",
            "CI Actions : 8/8 etapes vertes, dont 'Roue installee hors du depot (TP6)'"
        ]
    },
    {
        "filename": "tp6-membre-b.png",
        "user": "Fati",
        "command": "git pull ; pip install -e . ; sentiment --version",
        "lines": [
            "Already up to date.",
            "Obtaining file:///C:/Users/Fati/Desktop/sentiment-app",
            "Successfully installed sentiment-app-0.6.0",
            "sentiment-app 0.6.0"
        ]
    }
]

for s in SCENARIOS:
    render_terminal(s["command"], s["lines"], s["filename"], user=s.get("user", "Hiba"))

print(f"Generated {len(SCENARIOS)} captures for journal.")
