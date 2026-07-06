from datetime import date
from typing import Optional

from pydantic import BaseModel


class ExpenseCreate(BaseModel):
    title: str
    amount: float
    category: str
    expense_date: date
    notes: Optional[str] = None


class ExpenseResponse(ExpenseCreate):
    id: int

    class Config:
        from_attributes = True