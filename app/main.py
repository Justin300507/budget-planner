from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routes.stats_routes import stats_router
from app.routes.expenses_routes import expenses_router
from app.routes.income_routes import income_router
from app.routes.goals_routes import goals_router
from app.routes.seed_routes import seed_router
from app.routes.auth_routes import auth_router
from app.models.financialgoal import *  # noqa: F401
from app.models.user import *  # noqa: F401
from app.models.income import *  # noqa: F401
from app.models.expense import *  # noqa: F401

app = FastAPI()

# CORS (required for frontend access)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health endpoint (required for deployment health checks)
@app.get("/health")
def health():
    return {"status": "ok"}

Base.metadata.create_all(bind=engine)

app.include_router(stats_router)
app.include_router(expenses_router)
app.include_router(income_router)
app.include_router(goals_router)
app.include_router(auth_router)
app.include_router(seed_router)