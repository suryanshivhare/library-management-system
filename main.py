from utility import*
from add_book import*
from issue_book import*
from show_books import*
from return_books import*

def library():
    while True:
        print("*****Welcome To Digital library*****")
        print("\n1. Add Books")
        print("\n2. Show Books")
        print("\n3. Issue Books")
        print("\n4.  Return Books")
        print("\n5. Exit")
        choice=int(input("Enter your choice"))


        if choice==1: add()
        elif choice==2: show()
        elif choice==3: issue()
        elif choice==4: return_book()
        elif choice==5:
            print("Thank you \nVisit again")
            break 
        else: print("Invalid choice")
library()
