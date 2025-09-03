import json
import random
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# ---------------------------
# Text preprocessing
# ---------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text

# ---------------------------
# Load intents
# ---------------------------
with open("intents.json", "r", encoding="utf-8") as f:
    intents = json.load(f)

# ---------------------------
# Prepare training data
# ---------------------------
patterns = []
tags = []

for intent in intents:
    for pattern in intent["patterns"]:
        patterns.append(clean_text(pattern))
        tags.append(intent["tag"])

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(patterns)
y = tags

clf = LogisticRegression(random_state=0, max_iter=10000)
clf.fit(X, y)

# ---------------------------
# Chatbot function
# ---------------------------
def chatbot(user_input):
    user_input = clean_text(user_input)
    X_test = vectorizer.transform([user_input])
    probs = clf.predict_proba(X_test)[0]
    max_prob = max(probs)
    predicted_tag = clf.classes_[probs.argmax()]

    # Lower confidence threshold for small dataset
    if max_prob < 0.2:
        return "Sorry, I didn't understand that."

    for intent in intents:
        if intent["tag"] == predicted_tag:
            return random.choice(intent["responses"])
