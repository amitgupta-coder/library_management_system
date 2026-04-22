from utils import books
def show():
    if not books:
        print("No books available")
    else:
        for id , name in books.items():
            print(id,":",name)
