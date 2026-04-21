from models.book import Book
from models.member import Member
from models.loan import Loan
from storage import save_data, load_data
class Library:
    def __init__(self):
        self.books = []
        self.members = []
        self.loans = []
        self.books, self.members, self.loans = load_data()
        print("📂 Məlumatlar yükləndi.")
    
    def add_book(self, book: Book):
        self.books.append(book)
        print(f"✅ '{book.title}' kitabı uğurla əlavə edildi.")
        save_data(self.books, self.members, self.loans)
        
    
    def add_member(self, member: Member):
        self.members.append(member)
        print(f"✅ '{member.name}' üzvü uğurla qeydiyyatdan keçdi.")
        save_data(self.books, self.members, self.loans)

    def remove_member(self, member_email):
        member = self.find_member_by_email(member_email)
        if member:
            self.members.remove(member)
            print(f"✅ '{member.name}' üzvü uğurla qeydiyyatdan cixarildi.")
        else:
            print("Xeta! Yazdiginiz email ile qeydiyyatdan kecmis uzv yoxdur.")
        save_data(self.books, self.members, self.loans)
    
    def find_book_by_id(self, book_id: int):
        for book in self.books:
            if book.id == book_id:
                return book
        return None
    
    def find_member_by_email(self, member_email: str):
        for member in self.members:
            if member.email == member_email:
                return member
        return None
    def list_books(self):
        if not self.books:
            print("kitabxanada hele kitab yoxdur.")
            return


        print("\n--- KİTABLAR SİYAHISI ---")
        for book in self.books:
            print(book)
        print("------------------------\n")
    def list_members(self):
        if not self.members:
            print("helelik qeydiyyatdan kecmis uzv yoxdur")
            return
        

        print("\n--- ÜZVLƏR SİYAHISI ---")
        for member in self.members:
            print(member)
        print("-----------------------\n")
    
    def borrow_book(self, book_id: int, member_email: str, borrow_days: int):
        book = self.find_book_by_id(book_id)
        if not book:
            print("Xeta! bu id ile kitab yoxdur.")
            return 

        member = self.find_member_by_email(member_email)
        if not member:
            print("Xeta! bu email ile uzv yoxdur.")
            return 
        
        if not book.is_available:
            print(f"Xeta! '{book.title}' kitabi hazirda basqa uzvdedir.")
            return 
        
        new_loan = Loan(book_id, member_email, borrow_days)
        self.loans.append(new_loan)

        book.is_available = False

        print(f"Ugurlu! '{book.title}' kitabi '{member.name}' uzvune verildi. son qaytarilma tarixi : {new_loan.due_date.strftime('%Y-%m-%d')}")
        save_data(self.books, self.members, self.loans)
    
    def return_book(self, book_id: int):
        active_loan = None
        for loan in self.loans:
            if loan.book_id == book_id and not loan.is_returned:
                active_loan = loan
                break
        
        if not active_loan:
            print("Xeta! Bu kitab ucun aktiv borc tapilmadi.")
            return

        book = self.find_book_by_id(book_id)
        if book:
            book.is_available = True

        active_loan.is_returned = True

        print(f"Ugurlu! '{book.title}' kitabi qaytarildi ")
        save_data(self.books, self.members, self.loans)
        

