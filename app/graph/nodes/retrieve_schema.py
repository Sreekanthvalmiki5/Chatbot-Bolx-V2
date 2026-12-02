from functools import lru_cache
from pathlib import Path
import yaml

SCHEMA_DIR = Path(__file__).resolve().parents[3] / "schema_docs"
@lru_cache()
@lru_cache()
def load_cards() -> list[dict]:
    cards = []
    for f in SCHEMA_DIR.glob("*.yaml"):
        doc = yaml.safe_load(f.read_text(encoding="utf-8"))
        if not isinstance(doc, dict):          # skips empty files like views.yaml
            continue
        for t in doc.get("tables") or []:
            t["domain"] = doc.get("domain")
            cards.append(t)
    if not cards:
        raise RuntimeError(f"No schema cards found in {SCHEMA_DIR}")
    return cards
def card_to_text(c: dict) -> str:
    cols = ", ".join(f"{k} -- {v}" for k, v in c["columns"].items())
    return f"{c['name']}: {c['description']}\n  columns: {cols}"

def score(card: dict, q: str) -> int:
    words = set(q.lower().split())
    text = " ".join([card["name"], card["description"], *card["columns"].keys(),
                     *card.get("sample_questions", [])]).lower()
    return sum(1 for w in words if len(w) > 2 and w in text)

async def retrieve_schema(state: dict) -> dict:
    cards = load_cards()
    ranked = sorted(cards, key=lambda c: score(c, state["question"]), reverse=True)
    top = ranked[:4] if len(cards) > 4 else cards
    return {
        "schema_context": "\n\n".join(card_to_text(c) for c in top),
        "related_tables": [c["name"] for c in top],}

