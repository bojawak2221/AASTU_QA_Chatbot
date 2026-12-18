# AASTU Multilingual Student Chatbot

## 1. Project Title

**A Retrieval-Based Question Answering Chatbot for AASTU Student Services Using TF-IDF and Cosine Similarity**

## 2. Introduction

This project develops  AASTU Multilingual Student Chatbot AI-based question-answering chatbot for Addis Ababa Science and Technology University (AASTU) student services.

The chatbot supports exactly three languages:

- English
- Afaan Oromoo
- Amharic

It uses a retrieval-based approach with TF-IDF vectorization and cosine similarity to identify relevant questions and retrieve corresponding answers from an FAQ dataset.

This project is an academic prototype and is not an official AASTU chatbot.

## 3. Objectives

- Develop AASTU Multilingual Student Chatbot student services chatbot.
- Support English Afaan Oromoo and Amharic.
- Apply TF-IDF for text representation.
- Use cosine similarity for question matching.
- Provide relevant answers to student questions.
- Evaluate chatbot retrieval performance.
- Examine fairness, privacy, and reliability.

## 4. Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- TF-IDF
- Cosine Similarity

## 5. Supported Languages

| Language | Support |
|---|---|
| English | Yes |
| Afaan Oromoo | Yes |
| Amharic | Yes |

The chatbot is designed for English Afaan Oromoo and Amharic only.

## 6. Project Structure

```text
AASTU_QA_Chatbot/
├── app.py
├── chatbot.py
├── faq_dataset.csv
├── faq_dataset_original.csv
├── chatbot_dataset.csv
├── test_queries.csv
├── evaluate.py
├── evaluate_chatbot.py
├── improve_dataset.py
├── generate_augmented_dataset.py
├── ethical_audit.py
├── AASTU_Chatbot_Experiment.ipynb
├── evaluation_results.csv
├── evaluation_results_improved.csv
├── ethical_audit_results.csv
├── aastu_logo.png
├── presentation/
├── reports/
├── requirements.txt
└── README.md
```

## 7. Installation

Clone the repository:

```bash
git clone https://github.com/bojawak2221/AASTU_QA_Chatbot.git
```

Open the project directory:

```bash
cd AASTU_QA_Chatbot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 8. Run the Application

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 9. Methodology

The chatbot follows these steps:

1. FAQ dataset preparation.
2. Text preprocessing.
3. Language-specific question matching.
4. TF-IDF feature extraction.
5. Cosine similarity calculation.
6. Best-match FAQ retrieval.
7. Similarity threshold checking.
8. Fallback response when no suitable answer is found.

## 10. Experiment and Evaluation

The project includes experimental files for:

- Dataset inspection and preprocessing.
- TF-IDF feature extraction.
- Cosine similarity computation.
- English chatbot testing.
- Afaan Oromoo chatbot testing.
- Retrieval performance evaluation.

The expanded FAQ dataset contains synthetic question variations. These variations increase question-matching coverage but do not represent independently verified university facts.

Similarity scores measure textual similarity and should not be interpreted as overall chatbot accuracy.

## 11. Ethical Audit

### Language Fairness

The chatbot supports English , Afaan Oromoo and Amharic. Further independent testing is required to assess performance across both languages.

### Privacy

The prototype does not require student passwords or unnecessary personal information.

### Reliability

The chatbot provides fallback responses when it cannot identify a sufficiently similar question. Important university information should be verified through official AASTU channels.

### Data Provenance

The FAQ dataset is prepared for academic and experimental purposes. It is not an official university database.

## 12. Limitations

- Limited FAQ coverage.
- Limited Afaan Oromoo spelling and dialect coverage.
- No connection to official AASTU databases.
- Some answers require verification.
- Synthetic questions may not represent all real student questions.

## 13. Future Improvements

- Expand and validate the English , Afaan Oromoo and Amharic datasets.
- Improve Afaan Oromoo language processing.
- Add more independently tested student questions.
- Connect the chatbot to verified university information.
- Develop FAQ administration tools.
- Improve chatbot usability and retrieval performance.

## 14. Conclusion

This project demonstrates a AASTU Multilingual Student Chatbot retrieval-based question-answering chatbot for AASTU student services.

Using TF-IDF and cosine similarity, the system retrieves relevant answers in English , Afaan Oromoo and Amharic.

The prototype provides a foundation for further research and development of multilingual university support systems.

## 15. Academic Disclaimer

This chatbot is developed for educational and research purposes only. It is not an official AASTU service. Users should verify important information through official university channels.

## 16. GitHub Repository

**Repository:** https://github.com/bojawak2221/AASTU_QA_Chatbot

The repository contains the source code, FAQ datasets, experiment notebook, evaluation files, presentation, and project report.

## 17. Data Source

**Data Source Type:** Synthetic Dataset

The FAQ records are created for academic and experimental purposes. They are illustrative and should not be considered verified official AASTU information.
