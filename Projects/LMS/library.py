from book import Book
from user import User

class Library:
    #book = Book(1,  'Purpose Driven Life', 'Eric Warren', 2)
    def __init__(self):
        self.books = []
        self.catalog = []
        self.borrowed_books = []
        self.user = {}

    def add_book (self, book):
        self.books.append(book)
        print(f'Book {book} added to the library')

    def display_books(self):
        if not self.books:
            print('No Book Available')
        else:
            print(f'\nAvailable Books:')
            for book in self.books:
                #print(f'{book}')
                print(f'- {book.title} by {book.author}| ISBN: {book.book_id}')

    def find_book (self, book_title):
        for book in self.books:
            if book.title == book_title:
                return book
        return None

    def borrow_book (self, user_name, book_title):
        book = self.find_book(book_title)
        if not book:
            print('Book not found')
            return
        if user_name not in self.user:
            # in the next line an instance of User class was made
            self.user[user_name] = User(user_name)
        # In the next line the instance is stored in a variable for easy usage
        user = self.user[user_name]
        user.borrow_book(book)
        self.books.remove(book)

        print(f'{user_name} borrowed {book_title}')
        print(f"Borrowed books by {user_name}: {[b.title for b in user.borrowed_books]}")

    def return_book (self, user_name, book):
        if user_name not in self.user:
            print(f'{user_name} is not registered')
            return
        user = self.user[user_name]

        if user.return_book(book):
            self.books.append(book)
            print(f'{user_name} returned {book}')
        else:
            print('Book not found')
            print(f'{user_name} returned {book}')





