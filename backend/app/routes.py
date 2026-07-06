from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas import ExpenseCreate
from app.schemas import ExpenseResponse

from app import crud

router = APIRouter()


@router.post("/expenses", response_model=ExpenseResponse)
def create(
    expense: ExpenseCreate,
    db: Session = Depends(get_db)
):
    return crud.create_expense(db, expense)


@router.get("/expenses", response_model=list[ExpenseResponse])
def get_all(db: Session = Depends(get_db)):
    return crud.get_expenses(db)