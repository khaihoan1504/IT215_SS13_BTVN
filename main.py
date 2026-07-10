from fastapi import FastAPI, status, HTTPException, Depends
from sqlalchemy.orm import Session, Query
from database import *
from models import *
from schemas import *
from services import *

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def test_server():
    return "Server đang hoạt động!"

@app.get("/books", status_code=status.HTTP_200_OK, response_model=DisplayBooksResponse)
def display_all_books(db: Session = Depends(get_db)):
    data = display_all_books_service(db)
    if data:
        return {
            "message": "Hiển thị thành công!",
            "data": data
        }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail= "Danh sách rỗng!"
    )

@app.get("/books/{book_id}", status_code=status.HTTP_200_OK, response_model=DisplayBookResponse)
def display_book_by_id(book_id: int, db: Session = Depends(get_db)):
    data = display_book_by_id_service(book_id, db)
    if data:
        return {
            "message": "Hiển thị thành công!",
            "data": data
        }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail= "Không tìm thấy ID này!"
    )

@app.post("/books", status_code=status.HTTP_201_CREATED, response_model=CreateBookResponse)
def create_book(new_book: CreateBook, db: Session = Depends(get_db)):
    data = create_book_service(new_book, db)

    return {
        "message": "Thêm sách thành công!",
        "data": data
    }

@app.put("/books/{book_id}", status_code=status.HTTP_200_OK, response_model=UpdateBookResponse)
def update_book_by_id(book_id: int, update_book: UpdateBook, db: Session = Depends(get_db)):
    data = update_book_by_id_service(book_id, update_book, db)

    if data:
        return {
            "message": "Cập nhật sách thành công!",
            "data": data
        }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail= "Không tìm thấy ID này!"
    )

@app.delete("/books/{book_id}", status_code=status.HTTP_200_OK)
def delete_book_by_id(book_id: int, db: Session = Depends(get_db)):
    data = delete_book_by_id_service(book_id, db)

    if data:
        return {
            "message": "Xóa thành công!"
        }
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail= "Không tìm thấy ID này!"
    )

@app.get("/books/search", status_code=status.HTTP_200_OK)
def search_book_by_title(key_word: str, db: Session = Depends(get_db)):
    data = search_books_by_title_service(key_word, db)

    if data:
        return {
            "message": "Hiển thị thành công!",
            "data": data
        }

    raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail= "Danh sách rỗng!"
    )

@app.get("/books/sort", status_code=status.HTTP_200_OK, response_model=DisplayBooksResponse)
def sort_books(order: str = Query("desc", regex="^(asc|desc)$"), db: Session = Depends(get_db)):
    data = sort_books_by_category_service(order, db)
    return {
        "message": f"Sắp xếp theo thể loại ({order}) thành công!",
        "data": data
    }