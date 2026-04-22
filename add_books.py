from utils import books
def add():
    book_id=int(input("Enter book id :"))
    book_name=input("Enter book name :")
    books[book_id]=book_name
    print("Book add succesfully")
