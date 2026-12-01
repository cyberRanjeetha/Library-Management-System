import json
class Book:
    def __init__(self, title, author, book_id):
        self.title = title
        self.author = author
        self.book_id = book_id

class Library:
    def __init__(self):
        self.books = []
    def add_book(self,book):
        self.books.append(book)
        print("Book added successfully")

    def display_books(self):
      if not self.books:
        print("No books available")
      else:
        for book in self.books:
            print("Title:", book.title)
            print("Author:", book.author)
            print("Book ID:", book.book_id)

   
Lib = Library()

book1 = Book("Python Basics", "John", 101)
book2 = Book("Java Basics","David",102)
book3 = Book("HTML Basics","Alex",103)
Lib.add_book(book1)
Lib.add_book(book2)
Lib.add_book(book3)
print(len(Lib.books))

