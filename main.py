from library_system import Book, Library, permission_check, track_access

# Apply decorators to Library methods (done here for demo; in practice, apply in class def)
Library.add_book = permission_check("Admin")(Library.add_book)
Library.borrow_item = track_access(Library.borrow_item)
Library.return_item = track_access(Library.return_item)

if __name__ == "__main__":
    # Demonstration
    print("=== Smart Library System Demo ===")

    # Create library and books
    my_library = Library()
    book1 = Book("Python Mastery", "Guido van Rossum", 300)
    book2 = Book("Clean Code", "Robert C. Martin", 464)

    # Add books (with admin role)
    try:
        my_library.add_book(book1, user_role="Admin")
        my_library.add_book(book2, user_role="Admin")
    except PermissionError as e:
        print(e)

    # Iterate over library
    print("\nLibrary Books:")
    for book in my_library:
        print(book)

    # Borrow and return (with duck typing demo)
    print("\nBorrowing and Returning:")
    my_library.borrow_item(book1)  # Book object
    my_library.return_item(book1)

    # Duck typing: any object with .title
    class Magazine:
        def __init__(self, title):
            self.title = title

    mag = Magazine("Tech Weekly")
    my_library.borrow_item(mag)  # Works seamlessly if has .title
    my_library.return_item(mag)

    # Attempt add without admin
    try:
        my_library.add_book(Book("Test", "Author", 100), user_role="User")
    except PermissionError as e:
        print(f"\n{e}")

    # Other magic methods
    print(f"\nBook1 length: {len(book1)} pages")
    print(f"Book1 == Book2: {book1 == book2}")