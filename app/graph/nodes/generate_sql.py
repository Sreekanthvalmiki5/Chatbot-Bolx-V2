from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from app.llm.client import get_llm
from app.prompts.templates import SQL_SYSTEM,SQL_USER
from app.utils.sql_extract import extract_sql 

def history_text(messages,n=6)->str:
    recent=messages[-(n+1):-1] 
    return "\n".join([f"{m.type}: {m.content}" for m in recent]) or "(none)"

async def get_examples(question:str)->str:
     return ("Q: who is the CSM for this client\n"
            "SQL: SELECT customer_name, csm_name FROM chat.v_customer LIMIT 1")
async def generate_sql(state:dict)->dict:
    msgs=[
        SystemMessage(SQL_SYSTEM.format(schema=state["schema_context"],examples=get_examples(state["question"]))),
        HumanMessage(SQL_USER.format(history=history_text(state["messages"]),question=state["question"]))
    ]
    r=await get_llm().ainvoke(msgs)
    sql=extract_sql(r.content)
    if "CANNOT_ANSWER" in sql:
        return {**state,"sql":None,"sql_error": "CANNOT_ANSWER","status":"cannot_answer"}
    return {"sql":sql,"sql_error":None}