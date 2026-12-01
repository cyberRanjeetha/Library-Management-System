class Book:
    def __init__(self,title,author,book_id):
        self.title = title
        self.author = author
        self.book_id = book_id
    def display_info(self):
         
         print(f"Title: {self.title}")
         print(f"Author: {self.author}")
         print(f"Book ID: {self.book_id}")
         

book1 = Book("python basics","john",101)
book2 = Book("Java Basics","David",102)
book3 = Book("HTML Basics","Alex",103)

book1.display_info()
book2.display_info()
book3.display_info()