import sqlglot
from sqlglot import exp


class SQLGuardError(Exception):
    pass


# Add each new view here as you create it
ALLOWED_VIEWS = {
    "chat.v_customer","chat.v_customer_contact"
}

# Postgres functions that could read files, sleep, or touch the server
BLOCKED_FUNCTIONS = {
    "pg_sleep", "pg_read_file", "pg_read_binary_file", "pg_ls_dir",
    "lo_import", "lo_export", "dblink", "copy", "set_config", "current_setting",
}

WRITE_NODES = (
    exp.Insert, exp.Update, exp.Delete, exp.Drop,
    exp.Create, exp.Alter, exp.Command, exp.Merge,
)


def guard_sql(sql: str, max_rows: int = 100) -> str:
    # 1. Must parse, and be exactly one statement
    try:
        stmts = sqlglot.parse(sql, read="postgres")
    except Exception as e:
        raise SQLGuardError(f"Invalid SQL: {e}")
    stmts = [s for s in stmts if s is not None]
    if len(stmts) != 1:
        raise SQLGuardError("Only one statement allowed")
    tree = stmts[0]

    # 2. Only SELECT (or UNION of SELECTs)
    if not isinstance(tree, (exp.Select, exp.Union)):
        raise SQLGuardError("Only SELECT allowed")
    if any(tree.find(node) for node in WRITE_NODES):
        raise SQLGuardError("Write operations are not allowed")

    # 3. Block dangerous functions
    for fn in tree.find_all(exp.Func):
        name = (fn.sql_name() if isinstance(fn, exp.Anonymous) is False else fn.name).lower()
        if name in BLOCKED_FUNCTIONS:
            raise SQLGuardError(f"Function {name} is not allowed")

    # 4. Only allowed views (CTE names are fine)
    cte_names = {c.alias for c in tree.find_all(exp.CTE)}
    for t in tree.find_all(exp.Table):
        if t.name in cte_names:
            continue
        name = f"{t.db}.{t.name}" if t.db else t.name
        if name not in ALLOWED_VIEWS:
            raise SQLGuardError(f"Access to {name} is not allowed")

    # 5. Enforce a row limit (add if missing, cap if too high)
    limit = tree.args.get("limit")
    if limit is None:
        tree = tree.limit(max_rows)
    else:
        try:
            if int(limit.expression.name) > max_rows:
                tree = tree.limit(max_rows)
        except (ValueError, AttributeError):
            tree = tree.limit(max_rows)

    return tree.sql(dialect="postgres")