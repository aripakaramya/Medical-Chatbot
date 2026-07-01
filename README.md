# 🩺 MediBot: An End-to-End NLP-Based Medical Chatbot

## Overview
MediBot is a web-based medical chatbot developed using Python, Flask, and Natural Language Processing (NLP). It helps users by understanding health-related queries and providing general healthcare information. The chatbot is designed for educational purposes and does not replace professional medical advice.

## Features
- User-friendly web interface
- NLP-based intent recognition
- TF-IDF vectorization
- LinearSVC classifier
- Confidence-based prediction
- Emergency response handling
- Medical disclaimer
- Browser-based chatbot

## Technologies Used
- Python 3
- Flask
- HTML
- CSS
- JavaScript
- Scikit-learn
- TF-IDF
- LinearSVC
- CalibratedClassifierCV
- Joblib

## Project Structure

Medical-Chatbot/
│
├── app.py
├── chatbot_engine.py
├── preprocess.py
├── train.py
├── intents.json
├── requirements.txt
├── README.md
│
├── models/
│ ├── classifier.joblib
│ └── vectorizer.joblib
│
├── templates/
│ └── index.html
│
├── static/
│ ├── style.css
│ └── script.js

## Installation

Clone the repository:

```bash
git clone <repository-link>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000
```

## Medical Disclaimer

This chatbot provides general health information only. It is not a substitute for professional medical advice, diagnosis, or treatment.

## Future Enhancements

- Voice-based interaction
- Multilingual support
- Larger medical dataset
- Improved NLP models
- Appointment booking