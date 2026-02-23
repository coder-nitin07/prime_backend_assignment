from sqlalchemy.orm import Session
from app.models.task import Task
from app.models.user import User

def create_task(db: Session, title: str, description: str, user: User):
    task = Task(
        title=title,
        description=description,
        owner_id=user.id
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_tasks(db: Session, user: User, skip: int = 0, limit: int = 10):
    if user.role == "admin":
        return db.query(Task).offset(skip).limit(limit).all()
    else:
        return db.query(Task).filter(Task.owner_id == user.id).offset(skip).limit(limit).all()


def get_task_by_id(db: Session, task_id: int):
    return db.query(Task).filter(Task.id == task_id).first()


def delete_task(db: Session, task: Task):
    db.delete(task)
    db.commit()


def update_task(db: Session, task: Task, updates: dict):
    for key, value in updates.items():
        setattr(task, key, value)
    db.commit()
    db.refresh(task)
    return task