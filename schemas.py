from pydantic import BaseModel, Field
from datetime import date
from typing import Optional


class TransactionUpdate(BaseModel):
    transaction_date: date
    product_name: str
    quantity: int = Field(..., ge=1)
    price: float = Field(..., gt=0)
    payment_method: str
    transaction_status: Optional[str] = "Unknown"

class ProductStatsResponse(BaseModel):
    product_name: str
    total_revenue: float
    average_price: float
    total_quantity_sold: int
    transaction_count: int

class RevenueTrendResponse(BaseModel):
    period: str
    total_revenue: float

class YearlySalesVisualizationResponse(BaseModel):
    year: int
    total_revenue: float
    recommended_chart: str


