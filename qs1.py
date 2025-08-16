class Book:
    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self.copies = copies


class Library:
    def __init__(self):
        self.books = {}

    def add_books(self, book):
        if not isinstance(book, Book):
            raise TypeError("only Book instances can be added.")
        if book.title in self.books:
            self.books[book.title].copies += book.copies
        else:
            self.books[book.title] = book

    @property
    def available_books(self):
        return [f"title: {book.title}, Copies: {book.copies}" for book in self.books.values()]


book1 = Book("love", "person1", 5)
book2 = Book("hate", "peron2", 3)
book3 = Book("love", "person1", 2)
lib = Library()
lib.add_books(book1)
lib.add_books(book2)
lib.add_books(book3)
print(lib.available_books)
