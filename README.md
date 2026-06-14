```mermaid
graph TD
    A[User Input: Search trends] --> B(Planner Node)
    B -- next_step: call_tool --> C[Executor Node: web_search_tool]
    B -- next_step: respond --> D[Responder Node: LLM]
    C -- After Tool Execution --> D
    D --> E([END: Final Response])
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style C fill:#bbf,stroke:#333,stroke-width:2px
    style E fill:#bfb,stroke:#333,stroke-width:2px
```mermaid
