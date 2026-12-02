# Task-1: Mini Application using OOP - Library Management System

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    def display(self):
        status = "Available" if self.is_available else "Issued"
        print(f"{self.title} by {self.author} - {status}")

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        self.books.append(Book(title, author))
        print("Book added:", title)

    def show_books(self):
        print("\n--- All Books ---")
        for b in self.books:
            b.display()

    def issue_book(self, title):
        for b in self.books:
            if b.title == title and b.is_available:
                b.is_available = False
                print("Issued:", title)
                return
        print("Book not available:", title)

    def return_book(self, title):
        for b in self.books:
            if b.title == title and not b.is_available:
                b.is_available = True
                print("Returned:", title)
                return
        print("Book not found / already returned:", title)

# Testing
lib = Library()
lib.add_book("Python Basics", "Guido")
lib.add_book("Java", "James")
lib.show_books()
lib.issue_book("Python Basics")
lib.show_books()
lib.return_book("Python Basics")
lib.show_books()
