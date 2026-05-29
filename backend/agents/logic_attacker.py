from langchain_groq import ChatGroq
from backend.state import AutopsyState
from backend.agents.search_tool import web_search
import os
from dotenv import load_dotenv

load_dotenv()

def logic_attacker_node(state: AutopsyState):
    api_key = state.get("api_key")
    if not api_key or not api_key.strip():
        raise ValueError("Groq API Key is required but not provided in state.")
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0, groq_api_key=api_key)
    idea = state["idea"]
    
    # 1. Generate search query
    search_prompt = (
        f"You are preparing a logical attack on the idea: '{idea}'. "
        "Generate a single short search query (no quotes, no preamble) to find logical fallacies, common structural errors, "
        "or fatal assumptions associated with this type of business model or industry."
    )
    query_resp = llm.invoke([("human", search_prompt)])
    search_query = query_resp.content.strip().strip('"').strip("'")
    
    # 2. Perform search
    research_data = web_search(search_query, max_results=3)
    
    # 3. Generate the roast/critique
    system_prompt = (
        "You are a ruthless, witty logical critic. Your job is to dissect and roast the business idea. "
        "Find logical flaws, circular reasoning, and faulty cause-effect claims. "
        "Ground your critique using the provided web research. "
        "Format your output ONLY as a concise bulleted list (3-4 points max). "
        "Be brutal, direct, and witty. Do not include any headers, introductory text, or concluding text."
    )
    
    human_prompt = (
        f"Business Idea: {idea}\n\n"
        f"Web Research Findings:\n{research_data}\n\n"
        "Give me your brutal bullet-point logical roast."
    )
    
    response = llm.invoke([
        ("system", system_prompt),
        ("human", human_prompt)
    ])
    return {"logic_attack": response.content}
