# Architecture — Budget Planner

## ER Diagram

```
┌─────────────────────┐
│ Expense             │
├─────────────────────┤
│ id         Integer ││
│ category_name String │
│ budgeted_amount Float│
│ income_id  Integer ││
│ financial_goal_id Int│
│ user_id    Integer ││
└─────────────────────┘

┌─────────────────────┐
│ FinancialGoal       │
├─────────────────────┤
│ id         Integer ││
│ goal_name  String  ││
│ target_amount Float  │
└─────────────────────┘

┌─────────────────────┐
│ Income              │
├─────────────────────┤
│ id         Integer ││
│ source_name String  ││
│ amount     Float   ││
└─────────────────────┘

┌─────────────────────┐
│ User                │
├─────────────────────┤
│ id         Integer ││
│ username   String  ││
│ password_hash String │
└─────────────────────┘

```

## Backend Architecture

```
FastAPI Application
├── Routing Layer (app/routes/)     → HTTP request handling
├── Service Layer (app/services/)   → Business logic
├── Model Layer (app/models/)       → Database ORM (SQLAlchemy)
├── Schema Layer (app/schemas/)     → Validation (Pydantic v2)
└── Database (app/database.py)      → Session management (SQLite)
```

## Design Patterns

- **Repository pattern**: services own DB queries, routes own HTTP logic
- **Dependency injection**: `get_db` session injected via FastAPI `Depends()`
- **Schema separation**: ORM models never exposed directly; Pydantic schemas serialize responses
- **JWT auth**: Bearer tokens validated via `oauth2_scheme` dependency
