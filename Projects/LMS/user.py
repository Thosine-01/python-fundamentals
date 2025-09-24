class User:
    def __init__(self, name,):
        self.name = name
        self.borrowed_books = []


    def borrow_book(self, book):
        print(f"{self.name} is borrowing '{book}'")
        self.borrowed_books.append(book)

    def return_book(self, book):
        book_title = book.strip().lower()
        for b in self.borrowed_books:  # b is a Book object
            if b.title.strip().lower() == book_title:
                self.borrowed_books.remove(b)
                return True
        return False


    def __str__(self):
        return f'{self.name}, \nBook borrowed: {len(self.books)} \nBooks: {self.books}'

#user1 = User('John')
#user1.books = ['Lord of Rings', 'Green lantern', 'Love you more']
#print(user1)
