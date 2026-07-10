from models import *
from schemas import *
from sqlalchemy.orm import Session
from sqlalchemy import asc, desc

def display_all_books_service(db: Session):
    return db.query(BooksModel).all()

def display_book_by_id_service(book_id, db: Session):
    return db.query(BooksModel).filter(BooksModel.id == book_id).first()

def create_book_service(new_book: CreateBook, db: Session):
    new_book_db = BooksModel(
        title = new_book.title,
        author = new_book.author,
        category = new_book.category
    )

    db.add(new_book_db)
    db.commit()
    db.refresh(new_book_db)

    return new_book_db

def update_book_by_id_service(book_id, update_book: UpdateBook, db: Session):
    data_db = db.query(BooksModel).filter(BooksModel.id == book_id).first()

    if data_db:
        data_db.title = update_book.title
        data_db.author = update_book.author
        data_db.category = update_book.category

    db.commit()
    db.refresh(data_db)

    return data_db

def delete_book_by_id_service(book_id, db: Session):
    data_db = db.query(BooksModel).filter(BooksModel.id == book_id).first()

    if data_db:
        db.delete(data_db)
        db.commit()
        return data_db
    
    return None

def search_books_by_title_service(key_word: str, db: Session):
    return db.query(BooksModel).filter(BooksModel.title.contains(key_word)).all()

def sort_books_by_category_service(order: str, db: Session):
    if order == "asc":
        return db.query(BooksModel).order_by(asc(BooksModel.category)).all()
    else:
        return db.query(BooksModel).order_by(desc(BooksModel.category)).all()