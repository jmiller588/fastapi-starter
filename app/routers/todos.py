from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import TodoCreate, TodoUpdate, TodoResponse
from ..services import todo_service
from ..models import Todo


router = APIRouter(prefix="/todos", tags=["todos"])


@router.post("/", response_model=TodoResponse)
def create_todo(
    todo: TodoCreate,
    db: Session = Depends(get_db),
):
    return todo_service.create_todo(db, todo.title)


@router.get("/", response_model=list[TodoResponse])
def get_todos(db: Session = Depends(get_db)):
    return todo_service.get_todos(db)


@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.get(Todo, todo_id)

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    return todo


@router.patch("/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, updated: TodoUpdate, db: Session = Depends(get_db)):
    todo = todo_service.get_todo(db, todo_id)

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    return todo_service.update_todo(
        db,
        todo,
        updated.title,
        updated.completed,
    )


@router.delete("/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):

    todo = todo_service.get_todo(db, todo_id)

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    todo_service.delete_todo(db, todo)

    return {"message": "Todo deleted"}
