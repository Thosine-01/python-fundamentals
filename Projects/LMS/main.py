from library import Library
from book import Book
#from user import User

def menu():
    # created an instance of the Library Class: name of instance == lawsons_library
    lawsons_library = Library()


    # the Library Class has lots of variables and method one of which include the add_book method
    # the add_book method basically append books to the books list which is a variable in the Library class
    lawsons_library.add_book(Book(1, 'Deep Work', 'Cal Newport'))
    lawsons_library.add_book(Book(2, 'Think and grow rich', 'Napolean Hill' ))
    lawsons_library.add_book(Book(3, 'Spirit', 'Napole Hill' ))



    while True:

        print("\n === Lawsons Library Menu ===")

        # As seen before that some books were added and stored in the book list.
        # so to display the books we first needed to check if there is nay book in the list then if there are any then I can loop over it and print it out
        print("1. Display Books")

        # To add book i will surely need the instance of the Book class
        # The input function is used to get all the information of the book to get the book instance
        # Once the book instance have been made, it is passed to the add_book function in the Library class so that the book can be append to the list of books
        print("2. Add Book")

        # To create a logic for borrow books, we need some certain parameters such has, the name of person borrowing the book and the book the person want to borrow.
        # to get this parameter, a user class is put in place and it has a method 'borrow_book' This method takes the name of the user and attribute it to the book he has requested to borrow then append this book to a list of borrowed books to check
        # then in the library some logic are been done when a user request to borrow book. first the library find the book to confirm if the book is in available. It does this by looping through all the books in the book list and check the title if it tally's with the book title
        # If the title tally's then we can go ahead and tender the book. and use a borrow_book method from the library to check the username of the person that want to borrow the book, then calling the borrow_book from the user.py to append the book to the list of borrowed books and to remove the book from the list of books
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Check Book")
        print("6. Exit")
        print(" ================= ")

        choice = input("Enter Your Option: ")

        if choice == "1":
            lawsons_library.display_books()
        elif choice == "2":
            Book_title = input("Enter Book Title: ")
            Book_author = input("Enter Author: ")
            Book_ISBN = int(input("Enter Book Serial No: "))
            new_book = Book(Book_ISBN, Book_title, Book_author)
            lawsons_library.add_book(new_book)
        elif choice == "3":
            user_name = input("Enter Your Name: ")
            book_title = input("Enter Book Title: ")
            lawsons_library.borrow_book(user_name, book_title)
        elif choice == "4":
            user_name = input("Enter Your Name: ")
            book = input("Enter Book Title: ")
            lawsons_library.return_book(user_name, book)


        elif choice == "6":
            print('Exiting .......')
            break
        else:
            print('Invalid Option')

if __name__ == "__main__":
    menu()