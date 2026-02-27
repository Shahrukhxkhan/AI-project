class Library:
    def __init__(self):
        self.books = []
        self.graph = {}

    # -------------------------
    # Add Single Book
    # -------------------------
    def add_book(self, book_title):
        if book_title not in self.books:
            self.books.append(book_title)
            self.graph[book_title] = []
            print(f'"{book_title}" added successfully.')
        else:
            print(f'"{book_title}" already exists.')

    # -------------------------
    # Add Multiple Books
    # -------------------------
    def add_multiple_books(self, *books):
        for book in books:
            self.add_book(book)

    # -------------------------
    # Remove Book
    # -------------------------
    def remove_book(self, book_title):
        if book_title in self.books:
            self.books.remove(book_title)
            self.graph.pop(book_title, None)

            # Remove references from other books
            for related in self.graph.values():
                if book_title in related:
                    related.remove(book_title)

            print(f'"{book_title}" removed successfully.')
        else:
            print(f'"{book_title}" not found.')

    # -------------------------
    # Check Availability
    # -------------------------
    def is_book_available(self, book_title):
        if book_title in self.books:
            print(f'"{book_title}" is available.')
            return True
        else:
            print(f'"{book_title}" is not available.')
            return False

    # -------------------------
    # Count Books (Recursive)
    # -------------------------
    def count_books(self):
        def recursive_count(book_list):
            if not book_list:
                return 0
            return 1 + recursive_count(book_list[1:])
        return recursive_count(self.books)

    # -------------------------
    # Calculate Fine
    # -------------------------
    def calculate_fine(self, days_late, rate_per_day=5):
        fine = days_late * rate_per_day
        print(f"Fine for {days_late} days late: {fine}")
        return fine

    # -------------------------
    # Add Relationship (Graph Edge)
    # -------------------------
    def add_relationship(self, book1, book2):
        if book1 in self.graph and book2 in self.graph:
            self.graph[book1].append(book2)
            self.graph[book2].append(book1)
            print(f'Relationship added between "{book1}" and "{book2}".')
        else:
            print("Both books must exist in library.")

    # -------------------------
    # DFS Traversal
    # -------------------------
    def dfs(self, start_book, visited=None):
        if visited is None:
            visited = set()

        if start_book not in self.graph:
            print("Book not found in library.")
            return

        visited.add(start_book)
        print(start_book)

        for neighbor in self.graph[start_book]:
            if neighbor not in visited:
                self.dfs(neighbor, visited)


# ---------------------------------
# Main Program (User Input Based)
# ---------------------------------

library = Library()

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. Add Multiple Books")
    print("3. Remove Book")
    print("4. Check Availability")
    print("5. Count Books")
    print("6. Calculate Fine")
    print("7. Add Relationship Between Books")
    print("8. DFS Traverse")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = input("Enter book title: ")
        library.add_book(book)

    elif choice == "2":
        books = input("Enter book titles separated by commas: ")
        book_list = [b.strip() for b in books.split(",")]
        library.add_multiple_books(*book_list)

    elif choice == "3":
        book = input("Enter book title to remove: ")
        library.remove_book(book)

    elif choice == "4":
        book = input("Enter book title to check: ")
        library.is_book_available(book)

    elif choice == "5":
        print("Total Books:", library.count_books())

    elif choice == "6":
        days = int(input("Enter number of days late: "))
        library.calculate_fine(days)

    elif choice == "7":
        b1 = input("Enter first book: ")
        b2 = input("Enter second book: ")
        library.add_relationship(b1, b2)

    elif choice == "8":
        start = input("Enter starting book for DFS: ")
        print("DFS Traversal:")
        library.dfs(start)

    elif choice == "9":
        print("Exiting system...")
        break

    else:
        print("Invalid choice. Try again.")