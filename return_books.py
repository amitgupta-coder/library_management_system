from utils import books,issued_books
def return_books():
    book_id=int(input("Enter book id to return :"))
    if book_id in issued_books:
        book_name, student = issued_books[book_id]
        del issued_books[book_id]
        books[book_id]=book_name
        print("book returned succesfully")
    else:
        print("This book was not issued")




    