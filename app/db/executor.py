from psycopg.rows import tuple_row
from app.db import pool                      # ← import the module, not bolx_pool
from app.config import settings


async def run_readonly(sql: str, client_id: int) -> tuple[list[str], list[list]]:
    async with pool.bolx_pool.connection() as conn:     # ← pool.bolx_pool
        async with conn.transaction():
            await conn.execute("SET TRANSACTION READ ONLY")
            await conn.execute(f"SET LOCAL statement_timeout = {settings.SQL_TIMEOUT_MS}")
            await conn.execute("SELECT set_config('app.client_id', %s, true)", (str(client_id),))
            async with conn.cursor(row_factory=tuple_row) as cur:
                await cur.execute(sql)
                cols = [d.name for d in cur.description] if cur.description else []
                rows = await cur.fetchmany(settings.MAX_ROWS)
    return cols, [list(r) for r in rows]