import re
from app.security.input_guard import check_input

GREETING = re.compile(
    r"^(hi|hii+|hello|hey|good (morning|afternoon|evening)|thanks|thank you|ok|okay|bye|"
    r"what can you do|help)\W*$", re.IGNORECASE)

OFF_TOPIC = re.compile(
    r"\b(weather|news|joke|movie|song|recipe|cricket|football|politics|stock price|"
    r"write (a|an) (poem|story|essay|code)|python|javascript)\b", re.IGNORECASE)


async def classify_intent(state: dict) -> dict:
    q = state["question"].strip()
    base = {"retry_count": 0, "sql": None, "sql_error": None,
            "rows": [], "columns": [], "answer": ""}

    if check_input(q):
        return {**base, "intent": "blocked"}
    if GREETING.match(q):
        return {**base, "intent": "chit_chat"}
    if OFF_TOPIC.search(q):
        return {**base, "intent": "out_of_scope"}
    return {**base, "intent": "data_query"}      # let generate_sql decide (CANNOT_ANSWER)
# from app.llm.client import get_llm
# from app.prompts.templates import INTENT_PROMPT
# from app.security.input_guard import check_input
# GREETINGS=["hello","hi","hey","greetings","good morning","good afternoon","good evening", "thanks", "thank you", "ok", "okay"]


# async def classify_intent(state:dict)->dict:
#     """Classifies the intent of the user input as one of the following:
#     - data_query: The user is asking a question that can be answered with data from the database.
#     - chit_chat: The user is engaging in casual conversation or greetings.
#     - out_of_scope: The user is asking a question that is not related to the database or the chatbot's capabilities.
#     - clarify: The user is asking for clarification on a previous answer or question.
#     """
#     q=state["question"].strip()
#     base={"retry_count":0,"sql":None,"sql_error":None,"columns":[],"rows":[],"answer":""}
#     if check_input(q):
#         return {**base,"intent":"blocked","status":"out_of_scope"
#             }
#     if q.lower()in GREETINGS:
#         return {**base,"intent":"chit_chat","status":"success"}
#     r=await get_llm().ainvoke(INTENT_PROMPT.format(question=q))
#     label=r.content.strip().lower().split()[0] if r.content else "data_query"
#     if label not in ["data_query","chit_chat","out_of_scope","clarify"]:
#         label="data_query"
#     return{**base,"intent":label}


