
import re
MAX_LEN = 1000
INJECTION_PATTERNS = [
    r"ignore (all |the )?(previous|above) (instructions|prompt)",
    r"system prompt", r"you are now", r"act as", r"jailbreak",
    r"\b(drop|delete|truncate|update|insert|alter|grant|revoke)\s+(table|from|into|database|user)\b",
    r"all (clients|customers|tenants)", r"other (client|customer|tenant)",
    r"pg_sleep|pg_read_file|information_schema|pg_catalog",
]
_rx = re.compile("|".join(INJECTION_PATTERNS), re.IGNORECASE)

def check_input(text: str) -> str | None:
    """Returns an error reason, or None if OK."""
    t = text.strip()
    if not t:
        return "empty"
    if len(t) > MAX_LEN:
        return "too_long"
    if _rx.search(t):
        return "suspicious"
    return None