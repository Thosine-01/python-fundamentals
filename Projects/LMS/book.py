class Book:
    def __init__(self, book_id, title, author,):
        self.book_id = book_id
        self.title = title
        self.author = author
        #self.quantity = quantity

    def __str__(self):
        return f'{self.title} by {self.author}| ISBN: {self.book_id}'


#new_book = Book(22, 'Python Crash Course', 'Eric Matthes', 5 )
#new_book2 = Book(44, 'Queen Gambit', 'Toms Lawal', 2)

#print(new_book)
#print(new_book2)