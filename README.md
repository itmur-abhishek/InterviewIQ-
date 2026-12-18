# AI Interviewer

Open the extracted ai-interviewer-main folder in VS Code. Use Python 3.12 and run these commands from the project folder in PowerShell.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open http://localhost:8501 in your browser. The homepage, sample questions and account screens work without credentials. The login, signup and demo actions open a new tab.

## Live interviews

Copy .env.example to .env in the project folder, fill in your keys and restart Streamlit. Keep the file private.

- GROQ_API_KEY enables personalized questions and scoring. Use a PDF with selectable text (at least 100 characters, up to 5 MB). Try demo skips account creation but still uses the configured AI services.
- BEY_API_KEY enables the Beyond Presence video interviewer. Video requires available minutes and microphone access. Text practice uses Groq.

The homepage portrait is an illustration. The live avatar depends on the provider. Account data uses local SQLite. Review data handling and service limits before public deployment.

## Frontend

Edit assets/home.html for layout, styling and sample questions. landing.py embeds the homepage and its local image in Streamlit. auth.py contains the account screens. app.py contains interview steps and the scorecard. Streamlit is pinned to the tested version because the app uses the legacy components API.
