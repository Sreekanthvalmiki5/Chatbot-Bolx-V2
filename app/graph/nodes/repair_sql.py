from app.llm.client import get_llm
from app.prompts.templates import REPAIR_PROMPT
from app.utils.sql_extract import extract_sql

async def repair_sql(state: dict) -> dict:
    r = await get_llm().ainvoke(REPAIR_PROMPT.format(
        schema=state["schema_context"], question=state["question"],
        sql=state.get("sql") or "", error=state["sql_error"]))
    return {"sql": extract_sql(r.content), "sql_error": None,
            "retry_count": state.get("retry_count", 0) + 1}