from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

class Book(BaseModel):
    id: int
    title: str
    author: str

books = [
    Book(id=1, title="The Great Gatsby", author="F. Scott Fitzgerald"),
    Book(id=2, title="To Kill a Mockingbird", author="Harper Lee"),
    Book(id=3, title="1984", author="George Orwell"),
]

app = FastAPI()

@app.get(
    "/books",
    tags=["Books"],
    summary="Get a list of books",
)
def read_books():
    return books

@app.get(
    "/books/{book_id}",
    tags=["Books"],
    summary="Get a book by ID",
)
def read_book(book_id: int):
    for book in books:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

@app.post(
    "/books",
    tags=["Books"],
    summary="Add a new book",
)
def create_book(book: Book):
    book_id = len(books) + 1
    book.id = book_id
    books.append(book)
    return book

if __name__ == "__main__":
    uvicorn.run("main_book_endpoints:app", reload=True)