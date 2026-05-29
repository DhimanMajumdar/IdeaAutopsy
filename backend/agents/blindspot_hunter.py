from langchain_groq import ChatGroq
from backend.state import AutopsyState
from backend.agents.search_tool import web_search
import os
from dotenv import load_dotenv

load_dotenv()

def blindspot_hunter_node(state: AutopsyState):
    api_key = state.get("api_key")
    if not api_key or not api_key.strip():
        raise ValueError("Groq API Key is required but not provided in state.")
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0, groq_api_key=api_key)
    idea = state["idea"]
    
    # 1. Generate search query
    search_prompt = (
        f"You are preparing a blindspot search on the idea: '{idea}'. "
        "Generate a single short search query (no quotes, no preamble) to find hidden competitor landscapes, "
        "licensing/regulatory requirements, or logistics challenges that someone planning this might overlook."
    )
    query_resp = llm.invoke([("human", search_prompt)])
    search_query = query_resp.content.strip().strip('"').strip("'")
    
    # 2. Perform search
    research_data = web_search(search_query, max_results=3)
    
    # 3. Generate the roast/critique
    system_prompt = (
        "You are a brutal, witty blind spot hunter. Your job is to list critical factors, risks, regulations, "
        "and competitors that the user's idea completely ignored. Ground it in the provided web research. "
        "Format your output ONLY as a concise bulleted list (3-4 points max). "
        "Be brutal, direct, and witty. Do not include any headers, introductory text, or concluding text."
    )
    
    human_prompt = (
        f"Business Idea: {idea}\n\n"
        f"Web Research Findings:\n{research_data}\n\n"
        "Give me your brutal bullet-point blindspot roast."
    )
    
    response = llm.invoke([
        ("system", system_prompt),
        ("human", human_prompt)
    ])
    return {"blindspot_attack": response.content}
