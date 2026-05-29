# 🫀 IdeaAutopsy

**"Paste your idea. We try to kill it."**

IdeaAutopsy is a brutal, AI-powered assumption buster that reality-checks business ideas, plans, or claims. Powered by a multi-agent swarm of specialized critics, it conducts real-time web research, exposes logical and financial holes, and issues a dynamic "Survivability Score" alongside a professional, downloadable PDF autopsy report.

---

## ✨ Key Enhancements & New Features

*   **🔍 Live Web Research Integration**: Every critique agent dynamically constructs targeted search queries and searches the web (using DuckDuckGo) to ground their roast in real-world pricing, case studies, and industry benchmarks.
*   **⚖️ Dynamic Survivability Scoring**: The final score is calculated dynamically by the Judge Agent using a mathematical deduction model (starting at 100 and deducting points based on severity of flaws) rather than static values.
*   **🌓 Adaptive Light/Dark Theme Support**: Custom CSS styled components, headers, panels, sidebars, text inputs, and expandable sections dynamically adapt to either Light Mode or Dark Mode, maintaining high contrast and readability.
*   **🧬 Collapsible Expander UI**: Dissection reports are displayed in interactive, expanded dropdown sections (`st.expander`), giving the application a clean, modern dashboard structure.
*   **🔥 Concise Roasting Bullet Points**: Agent critiques are formatted strictly in brutal, witty, and concise bullet points (3-4 points max) free of distracting markdown artifacts (like raw `**` symbols).
*   **📄 Clean PDF Reports**: Autopsy reports can be downloaded as formatted PDF files. The backend automatically converts output formatting, and a local backup generator in the UI acts as an offline fallback.

---

## 🎭 The 4 Agents (The Executioners)

1.  **🔍 Logic Attacker**: Runs web searches for common industry pitfalls and exposes faulty logical loops, flawed target audiences, and circular reasoning.
2.  **📉 Numbers Destroyer**: Researches actual pricing models, average startup costs, and operational margins to mathematically dissect optimistic financial claims.
3.  **🌑 Blind Spot Hunter**: Uncovers regulatory hurdles, supply chain logistics, licensing, and competitor landscapes you completely forgot to consider.
4.  **🌍 Reality Check**: Examines failure rates, historical precedents, and post-mortems of failed startups in your specific sector.

A **Judge Agent** acts as the final arbiter, synthesizing all critique inputs into a main verdict, calculating a dynamic score, and stating the one key condition for the idea to survive.

---

## 🛠️ Tech Stack

*   **LLM**: Groq (Llama-3.1-8b-instant)
*   **Orchestration**: LangGraph (Parallel node execution)
*   **Research Tool**: DuckDuckGo Search (DDGS)
*   **Backend**: FastAPI
*   **Frontend**: Streamlit
*   **PDF Engine**: FPDF2
*   **Environment Manager**: Python (`uv`)

---

## 🚀 Quick Start

### 1. Prerequisites
*   Python 3.10+
*   [uv](https://github.com/astral-sh/uv) (recommended)
*   Groq API Key

### 2. Setup
```bash
# Clone the repository
git clone https://github.com/yourusername/IdeaAutopsy.git
cd IdeaAutopsy

# Initialize environment and install dependencies
uv sync
```

### 3. Run the App

Start the backend API server:
```bash
uv run python -m backend.main
```

Start the Streamlit UI dashboard (in a separate terminal):
```bash
uv run streamlit run frontend_old/app.py
```

---

## 🔑 API Configuration

To run an autopsy, a user-provided **Groq API Key** is strictly required:
1. Enter your Groq API Key in the **API Configuration** input box in the Streamlit sidebar.
2. The frontend forwards this key in the payload of the request to the FastAPI backend.
3. The backend's LLM instances initialize using your custom API key exclusively. No internal or fallback keys are used.
4. If the key is not entered, the frontend and backend validation will prevent the autopsy from running.

## ☁️ Deployment Guide

IdeaAutopsy has been optimized into a **fully self-contained Streamlit application**. The LangGraph multi-agent workflow runs directly inside the Streamlit instance, meaning you **do not need a separate backend server** in production!

### Deploy to Streamlit Community Cloud (Free)

1.  Push your repository code to GitHub.
2.  Go to [Streamlit Community Cloud](https://share.streamlit.io/) and log in with your GitHub account.
3.  Click **New App** in the top right.
4.  Configure the deployment:
    *   **Repository:** Select your `IdeaAutopsy` repository.
    *   **Branch:** `main`
    *   **Main file path:** `frontend_old/app.py`
5.  Click **Deploy**! Streamlit will automatically read `pyproject.toml`, install all requirements (LangGraph, Groq, FPDF2, etc.), and build the app.
6.  The app runs securely and locally on the Streamlit server using the Groq API key entered dynamically by the user in the sidebar.
