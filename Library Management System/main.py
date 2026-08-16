from menu import show_menu
from book import Book
from member import Member
from file_manager import save_books, load_books, save_members, load_members
from transaction import issue_book, return_book
from statistics import show_statistics

books = []
members = []

while True:

    show_menu()

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        author = input("Enter author: ")
        genre = input("Enter genre: ")

        book = Book(name, author, genre)
        books.append(book)
        print("Book added successfully!")
    elif choice == "2":
        if len(books) == 0:
            print("No books available!")
        else:
            for book in books:
                book.show_details()
    elif choice == "3":
        title = input("Enter name of book to search: ")
        found = False
        for book in books:
            if book.title.lower() == title.lower():
                book.show_details()
                found = True
                break
        if not found:
            print("Book not available!")
    elif choice == "4":
        book_id = int(input("Enter book id: "))
        found = False
        for book in books:
            if book.get_book_id() == book_id:
                books.remove(book)
                print("Book deleted successfully!")
                found = True
                break
        if not found:
            print("Book not available!")
    elif choice == "5":
        name = input("Enter name: ")
        phone_no = input("Enter phone no: ")
        email = input("Enter email: ")
        member = Member(name, phone_no, email)
        members.append(member)
        print("Member added successfully!")
    elif choice == "6":
        if len(members) == 0:
            print("No member available!")
        else:
            for member in members:
                member.show_details()
    elif choice == "7":
        member_id = int(input("Enter member id to search: "))
        found = False
        for member in members:
            if member.get_member_id() == member_id:
                member.show_details()
                found = True
                break
        if not found:
            print("Member not available!")
    elif choice == "8":
        issue_book(books, members)

    elif choice == "9":
        return_book(books)
    elif choice == "10":
        show_statistics(books, members)
    elif choice == "11":
        save_books(books)
    elif choice == "12":
        books = load_books()
    elif choice == "13":
        save_members(members)
    elif choice == "14":
        members = load_members()
    elif choice == "15":
        print("Thank you!")
        break
    else:
        print("Invalid input!")
