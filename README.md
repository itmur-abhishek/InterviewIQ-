Suppose you’re applying for an AI engineering internship and your résumé lists a news verification tool. Here’s an example of how you might use InterviewIQ to improve an answer.
[README(1) (1).md](https://github.com/user-attachments/files/36565276/README.1.1.md)
<h1 align="center">InterviewIQ</h1>

<p align="center">
  <strong>Practice explaining the projects on your résumé.</strong><br>
  Choose a target role, rehearse your answers, and see which details you left out.
</p>

<p align="center">
  <img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-306998?style=flat-square">
  <img alt="Streamlit" src="https://img.shields.io/badge/UI-Streamlit-DC3545?style=flat-square">
  <img alt="Groq" src="https://img.shields.io/badge/Inference-Groq-E45129?style=flat-square">
  <img alt="SQLite" src="https://img.shields.io/badge/Accounts-SQLite-155B84?style=flat-square">
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#practice-modes">Practice modes</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="#troubleshooting">Troubleshooting</a>
</p>

## A practice session

Suppose you’re applying for an **AI engineering internship** and your résumé lists a news verification tool. Here’s an example of how you might use InterviewIQ to improve an answer.

> **Question** — How did your system handle two credible sources that disagreed?
>
> **First attempt** — “We marked the claim as uncertain.”
>
> **What to add** — Explain the decision rule, the trade-off, and what the user saw.
>
> **Revised answer** — “When our sources disagreed, we showed both reports and marked the claim as uncertain. That meant fewer definitive answers, but readers could inspect the evidence before deciding what to trust.”

This example illustrates the kind of detail to practice. Actual questions and feedback depend on the role, résumé, and answers you provide.

## Quick start

Use **Python 3.12** and Git. You can explore the homepage and sample questions without API keys.

```bash
git clone https://github.com/itmur-abhishek/InterviewIQ-.git
cd InterviewIQ-
```

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

<details>
<summary><strong>macOS and Linux</strong></summary>

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

</details>

Open [localhost:8501](http://localhost:8501). Select **Sample questions** and switch between Projects, Teamwork, and Motivation to check that the interface works.

### Enable personalized practice

Create a file named `.env` beside [app.py](app.py). Add your [Groq API key](https://console.groq.com/keys). For video, also add a [Beyond Presence](https://docs.bey.dev/) key.

```dotenv
GROQ_API_KEY="replace_with_your_groq_key"
# Uncomment the next line for video interviews
# BEY_API_KEY="replace_with_your_beyond_presence_key"
```

Restart Streamlit after saving. Select **Try demo** to continue as a guest, enter a target role, and upload a PDF with at least 100 characters of selectable text. The upload limit is **5 MB**.

> [!IMPORTANT]
> Guest mode skips registration. It still uses the configured API keys for personalized interviews. Keep `.env`, `.streamlit/secrets.toml`, and `users.db` out of Git.

## Practice modes

| Mode | Experience | Requirements |
| --- | --- | --- |
| Homepage preview | Browse three example questions and coaching tips | No account or keys |
| Text interview | Answer three questions generated from your résumé and role | Groq API key |
| Video demo | Speak with an avatar about your education and a project | Both keys, microphone access, and available avatar minutes |

> [!WARNING]
> **Use text mode for scored practice.** The video demo asks two fixed questions, while the scorer expects the three generated questions. The scorecard may mark answers as missing even when you answered both video prompts.

### Reading your scorecard

- **Interview score** — Review the overall score out of 100, then expand each question for its score out of 10, an answer summary, and missing details.
- **Résumé fit** — Check the estimated match to the target role and review the skills the model identified as gaps.
- **Next project** — Get a project suggestion designed for two to four weeks of practice.

The scoring rubric focuses on relevance, examples, and depth. It excludes accent and speaking confidence. Treat scores as coaching estimates rather than hiring predictions.

## Architecture

```mermaid
flowchart TD
    A["Role and PDF résumé"] --> B["Extract text with pypdf"]
    B --> C["Groq generates three questions"]
    C --> D{"Practice mode"}
    D -->|Text| E["Three typed answers"]
    D -->|Video| F["Beyond Presence · two fixed prompts"]
    F --> G["Session transcript"]
    E --> H["Groq scores against generated questions"]
    G --> H
    H --> I["Scorecard and project suggestion"]
```

| File | Responsibility |
| --- | --- |
| [app.py](app.py) | Streamlit session state, interview steps, and scorecard |
| [ai_helpers.py](ai_helpers.py) | Question generation and structured scoring with `openai/gpt-oss-120b` via Groq |
| [avatar.py](avatar.py) | Video agent setup, minute checks, and transcript retrieval |
| [utils.py](utils.py) | PDF extraction, input cleanup, and credential lookup |
| [auth.py](auth.py) | Registration and sign-in with local SQLite storage |
| [landing.py](landing.py) · [home.html](assets/home.html) | Homepage layout, sample questions, and navigation |

### Data handling

The app extracts PDF text locally and sends résumé text and the target role to Groq. Scoring also sends the questions and typed answers or video transcript. Video sessions use Beyond Presence and include the candidate’s name and role. Remove unnecessary personal details from your résumé before uploading it.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Missing `GROQ_API_KEY` | Confirm the filename is exactly `.env`, beside `app.py`. Restart Streamlit after editing. |
| PDF text cannot be read | Export a text-based PDF. Scanned pages need OCR before upload. |
| Video unavailable | Check the Beyond Presence key, remaining minutes, and microphone permissions. Text practice is available with Groq alone. |
| Login or demo does not open | Allow the app to open a new browser tab. |

## Contributing

Start with a reproducible example. Include your Python version, operating system, interview mode, and expected behavior. Use a fictional résumé and remove credentials from logs and screenshots.

A useful first contribution is to pass the same generated questions to the video agent and scorer, then test that each transcript answer maps to the correct question.

---

Built by [Abhishek Sharma](https://github.com/itmur-abhishek)
