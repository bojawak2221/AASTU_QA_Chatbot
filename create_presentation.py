from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
import os

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

slides = [
    ("A Retrieval-Based Question Answering Bot",
     ["AASTU Student Services",
      "Bilingual: Afaan Oromoo and English",
      "Using TF-IDF and Cosine Similarity",
      "Course: Natural Language Processing (ArIn7017)",
      "Addis Ababa Science and Technology University"]),

    ("Background and Problem Statement",
     ["University students need quick and reliable service information.",
      "Finding information manually can take time.",
      "Language barriers may limit access to information.",
      "This project develops a bilingual FAQ chatbot."]),

    ("Project Objectives",
     ["Develop a retrieval-based question answering chatbot.",
      "Support Afaan Oromoo and English.",
      "Use TF-IDF for text representation.",
      "Use cosine similarity to retrieve relevant answers.",
      "Evaluate performance and ethical considerations."]),

    ("Dataset and Data Collection",
     ["FAQ dataset contains 50 records.",
      "30 English records and 20 Afaan Oromoo records.",
      "Questions and answers cover university student services.",
      "Dataset is small and requires further expansion.",
      "Data provenance should be clearly documented."]),

    ("System Architecture",
     ["User selects English or Afaan Oromoo.",
      "User enters a question.",
      "Text preprocessing is applied.",
      "TF-IDF converts text into numerical vectors.",
      "Cosine similarity identifies the closest FAQ.",
      "The chatbot returns the matched answer."]),

    ("Methodology",
     ["Retrieval-based Natural Language Processing approach.",
      "TF-IDF: represents questions using word importance.",
      "Cosine similarity: measures vector similarity.",
      "The highest-scoring FAQ is selected.",
      "A fallback response is used when no suitable match exists."]),

    ("Implementation and Demonstration",
     ["Programming language: Python.",
      "Dataset: CSV format.",
      "Core modules: chatbot, model and evaluation scripts.",
      "Interface: Streamlit application.",
      "Live demonstration: ask questions in both languages."]),

    ("Evaluation Results",
     ["Evaluation uses a separate test-query dataset.",
      "Metrics include Accuracy, Precision, Recall and F1-score.",
      "Results must be taken from evaluation_results.csv.",
      "Performance should be examined separately by language.",
      "A larger test dataset is needed for stronger conclusions."]),

    ("Ethical Audit and Limitations",
     ["Language imbalance: 30 English and 20 Afaan Oromoo records.",
      "Small dataset may reduce answer coverage.",
      "Incorrect retrieval may provide misleading information.",
      "Avoid collecting unnecessary personal information.",
      "Expand and review Afaan Oromoo FAQs with fluent speakers."]),

    ("Conclusion and Future Work",
     ["A bilingual retrieval-based chatbot was developed.",
      "TF-IDF and cosine similarity support FAQ retrieval.",
      "Future work: expand and validate the dataset.",
      "Improve language coverage and retrieval accuracy.",
      "Thank you! Questions and discussion."])
]

def add_slide(title, bullets, number):
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = RGBColor(245, 248, 252)

    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0,
        prs.slide_width, Inches(1.15)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(20, 55, 95)
    bar.line.fill.background()

    title_box = slide.shapes.add_textbox(
        Inches(0.55), Inches(0.25), Inches(12.2), Inches(0.7)
    )
    p = title_box.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    body = slide.shapes.add_textbox(
        Inches(0.85), Inches(1.55), Inches(11.7), Inches(5.2)
    )
    tf = body.text_frame
    tf.word_wrap = True

    for i, item in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.size = Pt(23)
        p.font.color.rgb = RGBColor(35, 45, 60)
        p.space_after = Pt(18)
        p.level = 0

    footer = slide.shapes.add_textbox(
        Inches(11.8), Inches(7.05), Inches(1.0), Inches(0.25)
    )
    fp = footer.text_frame.paragraphs[0]
    fp.text = f"{number}/10"
    fp.font.size = Pt(11)
    fp.font.color.rgb = RGBColor(90, 100, 110)
    fp.alignment = PP_ALIGN.RIGHT

for i, (title, bullets) in enumerate(slides, 1):
    add_slide(title, bullets, i)

os.makedirs("presentation", exist_ok=True)
output = os.path.join("presentation", "AASTU_Chatbot_Presentation.pptx")
prs.save(output)

print("Presentation created successfully!")
print("Saved to:", output)