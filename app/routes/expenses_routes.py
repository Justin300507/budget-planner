from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.expense import Expense
from app.schemas.expenses import ExpensesCreate, ExpensesUpdate
from app.utils.auth import get_current_user

expenses_router = APIRouter()

@expenses_router.get("/expenses")
def get_expenses(search: str = Query(None), limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    query = db.query(Expense)
    if search:
        query = query.filter(Expense.category_name.ilike(f"%{search}%"))
    total = query.count()
    items = query.offset(offset).limit(limit).all()
    return {"items": items, "total": total}

@expenses_router.get("/expenses/{id}")
def get_expense(id: int, db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Not found")
    return expense

@expenses_router.post("/expenses", status_code=201)
def create_expense(expense_in: ExpensesCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    expense = Expense(**{k: v for k, v in expense_in.dict().items() if k in Expense.__table__.columns.keys()})
    expense.user_id = current_user.id
    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense

@expenses_router.put("/expenses/{id}")
def update_expense(id: int, expense_in: ExpensesUpdate, db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Not found")
    for key, value in expense_in.dict(exclude_unset=True).items():
        setattr(expense, key, value)
    db.commit()
    db.refresh(expense)
    return expense

@expenses_router.delete("/expenses/{id}", status_code=204)
def delete_expense(id: int, db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(expense)
    db.commit()