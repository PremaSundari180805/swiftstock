from pydantic import BaseModel, Field
class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    unit_price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    warehouse_location: str = Field(min_length=1, max_length=150)
class ItemResponse(BaseModel):
    id: int; name: str; unit_price: float; quantity: int; warehouse_location: str
class RestockRequest(BaseModel):
    quantity: int = Field(gt=0)
class InventoryStats(BaseModel):
    total_items: int; total_inventory_value: float
