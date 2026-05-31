import streamlit as st
import json, re
from datetime import datetime
from groq import Groq

st.set_page_config(page_title="AI Resume Analyser", page_icon="🎯", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
.main-title{font-size:2.2rem;font-weight:700;background:linear-gradient(90deg,#1A56A0,#4F8ED4);
-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:.2rem}
.subtitle{color:#6B7280;font-size:1rem;margin-bottom:2rem}
.score-box{background:linear-gradient(135deg,#1A56A0,#2D7DD2);border-radius:16px;padding:1.5rem;
text-align:center;color:white;margin-bottom:1rem}
.score-number{font-size:3.5rem;font-weight:800;line-height:1}
.score-label{font-size:.85rem;opacity:.85;margin-top:.3rem}
.metric-card{background:#F8FAFC;border:1px solid #E2E8F0;border-radius:12px;padding:1rem;margin-bottom:.75rem}
.keyword-hit{display:inline-block;background:#D1FAE5;color:#065F46;border-radius:6px;padding:3px 10px;margin:3px;font-size:.82rem;font-weight:500}
.keyword-miss{display:inline-block;background:#FEE2E2;color:#991B1B;border-radius:6px;padding:3px 10px;margin:3px;font-size:.82rem;font-weight:500}
.section-header{font-size:1.1rem;font-weight:600;color:#1E293B;border-left:3px solid #1A56A0;padding-left:.6rem;margin:1.2rem 0 .6rem 0}
.tip-box{background:#EFF6FF;border:1px solid #BFDBFE;border-radius:10px;padding:.75rem 1rem;margin:.5rem 0;font-size:.88rem;color:#1E40AF}
.warning-box{background:#FFFBEB;border:1px solid #FDE68A;border-radius:10px;padding:.75rem 1rem;margin:.5rem 0;font-size:.88rem;color:#92400E}
.api-box{background:#F0FDF4;border:1px solid #BBF7D0;border-radius:10px;padding:1rem;margin:.5rem 0;font-size:.88rem;color:#14532D}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Setup")
    st.markdown("""
    <div class="api-box">
    <b>Get FREE API key (2 mins):</b><br><br>
    1. Go to <b>console.groq.com</b><br>
    2. Sign up with Gmail (free)<br>
    3. Click <b>"API Keys"</b> on left sidebar<br>
    4. Click <b>"Create API Key"</b><br>
    5. Give it any name → Create<br>
    6. Copy the key (starts with gsk_...)<br>
    7. Paste it below<br><br>
    ✅ Free · No credit card · No rate limit issues
    </div>
    """, unsafe_allow_html=True)

    api_key = st.text_input("Groq API Key", type="password", placeholder="gsk_...", help="Free at console.groq.com")
    if api_key:
        if api_key.startswith("gsk_"):
            st.success("✅ Key looks correct")
        else:
            st.warning("⚠️ Key should start with gsk_")

    st.markdown("---")
    st.markdown("**Built by Vignesh D**  \n[GitHub](https://github.com/vigneshd0102)")

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown('<div class="main-title">🎯 AI Resume Analyser</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Paste your resume + any job description → instant AI match score, keyword gaps, and improvement plan.</div>', unsafe_allow_html=True)

# ── Inputs ────────────────────────────────────────────────────────────────────
c1, c2 = st.columns(2)
with c1:
    st.markdown("### 📄 Your Resume")
    resume_text = st.text_area("Resume", height=320,
        placeholder="Paste your full resume text here...\n\nExample:\nVignesh D\nECE Graduate 2026\n\nSKILLS\nPython, C, ESP32, AWS IoT...\n\nEXPERIENCE\nCloud IoT Intern | SBV Technologies...",
        label_visibility="collapsed")
with c2:
    st.markdown("### 💼 Job Description")
    jd_text = st.text_area("JD", height=320,
        placeholder="Paste the job description here...\n\nExample:\nSoftware Engineer - Infinite Computer Solutions\n\nRequirements:\n- Python or Java\n- REST API development\n- SQL / databases\n- Cloud (AWS/Azure)\n- Good communication skills",
        label_visibility="collapsed")

st.markdown("<br>", unsafe_allow_html=True)
_, bc, _ = st.columns([2,1,2])
with bc:
    go = st.button("🚀 Analyse Now", use_container_width=True, type="primary")

# ── Helpers ───────────────────────────────────────────────────────────────────
def analyse(api_key, resume, jd):
    client = Groq(api_key=api_key)
    prompt = f"""You are an expert recruiter and career coach.
Analyse the resume against the job description below.

RESUME:
{resume}

JOB DESCRIPTION:
{jd}

Return ONLY a valid JSON object — no markdown, no code fences, no explanation. Pure JSON only.
Use this exact structure:
{{
  "match_score": <integer 0-100>,
  "verdict": "<one clear sentence overall verdict>",
  "strengths": ["<strength 1>","<strength 2>","<strength 3>"],
  "missing_skills": ["<missing skill 1>","<missing skill 2>","<missing skill 3>"],
  "matched_keywords": ["<keyword found in both>","<keyword 2>","<keyword 3>","<keyword 4>","<keyword 5>"],
  "missing_keywords": ["<keyword in JD not in resume>","<keyword 2>","<keyword 3>","<keyword 4>"],
  "improvements": ["<specific actionable improvement 1>","<improvement 2>","<improvement 3>"],
  "interview_tips": ["<interview tip 1>","<tip 2>"],
  "rewritten_summary": "<rewritten 3-4 sentence professional summary targeting this specific JD>"
}}"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=1500,
    )
    raw = response.choices[0].message.content.strip()
    # strip any accidental markdown fences
    raw = re.sub(r'^```json\s*', '', raw)
    raw = re.sub(r'^```\s*', '', raw)
    raw = re.sub(r'\s*```$', '', raw)
    return json.loads(raw)

def score_color(s):
    if s >= 75: return "#059669"
    if s >= 50: return "#D97706"
    return "#DC2626"

def score_label(s):
    if s >= 80: return "Excellent Match 🎉"
    if s >= 65: return "Good Match ✅"
    if s >= 50: return "Moderate Match ⚠️"
    return "Low Match ❌"

# ── Run ───────────────────────────────────────────────────────────────────────
if go:
    if not api_key or not api_key.startswith("gsk_"):
        st.error("⚠️ Please enter your Groq API key (starts with gsk_) in the sidebar. Get one free at console.groq.com")
        st.stop()
    if not resume_text or len(resume_text.strip()) < 50:
        st.error("⚠️ Please paste your resume text.")
        st.stop()
    if not jd_text or len(jd_text.strip()) < 30:
        st.error("⚠️ Please paste the job description.")
        st.stop()

    with st.spinner("🤖 AI is reading your resume... (5–10 seconds)"):
        try:
            data = analyse(api_key, resume_text, jd_text)
        except json.JSONDecodeError:
            st.error("⚠️ AI returned unexpected format. Click Analyse Now once more.")
            st.stop()
        except Exception as e:
            err = str(e)
            if "invalid_api_key" in err or "auth" in err.lower():
                st.error("❌ Invalid API key. Copy it again from console.groq.com → API Keys.")
            elif "rate" in err.lower():
                st.error("❌ Rate limit hit. Wait 10 seconds and try again.")
            else:
                st.error(f"❌ Error: {err}")
            st.stop()

    st.success("✅ Analysis complete!")
    st.markdown("---")

    # ── Score block ───────────────────────────────────────────────────────────
    score = int(data.get("match_score", 0))
    col_score, col_verdict = st.columns([1, 2])
    with col_score:
        st.markdown(f"""
        <div class="score-box">
          <div class="score-number">{score}%</div>
          <div class="score-label">{score_label(score)}</div>
        </div>""", unsafe_allow_html=True)
        st.progress(score / 100)
        st.markdown(f"**{score} / 100**")
    with col_verdict:
        st.markdown('<div class="section-header">📋 Verdict</div>', unsafe_allow_html=True)
        st.markdown(f"> {data.get('verdict','')}")
        st.markdown('<div class="section-header">💪 Strengths</div>', unsafe_allow_html=True)
        for s in data.get("strengths", []):
            st.markdown(f"✅ {s}")

    st.markdown("---")

    # ── Keywords ──────────────────────────────────────────────────────────────
    st.markdown('<div class="section-header">🔑 Keyword Analysis</div>', unsafe_allow_html=True)
    kc1, kc2 = st.columns(2)
    with kc1:
        st.markdown("**✅ Keywords You Already Have**")
        hits = data.get("matched_keywords", [])
        st.markdown("".join([f'<span class="keyword-hit">{k}</span>' for k in hits]) if hits else "_None matched_", unsafe_allow_html=True)
    with kc2:
        st.markdown("**❌ Missing Keywords — add these to your resume**")
        miss = data.get("missing_keywords", [])
        st.markdown("".join([f'<span class="keyword-miss">{k}</span>' for k in miss]) if miss else "_Great coverage!_", unsafe_allow_html=True)

    st.markdown("---")

    # ── Gaps + improvements ───────────────────────────────────────────────────
    gc1, gc2 = st.columns(2)
    with gc1:
        st.markdown('<div class="section-header">🚨 Skill Gaps</div>', unsafe_allow_html=True)
        for g in data.get("missing_skills", []):
            st.markdown(f'<div class="warning-box">⚠️ {g}</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-header">🎤 Interview Tips</div>', unsafe_allow_html=True)
        for t in data.get("interview_tips", []):
            st.markdown(f'<div class="tip-box">💡 {t}</div>', unsafe_allow_html=True)
    with gc2:
        st.markdown('<div class="section-header">✏️ Resume Improvements</div>', unsafe_allow_html=True)
        for i, imp in enumerate(data.get("improvements", []), 1):
            st.markdown(f'<div class="metric-card"><b>{i}.</b> {imp}</div>', unsafe_allow_html=True)

    st.markdown("---")

    # ── Rewritten summary ─────────────────────────────────────────────────────
    st.markdown('<div class="section-header">🔄 AI-Rewritten Summary — copy this into your resume</div>', unsafe_allow_html=True)
    rw = data.get("rewritten_summary", "")
    if rw:
        st.markdown(f'<div style="background:#F0FDF4;border:1px solid #BBF7D0;border-radius:12px;padding:1rem 1.25rem;font-size:.95rem;line-height:1.7;color:#14532D;">{rw}</div>', unsafe_allow_html=True)
        st.code(rw, language=None)

    st.markdown("---")

    # ── Action plan ───────────────────────────────────────────────────────────
    st.markdown('<div class="section-header">📅 Your Action Plan</div>', unsafe_allow_html=True)
    a1, a2, a3 = st.columns(3)
    gaps = data.get("missing_skills", [])
    with a1:
        st.markdown("**Today**")
        st.markdown("- Copy the rewritten summary into your resume")
        st.markdown("- Add missing keywords to your skills section")
        if gaps: st.markdown(f"- Start learning: **{gaps[0]}**")
    with a2:
        st.markdown("**This week**")
        st.markdown("- Build one project using a missing skill")
        st.markdown("- Push all projects to GitHub with README files")
        if len(gaps) > 1: st.markdown(f"- Practice: **{gaps[1]}**")
    with a3:
        st.markdown("**Before interview**")
        st.markdown("- Explain each project in 90 seconds out loud")
        st.markdown("- Research Infinite Computer Solutions services")
        st.markdown("- Prepare 2 smart questions for the interviewer")

    st.markdown(f"<br><sub>Generated: {datetime.now().strftime('%d %b %Y, %I:%M %p')}</sub>", unsafe_allow_html=True)
