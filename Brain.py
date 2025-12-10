from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import random
import time
import Pulse

X_train = [
    "I love this product",
    "This is the worst service ever",
    "Absolutely fantastic experience",
    "I am very disappointed",
    "I hate this bad service"  # <--- Make sure this line is here!
]
# 1 = Positive, 0 = Negative
y_train = [1, 0, 1, 0, 0]
print("Brain module loaded successfully.")
# Create the tool
vectorizer = TfidfVectorizer()

# Learn the vocabulary and convert text to numbers
X_train_vectors = vectorizer.fit_transform(X_train)
# Create the classifier
clf = MultinomialNB()
# Train the classifier
clf.fit(X_train_vectors, y_train)
# Sample training data
test_tweet = ["I hate this"]

X_test_vector = vectorizer.transform(test_tweet)
# Predict the sentiment
predicted = clf.predict(X_test_vector)
print(predicted)
def load_model():
    # ... code ...
    return vectorizer, clf
def get_prediction(vectorizer, clf):
    # 1. Get the text from the Pulse
    tweet = Pulse.get_random_tweet()
    
    # 2. Turn text into numbers
    input_vector = vectorizer.transform([tweet])
    
    # 3. Ask the Brain for a prediction
    prediction = clf.predict(input_vector)
    
    # 4. Return both the text and the answer
    return tweet, prediction[0]

