MAX_RETRIES = 3

def after_intent(state) -> str:
    return "retrieve_schema" if state.get("intent") == "data_query" else "format_answer"

def after_generate(state) -> str:
    return "format_answer" if state.get("sql_error") == "CANNOT_ANSWER" else "validate_sql"

def after_validate(state) -> str:
    if not state.get("sql_error"):
        return "execute_sql"
    return "repair_sql" if state.get("retry_count", 0) < MAX_RETRIES else "format_answer"

def after_execute(state) -> str:
    if not state.get("sql_error"):
        return "format_answer"
    return "repair_sql" if state.get("retry_count", 0) < MAX_RETRIES else "format_answer"