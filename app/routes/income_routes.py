from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.income import Income
from app.schemas.income import IncomeCreate, IncomeUpdate

income_router = APIRouter()

@income_router.get("/incomes")
def get_incomes(search: str = "", limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    query = db.query(Income)
    if search:
        query = query.filter(Income.source_name.ilike(f"%{search}%"))
    total = query.count()
    items = query.offset(offset).limit(limit).all()
    return {"items": items, "total": total}

@income_router.get("/incomes/{id}")
def get_income(id: int, db: Session = Depends(get_db)):
    income = db.query(Income).filter(Income.id == id).first()
    if not income:
        raise HTTPException(status_code=404, detail="Not found")
    return income

@income_router.post("/incomes", status_code=201)
def create_income(income_in: IncomeCreate, db: Session = Depends(get_db)):
    income = Income(**{k: v for k, v in income_in.dict().items() if k in Income.__table__.columns.keys()})
    db.add(income)
    db.commit()
    db.refresh(income)
    return income

@income_router.put("/incomes/{id}")
def update_income(id: int, income_in: IncomeUpdate, db: Session = Depends(get_db)):
    income = db.query(Income).filter(Income.id == id).first()
    if not income:
        raise HTTPException(status_code=404, detail="Not found")
    for key, value in income_in.dict(exclude_unset=True).items():
        setattr(income, key, value)
    db.commit()
    db.refresh(income)
    return income

@income_router.delete("/incomes/{id}", status_code=204)
def delete_income(id: int, db: Session = Depends(get_db)):
    income = db.query(Income).filter(Income.id == id).first()
    if not income:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(income)
    db.commit()
    return None

@income_router.get("/income")
def get_income_endpoint():
    return {"message": "Income endpoint is working"}