"""Create the legacy three-column dataset from faq_dataset.csv."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
faq_path = ROOT / "faq_dataset.csv"
output_path = ROOT / "chatbot_dataset.csv"

df = pd.read_csv(faq_path)
df[["question", "answer", "language"]].to_csv(
    output_path, index=False, encoding="utf-8-sig"
)
print("Dataset created successfully!")
print("Dataset shape:", df.shape)
print("\\nLanguage distribution:")
print(df["language"].value_counts())
