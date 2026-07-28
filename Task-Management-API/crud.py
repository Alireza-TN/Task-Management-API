from typing import Optional, List
from sqlalchemy import func
from sqlalchemy.orm import Session
from models import Task, Priority, Status, Category
from schemas import TaskCreate, TaskUpdate
from utils import resolve_sort_field, completion_rate


def create_task(db: Session, task_in: TaskCreate) -> Task:
    task = Task(**task_in.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_task(db: Session, task_id: int) -> Optional[Task]:
    return db.query(Task).filter(Task.id == task_id).first()


def get_tasks(
    db: Session,
    priority: Optional[Priority],
    status: Optional[Status],
    category: Optional[Category],
    sort_by: str,
    order: str,
    skip: int,
    limit: int,
) -> List[Task]:
    query = db.query(Task)

    if priority:
        query = query.filter(Task.priority == priority)
    if status:
        query = query.filter(Task.status == status)
    if category:
        query = query.filter(Task.category == category)

    column = getattr(Task, resolve_sort_field(sort_by))
    query = query.order_by(column.desc() if order == "desc" else column.asc())

    return query.offset(skip).limit(limit).all()


def search_tasks(db: Session, keyword: str) -> List[Task]:
    pattern = f"%{keyword}%"
    return (
        db.query(Task)
        .filter((Task.title.ilike(pattern)) | (Task.description.ilike(pattern)))
        .order_by(Task.created_at.desc())
        .all()
    )


def update_task(db: Session, task_id: int, task_in: TaskUpdate) -> Optional[Task]:
    task = get_task(db, task_id)
    if not task:
        return None

    update_data = task_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)
    return task


def complete_task(db: Session, task_id: int) -> Optional[Task]:
    task = get_task(db, task_id)
    if not task:
        return None

    task.status = Status.COMPLETED
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int) -> bool:
    task = get_task(db, task_id)
    if not task:
        return False

    db.delete(task)
    db.commit()
    return True


def get_stats(db: Session) -> dict:
    total = db.query(func.count(Task.id)).scalar() or 0
    completed = db.query(func.count(Task.id)).filter(Task.status == Status.COMPLETED).scalar() or 0
    in_progress = db.query(func.count(Task.id)).filter(Task.status == Status.IN_PROGRESS).scalar() or 0
    pending = db.query(func.count(Task.id)).filter(Task.status == Status.PENDING).scalar() or 0

    return {
        "total": total,
        "completed": completed,
        "in_progress": in_progress,
        "pending": pending,
        "completion_rate": completion_rate(completed, total),
    }