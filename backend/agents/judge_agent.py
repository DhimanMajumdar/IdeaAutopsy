from langchain_groq import ChatGroq
from backend.state import AutopsyState
import os
import re
from dotenv import load_dotenv

load_dotenv()

def judge_node(state: AutopsyState):
    api_key = state.get("api_key")
    if not api_key or not api_key.strip():
        raise ValueError("Groq API Key is required but not provided in state.")
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0, groq_api_key=api_key)
    
    system_prompt = (
        "You are the final, brutal, and witty judge. You will receive four independent attack reports on an idea. "
        "Your job is to:\n"
        "1) Summarize the 3 most fatal flaws across all reports in highly concise bullet points (no headers/bold titles, just simple bullet points).\n"
        "2) Identify if any attacks were weak or unfair in highly concise bullet points.\n"
        "3) Assign a DYNAMIC Survivability Score from 0 to 100. Start at 100 and subtract points based on the severity of issues: "
        "Deduct 15-25 points for each fatal/structural flaw, 5-10 points for minor risks, and 15-20 points for massive market/operational blind spots. "
        "The score must reflect the actual feasibility and vary dynamically across different business concepts.\n"
        "4) State ONE key thing that would need to be true for this idea to survive in one sentence.\n\n"
        "Be brutally honest, witty, and direct.\n"
        "You MUST ALWAYS end your response with exactly: SURVIVABILITY SCORE: [number]/100"
    )
    
    reports = (
        f"LOGIC ATTACK:\n{state['logic_attack']}\n\n"
        f"NUMBERS ATTACK:\n{state['numbers_attack']}\n\n"
        f"BLIND SPOT ATTACK:\n{state['blindspot_attack']}\n\n"
        f"REALITY CHECK:\n{state['reality_attack']}"
    )
    
    messages = [
        ("system", system_prompt),
        ("human", f"Here are the attack reports for the idea: '{state['idea']}'\n\n{reports}")
    ]
    
    response = llm.invoke(messages)
    content = response.content
    
    # Extract score
    score = 0
    match = re.search(r"survivability\s*score:\s*(?:\*\*)?(\d+)", content, re.IGNORECASE)
    if match:
        score = int(match.group(1))
    
    return {"judge_verdict": content, "survivability_score": score}
