
from typing import TypedDict, Any

from langgraph.graph import StateGraph, END

from src.sql_agent import generate_sql, generate_summary
from src.query_engine import run_sql_query


# --------------------------------
# Define Agent State
# --------------------------------

class AgentState(TypedDict):
    question: str
    sql: str
    results: list
    summary: str
    success: bool
    error: str


# --------------------------------
# Step 1: Generate SQL
# --------------------------------

def generate_sql_node(state: AgentState):

    sql = generate_sql(state["question"])

    return {
        "sql": sql
    }


# --------------------------------
# Step 2: Execute SQL
# --------------------------------

def execute_sql_node(state: AgentState):

    result = run_sql_query(
        state["question"],
        state["sql"]
    )

    return {
        "sql": result.get("sql", state["sql"]),
        "results": result["results"],
        "success": result["success"],
        "error": result["error"] or ""
    }


# --------------------------------
# Step 3: Generate Summary
# --------------------------------

def summary_node(state: AgentState):

    if state["success"] and state["results"]:

        summary = generate_summary(
            state["question"],
            state["results"]
        )

    else:

        summary = "No summary available."

    return {
        "summary": summary
    }


# --------------------------------
# Build LangGraph Workflow
# --------------------------------

workflow = StateGraph(AgentState)

workflow.add_node("generate_sql", generate_sql_node)
workflow.add_node("execute_sql", execute_sql_node)
workflow.add_node("generate_summary", summary_node)

workflow.set_entry_point("generate_sql")

workflow.add_edge("generate_sql", "execute_sql")
workflow.add_edge("execute_sql", "generate_summary")
workflow.add_edge("generate_summary", END)


# Compile workflow
agent = workflow.compile()


# --------------------------------
# Run Agent
# --------------------------------

def run_agent(question):

    initial_state = {
        "question": question,
        "sql": "",
        "results": [],
        "summary": "",
        "success": False,
        "error": ""
    }

    return agent.invoke(initial_state)
