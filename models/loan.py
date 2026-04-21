from datetime import datetime, timedelta
class Loan:
    def __init__(self, book_id: int, member_email: str, borrow_days: int):
        self.book_id = book_id
        self.member_email = member_email
        self.borrow_days = borrow_days
        self.borrow_date = datetime.now()
        self.due_date = self.borrow_date + timedelta(days=borrow_days)
        self.is_returned = False

    def __str__(self):
        if self.is_returned:
            status = "Qaytarilib"
        else:
            status = "qaytarilmayib"
        return (f"Borc: Kitab ID={self.book_id} | Üzv: {self.member_email} | "
                f"Verilib: {self.borrow_date.strftime('%Y-%m-%d')} | "
                f"Son Tarix: {self.due_date.strftime('%Y-%m-%d')} | Status: {status}")
    
    def to_dict(self) -> dict:
        return {
            "book_id": self.book_id,
            "member_email": self.member_email,
            "borrow_date": self.borrow_date.isoformat(), 
            "due_date": self.due_date.isoformat(),       
            "is_returned": self.is_returned
        }
    
    @staticmethod
    def from_dict(data: dict) -> 'Loan':
        loan = Loan(
            book_id=data["book_id"],
            member_email=data["member_email"],
            is_returned = data["is_returned"],
            borrow_days=0
        )
        loan.borrow_date = datetime.fromisoformat(data["borrow_date"])
        loan.due_date = datetime.fromisoformat(data["due_date"])
        return loan
        
