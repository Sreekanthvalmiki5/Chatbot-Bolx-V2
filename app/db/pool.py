import logging
from psycopg_pool import AsyncConnectionPool
from app.config import settings

logging.getLogger("psycopg.pool").setLevel(logging.DEBUG)

bolx_pool: AsyncConnectionPool | None = None
chat_pool: AsyncConnectionPool | None = None


async def open_pools():
    global bolx_pool, chat_pool
    bolx_pool = AsyncConnectionPool(
        settings.BOLX_DB_URL, min_size=1, max_size=10, open=False,
        kwargs={"autocommit": False},
    )
    chat_pool = AsyncConnectionPool(
        settings.CHATBOT_DB_URL, min_size=1, max_size=10, open=False,
        kwargs={"autocommit": True, "prepare_threshold": 0},   # needed by LangGraph checkpointer
    )
    await bolx_pool.open(wait=True, timeout=10)
    await chat_pool.open(wait=True, timeout=10)


async def close_pools():
    if bolx_pool:
        await bolx_pool.close()
    if chat_pool:
        await chat_pool.close()