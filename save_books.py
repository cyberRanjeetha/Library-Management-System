import json 
class Library:
    def __init__(self):
        self.books = []
    def save_books(self):
         books_data = []

         for book in self.books:
            books_data.append({
            "title": book.title,
            "author": book.author,
            "book_id": book.book_id,
            "is_available": book.is_available
           })
         with open("books.json", "w") as file:
           json.dump(books_data, file, indent=4)

         print("Books saved successfully")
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
Lib.save_books()