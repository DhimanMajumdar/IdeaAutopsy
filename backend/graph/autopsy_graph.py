from langgraph.graph import StateGraph, START, END
from backend.state import AutopsyState
from backend.agents.logic_attacker import logic_attacker_node
from backend.agents.numbers_destroyer import numbers_destroyer_node
from backend.agents.blindspot_hunter import blindspot_hunter_node
from backend.agents.reality_check import reality_check_node
from backend.agents.judge_agent import judge_node

def create_graph():
    # Initialize the graph
    workflow = StateGraph(AutopsyState)

    # Add agent nodes
    workflow.add_node("logic_attacker", logic_attacker_node)
    workflow.add_node("numbers_destroyer", numbers_destroyer_node)
    workflow.add_node("blindspot_hunter", blindspot_hunter_node)
    workflow.add_node("reality_check", reality_check_node)
    workflow.add_node("judge", judge_node)

    # Define the parallel connections from START
    # In LangGraph, we can branch from one node to multiple nodes to run them in parallel
    workflow.add_edge(START, "logic_attacker")
    workflow.add_edge(START, "numbers_destroyer")
    workflow.add_edge(START, "blindspot_hunter")
    workflow.add_edge(START, "reality_check")

    # All parallel agents lead to the judge
    workflow.add_edge("logic_attacker", "judge")
    workflow.add_edge("numbers_destroyer", "judge")
    workflow.add_edge("blindspot_hunter", "judge")
    workflow.add_edge("reality_check", "judge")

    # Judge leads to END
    workflow.add_edge("judge", END)

    # Compile the graph
    return workflow.compile()
