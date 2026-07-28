from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from database import get_db
from models import Priority, Status, Category
from schemas import TaskCreate, TaskUpdate, TaskResponse, TaskStats
import crud
from utils import clamp_limit
from config import DEFAULT_PAGE_SIZE

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/search", response_model=List[TaskResponse])
def search_tasks(q: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    return crud.search_tasks(db, q)


@router.get("/stats", response_model=TaskStats)
def get_stats(db: Session = Depends(get_db)):
    return crud.get_stats(db)


@router.get("/", response_model=List[TaskResponse])
def list_tasks(
    priority: Optional[Priority] = None,
    status: Optional[Status] = None,
    category: Optional[Category] = None,
    sort_by: str = Query("created_at"),
    order: str = Query("desc", pattern="^(asc|desc)$"),
    skip: int = Query(0, ge=0),
    limit: int = Query(DEFAULT_PAGE_SIZE, ge=1),
    db: Session = Depends(get_db),
):
    return crud.get_tasks(
        db,
        priority=priority,
        status=status,
        category=category,
        sort_by=sort_by,
        order=order,
        skip=skip,
        limit=clamp_limit(limit),
    )


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task_in: TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, task_in)


@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_in: TaskUpdate, db: Session = Depends(get_db)):
    task = crud.update_task(db, task_id, task_in)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.patch("/{task_id}/complete", response_model=TaskResponse)
def complete_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.complete_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    if not crud.delete_task(db, task_id):
        raise HTTPException(status_code=404, detail="Task not found")