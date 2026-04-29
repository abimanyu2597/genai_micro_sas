from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph, END
from app.services.llm import llm_service
from app.rag.store import rag_store


class AgentState(TypedDict):
    goal: str
    tools: List[str]
    memory: bool
    trace: List[Dict[str, Any]]
    context: str
    answer: str


def planner_node(state: AgentState) -> AgentState:
    state["trace"].append({
        "step": "Planner",
        "status": "done",
        "detail": "Understood the user goal and selected the execution path."
    })
    return state


def retriever_node(state: AgentState) -> AgentState:
    if "rag" not in state["tools"]:
        state["context"] = ""
        state["trace"].append({
            "step": "RAG Retrieval",
            "status": "skipped",
            "detail": "RAG tool was not selected."
        })
        return state

    docs = rag_store.search(state["goal"], k=3)
    state["context"] = "\n\n".join(doc["text"] for doc in docs)

    state["trace"].append({
        "step": "RAG Retrieval",
        "status": "done",
        "detail": f"Retrieved {len(docs)} relevant chunks from the knowledge base."
    })
    return state


def tool_node(state: AgentState) -> AgentState:
    selected = ", ".join(state["tools"]) if state["tools"] else "none"

    state["trace"].append({
        "step": "Tool Use",
        "status": "done",
        "detail": f"Available tools checked: {selected}."
    })
    return state


def answer_node(state: AgentState) -> AgentState:
    prompt = f"""
You are a senior AI architect explaining GenAI and Agentic AI clearly.

Goal:
{state["goal"]}

Retrieved Context:
{state["context"]}

Explain in a clean way:
- What is happening
- How the agent works
- Why RAG/tools/memory matter
"""

    state["answer"] = llm_service.complete(prompt)

    state["trace"].append({
        "step": "Final Answer",
        "status": "done",
        "detail": "Generated the final response."
    })

    return state


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("planner", planner_node)
    graph.add_node("retriever", retriever_node)
    graph.add_node("tool_runner", tool_node)
    graph.add_node("final_answer", answer_node)

    graph.set_entry_point("planner")

    graph.add_edge("planner", "retriever")
    graph.add_edge("retriever", "tool_runner")
    graph.add_edge("tool_runner", "final_answer")
    graph.add_edge("final_answer", END)

    return graph.compile()


agent_graph = build_graph()


def run_agent(goal: str, tools: List[str], memory: bool = True):
    state: AgentState = {
        "goal": goal,
        "tools": tools,
        "memory": memory,
        "trace": [],
        "context": "",
        "answer": ""
    }

    return agent_graph.invoke(state)