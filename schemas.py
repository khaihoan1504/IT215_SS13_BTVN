from pydantic import BaseModel, Field, ConfigDict

class CreateBook(BaseModel):
    title: str = Field(...)
    author:str = Field(...)
    category: str = Field(...)

class UpdateBook(BaseModel):
    title: str = Field(...)
    author:str = Field(...)
    category: str = Field(...)

class BooksResponse(BaseModel):
    id: int
    title: str 
    author: str
    category: str

    model_config = ConfigDict(from_attributes=True)

class DisplayBooksResponse(BaseModel):
    message: str
    data: list[BooksResponse]

class DisplayBookResponse(BaseModel):
    message: str
    data: BooksResponse

class CreateBookResponse(BaseModel):
    message: str
    data: BooksResponse

class UpdateBookResponse(BaseModel):
    message: str
    data: BooksResponse


