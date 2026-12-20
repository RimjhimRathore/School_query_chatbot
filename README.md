# School AI Chatbot — Class 12 AI Project

A single-Python-file school chatbot built with Python, Streamlit, and the Google Gemini API.

## Project files

- `app.py` — complete application: school data, prompt, Gemini connection, chat history, and interface.
- `.env` — your private Gemini API key (create this by copying `.env.example`).
- `requirements.txt` — Python dependencies.

## 1. Requirements

- Windows 10/11, macOS, or Linux
- Python 3.10 or newer
- Internet connection
- A Gemini API key from Google AI Studio: https://aistudio.google.com/apikey

## 2. Open the project

Extract the ZIP file. Open the extracted `School_AI_Chatbot` folder in VS Code.

## 3. Create and activate a virtual environment (Windows CMD)

```cmd
python -m venv venv
venv\Scripts\activate
```

If you use PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

## 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 5. Configure your API key

1. Make a copy of `.env.example` in the same folder.
2. Rename the copy to `.env` (the filename must be exactly `.env`, not `.env.txt`).
3. Open `.env` and replace the placeholder with your real key:

```env
GEMINI_API_KEY=your_real_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Keep `.env private. Do not share it or upload it to GitHub.

## 6. Add your school's information

Open `app.py` and edit the `SCHOOL_DATA` section near the top.
Replace the sample school name, principal, timings, subjects, facilities, admission documents, and contact details with verified information from your school.

Do not submit the sample information as if it were real.

## 7. Run the chatbot

```bash
streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`. Open it in your browser.

## 8. Test questions

- What are the school timings?
- Which facilities are available?
- Which subjects are offered in Class 12?
- हमारे स्कूल का समय क्या है?
- What is the admission process?

Ask a question about information that is not in `SCHOOL_DATA` too. The assistant should say that the school-specific information is unavailable.

## Notes

- Gemini API availability, model names, quotas, and pricing can change. If the configured model is unavailable for your API account, check the current model list in Google AI Studio / Gemini API documentation and update `GEMINI_MODEL` in `.env`.
- The chatbot sends the school information and recent conversation messages to Gemini. Do not put private student records, passwords, or confidential school information in this project.
- Generative AI can make mistakes. Verify official answers before relying on them.
