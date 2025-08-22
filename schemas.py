from pydantic import BaseModel

class Book_Base(BaseModel):
    
    title: str
    description: str
    author: str
    Year: int

class Book_Create(Book_Base):
    pass

class Book(Book_Base):
    id: int

    class Config:
        # orm_mode = True 
        from_attributes = True


