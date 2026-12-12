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
            self.book[title] = price
            print("Book added successfully")
    def search_book(self, title):
        if title in self.books:
            print(f"Found: {title}")
            print(f"price: {self.books[title]}Toman")