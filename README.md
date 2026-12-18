# AASTU Bilingual Student Services Chatbot

## Project Title
**A Retrieval-Based Question Answering Bot for AASTU Student Services Using TF-IDF and Cosine Similarity**

## 1. Introduction
This project develops a bilingual retrieval-based question-answering chatbot for Addis Ababa Science and Technology University (AASTU) student services.
The chatbot supports:
- English
- Afaan Oromoo

It retrieves answers from a manually prepared prototype FAQ dataset using TF-IDF and cosine similarity.

This is an academic prototype, not an official AASTU chatbot.

## 2. Objectives
- Develop a bilingual FAQ chatbot.
- Apply TF-IDF for text representation.
- Use cosine similarity for question matching.
- Evaluate retrieval performance.
- Examine language fairness, privacy, and reliability.

## 3. Technologies
- Python 3.12
- Pandas and NumPy
- Scikit-learn
- Streamlit
- Matplotlib
- TF-IDF
- Cosine Similarity

## 4. Project Structure
```text
AASTU_QA_Chatbot/
├── app.py
├── chatbot.py
├── faq_dataset.csv
├── test_queries.csv
├── evaluate.py
├── improve_dataset.py
├── ethical_audit.py
├── AASTU_Chatbot_Experiment.ipynb
├── notebook_evaluation_results.csv
├── evaluation_results.csv
├── evaluation_results_improved.csv
├── ethical_audit_results.csv
├── requirements.txt
└── README.md
```

## 5. Installation
Install the required packages:

```bash
pip install -r requirements.txt
```

## 6. Run the Application
Start the Streamlit application:

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 7. Methodology
The system follows these steps:
1. FAQ dataset preparation.
2. Data cleaning and duplicate removal.
3. Language-specific question processing.
4. TF-IDF text representation.
5. Cosine similarity calculation.
6. Best-match FAQ retrieval.
7. Similarity threshold and fallback response.

## 8. Experiment and Evaluation
The experiment notebook documents:
- Dataset inspection and cleaning.
- TF-IDF feature extraction.
- Cosine similarity computation.
- English and Afaan Oromoo chatbot tests.
- Similarity-score visualization.

The expanded FAQ dataset contains 2,263 synthetic question records: 1,395 English and 868 Afaan Oromoo. The records are generated as wording variations of 73 seed FAQ entries. They increase paraphrase coverage but do not represent 2,263 independently verified university facts. Four manually selected test questions were used in the notebook experiment.

The average similarity score was 0.788. This is a similarity measure, not classification accuracy. The small test set is preliminary and does not establish general chatbot accuracy.

## 9. Ethical Audit

### Language Fairness
The system supports English and Afaan Oromoo. Further testing with independent questions and language-specific examples is needed to evaluate fairness.

### Privacy
The prototype is designed not to request student passwords or unnecessary personal information.

### Reliability
The chatbot uses a fallback response when it cannot find a sufficiently similar question. Important university information should be verified through official channels.

### Data Provenance
The FAQ records are synthetic prototype data and are not verified official AASTU answers.

## 10. Limitations
- Limited FAQ dataset.
- Limited paraphrase coverage.
- No connection to official university databases.
- Limited Afaan Oromoo spelling and dialect coverage.
- Small preliminary evaluation set.

## 11. Future Improvements
- Expand and validate the bilingual FAQ dataset.
- Collect verified university information with permission.
- Increase independent evaluation queries.
- Improve Afaan Oromoo spelling and dialect coverage.
- Add administrator tools for FAQ management.
- Conduct usability and reliability testing.

## 12. Conclusion
This project demonstrates a bilingual retrieval-based student services chatbot using TF-IDF and cosine similarity. The experiment illustrates how questions in English and Afaan Oromoo can be matched with FAQ entries.

The prototype provides a foundation for further research and development of bilingual university support systems.

## 13. Academic Disclaimer
This system is developed for educational and research purposes only. It is not an official AASTU service. Users should verify important information through official university channels.
## 14. GitHub Repository

The complete project source code, dataset, experiment notebook, and evaluation files are available here:

**GitHub:** https://github.com/bojawak2221/AASTU-Bilingual-Student-Chatbot

## 15. Data Source

**Data Source Type: Synthetic Dataset**

The FAQ dataset was created for academic and experimental purposes. It contains illustrative questions and answers in English and Afaan Oromoo. The dataset is not collected from an official AASTU database or verified university records. Therefore, chatbot responses should not be treated as official university information.\n## 16. Expanded Dataset\n\nThe expanded dataset is generated from the original prototype FAQs using `generate_augmented_dataset.py`. Run `python generate_augmented_dataset.py` to rebuild `faq_dataset.csv` and `chatbot_dataset.csv`. All records are marked synthetic. Confirm current procedures, dates, office names, and policies with official AASTU sources before relying on them.\n