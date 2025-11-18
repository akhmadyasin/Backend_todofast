from sqlalchemy.orm import Session

import models
import schema

def list_todos(db:Session):
    return db.query(models.Todo).all()

def create_todo(db:Session, todo:schema.TodoCreateSchema):
    db_todo = models.Todo(
        title=todo.title,
        description=todo.description,
        status=todo.status
    )
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

def get_todo_by_id(db:Session, todo_id:int):
    return db.query(models.Todo).filter(models.Todo.id == todo_id).first()

def update_todo(db:Session, todo_id:int, todo:schema.TodoCreateSchema):
    db_todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if db_todo:
        db_todo.title = todo.title
        db_todo.description = todo.description
        db_todo.status = todo.status
        db.commit()
        db.refresh(db_todo)
    return db_todo

def delete_todo(db:Session, todo_id:int):
    db_todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if db_todo:
        db.delete(db_todo)
        db.commit()
    return db_todo

def list_categories(db:Session):
    return db.query(models.Category).all()

def create_category(db:Session, category:schema.CategoryCreateSchema):
    db_category = models.Category(
        name=category.name,
        description=category.description
    )
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def get_category_by_id(db:Session, category_id:int):
    return db.query(models.Category).filter(models.Category.id == category_id).first()

def update_category(db:Session, category_id:int, category:schema.CategoryCreateSchema):
    db_category = db.query(models.Category).filter(models.Category.id == category_id).first()
    if db_category:
        db_category.name = category.name
        db_category.description = category.description
        db.commit()
        db.refresh(db_category)
    return db_category

def delete_category(db:Session, category_id:int):
    db_category = db.query(models.Category).filter(models.Category.id == category_id).first()
    if db_category:
        db.delete(db_category)
        db.commit()
    return db_category