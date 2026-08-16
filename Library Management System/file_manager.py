from book import Book
from member import Member


def save_books(books):

    file = open("Books.txt", "w")
    for book in books:
        file.write(
            f"{book.title}:{book.author}:{book.genre}:{book.get_book_id()}:{book.get_status()}:{book.created_at}\n"
        )
    file.close()
    print("Saved successfully!")


def save_members(members):

    file = open("Members.txt", "w")
    for member in members:
        file.write(
            f"{member.name}:{member.phone_no}:{member.email}:{member.get_member_id()}:{member.added_at}\n"
        )
    file.close()
    print("Saved successfully!")


def load_books():
    books = []

    try:
        file = open("Books.txt", "r")
        for line in file:
            title, author, genre, book_id, status, created_at = line.strip().split(":")
            book = Book(title, author, genre)

            book.load_data(book_id, status, created_at)
            books.append(book)
        file.close()
        print("Loaded successfully!")
    except FileNotFoundError:
        print("Books.txt not found!")

    return books


def load_members():
    members = []
    try:
        file = open("Members.txt", "r")
        for line in file:
            name, phone_no, email, member_id, added_at = line.strip().split(":")
            member = Member(name, phone_no, email)

            member.load_data(member_id, added_at)
            members.append(member)
        file.close()
        print("Loaded successfully!")
    except FileNotFoundError:
        print("Members.txt not found!")

    return members
