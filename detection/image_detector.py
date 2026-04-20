import tensorflow as tf
import numpy as np
import cv2
import json
import os

# -------------------------------------------------
# BASE PATH
# -------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "disease_model.h5")
LABEL_PATH = os.path.join(BASE_DIR, "models", "class_labels.json")

# -------------------------------------------------
# LOAD MODEL
# -------------------------------------------------
model = tf.keras.models.load_model(MODEL_PATH)

# -------------------------------------------------
# LOAD LABELS
# -------------------------------------------------
with open(LABEL_PATH, "r") as f:
    class_labels = json.load(f)

class_names = list(class_labels.keys())


# -------------------------------------------------
# PREDICT FUNCTION
# -------------------------------------------------
def predict_disease(image_path):

    try:
        # -------------------------
        # Read image
        # -------------------------
        img = cv2.imread(image_path)

        if img is None:
            return "Invalid image file"

        img = cv2.resize(img, (224, 224))

        # 🔥 Noise reduction
        img = cv2.GaussianBlur(img, (5, 5), 0)

        # 🔥 Improve contrast (NEW)
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        l = cv2.equalizeHist(l)
        img = cv2.merge((l, a, b))
        img = cv2.cvtColor(img, cv2.COLOR_LAB2RGB)

        # Normalize
        img = img / 255.0
        img = np.expand_dims(img, axis=0)

        # -------------------------
        # Predict
        # -------------------------
        preds = model.predict(img, verbose=0)

        index = np.argmax(preds[0])
        confidence = float(np.max(preds[0]))

        disease = class_names[index]

        # -------------------------
        # LOW CONFIDENCE CHECK 🔥
        # -------------------------
        if confidence < 0.60:
            return "⚠️ Not confident. Please upload a clear leaf image."

        # Clean text
        disease = disease.replace("___", " - ").replace("_", " ")

        return f"{disease} (Confidence: {confidence:.2f})"

    except Exception as e:
        return f"Error: {str(e)}"