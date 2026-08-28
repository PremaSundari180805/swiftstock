import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Query
from .database import get_pool, create_tables, close_pool
from .schemas import ItemCreate, ItemResponse, RestockRequest, InventoryStats
@asynccontextmanager
async def lifespan(app):
    await create_tables(); yield; await close_pool()
app = FastAPI(title="SwiftStock - Multi-Warehouse Inventory API", lifespan=lifespan)
@app.post('/items/', response_model=ItemResponse, status_code=201)
async def create_item(data: ItemCreate):
    pool=await get_pool()
    async with pool.acquire() as conn:
        row=await conn.fetchrow('INSERT INTO items (name,unit_price,quantity,warehouse_location) VALUES ($1,$2,$3,$4) RETURNING id,name,unit_price,quantity,warehouse_location',data.name,data.unit_price,data.quantity,data.warehouse_location)
    return dict(row)
async def get_total_items():
    pool=await get_pool()
    async with pool.acquire() as conn: return await conn.fetchval('SELECT COUNT(*) FROM items')
async def get_total_value():
    pool=await get_pool()
    async with pool.acquire() as conn: return await conn.fetchval('SELECT COALESCE(SUM(unit_price * quantity),0) FROM items')
@app.get('/inventory/stats', response_model=InventoryStats)
async def inventory_stats():
    total_items,total_value=await asyncio.gather(get_total_items(),get_total_value())
    return {'total_items':total_items,'total_inventory_value':float(total_value)}
@app.patch('/items/{item_id}/restock', response_model=ItemResponse)
async def restock_item(item_id:int,data:RestockRequest):
    pool=await get_pool()
    async with pool.acquire() as conn:
        row=await conn.fetchrow('UPDATE items SET quantity=quantity+$1 WHERE id=$2 RETURNING id,name,unit_price,quantity,warehouse_location',data.quantity,item_id)
    if not row: raise HTTPException(404,'Item not found')
    return dict(row)
@app.get('/inventory/low-stock', response_model=list[ItemResponse])
async def low_stock():
    pool=await get_pool()
    async with pool.acquire() as conn: rows=await conn.fetch('SELECT id,name,unit_price,quantity,warehouse_location FROM items WHERE quantity < 5 ORDER BY quantity,id')
    return [dict(r) for r in rows]
@app.get('/inventory/search', response_model=list[ItemResponse])
async def search_inventory(warehouse_location:str=Query(min_length=1)):
    pool=await get_pool()
    async with pool.acquire() as conn: rows=await conn.fetch('SELECT id,name,unit_price,quantity,warehouse_location FROM items WHERE warehouse_location=$1 ORDER BY id',warehouse_location)
    return [dict(r) for r in rows]
