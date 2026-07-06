from sqlalchemy.orm import Session

from app.models import Expense
from app.schemas import ExpenseCreate


def create_expense(db: Session, expense: ExpenseCreate):
    db_expense = Expense(**expense.model_dump())

    db.add(db_expense)

    db.commit()

    db.refresh(db_expense)

    return db_expense


def get_expenses(db: Session):
    return db.query(Expense).all()