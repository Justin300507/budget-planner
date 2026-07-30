import builtins
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.database import Base

class Expense(Base):
    __tablename__ = 'expenses'
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True, nullable=False)
    category_name = Column(String, nullable=False)
    budgeted_amount = Column(Float, nullable=False)

    # Relationships
    income_id = Column(Integer, ForeignKey('income.id'), nullable=True)
    financial_goal_id = Column(Integer, ForeignKey('financial_goals.id'), nullable=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)

    @builtins.property
    def user(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None or self.user_id is None:
            return None
        from app.models.user import User
        return _sess.query(User).get(self.user_id)

    @builtins.property
    def financial_goal(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None or self.financial_goal_id is None:
            return None
        from app.models.financialgoal import FinancialGoal
        return _sess.query(FinancialGoal).get(self.financial_goal_id)

    @builtins.property
    def income(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None or self.income_id is None:
            return None
        from app.models.income import Income
        return _sess.query(Income).get(self.income_id)
