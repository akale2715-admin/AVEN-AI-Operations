from fastapi import Depends, FastAPI
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db import Base, engine, get_db
from app.models import Task
from app.schemas import TaskCreate, TaskRead
from app.security import require_api_key

app = FastAPI(title="AVEN AI Operations API", version="0.1.0")

@app.on_event("startup")
def startup():
    # Creates tables only in this app's configured database. Never configure this
    # URL to point at AVEN's existing Supabase project.
    Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"status": "ok", "service": "aven-ai-operations"}

@app.post("/v1/tasks", response_model=TaskRead, dependencies=[Depends(require_api_key)])
def create_task(payload: TaskCreate, db: Session = Depends(get_db)):
    approval = payload.risk_level in {"high", "critical"}
    task = Task(title=payload.title, description=payload.description,
                status="awaiting_approval" if approval else "queued",
                approval_required=approval)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

@app.get("/v1/tasks", response_model=list[TaskRead], dependencies=[Depends(require_api_key)])
def list_tasks(db: Session = Depends(get_db)):
    return list(db.scalars(select(Task).order_by(Task.created_at.desc())).all())
