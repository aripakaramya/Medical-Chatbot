import json
import random
import joblib

from preprocess import preprocess_text

# -----------------------------
# Load trained model
# -----------------------------
classifier = joblib.load("models/classifier.joblib")
vectorizer = joblib.load("models/vectorizer.joblib")

# -----------------------------
# Load intents
# -----------------------------
with open("intents.json", "r", encoding="utf-8") as file:
    intents = json.load(file)["intents"]

intent_dict = {intent["tag"]: intent for intent in intents}

# -----------------------------
# Medical Disclaimer
# -----------------------------
DISCLAIMER = (
    "\n\n⚠ Medical Disclaimer:\n"
    "This chatbot provides general health information only. "
    "It is not a substitute for professional medical advice, "
    "diagnosis, or treatment."
)

# -----------------------------
# Emergency Tags
# -----------------------------
EMERGENCY_TAGS = ["emergency"]

# -----------------------------
# Chat Function
# -----------------------------
def get_response(user_input):

    # Preprocess input
    processed = preprocess_text(user_input)

    # Convert to TF-IDF
    vector = vectorizer.transform([processed])

    # Predict intent
    prediction = classifier.predict(vector)[0]

    # Confidence score
    probabilities = classifier.predict_proba(vector)[0]
    confidence = max(probabilities)
	
    print(f"Predicted Intent : {prediction}")
    print(f"Confidence Score : {confidence:.2f}")

    # If confidence is low
    if confidence < 0.25:
        return (
            "I'm not completely sure I understood your question.\n"
            "Could you please rephrase it or describe your symptoms more clearly?"
        )

    # Emergency response
    if prediction in EMERGENCY_TAGS:

        response = random.choice(intent_dict[prediction]["responses"])

        return (
            "🚨 EMERGENCY ALERT 🚨\n\n"
            + response +
            "\n\nPlease seek immediate medical attention."
        )

    # Normal response
    response = random.choice(intent_dict[prediction]["responses"])

    return response + DISCLAIMER


# -----------------------------
# Testing
# -----------------------------
if __name__ == "__main__":

    print("=" * 50)
    print("        MediBot Medical Chatbot")
    print("=" * 50)
    print("Type 'exit' to quit.\n")

    while True:

        user = input("You : ")

        if user.lower() == "exit":
            print("\nBot : Stay healthy! Goodbye 😊")
            break

        bot = get_response(user)

        print("\nBot :", bot)
        print()