from sqlalchemy.orm import Session

from app.models import Todo


def create_todo(db: Session, title: str) -> Todo:
    todo = Todo(title=title)

    db.add(todo)
    db.commit()
    db.refresh(todo)

    return todo


def get_todos(db: Session) -> list[Todo]:
    return db.query(Todo).all()


def get_todo(db: Session, todo_id: int) -> Todo | None:
    return db.get(Todo, todo_id)


def update_todo(
    db: Session,
    todo: Todo,
    title: str | None,
    completed: bool | None,
) -> Todo:
    if title is not None:
        todo.title = title

    if completed is not None:
        todo.completed = completed

    db.commit()
    db.refresh(todo)

    return todo


def delete_todo(db: Session, todo: Todo) -> None:
    db.delete(todo)
    db.commit()
