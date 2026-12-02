import json
from app.db import pool


async def upsert_session(session_id, client_id, user_id, warehouse_id):
    async with pool.chat_pool.connection() as conn:
        await conn.execute("""
            INSERT INTO chat_sessions (session_id, client_id, user_id, warehouse_id)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (session_id) DO UPDATE
              SET last_active = now(), warehouse_id = EXCLUDED.warehouse_id
        """, (session_id, client_id, user_id, warehouse_id))


async def log_query(**f):
    try:
        async with pool.chat_pool.connection() as conn:
            await conn.execute("""
                INSERT INTO query_logs (session_id, client_id, user_id, warehouse_id, question,
                  generated_sql, answer, result_data, status, error, row_count, latency_ms)
                VALUES (%(session_id)s, %(client_id)s, %(user_id)s, %(warehouse_id)s, %(question)s,
                  %(sql)s, %(answer)s, %(result_data)s, %(status)s, %(error)s, %(row_count)s, %(latency_ms)s)
            """, {**f, "result_data": json.dumps(f["result_data"], default=str) if f.get("result_data") else None})
    except Exception as e:
        print("log_query failed:", e)      # logging must never break the chat