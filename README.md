Agentic AI Architecture using LangGraph
This project demonstrates a foundational and robust architecture for an Agentic AI Workflow. Utilizing LangGraph and LangChain, it builds an intelligent agent capable of understanding user requests, dynamically constructing an execution plan (DAG - Directed Acyclic Graph), and autonomously executing tools (such as Web Search) when necessary.

Key Components (Core Architecture)
The architecture implements 5 core layers of an Agentic AI system:

State Management (AgentState)

Acts as the system's memory, maintaining track of conversational messages, the next execution step (next_step), and the generated task plan (plan).

API Tools Layer (web_search_tool)

A custom tool that connects the agent to the external world, providing the capability to look up real-time information.

DAG Planner Node (dag_planner_node)

Powered by a Foundation Model (gpt-4o), this node analyzes user queries to determine whether to invoke a specific tool or respond directly.

Perception & Execution Loop (execution_node)

Executes tools with the correct parameters according to the generated plan and feeds the output back into the system state.

StateGraph Workflow (The Router)

Orchestrates the entire system using LangGraph. It relies on conditional edges to dynamically route the workflow to the executor node or terminate the loop (END).

How it Works (Workflow)
[User Input] -> [Planner Node] --(Decision)--> [Executor Node (Tools)]
|                               |
(Direct Respond)                (After Tool Run)
|                               |
v                               v
[Responder Node] -> [Final Response to User]

Input: The user asks: "Search about Agentic AI trends."

Planning: The planner detects the keyword "search" and sets the next_step to "call_tool".

Execution: The executor node runs the web_search_tool and appends the search results to the system state.

Response: The responder node utilizes the LLM (gpt-4o) to generate a final context-aware answer, and the workflow gracefully completes.

Requirements & Setup
To run this architecture, you need to install the following packages:

pip install langchain-core langchain-openai langgraph

Environment Variable:
Before executing the script, make sure to set your OpenAI API key:

export OPENAI_API_KEY="your-openai-api-key"
