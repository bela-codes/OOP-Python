class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' by {book.author} added to the library.")

    def display_books(self):
        if not self.books:
            print("The library has no books.")
            return
        
        print("Library Catalog:")
        for book in self.books:
            status = "Available" if book.is_available else "Not Available"
            print(f" - {book.title} by {book.author} [{status}]")
        
    
    def lend_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.is_available:
                    book.is_available = False
                    print(f"You have successfully borrowed '{book.title}'.")
                    return
                else:
                    print(f"'{book.title} is currently not available.'")
                    return

        print(f"Book titled '{title} not found in the library.'")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if not book.is_available:
                    book.is_available = True
                    print(f"You have successfully returned '{book.title}'.")
                    return
                else:
                    print(f"'{book.title}' was not borrowed.")
                    return
        print(f"Book titled '{title}' not found in the library.")



book1 = Book("1984", "George Orwell")
book2 = Book("To Kill a Mockingbird", "Harper Lee")

library = Library()
library.add_book(book1)
library.add_book(book2)

library.display_books()

library.lend_book("1984")
library.display_books()

library.return_book("1984")
library.display_books()
