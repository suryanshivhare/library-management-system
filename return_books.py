from utility import books
def return_book():
    book_name= input("Enter a book name").upper()
    giving_week=int(input("Enter number giving_week"))
    return_week=int(input("Enter number return_week"))
    amt=10
    if book_name in books :
     books[book_name]+=1
     if (giving_week<return_week):
        print("pay extra fine")
     elif (giving_week==return_week)==1:
        print(f"Amount={amt*7}")
     elif (giving_week==return_week)==2:
        print(f"Amount={amt*14}")
     elif (giving_week==return_week)==3:
        print(f"Amount={amt*21}")
    else:
        print("Book is not available")
