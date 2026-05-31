# 🎯 AI Resume Analyser

> Instantly analyse your resume against any job description using Google Gemini AI. Get a match score, missing keywords, skill gaps, and a rewritten summary — in seconds.

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35-red?logo=streamlit)
![Gemini](https://img.shields.io/badge/Google%20Gemini-AI-orange?logo=google)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🖥️ Live Demo

> Paste your resume + any job description → get instant AI analysis

![Demo Screenshot](assets/screenshot.png)

---

## ✨ Features

| Feature | Description |
|---|---|
| 📊 **Match Score** | 0–100 score showing how well your resume fits the JD |
| 🔑 **Keyword Analysis** | Keywords you have ✅ vs keywords you're missing ❌ |
| 🚨 **Skill Gap Detection** | Specific skills the JD requires that aren't on your resume |
| ✏️ **Resume Improvements** | Actionable bullet-point suggestions |
| 🔄 **AI Rewritten Summary** | Gemini rewrites your profile summary for the specific role |
| 🎤 **Interview Tips** | Tailored tips based on your resume + the JD |
| 📅 **Action Plan** | Today / This week / Before interview checklist |

---

## 🚀 Quick Start

### 1. Clone the repo

```bash
git clone https://github.com/vigneshd0102/ai-resume-analyser.git
cd ai-resume-analyser
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Get your FREE Gemini API key

1. Go to **[aistudio.google.com](https://aistudio.google.com)**
2. Sign in with your Google account
3. Click **"Get API Key"** → **"Create API Key"**
4. Copy the key (starts with `AIza...`)

> ✅ 100% Free · No credit card · 15 RPM on free tier

### 4. Run the app

```bash
streamlit run app.py
```

5. Open **http://localhost:8501** in your browser
6. Paste your API key in the sidebar
7. Paste your resume and job description
8. Click **Analyse Now** 🚀

---

## 🗂️ Project Structure

```
ai-resume-analyser/
│
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── assets/
    └── screenshot.png  # Demo screenshot
```

---

## 🧠 How it works

```
User pastes Resume + JD
         │
         ▼
  Build structured prompt
         │
         ▼
  Google Gemini 1.5 Flash API
         │
         ▼
  Parse JSON response
         │
         ▼
  Display: Score · Keywords · Gaps · Tips · Rewritten Summary
```

1. Resume and JD text are sent to **Gemini 1.5 Flash** with a structured prompt
2. Gemini returns a JSON object with scores, keywords, gaps, and suggestions
3. Streamlit renders everything in a clean, interactive dashboard

---

## 📦 Dependencies

```
streamlit==1.35.0          # Web UI framework
google-generativeai==0.7.2  # Google Gemini SDK
```

---

## 💡 Use cases

- **Job seekers** — check fit before applying
- **Freshers** — understand what skills to add
- **Career switchers** — identify gaps for new roles
- **Resume writers** — validate optimisation

---

## 🙋 Author

**Vignesh D**  
ECE Graduate · Embedded Systems & IoT · 2 Patents  
[LinkedIn](https://linkedin.com/in/vigneshd03) · [GitHub](https://github.com/vigneshd0102)

---

## 📄 License

MIT — free to use, modify, and distribute.
