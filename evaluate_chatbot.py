
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# Load dataset
df = pd.read_csv("chatbot_dataset.csv")

questions = df["question"].tolist()

# TF-IDF
vectorizer = TfidfVectorizer(
    analyzer="char_wb",
    ngram_range=(2, 5)
)

X = vectorizer.fit_transform(questions)

# Test using each question
y_true = []
y_pred = []

for i, question in enumerate(questions):

    test_vector = vectorizer.transform([question])

    similarities = cosine_similarity(test_vector, X)

    similarities[0][i] = -1

    predicted_index = similarities.argmax()

    y_true.append(df.iloc[i]["language"])
    y_pred.append(df.iloc[predicted_index]["language"])

# Evaluation
print("\n===== CHATBOT EVALUATION =====")

print("Accuracy:", accuracy_score(y_true, y_pred))

print("Precision:", precision_score(
    y_true, y_pred,
    average="macro",
    zero_division=0
))

print("Recall:", recall_score(
    y_true, y_pred,
    average="macro",
    zero_division=0
))

print("F1-score:", f1_score(
    y_true, y_pred,
    average="macro",
    zero_division=0
))

print("\nClassification Report:")
print(classification_report(
    y_true, y_pred,
    zero_division=0
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_true, y_pred))

print("\nEvaluation completed!")
