import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# --------------------------------------------------
# 1. Configuration
# --------------------------------------------------
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()

st.set_page_config(
    page_title="School AI Assistant",
    page_icon="🏫",
    layout="centered"
)

# --------------------------------------------------
# 2. School information
# Replace the sample details with your school's
# verified information before using the chatbot.
# --------------------------------------------------
SCHOOL_DATA = """
School Name: Sharda Vidya Mandir
Location: Sehore, Madhya Pradesh
Principal: Mrs. Anita Upadhyay
School Timings: 8:30 AM to 2:00 PM
Working Days: Monday to Saturday
Classes: Nursery to Class 12

Facilities:
- Library
- Computer Laboratory
- Science Laboratory
- Sports Ground
- Smart Classrooms

Class 12 Subjects:
- Physics
- Chemistry
- Mathematics
- Biology
- English
- Artificial Inteligence
- Accountancy
- Economics
- Business
- Hindi

Admission Documents:
- Previous Class Marksheet
- Transfer Certificate
- Birth Certificate
- Passport Size Photographs

Contact:
Email: svmschool@gmail.com
Phone: 1600234566

Fees: Contact the school office for the latest fee structure.
"""

SYSTEM_PROMPT = f"""
You are a friendly and helpful School AI Assistant.
You help students, parents, and teachers with school-related
questions and basic educational questions.

Verified school information:
{SCHOOL_DATA}

Rules:
1. Reply in the language used by the student, including Hindi
   or English where possible.
2. Keep answers clear, polite, and suitable for school students.
3. For official school facts, use only the information above.
4. Never invent school fees, dates, timings, staff details,
   phone numbers, or policies.
5. If a school-specific answer is not in the information,
   say that it is not available and ask the user to contact
   the school office.
6. You may answer general academic questions, but do not
   present general knowledge as official school information.
"""

# --------------------------------------------------
# 3. Gemini client
# --------------------------------------------------
@st.cache_resource
def get_gemini_client(api_key: str):
    return genai.Client(api_key=api_key)


def generate_response(question: str, history: list[dict]) -> str:
    """Send the conversation and current question to Gemini."""
    client = get_gemini_client(API_KEY)

    contents = []
    for message in history[-10:]:
        contents.append({
            "role": message["role"],
            "parts": [{"text": message["content"]}]
        })

    contents.append({
        "role": "user",
        "parts": [{"text": question}]
    })

    response = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config={
            "system_instruction": SYSTEM_PROMPT,
            "temperature": 0.3
        }
    )

    answer = getattr(response, "text", None)
    if not answer:
        return "Sorry, I couldn't generate an answer. Please try again."
    return answer


# --------------------------------------------------
# 4. User interface
# --------------------------------------------------
st.title("🏫 Sharda School AI Assistant")
st.write(
    "Welcome! Ask me about school timings, admissions, "
    "facilities, subjects, or general academic topics."
)
st.caption("Powered by Google Gemini Generative AI")

if not API_KEY:
    st.error(
        "Gemini API key not found. Open the `.env` file, add "
        "your key after GEMINI_API_KEY=, save it, and restart "
        "the application."
    )
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.subheader("About this project")
    st.write("A Class 12 Artificial Intelligence project using Python, Streamlit, and Gemini.")
    st.caption(f"Gemini model: {MODEL}")
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Display conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Suggested questions
if not st.session_state.messages:
    st.markdown("**Try asking:**")
    st.markdown(
        "- What are the school timings?\n"
        "- Which facilities are available?\n"
        "- Where is school located?\n"
        "- Which documents are needed for class 12?"
    )

question = st.chat_input("Type your question here...")

if question:
    previous_history = st.session_state.messages.copy()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = generate_response(question, previous_history)
                st.markdown(answer)
            except Exception as exc:
                answer = (
                    "Sorry, I couldn't process your request. "
                    "Please check your internet connection, API key, "
                    "and Gemini API access, then try again."
                )
                st.error(answer)
                # Detailed error is printed in the terminal, not shown
                # to users because it may contain implementation details.
                print(f"Gemini API error: {exc}")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

st.divider()
st.caption("Class 12 Artificial Intelligence Project | Made by Ananya,Urvashi,Adiba,Sakshi,Himanshi")
