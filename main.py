from library import Library
from models.book import Book
from models.member import Member

def show_menu():
    """Menyunu ekrana çap edir"""
    print("\n========================================")
    print("       📚 KİTABXANA İDARƏETMƏ SİSTEMİ       ")
    print("========================================")
    print("1. Kitab əlavə et")
    print("2. Üzv əlavə et")
    print("3. Kitabı borc ver")
    print("4. Borcda olan Kitabı qaytar")
    print("5. Kitablari göstər")
    print("6. Uzvleri göstər")
    print("7. Uzv qeydiyyatdan cixart")
    print("8. Çıxış")
    print("========================================")

def main():
    lib = Library()

    while True:
        show_menu()
        choice = input("Seçiminizi edin (1-8): ").strip()

        if choice == '1':
            print("Secim 1-i secdiniz. Kitab elave edirsiniz.")
            try:
                book_id = int(input("Kitab ID-ni daxil edin: "))
                title = input("kitabin adini qeyd edin: ")
                author = input("kitabin muellifini qeyd edin: ")
                publication_year = int(input("kitabin nesr olunma ilini qeyd edin: "))

                new_book = Book(book_id, title, author, publication_year)
                lib.add_book(new_book)
                print("Kitab ugurla elave olundu")
                

            except ValueError:
                print("Xeta! Id ve nesr olunma ili REQEM olmalidir!")
        
        elif choice == '2':
            print("Secim 2-ni secdiniz. yeni uzv qeydiyyatdan kecirirsiniz.")
            try:
                id = int(input("Uzv id-ni daxil edin: "))
                name = input("Uzv-un adini qeyd edin: ")
                email = input("email:")

                new_member = Member(id, name, email)
                lib.add_member(new_member)
            


            except ValueError :
                print("Xeta! Uzv id-si reqem olmalidir!")
        
        elif choice == '3':
            print("Secim 3-u secdiniz. Kitab borc goturursunuz.")
            try:
                book_id = int(input("Borc gotureceyiniz kitabin id-ni yazin: "))
                member_email = input("Uzv emailini qeyd edin: ")
                borrow_days = int(input("ne weder muddet borc gotureceyinizi qeyd edin: "))
                
                lib.borrow_book(book_id, member_email, borrow_days)

            except ValueError:
                print("Xeta! Kitab ID-si reqem olmalidir!")
        
        elif choice == '4':
            print("Secim 4-u secdiniz. Borcda olan kitabi qaytarirsiniz.")
            try:
                book_id = int(input("Qaytarmaq istediyiniz borcda olan kitabin ID-ni daxil edin: "))
                lib.return_book(book_id)
            
            except ValueError:
                print("Xeta! Kitab Id-si reqem olalidir!")
        
        elif choice == '5':
            print("secim 5-i secdiniz. Kitablar gosterilir.")
            lib.list_books()

        elif choice == '6':
            print("secim 6-ni secdiniz. uzvler gosterilir.")
            lib.list_members()
        
        elif choice == '7':
            print("secim 7 ni secdiniz. Uzv qeydiyyatdan cixarirsiziniz.")
            member_email = input("Qeydiyyatdan cixartmaq istediyiniz uzvun emailini qeyd edin: ")
            lib.remove_member(member_email)
            print("Uzv ugurla qeydiyyatdan cixarildi!")
        elif choice == '8':
            print("programdan Cixilir... melumatlar saxlanildi.")
            break
        else:
            print("Yanlsi secim! Zehmet olmasa 1-8 arasinda reqem secin.")


main()