from langfuse import get_client
from langfuse.langchain import CallbackHandler

langfuse = get_client()           # reads LANGFUSE_* from the environment

def langfuse_handler() -> CallbackHandler:
    return CallbackHandler()