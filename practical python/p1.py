FILE_NAME = "library.txt"

# ------------------ Utility Functions ------------------

def load_books():
    books = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                title, author, status = line.strip().split(" | ")
                books.append({
                    "title": title,
                    "author": author,
                    "status": status
                })
    except FileNotFoundError:
        pass
    return books


def save_books(books):
    with open(FILE_NAME, "w") as file:
        for book in books:
            file.write(f"{book['title']} | {book['author']} | {book['status']}\n")


# ------------------ Core Operations ------------------

def add_book():
    books = load_books()
    title = input("Enter book title: ").strip()

    for book in books:
        if book["title"].lower() == title.lower():
            print("❌ Book with this title already exists!")
            return

    author = input("Enter author name: ").strip()
    books.append({
        "title": title,
        "author": author,
        "status": "Available"
    })

    save_books(books)
    print("✅ Book added successfully!")


def borrow_book():
    books = load_books()
    title = input("Enter book title to borrow: ").strip()

    for book in books:
        if book["title"].lower() == title.lower():
            if book["status"] == "Available":
                book["status"] = "Borrowed"
                save_books(books)
                print("📘 Book borrowed successfully!")
                return
            else:
                print("❌ Book is already borrowed!")
                return

    print("❌ Book not found!")


def return_book():
    books = load_books()
    title = input("Enter book title to return: ").strip()

    for book in books:
        if book["title"].lower() == title.lower():
            if book["status"] == "Borrowed":
                book["status"] = "Available"
                save_books(books)
                print("📗 Book returned successfully!")
                return
            else:
                print("❌ Book is already available!")
                return

    print("❌ Book not found!")


def display_books():
    books = load_books()
    print("\n📚 Available Books:")
    for book in books:
        if book["status"] == "Available":
            print(f"- {book['title']} by {book['author']}")

    print("\n📕 Borrowed Books:")
    for book in books:
        if book["status"] == "Borrowed":
            print(f"- {book['title']} by {book['author']}")


# ------------------ Main Menu ------------------

def main():
    while True:
        print("\n====== Library Management System ======")
        print("1. Add Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. Display Books")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_book()
        elif choice == "2":
            borrow_book()
        elif choice == "3":
            return_book()
        elif choice == "4":
            display_books()
        elif choice == "5":
            print("👋 Exiting Library System. Goodbye!")
            break
        else:
            print("❌ Invalid choice! Try again.")


# ------------------ Run Program ------------------
main()
