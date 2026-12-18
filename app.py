
import streamlit as st
import pandas as pd
from pathlib import Path
from chatbot import AASTUChatbot

# FILE PATHS
BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "faq_dataset.csv"
LOGO_PATH = BASE_DIR / "aastu_logo.png"

# PAGE CONFIGURATION
st.set_page_config(
    page_title="AASTU AI Student Assistant",
    page_icon="🎓",
    layout="wide"
)

# PROFESSIONAL CSS
st.markdown("""
<style>
.stApp {
    background-color: #f4f7f5;
}
.main .block-container {
    padding-top: 2rem;
    max-width: 1100px;
}
.header-box {
    background: linear-gradient(120deg, #075b3b, #00845a);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.12);
}
.header-box h1 {
    color: white;
    font-size: 30px;
}
.header-box p {
    color: #e7f5ed;
    font-size: 16px;
}
.section-title {
    color: #075b3b;
    font-weight: bold;
    font-size: 21px;
}
div[data-testid="stChatMessage"] {
    background-color: white;
    border-radius: 14px;
    padding: 12px;
    border: 1px solid #e2ebe5;
}
.stButton button {
    background-color: #087348;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}
.stButton button:hover {
    background-color: #045532;
    color: white;
}
footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# LOAD CHATBOT
@st.cache_resource
def load_chatbot():
    return AASTUChatbot()

bot = load_chatbot()


# LOAD CSV DATASET
@st.cache_data
def load_questions():
    data = pd.read_csv(CSV_PATH, encoding="utf-8-sig")

    required = ["language", "question", "answer"]

    for column in required:
        if column not in data.columns:
            raise ValueError(
                f"CSV keessatti '{column}' column hin jiru."
            )

    data = data.dropna(subset=["language", "question"])
    data["language"] = data["language"].astype(str).str.strip()
    data["question"] = data["question"].astype(str).str.strip()

    if "category" not in data.columns:
        data["category"] = "General"

    data["category"] = (
        data["category"]
        .fillna("General")
        .astype(str)
        .str.strip()
    )

    return data


# NORMALIZE LANGUAGE NAMES
def normalize_language(value):
    value = " ".join(str(value).strip().casefold().split())

    aliases = {
        "english": "English",
        "en": "English",

        "afaan oromoo": "Afaan Oromoo",
        "oromo": "Afaan Oromoo",
        "afaan-oromoo": "Afaan Oromoo",
        "om": "Afaan Oromoo",

        "amharic": "Amharic",
        "amaric": "Amharic",
        "አማርኛ": "Amharic",
        "am": "Amharic"
    }

    return aliases.get(value, value)


# HEADER
col1, col2 = st.columns([1, 5])

with col1:
    if LOGO_PATH.exists():
        st.image(str(LOGO_PATH), width=130)
    else:
        st.markdown("## 🎓 AASTU")

with col2:
    st.markdown("""
    <div class="header-box">
        <h1>AASTU Bilingual Student Chatbot</h1>
        <p>Artificial Intelligence Student Support Assistant</p>
        <p>English | Afaan Oromoo | Amharic</p>
    </div>
    """, unsafe_allow_html=True)


# WELCOME SECTION
st.markdown(
    '<div class="section-title">🎓 Welcome to AASTU Student Support</div>',
    unsafe_allow_html=True
)

st.write(
    "Ask questions about AASTU student services using your preferred language."
)


# LANGUAGE SELECTION
language = st.selectbox(
    "🌐 Choose your language / Afaan filadhu / ቋንቋዎን ይምረጡ",
    ["English", "Afaan Oromoo", "Amharic"]
)


# TEXT LABELS
welcome = {
    "English": "Hello! Welcome to AASTU. How can I help you today?",
    "Afaan Oromoo": "Akkam! Gara AASTU dhuftan. Har'a maal irratti isin gargaaruu?",
    "Amharic": "ሰላም! ወደ AASTU እንኳን በደህና መጡ። እንዴት ልርዳዎት?"
}

input_labels = {
    "English": "Type your question here...",
    "Afaan Oromoo": "Gaaffii keessan asitti barreessi...",
    "Amharic": "ጥያቄዎን እዚህ ይጻፉ..."
}

clear_labels = {
    "English": "🗑️ Clear conversation",
    "Afaan Oromoo": "🗑️ Marii haqi",
    "Amharic": "🗑️ ውይይቱን አጽዳ"
}

browse_titles = {
    "English": "📚 Browse All Student Questions",
    "Afaan Oromoo": "📚 Gaaffilee Barattootaa Ilaali",
    "Amharic": "📚 የተማሪዎችን ጥያቄዎች ይመልከቱ"
}

search_labels = {
    "English": "Search questions...",
    "Afaan Oromoo": "Gaaffii barbaadi...",
    "Amharic": "ጥያቄዎችን ይፈልጉ..."
}


# CHAT HISTORY
if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_language" not in st.session_state:
    st.session_state.current_language = language

if st.session_state.current_language != language:
    st.session_state.messages = []
    st.session_state.current_language = language

if not st.session_state.messages:
    st.session_state.messages.append({
        "role": "assistant",
        "content": welcome[language]
    })


# DISPLAY CHAT HISTORY
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# QUESTION BROWSER FROM CSV
with st.expander(browse_titles[language], expanded=False):

    try:
        df = load_questions()

        # Match selected language
        df["normalized_language"] = df["language"].apply(
            normalize_language
        )

        language_data = df[
            df["normalized_language"] == language
        ].copy()

        st.write(
            f"Total questions in {language}: {len(language_data):,}"
        )

        if language_data.empty:
            st.warning(
                "Afaan filatame kanaan gaaffiin hin argamne. "
                "Maqaa afaanii CSV keessa jiru ilaali."
            )

            st.write(
                "Languages found in CSV:",
                sorted(df["language"].unique().tolist())
            )

        else:
            # CATEGORY FILTER
            categories = sorted(
                language_data["category"].dropna().unique().tolist()
            )

            selected_category = st.selectbox(
                "Select category",
                ["All Categories"] + categories,
                key=f"category_{language}"
            )

            if selected_category != "All Categories":
                language_data = language_data[
                    language_data["category"] == selected_category
                ]

            # SEARCH
            search_text = st.text_input(
                search_labels[language],
                key=f"search_{language}"
            )

            if search_text.strip():
                language_data = language_data[
                    language_data["question"].str.contains(
                        search_text.strip(),
                        case=False,
                        regex=False,
                        na=False
                    )
                ]

            # PAGINATION
            total_questions = len(language_data)
            page_size = 50

            total_pages = max(
                1,
                (total_questions + page_size - 1) // page_size
            )

            st.write(f"Matching questions: {total_questions:,}")

            selected_page = st.number_input(
                "Page number",
                min_value=1,
                max_value=total_pages,
                value=1,
                step=1,
                key=f"page_{language}"
            )

            start = (selected_page - 1) * page_size
            end = start + page_size

            page_data = language_data.iloc[start:end]

            st.caption(
                f"Showing {start + 1 if total_questions else 0} "
                f"to {min(end, total_questions)} "
                f"of {total_questions:,} questions."
            )

            # SCROLLABLE QUESTIONS
            with st.container(height=350, border=True):

                for row_index, row in page_data.iterrows():

                    question = str(row["question"])

                    if st.button(
                        f"💬 {question}",
                        key=f"question_{language}_{row_index}",
                        use_container_width=True
                    ):
                        st.session_state.quick_prompt = question
                        st.rerun()

    except FileNotFoundError:
        st.error(
            "faq_dataset.csv hin argamne. "
            "Faayila kana folder app.py keessa kaa'i."
        )

    except Exception as e:
        st.error(f"Dataset loading error: {e}")


# CHAT INPUT
prompt = st.chat_input(input_labels[language])


# USE SELECTED QUESTION
if "quick_prompt" in st.session_state:
    prompt = st.session_state.pop("quick_prompt")


# PROCESS QUESTION
if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        try:
            answer, score = bot.get_response(prompt, language)
            st.write(answer)

            with st.expander("Response similarity score"):
                st.write(round(score, 3))

        except Exception as e:
            answer = "Sorry, something went wrong. Please try again."
            st.error(str(e))

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()


# CLEAR BUTTON
if st.button(clear_labels[language]):
    st.session_state.messages = []
    st.rerun()


# FOOTER
st.divider()

st.markdown("""
<div style="text-align:center; padding:20px; color:#557064;">
    <b>AASTU Bilingual Student Chatbot</b><br>
    AI-Powered Student Support System<br>
    English • Afaan Oromoo • Amharic
</div>
""", unsafe_allow_html=True)
