import re

SQL_LEAK = re.compile(r"```|\bselect\b.+\bfrom\b|chat\.v_\w+", re.IGNORECASE | re.DOTALL)
MAX_ANSWER = 1500

def clean_answer(text: str) -> str:
    text = text.strip()
    if SQL_LEAK.search(text):          # model leaked SQL or view names
        text = SQL_LEAK.sub("", text).strip()
    if len(text) > MAX_ANSWER:
        text = text[:MAX_ANSWER].rsplit(" ", 1)[0] + "…"
    return text or "Here are the results."