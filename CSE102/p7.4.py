# Date: 16/03/2026
# 7.4 Book Class

class Book:
    def __init__(self, title, author, book_id):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.is_issued = False
    def issue(self):
        if not self.is_issued:
            self.is_issued = True
            print(f"Book '{self.title}' issued successfully")
        else:
            print(f"Book is already issued")
    def return_book(self):
        if self.is_issued:
            self.is_issued = False
            print(f"Book '{self.title}' returned successfully")
        else:
            print(f"Book was not issued")
    def display(self):
        status = "Issued" if self.is_issued else "Available"
        print(f"\n=== Book Details ===")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ID: {self.book_id}")
        print(f"Status: {status}")

title = input("Enter book title: ")
author = input("Enter author: ")
book_id = input("Enter book ID: ")
book = Book(title, author, book_id)
book.display()
book.issue()
book.display()
book.return_book()
book.display()
