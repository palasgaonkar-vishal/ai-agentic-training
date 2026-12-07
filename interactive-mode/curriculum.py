
CURRICULUM = {
    "Prompt Templates & Chat Prompt Templates": [
        "System prompts",
        "Role prompting",
        "Few-shot prompting",
        "Prompt engineering patterns"
    ],

    "Agent Fundamentals": [
        "Agent vs prompt vs workflow",
        "Planning vs execution",
        "Tool use",
        "Short-term and long-term memory",
        "Reflection and retries",
        "Build: Simple agent (Input → decide → call tool → return result)"
    ],

    "Output Parsers": [
        "Pydantic",
        "JSON Schema",
        "Structured responses",
        "Validation"
    ],

    "Agents and Tools": [
        "ReAct",
        "Tool/function calling",
        "Tool selection",
        "Agent loop",
        "Error handling and retries",
        "Build: Tool-using agent (calculator, web search, database query)"
    ],

    "Advanced Agents and Tools": [
        "Planning",
        "Reflection",
        "Routing",
        "Error recovery",
        "Dynamic tool invocation",
        "Retry and fallback"
    ],

    "LCEL": [
        "RunnableSequence",
        "RunnableParallel",
        "Branching",
        "Composition"
    ],

    "LangGraph": [
        "State management",
        "Conditional edges",
        "Checkpoints",
        "Human-in-the-loop"
    ],

    "Multi-Agent Patterns": [
        "Agent roles (planner, executor, critic)",
        "Sequential multi-agent patterns",
        "Hierarchical patterns (supervisor)",
        "Collaborative multi-agent patterns"
    ],

    "Assignment 1: Supervised Multi-Agent Blog Generation": [
        "Build: Supervisor → Researcher → Analyst → Writer; generate a ~500-word blog on 'When to Use an Agent as a Tool vs. an Agent as a Sub-Agent'"
    ],

    "Document Loaders & Splitters": [
        "PDF loading",
        "Recursive chunking",
        "Metadata enrichment",
        "Chunking strategies"
    ],

    "Embeddings & Vector Databases": [
        "Embeddings",
        "Similarity search",
        "Chroma",
        "FAISS",
        "Hybrid search"
    ],

    "Build First RAG Application": [
        "Retrieval pipeline",
        "Context injection",
        "Citations",
        "Grounding"
    ],

    "Memory Patterns": [
        "Short-term memory",
        "Long-term memory",
        "Vector memory",
        "Session state",
        "When to use memory vs. not"
    ],

    "Assignment 2: Real-Time Multi-Agent Debate Chatbot with Memory": [
        "Build: Moderator, Pro and Con agents; opening, rebuttal and closing rounds; streaming; store past debates in a vector database"
    ],

    "Tool Development": [
        "REST APIs",
        "SQL tools",
        "Internal systems integration",
        "Async tools"
    ],

    "Agentic RAG": [
        "Query rewriting",
        "Reranking",
        "Multi-step retrieval",
        "Context compression"
    ],

    "Evaluation & Observability": [
        "LangSmith",
        "Tracing",
        "Debugging and monitoring",
        "Hallucination detection",
        "Metrics and benchmarks"
    ],

    "MCP & A2A Protocols": [
        "MCP servers",
        "MCP clients",
        "Enterprise tool integration",
        "A2A protocol overview"
    ],

    "Guardrails, Advanced Patterns & Other Frameworks": [
        "Content filtering",
        "Safety and ethics",
        "Tree-of-Thought and multi-step reasoning",
        "Google ADK overview"
    ],

    "Engineering Knowledge Assistant": [
        "Build: Multi-Agent + LangGraph + RAG + MCP + Evaluation"
    ]
}

# print("Total topics:", len(CURRICULUM))
# print("Total subtopics:", sum(len(v) for v in CURRICULUM.values()))
