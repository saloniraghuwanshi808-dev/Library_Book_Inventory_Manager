import json
import os

FILE_NAME = "books.json"


def load_books():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_books(books):
    with open(FILE_NAME, "w") as file:
        json.dump(books, file, indent=4)


def add_book(books):
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    quantity = int(input("Enter Quantity: "))

    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "quantity": quantity
    }

    books.append(book)
    save_books(books)
    print("Book added successfully!")


def view_books(books):
    if not books:
        print("No books available.")
        return

    for book in books:
        print(book)


def search_book(books):
    book_id = input("Enter Book ID to search: ")

    for book in books:
        if book["id"] == book_id:
            print("Book Found:", book)
            return

    print("Book not found.")


def delete_book(books):
    book_id = input("Enter Book ID to delete: ")

    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            save_books(books)
            print("Book deleted successfully!")
            return

    print("Book not found.")


def main():
    books = load_books()

    while True:
        print("\n===== Library Book Inventory Manager =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Delete Book")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book(books)
        elif choice == "2":
            view_books(books)
        elif choice == "3":
            search_book(books)
        elif choice == "4":
            delete_book(books)
        elif choice == "5":
            print("Thank you for using Library Manager!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()