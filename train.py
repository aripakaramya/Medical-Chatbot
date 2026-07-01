import json
import os
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV

from preprocess import preprocess_text

# ---------------------------
# Load Dataset
# ---------------------------

with open("intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)

texts = []
labels = []

for intent in data["intents"]:
    tag = intent["tag"]

    for pattern in intent["patterns"]:
        texts.append(preprocess_text(pattern))
        labels.append(tag)

# ---------------------------
# TF-IDF Vectorizer
# ---------------------------

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(texts)

# ---------------------------
# Train Linear SVM
# ---------------------------

base_model = LinearSVC()

classifier = CalibratedClassifierCV(base_model)

classifier.fit(X, labels)

# ---------------------------
# Save Model
# ---------------------------

os.makedirs("models", exist_ok=True)

joblib.dump(vectorizer, "models/vectorizer.joblib")
joblib.dump(classifier, "models/classifier.joblib")

print("=" * 50)
print("✅ Training Completed Successfully!")
print("=" * 50)

print(f"Total Training Samples : {len(texts)}")
print(f"Total Intents          : {len(data['intents'])}")

print("\nModel Saved To:")
print("models/vectorizer.joblib")
print("models/classifier.joblib")