from pydantic import BaseModel
import asyncio, time
from fastapi import APIRouter, Depends, Request,HTTPException
from app.api.deps import get_user_context
from app.api.schemas import ChatRequest, ChatResponse, ChatStatus, TableResult, UserContext
from app.db.logs import upsert_session, log_query
from app.observability.tracing import langfuse_handler

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("", response_model=ChatResponse)
async def chat(req: ChatRequest, request: Request, ctx: UserContext = Depends(get_user_context)):
    t0 = time.perf_counter()
    await upsert_session(req.session_id, ctx.client_id, ctx.user_id, req.warehouse_id)

    config = {
        "configurable": {"thread_id": str(req.session_id)},
        "callbacks": [langfuse_handler()],
        "metadata": {"langfuse_session_id": str(req.session_id),
                     "langfuse_user_id": str(ctx.user_id)},
    }
    state = await request.app.state.graph.ainvoke(
        {"messages": [("user", req.message)], "question": req.message,
         "client_id": ctx.client_id, "user_id": ctx.user_id, "warehouse_id": req.warehouse_id},
        config,
    )

    rows, cols = state.get("rows") or [], state.get("columns") or []
    latency = int((time.perf_counter() - t0) * 1000)
    status = state.get("status") or "success"

    asyncio.create_task(log_query(            # non-blocking log
        session_id=req.session_id, client_id=ctx.client_id, user_id=ctx.user_id,
        warehouse_id=req.warehouse_id, question=req.message, sql=state.get("sql"),
        answer=state.get("answer"), result_data={"columns": cols, "rows": rows[:50]} if rows else None,
        status=status, error=state.get("sql_error"), row_count=len(rows), latency_ms=latency,
    ))

    return ChatResponse(
        session_id=req.session_id,
        answer=state.get("answer", ""),
        status=ChatStatus(status) if status in ChatStatus._value2member_map_ else ChatStatus.SUCCESS,
        data=TableResult(columns=cols, rows=[[str(v) if v is not None else None for v in r] for r in rows],
                         total_rows=len(rows), truncated=len(rows) >= 100) if rows else None,
        suggestions=[],
        latency_ms=latency,
    )