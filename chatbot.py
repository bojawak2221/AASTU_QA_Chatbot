import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion
from sklearn.metrics.pairwise import cosine_similarity


class AASTUChatbot:

    def __init__(self, dataset_path="faq_dataset.csv"):
        self.data = pd.read_csv(dataset_path)

        required = ["question", "answer", "language"]
        for col in required:
            if col not in self.data.columns:
                raise ValueError(f"Missing column: {col}")

        for col in required:
            self.data[col] = (
                self.data[col].fillna("").astype(str).str.strip()
            )

        self.data = self.data[
            (self.data["question"] != "") &
            (self.data["answer"] != "")
        ].copy()

        self.models = {}

        for language in self.data["language"].unique():
            language_data = self.data[
                self.data["language"].str.lower() == language.lower()
            ].copy()

            if len(language_data) < 2:
                continue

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

            vectors = vectorizer.fit_transform(
                language_data["question"]
            )

            self.models[language.lower()] = {
                "data": language_data,
                "vectorizer": vectorizer,
                "vectors": vectors
            }

        print("\nDataset loaded successfully!")
        for language, model in self.models.items():
            print(f"{language}: {len(model['data'])} questions")

    def get_response(self, user_question, language="English"):

        question = str(user_question).strip()
        lang = str(language).strip().lower()

        if not question:
            return "Please enter a question.", 0.0

        # Direct AASTU location answers
        location_words = [
            "where", "location", "located", "which city",
            "eessa", "bakka", "magaalaa",
            "የት", "ይገኛል", "የት ነው",
            "yeet", "yete", "yigegnal"
        ]

        aastu_words = [
            "aastu",
            "አአስቲዩ",
            "አስቲዩ",
            "addis ababa science and technology"
        ]

        q_lower = question.lower()

        mentions_aastu = any(
            word in q_lower for word in aastu_words
        )

        asks_location = any(
            word in q_lower for word in location_words
        )

        if mentions_aastu and asks_location:
            if lang == "english":
                return (
                    "AASTU is located in Addis Ababa, Ethiopia.",
                    1.0
                )

            elif lang == "afaan oromoo":
                return (
                    "AASTU magaalaa Finfinnee, Itoophiyaa keessatti argama.",
                    1.0
                )

            elif lang == "amharic":
                return (
                    "AASTU በኢትዮጵያ አዲስ አበባ ይገኛል።",
                    1.0
                )

        messages = {
            "english": (
                "Sorry, I could not understand your question. "
                "Please try another way."
            ),
            "afaan oromoo": (
                "Dhiifama. Gaaffii kee sirriitti hin hubanne. "
                "Maaloo gaaffii biraa gaafadhu."
            ),
            "amharic": (
                "ይቅርታ፣ ጥያቄዎን በትክክል ልረዳ አልቻልኩም። "
                "እባክዎ በሌላ መንገድ ይጠይቁ።"
            )
        }

        model = self.models.get(lang)

        if model is None:
            return messages.get(lang, messages["english"]), 0.0

        query_vector = model["vectorizer"].transform([question])

        similarities = cosine_similarity(
            query_vector, model["vectors"]
        )[0]

        best_position = similarities.argmax()
        best_score = float(similarities[best_position])

        # Reject weak matches instead of returning unrelated answers
        if best_score < 0.25:
            return messages.get(lang, messages["english"]), best_score

        best_row = model["data"].iloc[best_position]

        return best_row["answer"], best_score


if __name__ == "__main__":

    try:
        bot = AASTUChatbot()

        print("\n====================================")
        print("AASTU STUDENT SERVICES CHATBOT")
        print("====================================")

        while True:
            print("\n1. English")
            print("2. Afaan Oromoo")
            print("3. Amharic")
            print("4. Exit")

            choice = input("\nSelect language: ").strip()

            if choice == "4":
                print("Thank you. Goodbye!")
                break

            languages = {
                "1": "English",
                "2": "Afaan Oromoo",
                "3": "Amharic"
            }

            language = languages.get(choice)

            if language is None:
                print("Invalid choice. Try again.")
                continue

            question = input("\nEnter your question: ")

            answer, confidence = bot.get_response(
                question, language
            )

            print("\nChatbot:", answer)
            print("Similarity score:", round(confidence, 3))

    except FileNotFoundError:
        print("ERROR: faq_dataset.csv was not found.")

    except KeyboardInterrupt:
        print("\nChatbot stopped.")

    except Exception as error:
        print("ERROR:", error)
