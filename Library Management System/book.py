from datetime import datetime


class Book:
    next_book_id = 1001

    def __init__(self, title, author, genre):
        self.title = title
        self.author = author
        self.genre = genre
        self.__book_id = Book.next_book_id
        Book.next_book_id += 1
        self.__status = "Available"
        self.created_at = datetime.now().strftime("%d-%m-%Y %H-%M-%S")

    def get_book_id(self):
        return self.__book_id

    def get_status(self):
        return self.__status

    def set_status(self, status):
        self.__status = status

    def issue_book(self):
        self.__status = "Issued"

    def return_book(self):
        self.__status = "Available"

    def show_details(self):
        print("------ Book Details ------")
        print("Title:", self.title)
        print("Author:", self.author)
        print("Genre:", self.genre)
        print("Book Id:", self.get_book_id())
        print("Status:", self.get_status())
        print("Created At:", self.created_at)
        print("---------------------------")

    def load_data(self, book_id, status, created_at):
        self._Book__book_id = int(book_id)
        self._Book__status = status
        self.created_at = created_at
