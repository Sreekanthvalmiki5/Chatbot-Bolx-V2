from langgraph.graph import StateGraph,START,END
from app.graph.state import ChatState
from app.graph import edge
from app.graph.nodes.classify_intent import classify_intent
from app.graph.nodes.execute_sql import execute_sql
from app.graph.nodes.format_answer import format_answer
from app.graph.nodes.generate_sql import generate_sql
from app.graph.nodes.retrieve_schema import retrieve_schema
from app.graph.nodes.validate_sql import validate_sql
from app.graph.nodes.repair_sql import repair_sql

def build_graph()->StateGraph:
    g=StateGraph(ChatState)
    for name,fn in [
            ("classify_intent",classify_intent),
            ("retrieve_schema",retrieve_schema),
            ("generate_sql",generate_sql),("validate_sql", validate_sql),
                        ("execute_sql", execute_sql), ("repair_sql", repair_sql),
                        ("format_answer", format_answer)]:
        g.add_node(name,fn)
    g.add_edge(START,"classify_intent")
    g.add_conditional_edges("classify_intent",edge.after_intent,["retrieve_schema","format_answer"])
    g.add_edge("retrieve_schema","generate_sql")
    g.add_conditional_edges("generate_sql",edge.after_generate,["validate_sql","format_answer"])
    g.add_conditional_edges("validate_sql",edge.after_validate,["execute_sql","repair_sql","format_answer"])
    g.add_conditional_edges("execute_sql",edge.after_execute,["format_answer","repair_sql"])
    g.add_edge("repair_sql","validate_sql")
    g.add_edge("format_answer",END)
    return g
        
    