
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("chatbot_dataset.csv")

# Prepare questions
questions = df["question"].astype(str).tolist()

# TF-IDF model
vectorizer = TfidfVectorizer(
    analyzer="char_wb",
    ngram_range=(2, 5)
)

question_vectors = vectorizer.fit_transform(questions)

print("TF-IDF model trained successfully!")


# Chatbot function
def chatbot(user_question):

    user_vector = vectorizer.transform([user_question])

    similarities = cosine_similarity(
        user_vector,
        question_vectors
    )

    best_match = similarities.argmax()
    score = similarities[0][best_match]

    if score < 0.15:
        return "Sorry, I could not understand your question."

    answer = df.iloc[best_match]["answer"]

    return answer


# Interactive chatbot
print("\n================================")
print(" AASTU STUDENT SERVICES CHATBOT")
print("================================")
print("Type 'exit' to stop.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot: Thank you for using AASTU chatbot!")
        break

    response = chatbot(user_input)

    print("Chatbot:", response)
