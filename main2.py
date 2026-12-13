class Library:

    def __init__(self):
        self.books = {
            "python": 200000,
            "java": 300000,
            "c++": 250000,
            "javascript": 180000
        }

    def show_books(self):
        print("\n----Library Books----")

        for title, price in self.books.items():
            print(f"{title}: {price} Toman")

    def add_book(self, title, price):
        if title in self.books:
            print("This book already exists")
        else:
            self.books[title] = price
            print("Book added successfully")
    def search_book(self, title):
        if title in self.books:
            print(f"Found: {title}")
            print(f"price: {self.books[title]}Toman")
        else:
            print("Book not found!")

    def calculate_total(self):
        total = sum(self.books.values())
        print(f"Total value: {total} Toman")

library = Library()

while True:
    print("\n1. Show books")
    print("2. Add book")
    print("3. Search book")
    print("4. Calculate total value")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.show_books()

    elif choice == "2":
        title = input("Book title: ")
        price = int(input("Book price: "))
        library.add_book(title, price)

    elif choice == "3":
        title = input("Search title: ")
        library.search_book(title)

    elif choice == "4":
        library.calculate_total()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
