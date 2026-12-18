"""Build an expanded bilingual FAQ dataset from the existing prototype FAQs.

The added questions are wording variations, not new verified university policies.
Run: python generate_augmented_dataset.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "faq_dataset_original.csv"
OUTPUT = ROOT / "faq_dataset.csv"
LEGACY_OUTPUT = ROOT / "chatbot_dataset.csv"

ENGLISH_WRAPPERS = ['Please help me with this: {q}', 'I would like to know: {q}', 'Can you explain this to me: {q}', 'Could you give me information about this? {q}', 'I have a question: {q}', 'Please provide guidance on this: {q}', 'I need help. {q}', 'Can you tell me about this? {q}', 'Where can I get help with this? {q}', 'What information is available about this? {q}', 'Please clarify this for me: {q}', 'I am looking for guidance: {q}', 'Can you assist me with the following? {q}', 'I want to ask the student services office: {q}', 'Could you please answer this? {q}', 'I need some information. {q}', 'Please tell me what to do: {q}', 'Can you provide an explanation? {q}', 'I would appreciate some help: {q}', 'Help me understand this: {q}', 'Who should I contact about this? {q}', 'Where should I ask about this? {q}', 'What is the correct procedure? {q}', 'Please guide me regarding this matter: {q}', 'I need to find out the following: {q}', 'Can you share the relevant information? {q}', 'I am a student and I need to know: {q}', 'Could you guide me through this? {q}', 'Please give me the appropriate information: {q}', 'I would like some assistance with this question: {q}']

OROMO_WRAPPERS = ['Maaloo na gargaari: {q}', "Waa'ee kanaa odeeffannoo naaf kenni: {q}", 'Gaaffii tokko qaba: {q}', 'Maaloo kana naaf ibsi: {q}', 'Deebii gaaffii kanaa naaf kenni: {q}', 'Dhimmicha ilaalchisee na qajeelchi: {q}', 'Akka barataa tokkootti odeeffannoo barbaada: {q}', 'Maaloo adeemsa isaa naaf ibsi: {q}', "Eessa irraa odeeffannoo kana argachuu danda'a? {q}", 'Eenyuun qunnamuu akka qabu naaf himi: {q}', 'Dhimmicha irratti gorsa naaf kenni: {q}', 'Gaaffii kanaaf deebii barbaada: {q}', 'Naaf ibsuu dandeessaa? {q}', "Ragaa kana eessaa argachuu danda'a? {q}", 'Akkaataa itti hojjetamu naaf ibsi: {q}', 'Maaloo karaa sirrii na agarsiisi: {q}', 'Odeeffannoo dabalataa barbaada: {q}', 'Dhimmicha akkamittan hiikadha? {q}', "Barataa AASTU ta'ee kana beekuu barbaada: {q}", 'Waajjira kamitti gaafachuu qaba? {q}', 'Rakkoo kanaaf eenyu qunnamuu qaba? {q}', 'Maaloo gaaffii koo kana deebisi: {q}', 'Akkaataa itti raawwatamu naaf himi: {q}', 'Qajeelfama kana naaf kenni: {q}', "Kun akkamitti akka ta'u naaf ibsi: {q}", 'Naaf gorsa kennuu dandeessaa? {q}', 'Dhimmicha irratti maal gochuu qaba? {q}', 'Odeeffannoo kana argachuuf maal godhu? {q}', 'Gaaffii kana sirriitti hubachuuf na gargaari: {q}', 'Maaloo deebii fi qajeelfama naaf kenni: {q}']


def main():
    source = pd.read_csv(SOURCE)
    records = []
    for _, row in source.iterrows():
        language = str(row.get("language", "")).strip()
        if language not in ("English", "Afaan Oromoo"):
            continue
        for question in str(row.get("question", "")).split("|"):
            question = question.strip()
            if not question or question.lower() == "nan":
                continue
            records.append({
                "language": language,
                "category": str(row.get("category", "General")).strip(),
                "question": question,
                "answer": str(row.get("answer", "")).strip(),
                "provenance": "Synthetic - expanded paraphrase of existing prototype FAQ",
            })

    base = pd.DataFrame(records).drop_duplicates(
        subset=["language", "category", "question", "answer"]
    )
    expanded = []
    for _, row in base.iterrows():
        wrappers = ENGLISH_WRAPPERS if row["language"] == "English" else OROMO_WRAPPERS
        expanded.append(row.to_dict())
        for wrapper in wrappers:
            item = row.to_dict()
            item["question"] = wrapper.format(q=row["question"])
            expanded.append(item)

    result = pd.DataFrame(expanded).drop_duplicates(
        subset=["language", "category", "question", "answer"]
    ).reset_index(drop=True)
    result.insert(0, "id", range(1, len(result) + 1))
    result = result[["id", "language", "category", "question", "answer", "provenance"]]
    result.to_csv(OUTPUT, index=False, encoding="utf-8-sig")
    result[["question", "answer", "language"]].to_csv(
        LEGACY_OUTPUT, index=False, encoding="utf-8-sig"
    )
    print(f"Created {len(result)} FAQ rows.")
    print(result["language"].value_counts().to_string())


if __name__ == "__main__":
    main()
