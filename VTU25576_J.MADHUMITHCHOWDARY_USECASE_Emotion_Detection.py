from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Dataset
texts = ["I am happy", "I am sad", "I am angry", "I love this", "I hate this"]
labels = ["happy", "sad", "angry", "happy", "angry"]

# Convert text to numbers
cv = CountVectorizer()
X = cv.fit_transform(texts)

# Train model
model = MultinomialNB()
model.fit(X, labels)

# Test
test = ["I am very happy"]
test_vec = cv.transform(test)

print(model.predict(test_vec))