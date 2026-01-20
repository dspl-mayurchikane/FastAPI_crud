from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

class Book(BaseModel):
    id:int 
    title:str
    author:str

class BookCreate(BaseModel):
    title: str
    author: str

db = [
    {"id": 1, "title": "1984", "author": "George Orwell"},
    {"id": 2, "title": "Brave New World", "author": "Aldous Huxley"}
]

@app.post("/books", response_model=Book, status_code=201)
def create_book(book : BookCreate):
    new_id = max(item["id"] for item in db) + 1 if db else 1
    new_book = {"id": new_id, **book.dict()}
    db.append(new_book)
    return new_book

@app.get("/books",response_model=List[Book])
def get_books():
    return db

@app.get("/")
def home():
    return "Welcome to the book store"

@app.get('/book/{book_id}', response_model=Book)
def get_book(book_id : int):
    for book in db:
        if book['id'] == book_id:
            return book
    raise HTTPException(status_code=404,detail= "Book not found")

@app.put('/book/{book_id}',response_model=Book)
def update_book(book_id : int , updated_book : BookCreate):
    for index, book in enumerate(db):
        if book['id']== book_id:
            db[index]["title"]= updated_book.title
            db[index]["author"]=updated_book.author
            return db[index]
    raise HTTPException(status_code=404, detail="Book not found")

@app.delete('/books/{book_id}',status_code=204)
def delete_book(book_id: int):
    for index , book in enumerate(db):
        if book['id'] == book_id:
            del db[index]
            return {"message": "Book Deleted"}
    raise HTTPException(status_code=404, detail=" Book not found")