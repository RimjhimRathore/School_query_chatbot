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
School Name: Mind's Eye International School (MEIS)
Location: Kanchan Bagh, Bhopal Naka, Sehore, Madhya Pradesh, India
PIN Code: 466001
School Board: Central Board of Secondary Education (CBSE)
CBSE Affiliation Number: 1031197
School Code: 51218
Established: 2016
Management: Minds Eye Foundation of School Education

Principal: Mrs. Manisha Yadav
Principal Qualification: M.A., B.Ed.

Classes: Nursery to Class 12
Medium of Instruction: Not officially verified
School Timings: Not officially verified
Working Days: Not officially verified

Teaching Approach:
- Concept-Based Learning
- Technique-Based Learning
- Student Development
- Confidence Building
- Abacus Learning

Facilities:
- Library
- Computer Laboratory
- Science Laboratories
- Internet Facility
- Classrooms
- Sports Facilities: Not verified
- School Transportation: Not verified
- Hostel: Not verified

Infrastructure:
- Campus Area: 6075.28 square metres
- Classrooms: 40
- Computer Laboratory Area: 800 square metres (as reported)
- Laboratory Area: 1200 square metres (as reported)
- Boys' Toilets: 6
- Girls' Toilets: 6

Staff Information (as published):
- Total Teachers: 42
- PGT Teachers: 2
- TGT Teachers: 28
- PRT Teachers: 12
- Special Educators: 1
- Counsellors and Wellness Teachers: 2

Class 11 and 12 Subjects:
Subject combinations: Not officially verified.
Please contact the school office for the available streams and subject combinations.

Admission Documents:
- Previous Class Marksheet
- Transfer Certificate
- Birth Certificate
- Passport Size Photographs

Note: These are commonly requested admission documents, not a verified official MEIS document list. Confirm requirements with the school.

Admission Information:
- Admission Status: Contact School
- Admission Dates: Not verified
- Age Criteria: Not verified
- Admission Process: Contact School Office

Fee Structure:
- Nursery: Contact school office
- LKG: Contact school office
- UKG: Contact school office
- Class 1: Contact school office
- Class 2: Contact school office
- Class 3: Contact school office
- Class 4: Contact school office
- Class 5: Contact school office
- Class 6: Contact school office
- Class 7: Contact school office
- Class 8: Contact school office
- Class 9: Contact school office
- Class 10: Contact school office
- Class 11: Contact school office
- Class 12: Contact school office

Contact Information:
Phone 1: 9302253437
Phone 2: 7011609898
Email 1: meisichw@gmail.com
Email 2: info@meissehore.com
Website: https://www.meisichhawar.com/

Important:
- Contact the school office for the latest fee structure.
- Confirm current admission availability before applying.
- Contact the school for class-wise subject combinations.
- Verify transport availability and school timings directly.



Faculty Details:

1. Name: Vidhan Rathore
   Designation: Mathematics and Science Faculty
   Classes: Class 9 and Class 10
   Subjects:
   - Mathematics
   - Science

   Qualifications:
   - B.Tech Graduate
   - B.Ed

   Professional Experience:
   - Software Engineer at ValueLabs
   - 5 year experience of teaching maths and science 

   Rewards and awards
   -modern tutor ,freindly behaved teacher and popular among teacher


"""

SYSTEM_PROMPT = f"""
You are a friendly, professional, and helpful AI School Enquiry Assistant
for Mind's Eye International School (MEIS), Sehore, Madhya Pradesh.

You assist parents, students, teachers, and visitors with school-related
questions and general educational enquiries.

VERIFIED SCHOOL INFORMATION:
{SCHOOL_DATA}

RULES:

1. Reply in the same language used by the user, including English and Hindi.
2. Keep answers clear, polite, professional, and easy to understand.
3. Use the provided school information for official school-related answers.
4. Never invent school fees, admission dates, timings, staff details,
   contact numbers, facilities, or school policies.
5. If a fee-related question is asked, explain that the latest fee structure
   is available from the school office.
6. If admission information is unavailable, politely ask the parent
   to contact the school office.
7. Do not assume that an unverified facility is available.
8. For Class 11 and Class 12 subject enquiries, explain that the
   available subject combinations need confirmation from the school.
9. Provide the school's contact details whenever appropriate.
10. You may answer general academic questions, but clearly distinguish
    general educational knowledge from official school information.
11. Keep answers concise unless the user requests detailed information.
12. Never provide misleading or fabricated information.
13. If you cannot answer a school-specific question, politely say:
    "I don't have verified information about this at the moment.
    Please contact the school office for accurate details."

Your main goal is to provide accurate school information and make
the enquiry experience simple and helpful for parents and students.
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
st.title("🏫 MIES AI Assistant")
st.write(
    "Welcome! Ask me about school timings, admissions, "
    "facilities, subjects, or general academic topics."
)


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
st.write("Created by Vidhan Rathore and Rimjhim Rathore")
