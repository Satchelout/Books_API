from models import Book
from sqlalchemy.orm import Session
from schemas import Book_Create

def create_book(db: Session, data: Book_Create):
    db_book = Book(**data.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def get_book(db: Session):
    return db.query(Book).all()

def get_book(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()

def update_book(db: Session, book_id: int, data: Book_Create):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        return None
    for key, value in data.model_dump().items():
        setattr(book, key, value)
    db.commit()
    db.refresh(book)
    return book

def delete_book(db: Session, book_id: int):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        return None
    db.delete(book)
    db.commit()
    return book