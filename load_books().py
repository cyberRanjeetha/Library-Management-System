import json
class Library:
    def __init__(self):
        self.books = []
    def load_books(self):
        try:
          with open("books.json", "r") as file:
            books_data = json.load(file)

            self.books = []

            for item in books_data:
               book = Book(
                item["title"],
                item["author"],
                item["book_id"]
            )

            book.is_available = item["is_available"]
            self.books.append(book)

            print("Books loaded successfully")

        except FileNotFoundError:
          print("No saved books found")   


class Book:
    def __init__(self, title, author, book_id):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.is_available = True


# Create the objects AFTER defining the classes
Lib = Library()

book1 = Book("Python Basics", "John", 101)
book2 = Book("Java Basics", "David", 102)
book3 = Book("HTML Basics", "Alex", 103)
Lib.books.append(book1)
Lib.books.append(book2)
Lib.books.append(book3)
Lib.load_books()