from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

import crud
from database import SessionLocal

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "Hello, World!"}

@app.get("/list-todos", response_model=list[crud.schema.TodoSchema])
def list_todos(db:Session = Depends(get_db)):
    todo = crud.list_todos(db=db)
    return todo

@app.post("/create-todo", response_model=crud.schema.TodoSchema)
def create_todo(todo:crud.schema.TodoCreateSchema, db:Session = Depends(get_db)):
    todo = crud.create_todo(db=db, todo=todo)
    return todo

@app.put("/update-todo/{todo_id}", response_model=crud.schema.TodoSchema)
def update_todo(todo_id:int, todo:crud.schema.TodoCreateSchema, db:Session = Depends(get_db)):
    todo = crud.update_todo(db=db, todo_id=todo_id, todo=todo)
    return todo

@app.delete("/delete-todo/{todo_id}")
def delete_todo(todo_id:int, db:Session = Depends(get_db)):
    todo = crud.delete_todo(db=db, todo_id=todo_id)
    return {"message": "Todo deleted successfully", "todo": todo}

@app.get("/list-categories", response_model=list[crud.schema.CategorySchema])
def list_categories(db:Session = Depends(get_db)):
    category = crud.list_categories(db=db)
    return category

@app.post("/create-category", response_model=crud.schema.CategorySchema)
def create_category(category:crud.schema.CategoryCreateSchema, db:Session = Depends(get_db)):
    category = crud.create_category(db=db, category=category)
    return category

@app.put("/update-category/{category_id}", response_model=crud.schema.CategorySchema)
def update_category(category_id:int, category:crud.schema.CategoryCreateSchema, db:Session = Depends(get_db)):
    category = crud.update_category(db=db, category_id=category_id, category=category)
    return category

@app.delete("/delete-category/{category_id}")
def delete_category(category_id:int, db:Session = Depends(get_db)):
    category = crud.delete_category(db=db, category_id=category_id)
    return {"message": "Category deleted successfully", "category": category}