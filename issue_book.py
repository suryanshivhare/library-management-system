from utility import books 
def issue():
     book_name= input("Enter a book name").upper()
     if book_name in books and books[book_name]>0:
        books[book_name]-=1
        customer_name= input("PLease tell your name")
        customer_address= input("please tell your address")
        print("Book assigned sucessfully")
        while True:
         print("***Charges of book per day***\nFor 1 week- 10Rs per day\nFor 2 week - 10*2 per day\nFor 3 week -10*3 per day\nwe do not give book more than 3 week")
         break
        

     else:
        print("Book is not avilable")
