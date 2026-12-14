# EmoCare AI — Emotional AI Capstone

A free, educational prototype of a text-based emotional-wellness chatbot.

## Run on Windows
1. Install Python 3.10 or newer from https://www.python.org/downloads/ (select **Add Python to PATH**).
2. Open Command Prompt in this folder.
3. Run:
   ```bash
   python -m pip install -r requirements.txt
   python -m streamlit run app.py
   ```
4. Streamlit opens the app in your browser. If it does not, open the local URL printed in Command Prompt (usually http://localhost:8501).

## Features
- Keyword-based text-tone estimation: sadness, stress, frustration, anxiety-like language, happiness, or neutral.
- Empathetic response templates.
- Session-only mood check-ins.
- Basic safety phrase check that encourages immediate human support.
- Clear-session control.

## Important limitations
- This is not a clinical tool, therapist, diagnostic system, or emergency service.
- Keyword matching can misunderstand context, sarcasm, spelling, negation, and mixed emotions.
- The safety phrase check is limited and cannot reliably detect every urgent situation.
- Do not enter identifying or sensitive information.
- Do not use the app to make healthcare decisions.

## Project structure
- `app.py` — Streamlit application
- `requirements.txt` — free Python dependency
- `Project_Report.pdf` — capstone report
- `Presentation_Slides.pdf` — presentation
- `Demo_Script.txt` — narration and demo steps
- `Test_Cases.csv` — suggested manual tests

## Cost
The application code uses Python and Streamlit and does not require paid APIs, API keys, or a subscription. Internet access may be needed once to install Streamlit.
