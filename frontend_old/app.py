import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import requests
import json
import time
import re

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

from backend.graph.autopsy_graph import create_graph
from backend.pdf_generator import clean_pdf_text, generate_autopsy_pdf

@st.cache_resource
def get_graph():
    return create_graph()


# Page config for a specialized look
st.set_page_config(
    page_title="IdeaAutopsy | AI Assumption Buster",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Inter:wght@300;400;600&display=swap');

    :root {
        --primary: #ff4b4b;
        --bg: var(--background-color, #0e1117);
        --card-bg: var(--secondary-background-color, #161b22);
        --text: var(--text-color, #ffffff);
        --border: rgba(128, 128, 128, 0.2);
    }

    .main {
        background-color: var(--bg);
        color: var(--text);
        font-family: 'Inter', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Orbitron', sans-serif;
        color: var(--text) !important;
        letter-spacing: 2px;
    }

    .stTextArea textarea {
        background-color: var(--card-bg) !important;
        color: var(--text) !important;
        border: 1px solid var(--border) !important;
        border-radius: 8px !important;
        font-size: 16px !important;
    }

    .stButton button {
        background: linear-gradient(135deg, #ff4b4b 0%, #ff8080 100%) !important;
        color: white !important;
        font-weight: bold !important;
        border: none !important;
        padding: 12px 40px !important;
        border-radius: 50px !important;
        box-shadow: 0 4px 15px rgba(255, 75, 75, 0.3) !important;
        transition: all 0.3s ease !important;
        font-size: 16px !important;
        white-space: nowrap !important;
    }

    .stButton button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(255, 75, 75, 0.5) !important;
    }

    /* Custom Agent Cards */
    .agent-card {
        background-color: var(--card-bg);
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
        border-left: 4px solid var(--primary);
    }

    .agent-title {
        color: var(--primary);
        font-weight: 700;
        margin-bottom: 10px;
        display: flex;
        align-items: center;
        gap: 10px;
    }

    /* Survivability Score */
    .score-container {
        text-align: center;
        padding: 40px;
        background: radial-gradient(circle, rgba(255, 75, 75, 0.15) 0%, transparent 70%);
        border-radius: 50%;
        width: 300px;
        height: 300px;
        margin: 0 auto;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        border: 2px solid var(--border);
    }

    .score-value {
        font-size: 80px;
        font-weight: 900;
        font-family: 'Orbitron', sans-serif;
    }

    .verdict-text {
        font-style: italic;
        color: #8b949e;
        text-align: center;
        margin-top: 10px;
    }

    /* Layout tweaks */
    .stApp {
        max-width: 1200px;
        margin: 0 auto;
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: var(--bg) !important;
        border-right: 1px solid var(--border) !important;
    }
    
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stTextInput label {
        color: var(--text) !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
        opacity: 0.8;
    }

    [data-testid="stSidebar"] div[data-baseweb="select"] {
        background-color: var(--card-bg) !important;
        border: 1px solid var(--border) !important;
        border-radius: 8px !important;
    }

    .stTextArea textarea:focus, 
    [data-testid="stSidebar"] div[data-baseweb="select"]:focus-within,
    [data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
        border-color: var(--primary) !important;
        box-shadow: 0 0 0 1px var(--primary) !important;
    }

    [data-testid="stTextInput"] div[data-baseweb="input"] {
        background-color: var(--card-bg) !important;
        border: 1px solid var(--border) !important;
        border-radius: 8px !important;
    }

    [data-testid="stTextInput"] input {
        color: var(--text) !important;
        font-size: 16px !important;
        background-color: transparent !important;
    }

    [data-testid="InputInstructions"] {
        display: none !important;
    }

    /* Expander styling */
    div[data-testid="stExpander"] {
        background-color: var(--card-bg) !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        margin-bottom: 15px !important;
        overflow: hidden !important;
    }
    
    div[data-testid="stExpander"] details {
        border: none !important;
    }
    
    div[data-testid="stExpander"] summary {
        background-color: var(--card-bg) !important;
        padding: 15px 20px !important;
        font-family: 'Orbitron', sans-serif !important;
        font-size: 18px !important;
        color: var(--text) !important;
        border-bottom: 1px solid transparent !important;
    }
    
    div[data-testid="stExpander"] details[open] summary {
        border-bottom: 1px solid var(--border) !important;
    }
    
    div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
        padding: 20px !important;
        background-color: var(--bg) !important;
        color: var(--text) !important;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/wired/100/ff4b4b/heart-with-pulse.png", width=100)
    st.title("IDEA AUTOPSY")
    st.markdown("---")
    st.markdown("### 🗂️ Sample Ideas")
    
    samples = {
        "Tea Stall": "Me and 3 friends are planning to quit our ₹25LPA SDE jobs to open a premium tea stall in Pune near an IT park. We think the low overhead, high footfall, and growing chai culture means we can each earn ₹30LPA equivalent within 6 months.",
        "Crypto Bot": "I'm building a crypto trading bot that uses AI to predict 1% daily gains with 99% certainty. Trading on 10x leverage to maximize returns. Looking for $100k seed funding.",
        "Dropshipping": "Starting a dropshipping store for pet products. Plan to spend $500 on TikTok ads and hit $10k MRR by month 1. No inventory, no staff, just pure profit."
    }
    
    selected_sample = st.selectbox("Choose a sample idea:", ["Custom"] + list(samples.keys()))
    
    st.markdown("---")
    st.markdown("### 🔑 API Configuration")
    user_api_key = st.text_input("Enter your Groq API Key:", type="password", help="Your Groq API Key is required to run the autopsy.")
    
    st.markdown("---")
    st.info("Built with LangGraph + Groq + FastAPI")

# Main UI
st.markdown("<h1>IDEA AUTOPSY <span style='color:#ff4b4b'>BRUTAL</span> VERDICT</h1>", unsafe_allow_html=True)
st.markdown("<p style='color:#8b949e; font-size:18px;'>Paste your business concept. Our agents will try to destroy it.</p>", unsafe_allow_html=True)

if selected_sample != "Custom":
    input_text = samples[selected_sample]
else:
    input_text = ""

idea = st.text_area("Your Idea Here:", value=input_text, placeholder="Describe your plan in detail...", height=200)

run_button = st.button("RUN AUTOPSY")

if run_button:
    if not user_api_key.strip():
        st.error("🔑 Groq API Key is required! Please enter it in the sidebar to run the autopsy.")
    elif not idea.strip():
        st.error("The autopsy requires a body (an idea). Please provide one.")
    else:
        progress_bar = st.progress(0)
        progress_text = st.empty()
        
        # Simulated stages for "Impressive" loading
        stages = [
            "Summoning Logic Attacker...",
            "Deploying Numbers Destroyer...",
            "Activating Blind Spot Hunter...",
            "Consulting Reality Check Agent...",
            "Wait, the Judge is thinking...",
            "Finalizing the death certificate..."
        ]
        
        # Start API Call
        try:
            # We use a bit of a trick to show progress while waiting for the API
            # Ideally we'd use streaming, but for now we'll simulate the UX
            
            with st.status("🛠️ Agents are dissecting the idea...", expanded=True) as status:
                for i, stage in enumerate(stages):
                    progress_text.text(stage)
                    progress_bar.progress((i + 1) * 15)
                    time.sleep(0.5) # UX                 # Invoke the LangGraph directly in Streamlit!
                graph = get_graph()
                initial_state = {"idea": idea, "api_key": user_api_key.strip()}
                result = graph.invoke(initial_state)
                
                data = {
                    "logic_attack": clean_pdf_text(result.get("logic_attack", "")),
                    "numbers_attack": clean_pdf_text(result.get("numbers_attack", "")),
                    "blindspot_attack": clean_pdf_text(result.get("blindspot_attack", "")),
                    "reality_attack": clean_pdf_text(result.get("reality_attack", "")),
                    "judge_verdict": clean_pdf_text(result.get("judge_verdict", "")),
                    "survivability_score": result.get("survivability_score", 0)
                }
                
                status.update(label="✅ Autopsy Complete!", state="complete")
                progress_bar.progress(100)
                progress_text.empty()
                
                st.divider()
                
                # Top Section: Score & Judge
                score = data["survivability_score"]
                score_color = "#2ecc71" if score > 70 else "#f1c40f" if score > 40 else "#e74c3c"
                
                c1, c2 = st.columns([1, 2])
                with c1:
                    st.markdown(f"""
                        <div class="score-container">
                            <div style="color: #8b949e; font-size: 14px; margin-bottom: -10px;">SURVIVABILITY</div>
                            <div class="score-value" style="color: {score_color};">{score}</div>
                            <div style="color: #8b949e; font-size: 18px;">/ 100</div>
                        </div>
                    """, unsafe_allow_html=True)
                
                with c2:
                    st.markdown(f"### ⚖️ The Judge's Verdict")
                    st.markdown(f"""
                        <div style="background-color: var(--card-bg); color: var(--text); padding: 25px; border-radius: 12px; border: 1px solid var(--border);">
                            {re.sub(r'(survivability\s*score:)', r'<br><br><b>\1</b>', data['judge_verdict'], flags=re.IGNORECASE)}
                        </div>
                    """, unsafe_allow_html=True)
                
                st.divider()
                
                # Agent Reports in Grid
                st.markdown("### 🧬 Detailed Dissection")
                
                # Agent Reports in Expander dropdown sections
                with st.expander("🔍 LOGIC ATTACKER REPORT", expanded=True):
                    st.markdown(data['logic_attack'])
                    
                with st.expander("📉 NUMBERS DESTROYER REPORT", expanded=True):
                    st.markdown(data['numbers_attack'])
                    
                with st.expander("🌑 BLIND SPOT HUNTER REPORT", expanded=True):
                    st.markdown(data['blindspot_attack'])
                    
                with st.expander("🌍 REALITY CHECK REPORT", expanded=True):
                    st.markdown(data['reality_attack'])

                # Generate PDF bytes locally
                try:
                    pdf_payload = {
                        "idea": idea,
                        "logic_attack": data["logic_attack"],
                        "numbers_attack": data["numbers_attack"],
                        "blindspot_attack": data["blindspot_attack"],
                        "reality_attack": data["reality_attack"],
                        "judge_verdict": data["judge_verdict"],
                        "survivability_score": data["survivability_score"]
                    }
                    pdf_bytes = generate_autopsy_pdf(pdf_payload)
                except Exception as pdf_err:
                    pdf_bytes = None
                    st.error(f"Failed to generate PDF: {pdf_err}")
                
                if pdf_bytes:
                    st.download_button(
                        label="Download Full Autopsy Report (PDF)",
                        data=pdf_bytes,
                        file_name="idea_autopsy_report.pdf",
                        mime="application/pdf"
                    )
        except Exception as e:
            st.error(f"Autopsy failed: {e}")
