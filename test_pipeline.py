import asyncio
from backend.graph.autopsy_graph import create_graph
import os
from dotenv import load_dotenv

load_dotenv()

async def test_autopsy():
    # Check for API key
    if not os.getenv("GROQ_API_KEY"):
        print("❌ Error: GROQ_API_KEY not found in .env file.")
        return

    print("🚀 Initializing IdeaAutopsy Graph...")
    graph = create_graph()
    
    # The "Perfect Demo Input" from the blueprint
    demo_idea = (
        "Me and 3 friends are planning to quit our ₹25LPA SDE jobs to open a premium tea stall in "
        "Pune near an IT park. We think the low overhead, high footfall, and growing chai culture "
        "means we can each earn ₹30LPA equivalent within 6 months."
    )
    
    print(f"\n🧠 Input Idea: {demo_idea}")
    print("\n⏳ Agents are tearing this apart (Parallel execution)...")
    
    try:
        # Run the graph
        # Note: LangGraph invoke is synchronous by default unless using astream
        result = graph.invoke({"idea": demo_idea})
        
        print("\n" + "="*50)
        print(f"🏆 FINAL SURVIVABILITY SCORE: {result.get('survivability_score')}/100")
        print("="*50)
        
        print("\n⚖️ JUDGE VERDICT:")
        print(result.get("judge_verdict"))
        
        print("\n🔍 AGENT DETAILS:")
        print(f"\n[Logic Attacker]\n{result.get('logic_attack')}")
        print(f"\n[Numbers Destroyer]\n{result.get('numbers_attack')}")
        print(f"\n[Blind Spot Hunter]\n{result.get('blindspot_attack')}")
        print(f"\n[Reality Check Agent]\n{result.get('reality_attack')}")
        
    except Exception as e:
        print(f"❌ Error during autopsy: {e}")

if __name__ == "__main__":
    # LangGraph invoke is sync, so we don't strictly need asyncio here unless using async nodes
    import asyncio
    # Simple test
    from backend.graph.autopsy_graph import create_graph
    
    # Re-running sync for simplicity
    graph = create_graph()
    demo_idea = "Me and 3 friends are planning to quit our ₹25LPA SDE jobs to open a premium tea stall in Pune."
    result = graph.invoke({"idea": demo_idea})
    print(result["judge_verdict"])
