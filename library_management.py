
books = []

def add_book():
    name = input("Enter book name: ")
    author = input("Enter author name: ")

    book = {
        "name": name,
        "author": author,
        "available": True
    }

    books.append(book)
    print("Book added successfully!")

def view_books():
    if not books:
        print("No books available.")
        return

    print("\n===== BOOK LIST =====")

    for i, book in enumerate(books, 1):
        status = "Available" if book["available"] else "Borrowed"
        print(f"{i}. {book['name']} - {book['author']} ({status})")

def search_book():
    name = input("Enter book name to search: ").lower()

    found = False
    for book in books:
        if name in book["name"].lower():
            print(book)
            found = True

    if not found:
        print("Book not found.")

def borrow_book():
    view_books()

    try:
        number = int(input("Enter book number to borrow: "))

        if 1 <= number <= len(books):
            if books[number - 1]["available"]:
                books[number - 1]["available"] = False
                print("Book borrowed successfully!")
            else:
                print("Book is already borrowed.")
        else:
            print("Invalid book number.")

    except ValueError:
        print("Enter a valid number.")

def return_book():
    view_books()

    try:
        number = int(input("Enter book number to return: "))

        if 1 <= number <= len(books):
            if not books[number - 1]["available"]:
                books[number - 1]["available"] = True
                print("Book returned successfully!")
            else:
                print("This book was not borrowed.")
        else:
            print("Invalid book number.")

    except ValueError:
        print("Enter a valid number.")

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        borrow_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
