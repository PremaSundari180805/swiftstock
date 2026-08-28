# SwiftStock
FastAPI Multi-Warehouse Inventory API using raw async PostgreSQL queries with asyncpg.

PostgreSQL is required because the assignment specifically requires asyncpg.

## Run
```powershell
pip install uv
uv venv
uv pip install -r requirements.txt
.venv\Scripts\activate
uv run uvicorn app.main:app --reload
```
Swagger: http://127.0.0.1:8000/docs

Create PostgreSQL database `swiftstock`. Default connection is `postgresql://postgres:postgres@localhost:5432/swiftstock`. Edit `app/database.py` if your password differs.

The table is created automatically. `/inventory/stats` uses asyncio.gather() with COUNT() and SUM().
