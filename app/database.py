import asyncpg
DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/swiftstock"
_pool = None
async def get_pool():
    global _pool
    if _pool is None: _pool = await asyncpg.create_pool(DATABASE_URL)
    return _pool
async def create_tables():
    pool = await get_pool()
    async with pool.acquire() as conn:
        await conn.execute('''CREATE TABLE IF NOT EXISTS items (id SERIAL PRIMARY KEY, name VARCHAR(150) NOT NULL, unit_price DOUBLE PRECISION NOT NULL CHECK (unit_price > 0), quantity INTEGER NOT NULL CHECK (quantity >= 0), warehouse_location VARCHAR(150) NOT NULL)''')
async def close_pool():
    global _pool
    if _pool: await _pool.close(); _pool = None
