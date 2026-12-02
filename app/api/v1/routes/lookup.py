from fastapi import APIRouter
from app.db import pool

router = APIRouter(tags=["lookup"])

@router.get("/warehouses")
async def warehouses():
    async with pool.bolx_pool.connection() as conn:
        rows = await (await conn.execute(
            "SELECT uniqueid, warehouse_name FROM public.warehouse WHERE is_active ORDER BY warehouse_name"
        )).fetchall()
    return {"warehouses": [{"id": r[0], "name": r[1]} for r in rows]}

@router.get("/warehouses/{warehouse_id}/clients")
async def warehouse_clients(warehouse_id: int):
    async with pool.bolx_pool.connection() as conn:
        rows = await (await conn.execute("""
            SELECT c.uniqueid, c.customer_name
            FROM public.warehouse_customer_mapping m
            JOIN public.customer c ON c.uniqueid = m.customer_id
            WHERE m.warehouse_id = %s AND c.is_active
            ORDER BY c.customer_name""", (warehouse_id,))).fetchall()
    return {"clients": [{"id": r[0], "name": r[1]} for r in rows]}