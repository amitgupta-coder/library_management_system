from add_books import add
from issue_books import issue
from show_books import show
from return_books import return_books

def library():
    while True:
        print("\n1. Add Books")
        print("2. Show Book")
        print("3. Issue Book")
        print("4.Return Book")
        print("5. Exit")

        option=int(input("Select an option : "))
        if option==1:
            add()
        elif option==2:
            show()
        elif option==3:
            issue()
        elif option==4:
            return_books()
        elif option ==5:
            print("See You Again")
            break
        else:
            print("Thats Not valid option try again")
library()



        



    

              
    