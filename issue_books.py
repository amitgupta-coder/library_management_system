from utils import issued_books,books
def issue():
    book_id=int(input("Enter book id to issue : "))
    if book_id in books:
        student=input("Enter student name :")
        book_name=books[book_id]
        issued_books[book_id]=(book_name,student)
        del books[book_id]
        print("book issued succesfully")
    else:
        print("Book not find")