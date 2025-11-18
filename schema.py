from pydantic import BaseModel

class CategorySchema(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True

class TodoSchema(BaseModel):
    id: int
    title: str
    description: str
    status: str
    category: CategorySchema

    class Config:
        orm_mode = True

class TodoCreateSchema(BaseModel):
    title: str
    description: str
    status: str

    class Config:
        orm_mode = True

class CategoryCreateSchema(BaseModel):
    name: str
    description: str

    class Config:
        orm_mode = True