from utility import books
def show():
    if len(books)==0:
        print("Books not available")
    else:
        for name, count in books.items():
            print(name,":",count)
