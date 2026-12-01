import json
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        if not book.title or not book.author:
          print("Title and author cannot be empty")
          return
             
       
        for existing_book in self.books:
          if existing_book.book_id == book.book_id:
           print("Book ID already exists")
           return
        self.books.append(book)
        print("Book added successfully")   
    
    def display_books(self):
        if not self.books:
           print("No books available")
        else:
         for book in self.books:
            print(f"Title: {book.title}")
            print(f"Author: {book.author}")
            print(f"Book ID: {book.book_id}")
            print(f"Available: {book.is_available}") 
    def search_book(self,title):
       
       for book in self.books:
          if book.title.strip().lower() == title.strip().lower():
           print("Book found!")
           print("Title:", book.title)
           print("Author:", book.author)
           print("Book ID:", book.book_id)
          
           return
       else:
            print("\nbook is not found")
    def borrow_book(self, title):
       for book in self.books:
          if book.title.strip().lower() == title.strip().lower():
            if book.is_available:
                book.is_available = False
                print("Book borrowed successfully")
            else:
                print("Sorry, this book is already borrowed")
            return
       print("Book not found!")
    def return_book(self, title):
        for book in self.books:
            if book.title.strip().lower() == title.strip().lower():
              if not book.is_available:
               book.is_available = True
               print("Book returned successfully")
              else:
               print("This book was not borrowed")
              return
        else:
           print("Book not found!")
    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print("Book removed successfully") 
        else:
           print("Book not found!")
    def load_books(self):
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
    def __init__(self,title,author,book_id):
        self.title = title
        self.author = author
        self.book_id = book_id   
        self.is_available = True 
        
           
Lib = Library()



Lib.load_books()



while True:
    print("1. Add Book")
    print("2. Display Books")
    print("3. search Book")
    print("4. Exit")
    print("5. Borrow Book")
    print("6. Return Book")
    print("7. Remove Book")


    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        book_id = int(input("Enter book ID: "))

        book = Book(title, author, book_id)
        Lib.add_book(book)
        Lib.save_books()

    elif choice == "2":
        Lib.display_books()

    elif choice == "3":
      title = input("Enter book title to search: ")
      Lib.search_book(title)

    elif choice == "4":
      Lib.save_books()
      print("Thank you!")
      break

    elif choice == "5":
       title = input("Enter book title to borrow: ")
       Lib.borrow_book(title)
       Lib.save_books()

    elif choice == "6":
      title = input("Enter book title to return: ")
      Lib.return_book(title)
      Lib.save_books()

    elif choice == "7":
        book_id = int(input("Enter Book ID to remove: "))

        for book in Lib.books:
           if book.book_id == book_id:
              Lib.remove_book(book)
              Lib.save_books()
              break
        else:
           print("Book not found!")
     