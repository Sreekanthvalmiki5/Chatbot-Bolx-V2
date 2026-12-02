from app.db.executor import run_readonly

async def execute_sql(state: dict) -> dict:
    try:
        cols, rows = await run_readonly(state["sql"], state["client_id"])
        return {"columns": cols, "rows": rows, "sql_error": None,
                "status": "success" if rows else "no_data"}
    except Exception as e:
        msg = str(e).split("\n")[0][:300]      # short Postgres error for repair
        return {"sql_error": f"Execution error: {msg}"}