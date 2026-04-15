import json

# BOOK CLASS
class Book:
    def __init__(self, book_id, title, author, issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = issued

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }

#LIBRARY CLASS
class Library:
    def __init__(self, file_name="library.json"):
        self.file_name = file_name
        self.books = {}
        self.load_data()

    # Load from JSON
    def load_data(self):
        try:
            with open(self.file_name, "r") as f:
                data = json.load(f)
                for book in data:
                    self.books[book["book_id"]] = Book(**book)
        except FileNotFoundError:
            self.books = {}

    # Save to JSON
    def save_data(self):
        with open(self.file_name, "w") as f:
            json.dump([book.to_dict() for book in self.books.values()], f, indent=4)

    # Add book
    def add_book(self, book_id, title, author):
        if book_id in self.books:
            print("Book ID already exists!")
            return
        self.books[book_id] = Book(book_id, title, author)
        self.save_data()
        print("Book added successfully!")

    # Search by title/author
    def search_book(self, keyword):
        found = False
        for book in self.books.values():
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                print(f"{book.book_id} | {book.title} | {book.author} | Issued: {book.issued}")
                found = True
        if not found:
            print("No matching books found.")

    # Issue book
    def issue_book(self, book_id):
        if book_id in self.books:
            if not self.books[book_id].issued:
                self.books[book_id].issued = True
                self.save_data()
                print("Book issued successfully!")
            else:
                print("Book already issued!")
        else:
            print("Book not found!")

    # Return book
    def return_book(self, book_id):
        if book_id in self.books:
            if self.books[book_id].issued:
                self.books[book_id].issued = False
                self.save_data()
                print("Book returned successfully!")
            else:
                print("Book was not issued!")
        else:
            print("Book not found!")

    # Reports
    def report(self):
        total = len(self.books)
        issued = sum(1 for b in self.books.values() if b.issued)
        print(f"Total Books: {total}")
        print(f"Issued Books: {issued}")

# MAIN MENU 
def main():
    lib = Library()

    while True:
        print("\n📚 Library Menu")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Report")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            book_id = input("Enter Book ID: ")
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            lib.add_book(book_id, title, author)

        elif choice == "2":
            keyword = input("Enter title/author to search: ")
            lib.search_book(keyword)

        elif choice == "3":
            book_id = input("Enter Book ID to issue: ")
            lib.issue_book(book_id)

        elif choice == "4":
            book_id = input("Enter Book ID to return: ")
            lib.return_book(book_id)

        elif choice == "5":
            lib.report()

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")

main()