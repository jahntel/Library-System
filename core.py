class Book:
    """Represents a book in the library."""

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{self.title} by {self.author}"

    def __len__(self):
        return self.pages

    def __eq__(self, other):
        if isinstance(other, Book):
            return self.title == other.title and self.author == other.author
        return False

class Library:
    """Represents a library that manages books."""

    def __init__(self):
        self.books = []

    def __getitem__(self, index):
        return self.books[index]

    def __len__(self):
        return len(self.books)

    def add_book(self, book, user_role=None):
        """Add a book to the library."""
        self.books.append(book)

    def borrow_item(self, item):
        """Borrow an item (demonstrates duck typing by accessing .title)."""
        # No type checking; assumes item has .title (duck typing)
        print(f"Borrowing: {item.title}")

    def return_item(self, item):
        """Return an item (demonstrates duck typing by accessing .title)."""
        # No type checking; assumes item has .title (duck typing)
        print(f"Returning: {item.title}")