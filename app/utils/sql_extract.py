import re
_block = re.compile(r"```(?:sql)?\s*(.+?)```", re.IGNORECASE | re.DOTALL)

def extract_sql(text: str) -> str:
    m = _block.search(text)
    sql = (m.group(1) if m else text).strip().rstrip(";").strip()
    return sql