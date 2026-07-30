import builtins
from app.database import Base
from sqlalchemy import Column, Integer, String, Float
class FinancialGoal(Base):
    __tablename__ = 'financial_goals'
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    goal_name = Column(String, nullable=False)
    target_amount = Column(Float, nullable=False)

    @builtins.property
    def expenses(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None:
            return []
        from app.models.expense import Expense
        return _sess.query(Expense).filter(Expense.financial_goal_id == self.id).all()

    # Relationships