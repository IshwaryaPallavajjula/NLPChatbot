import json
import pickle
import os

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

from preprocess import clean_text

# Load intents data
with open("../data/intents.json", "r") as f:
    data = json.load(f)

texts = []
labels = []

for intent in data["intents"]:
    for pattern in intent["patterns"]:
        texts.append(clean_text(pattern))
        labels.append(intent["tag"])

# Convert text to numbers
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

# Train ML model
model = LogisticRegression(max_iter=1000)
model.fit(X, labels)

# Create models folder if not exists
os.makedirs("../models", exist_ok=True)

# Save model and vectorizer
pickle.dump(model, open("../models/intent_model.pkl", "wb"))
pickle.dump(vectorizer, open("../models/vectorizer.pkl", "wb"))

print("✅ Intent recognition model trained successfully")
