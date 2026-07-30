from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.financialgoal import FinancialGoal
from app.schemas.goals import GoalsCreate, GoalsUpdate

# Router for goals

goals_router = APIRouter()

# Retrieve a list of financial goals with optional search and pagination.
@goals_router.get('/goals')
def get_goals(search: str = '', limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    query = db.query(FinancialGoal).filter(FinancialGoal.goal_name.ilike(f'%{search}%'))
    total = query.count()
    items = query.offset(offset).limit(limit).all()
    return {'items': items, 'total': total}

# Retrieve a specific financial goal by ID.
@goals_router.get('/goals/{id}')
def get_goal(id: int, db: Session = Depends(get_db)):
    goal = db.query(FinancialGoal).filter(FinancialGoal.id == id).first()
    if not goal:
        raise HTTPException(status_code=404, detail='Not found')
    return goal

# Add a new financial goal.
@goals_router.post('/goals', status_code=201)
def create_goal(goal_in: GoalsCreate, db: Session = Depends(get_db)):
    goal = FinancialGoal(**{k: v for k, v in goal_in.dict().items() if k in FinancialGoal.__table__.columns.keys()})
    db.add(goal)
    db.commit()
    db.refresh(goal)
    return goal

# Update an existing financial goal.
@goals_router.put('/goals/{id}')
def update_goal(id: int, goal_in: GoalsUpdate, db: Session = Depends(get_db)):
    goal = db.query(FinancialGoal).filter(FinancialGoal.id == id).first()
    if not goal:
        raise HTTPException(status_code=404, detail='Not found')
    for key, value in goal_in.dict(exclude_unset=True).items():
        setattr(goal, key, value)
    db.commit()
    db.refresh(goal)
    return goal

# Delete a financial goal.
@goals_router.delete('/goals/{id}', status_code=204)
def delete_goal(id: int, db: Session = Depends(get_db)):
    goal = db.query(FinancialGoal).filter(FinancialGoal.id == id).first()
    if not goal:
        raise HTTPException(status_code=404, detail='Not found')
    db.delete(goal)
    db.commit()