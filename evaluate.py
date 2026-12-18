
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.metrics import accuracy_score, precision_recall_fscore_support

faq = pd.read_csv("faq_dataset.csv")
tests = pd.read_csv("test_queries.csv")

faq["id"] = faq["id"].astype(str)
tests["expected_id"] = tests["expected_id"].astype(str)

predictions = []

for _, test in tests.iterrows():
    language = test["language"]

    data = faq[
        faq["language"].str.lower() == language.lower()
    ].copy()

    # Combine word-level and character-level TF-IDF
    vectorizer = FeatureUnion([
        ("word", TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            sublinear_tf=True
        )),
        ("char", TfidfVectorizer(
            analyzer="char_wb",
            ngram_range=(2, 5),
            sublinear_tf=True
        ))
    ])

    faq_vectors = vectorizer.fit_transform(data["question"])
    query_vector = vectorizer.transform([test["query"]])

    scores = cosine_similarity(query_vector, faq_vectors)[0]

    best_index = scores.argmax()
    predicted_id = str(data.iloc[best_index]["id"])

    predictions.append({
        "language": language,
        "expected_id": str(test["expected_id"]),
        "predicted_id": predicted_id,
        "similarity": round(float(scores[best_index]), 3)
    })

results = pd.DataFrame(predictions)
results["correct"] = (
    results["expected_id"] == results["predicted_id"]
)

accuracy = accuracy_score(
    results["expected_id"],
    results["predicted_id"]
)

precision, recall, f1, _ = precision_recall_fscore_support(
    results["expected_id"],
    results["predicted_id"],
    average="macro",
    zero_division=0
)

print("\n===================================")
print(" AASTU CHATBOT - IMPROVED TF-IDF")
print("===================================")
print("Test queries:", len(results))
print(f"Accuracy:  {accuracy:.3f}")
print(f"Precision: {precision:.3f}")
print(f"Recall:    {recall:.3f}")
print(f"F1-score:  {f1:.3f}")

print("\nResults by language:")
for language, group in results.groupby("language"):
    print(
        f"{language}: "
        f"{group['correct'].mean():.3f} accuracy"
    )

results.to_csv("evaluation_results_improved.csv", index=False)

print("\nDetailed results saved to evaluation_results_improved.csv")
