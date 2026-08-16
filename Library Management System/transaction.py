def issue_book(books, members):
    book_id = int(input("Enter Book ID: "))
    member_id = int(input("Enter Member ID: "))

    book_found = None
    member_found = None

    for book in books:
        if book.get_book_id() == book_id:
            book_found = book
            break

    for member in members:
        if member.get_member_id() == member_id:
            member_found = member
            break

    if book_found is None:
        print("Book not found!")
        return

    if member_found is None:
        print("Member not found!")
        return

    if book_found.get_status() != "Available":
        print("Book is already issued!")
        return

    book_found.issue_book()
    print("Book issued successfully!")


def return_book(books):
    book_id = int(input("Enter Book ID: "))
    book_found = None
    for book in books:
        if book.get_book_id() == book_id:
            book_found = book
            break

    if book_found is None:
        print("Book not found!")
        return

    if book_found.get_status() == "Available":
        print("Book is already available!")
        return

    book_found.return_book()
    print("Book returned successfull!")
