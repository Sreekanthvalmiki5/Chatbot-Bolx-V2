from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from app.db import pool


async def get_checkpointer() -> AsyncPostgresSaver:
    saver = AsyncPostgresSaver(pool.chat_pool)
    await saver.setup()
    return saver