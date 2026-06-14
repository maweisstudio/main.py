
import os
from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.graph import StateGraph, END

# ==========================================
# 1. STATE DB (Flowchart: State DB)
# ==========================================
# Yeh hamare system ki memory/state ko manage karta hai
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], lambda x, y: x + y]
    next_step: str
    plan: list

# ==========================================
# 2. API TOOLS (Flowchart: API Tools)
# ==========================================
@tool
def web_search_tool(query: str) -> str:
    """Useful for searching the web for current events or technical facts."""
    # Real implementation mein aap yahan Tavily ya Google Search API integrate karenge
    return f"Search Result for '{query}': Agentic AI is the future of automation in 2026."

tools = {
    "web_search": web_search_tool
}

# ==========================================
# 3. FOUNDATION MODEL & PLANNER (Flowchart: Foundation Model + DAG Planner)
# ==========================================
model = ChatOpenAI(model="gpt-4o", temperature=0)

def dag_planner_node(state: AgentState):
    """
    Flowchart ke mutabik, yeh step tasks ko sequence (DAG) mein todta hai
    aur agla action decide karta hai.
    """
    messages = state['messages']
    last_message = messages[-1].content
    
    # Simple Execution Plan (DAG) generation simulation
    if "search" in last_message.lower():
        return {
            "plan": ["web_search"],
            "next_step": "call_tool"
        }
    else:
        return {
            "plan": [],
            "next_step": "respond"
        }

# ==========================================
# 4. PERCEPTION LOOP / EXECUTION (Flowchart: Perception Loop)
# ==========================================
def execution_node(state: AgentState):
    """Plan ke mutabik tools ko execute karta hai."""
    plan = state['plan']
    messages = state['messages']
    
    if plan and plan[0] == "web_search":
        # Tool call execute karna
        result = web_search_tool.invoke({"query": messages[-1].content})
        return {
            "messages": [AIMessage(content=f"[Tool Output]: {result}")],
            "plan": [],
            "next_step": "respond"
        }
    
    return {"next_step": "respond"}

def responder_node(state: AgentState):
    """Final response foundation model se generate karwata hai."""
    messages = state['messages']
    response = model.invoke(messages)
    return {"messages": [response], "next_step": "end"}

# ==========================================
# 5. BUILDING THE ARCHITECTURE GRAPH
# ==========================================
workflow = StateGraph(AgentState)

# Nodes add karna
workflow.add_node("planner", dag_planner_node)
workflow.add_node("executor", execution_node)
workflow.add_node("responder", responder_node)

# Entry point set karna
workflow.set_entry_point("planner")

# Conditional edges (Flowchart ke arrows ki tarah)
workflow.add_conditional_edges(
    "planner",
    lambda state: state["next_step"],
    {
        "call_tool": "executor",
        "respond": "responder"
    }
)

workflow.add_conditional_edges(
    "executor",
    lambda state: state["next_step"],
    {
        "respond": "responder"
    }
)

workflow.add_edge("responder", END)

# Graph compile karna
app = workflow.compile()

# ==========================================
# RUNNING THE APPLICATION
# ==========================================
if __name__ == "__main__":
    # Note: API key set hona zaroori hai: os.environ["OPENAI_API_KEY"] = "your-key"
    inputs = {"messages": [HumanMessage(content="Search about Agentic AI trends.")]}
    
    print("--- Running Agentic AI Architecture ---")
    for output in app.stream(inputs):
        print(output)
