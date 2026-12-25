"""Raccord entre l'API et le modèle entraîné par src/train.py (TP 1).

L'API n'entraîne rien et ne connaît pas scikit-learn : elle appelle la fonction
predict() du paquet (sentiment_app/predict.py), qui charge le modèle une seule fois.
"""
from typing import TypedDict

from api.schemas import Label
from sentiment_app.predict import charger_modele
from sentiment_app.predict import predict as _predict

# Choisi sur la courbe du seuil (python src/courbe_seuil.py) : voir docs/semaine4.md, partie 3
SEUIL_ABSTENTION = 0.60
# Étiquettes du pipeline -> étiquettes du contrat, vérifiées au démarrage.
CORRESPONDANCE: dict[str, Label] = {
    "positive": "POSITIVE",
    "negative": "NEGATIVE",
    "positif": "POSITIVE",
    "negatif": "NEGATIVE",
    "neutre": "INDETERMINE",
}


class Prediction(TypedDict):
    label: Label
    score: float
    text: str


class SentimentClassifier:
    """Enveloppe du modèle avec l'interface attendue par l'API."""

    model_name = "tfidf-logreg (models/sentiment.joblib)"

    def __init__(self) -> None:
        modele = charger_modele()  # FileNotFoundError si le joblib manque : on ne démarre pas
        inconnues = {str(c) for c in modele.classes_} - set(CORRESPONDANCE)
        if inconnues:  # un modèle réentraîné sur d'autres étiquettes casserait le contrat
            raise ValueError(f"classes inconnues du contrat : {sorted(inconnues)}")

    def predict(self, text: str) -> Prediction:
        """Renvoie l'étiquette du contrat, ou INDETERMINE quand le modèle hésite."""
        r = _predict(text)
        label: Label = "INDETERMINE" if r["score"] < SEUIL_ABSTENTION else CORRESPONDANCE[r["label"]]
        return {"label": label, "score": r["score"], "text": text[:100]}


def load_model() -> SentimentClassifier:
    """Construit le classifier (le cache de chargement est dans sentiment_app/predict.py)."""
    return SentimentClassifier()

