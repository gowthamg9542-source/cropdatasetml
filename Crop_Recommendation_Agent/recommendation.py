import os
import pickle
import numpy as np
from sklearn.preprocessing import LabelEncoder

MODULE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(MODULE_DIR, "crop_model.pkl")
SCALER_PATH = os.path.join(MODULE_DIR, "scaler.pkl")
LABEL_ENCODER_PATH = os.path.join(MODULE_DIR, "label_encoder.pkl")

CROP_LABELS = [
    "apple",
    "banana",
    "blackgram",
    "chickpea",
    "coconut",
    "coffee",
    "cotton",
    "grapes",
    "jute",
    "kidneybeans",
    "lentil",
    "maize",
    "mango",
    "mungbean",
    "mothbeans",
    "muskmelon",
    "orange",
    "papaya",
    "pigeonpeas",
    "pomegranate",
    "rice",
    "watermelon",
]


def load_pickle(file_path):
    if not os.path.exists(file_path):
        return None
    try:
        with open(file_path, "rb") as file:
            return pickle.load(file)
    except Exception:
        return None


class CropRecommendationModel:
    def __init__(self):
        self.model = load_pickle(MODEL_PATH)
        self.scaler = load_pickle(SCALER_PATH)
        self.label_encoder = load_pickle(LABEL_ENCODER_PATH)
        self.default_encoder = LabelEncoder().fit(CROP_LABELS)

        if self.model is None:
            raise FileNotFoundError(f"Model file not found at {MODEL_PATH}")

        if self.label_encoder is None:
            self.label_encoder = self.default_encoder

    def _prepare_features(self, features):
        array = np.array(features, dtype=float).reshape(1, -1)
        if self.scaler is not None:
            try:
                array = self.scaler.transform(array)
            except Exception:
                pass
        return array

    def unpack_label(self, label_value):
        try:
            crop_name = self.label_encoder.inverse_transform([label_value])[0]
            return str(crop_name)
        except Exception:
            try:
                return CROP_LABELS[int(label_value)]
            except Exception:
                return str(label_value)

    def predict(self, features):
        data = self._prepare_features(features)
        label = self.model.predict(data)[0]
        crop_name = self.unpack_label(label)
        confidence = None
        if hasattr(self.model, "predict_proba"):
            proba = self.model.predict_proba(data)[0]
            try:
                confidence = float(proba[int(label)])
            except Exception:
                confidence = float(max(proba))
        return crop_name, confidence
