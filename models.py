from sqlalchemy import Column, Integer, String
from database import Base

class BooksModel(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True)
    title = Column(String(50), nullable=False)
    author = Column(String(25), nullable=False)
    category = Column(String(25), nullable=False)
