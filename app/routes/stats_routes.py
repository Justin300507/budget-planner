from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.income import Income
from app.models.expense import Expense
from app.models.financialgoal import FinancialGoal

stats_router = APIRouter()

@stats_router.get("/stats/summary")
def get_summary(db: Session = Depends(get_db)):
    total_income = db.query(Income).count()
    total_expenses = db.query(Expense).count()
    total_goals = db.query(FinancialGoal).count()
    total_revenue = db.query(Income).with_entities(func.sum(Income.amount)).scalar() or 0

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "total_goals": total_goals,
        "total_revenue": total_revenue
    }
