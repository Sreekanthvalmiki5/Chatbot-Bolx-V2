from app.security.sql_guard import guard_sql, SQLGuardError
from app.config import settings

async def validate_sql(state: dict) -> dict:
    if not state.get("sql"):
        return {"sql_error": state.get("sql_error") or "No SQL generated"}
    try:
        return {"sql": guard_sql(state["sql"], max_rows=settings.MAX_ROWS), "sql_error": None}
    except SQLGuardError as e:
        return {"sql_error": f"Validation failed: {e}"}