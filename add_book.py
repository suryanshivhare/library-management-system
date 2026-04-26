from utility import books
def add():
    book_name=input("Enter book name").upper()
    if book_name in books:
        books[book_name]+=1
    else:
        books[book_name]=1
        print(f"book added:{book_name} ")

