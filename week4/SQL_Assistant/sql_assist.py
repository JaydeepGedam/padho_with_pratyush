import os
import re
import sqlite3
from pathlib import Path
from typing import Any, TypedDict

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import END, START, StateGraph

from sql_assistant.db import get_readonly_connection

# .env lives in the parent padho_with_pratyush folder
load_dotenv(Path(__file__).resolve().parents[2] / ".env")

MAX_CORRECTIONS = 3
FORBIDDEN = re.compile(
    r"\b(insert|update|delete|drop|alter|create|replace|truncate|attach|detach|pragma|vacuum|reindex)\b",
    re.IGNORECASE,
)

SCHEMA_TEXT = """
Department(dept_id INTEGER PK, name TEXT, location TEXT)
Employee(emp_id INTEGER PK, name TEXT, dept_id INTEGER FK->Department, salary REAL, hire_date TEXT)
Projects(project_id INTEGER PK, name TEXT, dept_id INTEGER FK->Department, budget REAL, lead_emp_id INTEGER FK->Employee)
"""

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=os.getenv("groq_api_key"),
)


class State(TypedDict, total=False):
    question: str
    sql: str
    error: str
    attempts: int
    rows: list[tuple[Any, ...]]
    columns: list[str]
    answer: str


def _strip_sql(text: str) -> str:
    text = text.strip()
    return re.sub(r"^```(?:sql)?\s*|\s*```$", "", text, flags=re.IGNORECASE).strip()


def generate_sql(state: State) -> State:
    prompt = (
        f"Schema:\n{SCHEMA_TEXT}\n"
        "Write one valid SQLite SELECT query for the question. "
        "Return only the SQL, no explanation.\n"
        f"Question: {state['question']}"
    )
    sql = _strip_sql(llm.invoke(prompt).content)
    return {"sql": sql, "attempts": 0, "error": ""}


def validate_sql(state: State) -> State:
    sql = state["sql"].strip().rstrip(";").strip()
    if not sql.lower().startswith("select"):
        return {"error": "Only SELECT queries are allowed."}
    if ";" in sql:
        return {"error": "Only a single statement is allowed."}
    if FORBIDDEN.search(sql):
        return {"error": "Query contains a write/DDL operation, which is not allowed."}
    return {"error": ""}


def correct_sql(state: State) -> State:
    prompt = (
        f"Schema:\n{SCHEMA_TEXT}\n"
        f"Question: {state['question']}\n"
        f"Previous SQL: {state['sql']}\n"
        f"Problem: {state['error']}\n"
        "Return a corrected read-only SQLite SELECT query only, no explanation."
    )
    sql = _strip_sql(llm.invoke(prompt).content)
    return {"sql": sql, "attempts": state.get("attempts", 0) + 1}


def execute_sql(state: State) -> State:
    try:
        conn = get_readonly_connection()
        try:
            cur = conn.execute(state["sql"])
            columns = [d[0] for d in cur.description or []]
            rows = cur.fetchall()
        finally:
            conn.close()
        return {"rows": rows, "columns": columns, "error": ""}
    except sqlite3.Error as e:
        return {"error": f"SQL execution error: {e}", "rows": [], "columns": []}


def format_response(state: State) -> State:
    if state.get("error"):
        return {"answer": f"Could not answer: {state['error']}"}
    rows, cols = state.get("rows", []), state.get("columns", [])
    if not rows:
        return {"answer": "No results found."}
    header = " | ".join(cols)
    lines = [header, "-" * len(header)]
    lines += [" | ".join(str(v) for v in r) for r in rows]
    return {"answer": "\n".join(lines)}


def finish(state: State) -> State:
    return {}


def route_after_validate(state: State) -> str:
    if not state.get("error"):
        return "execute_sql"
    if state.get("attempts", 0) < MAX_CORRECTIONS:
        return "correct_sql"
    return "format_response"


def route_after_execute(state: State) -> str:
    if state.get("error") and state.get("attempts", 0) < MAX_CORRECTIONS:
        return "correct_sql"
    return "format_response"


def build_graph():
    g = StateGraph(State)
    g.add_node("generate_sql", generate_sql)
    g.add_node("validate_sql", validate_sql)
    g.add_node("correct_sql", correct_sql)
    g.add_node("execute_sql", execute_sql)
    g.add_node("format_response", format_response)
    g.add_node("finish", finish)

    g.add_edge(START, "generate_sql")
    g.add_edge("generate_sql", "validate_sql")
    g.add_conditional_edges("validate_sql", route_after_validate)
    g.add_edge("correct_sql", "validate_sql")
    g.add_conditional_edges("execute_sql", route_after_execute)
    g.add_edge("format_response", "finish")
    g.add_edge("finish", END)
    return g.compile()


def main() -> None:
    app = build_graph()
    print("SQL Assistant (type 'exit' to quit)")
    while True:
        question = input("\nAsk: ").strip()
        if question.lower() in {"exit", "quit", ""}:
            break
        result = app.invoke({"question": question})
        print(f"\nSQL: {result.get('sql', '')}")
        print(result.get("answer", ""))


if __name__ == "__main__":
    main()
