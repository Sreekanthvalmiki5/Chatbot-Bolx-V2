from fastapi import APIRouter
from app.llm.client import get_llm
from app.db.pool import bolx_pool, chat_pool
router=APIRouter()

@router.get("/health")
async def check_health():
    return {"status":"ok"}

@router.get("/health/llm")
async def check_llm_health():
    r=await get_llm().ainvoke("What is the capital of India?")
    return {"llm":r.content.strip()}



@router.get("/health/db")
async def health_db():
    async with bolx_pool.connection() as c:
        bolx = (await (await c.execute("SELECT current_database()")).fetchone())[0]
    async with chat_pool.connection() as c:
        chat = (await (await c.execute("SELECT current_database()")).fetchone())[0]
    return {"bolx": bolx, "chatbot": chat}