from typing import Annotated, Any, Dict, List, Optional,Literal, TypedDict
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages
Intent=Literal["data_query","chit_chat","out_of_scope","clarify"]

class ChatState(TypedDict):
    messages:Annotated[List[AnyMessage], add_messages]
    client_id:int
    tenant_id:int
    user_id:str
    warehouse_id:int
    question:str
    intent:Intent
    related_tables:List[str]
    sql:str|None
    schema_context: str     
    sql_error:str|None
    retry_count:int
    columns:list[str]
    rows:list[list[Any]]
    answer:str
    status:str
    
    