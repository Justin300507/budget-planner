from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.financialgoal import FinancialGoal
from app.models.user import User
from app.models.income import Income
from app.models.expense import Expense

seed_router = APIRouter()

@seed_router.post('/seed')
def seed_database(db: Session = Depends(get_db)):
    # Seed Users
    users = [
        User(username='alexchen', password_hash='hashed_password'),
        User(username='mariagarcia', password_hash='hashed_password'),
        User(username='jameskim', password_hash='hashed_password'),
        User(username='sarahlee', password_hash='hashed_password'),
        User(username='johnsmith', password_hash='hashed_password')
    ]
    for user in users:
        try:
            db.add(user)
            db.commit()
            db.refresh(user)
        except Exception:
            db.rollback()

    # Seed Financial Goals
    goals = [
        FinancialGoal(goal_name='Save for a house'),
        FinancialGoal(goal_name='Emergency fund'),
        FinancialGoal(goal_name='Retirement savings'),
        FinancialGoal(goal_name='Vacation fund'),
        FinancialGoal(goal_name='New car')
    ]
    for goal in goals:
        try:
            db.add(goal)
            db.commit()
            db.refresh(goal)
        except Exception:
            db.rollback()

    # Seed Incomes
    incomes = [
        Income(source_name='Salary', amount=5000.00),
        Income(source_name='Freelance', amount=1500.00),
        Income(source_name='Investment', amount=300.00),
        Income(source_name='Rental', amount=1200.00),
        Income(source_name='Side Business', amount=800.00)
    ]
    for income in incomes:
        try:
            db.add(income)
            db.commit()
            db.refresh(income)
        except Exception:
            db.rollback()

    # Seed Expenses
    expenses = [
        Expense(category_name='Rent', budgeted_amount=1200.00),
        Expense(category_name='Groceries', budgeted_amount=300.00),
        Expense(category_name='Utilities', budgeted_amount=150.00),
        Expense(category_name='Transportation', budgeted_amount=200.00),
        Expense(category_name='Entertainment', budgeted_amount=100.00)
    ]
    for expense in expenses:
        try:
            db.add(expense)
            db.commit()
            db.refresh(expense)
        except Exception:
            db.rollback()

    return {'message': 'Database seeded successfully'}