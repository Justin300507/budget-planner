import builtins
from app.database import Base
from sqlalchemy import Column, Integer, String, Float
class Income(Base):
    __tablename__ = 'income'
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    source_name = Column(String, nullable=False)
    amount = Column(Float, nullable=False)

    @builtins.property
    def expenses(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None:
            return []
        from app.models.expense import Expense
        return _sess.query(Expense).filter(Expense.income_id == self.id).all()

    # Relationships