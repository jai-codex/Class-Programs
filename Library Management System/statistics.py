def show_statistics(books, members):

    total_books = len(books)
    total_members = len(members)

    available_books = 0
    issued_books = 0

    for book in books:
        if book.get_status() == "Available":
            available_books += 1
        else:
            issued_books += 1

    print("\n---------- LIBRARY STATISTICS ------------")
    print(f"Total Books     :{total_books}")
    print(f"Total Members   :{total_members}")
    print(f"Available Books :{available_books}")
    print(f"Issued Books    :{issued_books}")
