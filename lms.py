# ==========================================
# LIBRARY MANAGEMENT SYSTEM (USER INPUT)
# ==========================================

library = []
library_graph = {}


# ------------------------------------------
# Basic Functions
# ------------------------------------------

def add_book(book_title):
    if book_title not in library:
        library.append(book_title)
        library_graph[book_title] = []
        print(f'"{book_title}" added successfully.')
    else:
        print("Book already exists.")


def add_multiple_books():
    n = int(input("How many books do you want to add? "))
    for i in range(n):
        book = input(f"Enter book {i+1} title: ")
        add_book(book)


def remove_book():
    book = input("Enter book title to remove: ")
    if book in library:
        library.remove(book)
        library_graph.pop(book, None)
        print("Book removed successfully.")
    else:
        print("Book not found.")


def is_book_available():
    book = input("Enter book title to check: ")
    if book in library:
        print("Book is available.")
    else:
        print("Book is NOT available.")


def count_books(library):
    if not library:
        return 0
    return 1 + count_books(library[1:])


def calculate_fine():
    days = int(input("Enter number of late days: "))
    rate = input("Enter rate per day (Press Enter for default 5): ")

    if rate == "":
        rate = 5
    else:
        rate = int(rate)

    fine = days * rate
    print("Total fine:", fine)


def sort_books():
    library.sort()
    print("Books sorted successfully.")
    print("Library:", library)


# ------------------------------------------
# Graph Functions
# ------------------------------------------

def add_relationship():
    book1 = input("Enter first book: ")
    book2 = input("Enter related book: ")

    if book1 in library_graph and book2 in library_graph:
        library_graph[book1].append(book2)
        print("Relationship added successfully.")
    else:
        print("Both books must exist in library.")


def dfs_library(graph, start_book, visited=None):
    if visited is None:
        visited = set()

    visited.add(start_book)
    print(start_book)

    for neighbor in graph[start_book]:
        if neighbor not in visited:
            dfs_library(graph, neighbor, visited)


def start_dfs():
    start_book = input("Enter starting book for DFS: ")
    if start_book in library_graph:
        print("DFS Traversal:")
        dfs_library(library_graph, start_book)
    else:
        print("Book not found in graph.")


# ------------------------------------------
# MENU SYSTEM
# ------------------------------------------

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Add Multiple Books")
    print("3. Remove Book")
    print("4. Check Availability")
    print("5. Count Books (Recursive)")
    print("6. Calculate Fine")
    print("7. Sort Books")
    print("8. Add Relationship")
    print("9. DFS Traversal")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = input("Enter book title: ")
        add_book(book)

    elif choice == "2":
        add_multiple_books()

    elif choice == "3":
        remove_book()

    elif choice == "4":
        is_book_available()

    elif choice == "5":
        print("Total books:", count_books(library))

    elif choice == "6":
        calculate_fine()

    elif choice == "7":
        sort_books()

    elif choice == "8":
        add_relationship()

    elif choice == "9":
        start_dfs()

    elif choice == "10":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")
