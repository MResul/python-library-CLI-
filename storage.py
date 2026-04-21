import json
import os
from models.book import Book
from models.member import Member
from models.loan import Loan

DATA_FILE = "library_data.json"

def save_data(books: list[Book], members : list[Member], loans: list[Loan]):
    books_data = [book.to_dict() for book in books]
    members_data = [member.to_dict() for member in members]
    loans_data = [loan.to_dict() for loan in loans]

    data = {
        "books": books_data,
        "members": members_data,
        "loans": loans_data
    }

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
def load_data() -> tuple[list[Book], list[Member], list[Loan]]:
    if not os.path.exists(DATA_FILE):
            return [], [], []
        
    
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

    except (json.JSONDecodeError, FileNotFoundError):
        return [], [], []

        

    
    books = [Book.from_dict(b) for b in data.get("books", [])]
    members = [Member.from_dict(m) for m in data.get("members", [])]
    loans = [Loan.from_dict(l) for l in data.get("loans", [])]
    
    return books, members, loans