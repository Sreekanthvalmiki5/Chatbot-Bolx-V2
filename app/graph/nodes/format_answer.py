from langchain_core.messages import AIMessage
from app.llm.client import get_llm
from app.prompts import templates as T
from app.security.output_guard import clean_answer

async def format_answer(state: dict) -> dict:
    intent = state.get("intent")
    if intent == "chit_chat":
        ans, status = T.CHIT_CHAT_REPLY, "success"
    elif intent == "blocked":
        ans, status = T.BLOCKED_REPLY, "out_of_scope"
    elif intent == "out_of_scope" or state.get("sql_error") == "CANNOT_ANSWER":
        ans, status = T.OUT_OF_SCOPE_REPLY, "out_of_scope"
    elif state.get("sql_error"):
        ans, status = T.FAILED_REPLY, "sql_error"
    elif not state.get("rows"):
        ans, status = T.NO_DATA_REPLY, "no_data"
    else:
        rows = state["rows"]
        shown = rows[:20]
        r = await get_llm().ainvoke(T.ANSWER_PROMPT.format(
            question=state["question"], columns=state["columns"],
            row_count=len(rows), shown=len(shown),
            rows="\n".join(str(x) for x in shown)))
        ans, status = clean_answer(r.content), "success"
    return {"answer": ans, "status": status, "messages": [AIMessage(ans)]}