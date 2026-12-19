import struct

Filename = "library.txt"
Record_Size = 60

def pack_record(book_id,title,author,stock):
    title = title.strip().encode().ljust(30)
    author = author.strip().encode().ljust(30)

    return struct.pack('i30s20si',book_id,title,author,stock)

def unpack_record(record_bytes):
    book_id,title,author,stock = struct.unpack('i30s20si',record_bytes)

    return{
        "BookId" : book_id,
        "Title" : title.decode().strip(),
        "Author" : author.decode().strip(),
        "Stock"  : stock
    }

def add_book():
    book_id = int(input("Enter the book id: "))
    title = input("Enter the Book Title: ")
    author = input("Enter the author: ")
    stock = int(input("Enter the stock: "))

    record = pack_record(book_id,title,author,stock)

    with open(Filename,'ab') as f:
        f.write(record)
        print("Record Inserted Successfully..!")

def view_books():
    with open(Filename,'rb') as f:
        print("\n==Book Records==")

        while True:
            record = f.read(Record_Size)
            if not record:
                break
            book = unpack_record(record)
            print(book)

def search_books():
    book_id = int(input("Enter the book id: "))

    with open(Filename,'rb') as f:
        while True:
            record = f.read(Record_Size)
            if not record:break
            book = unpack_record(record)
            if book["BookId"] == book_id:
                print("Book Found: ",book)
                return
        print("Book not Found..")

def delete_books():

    book_id = int(input("Enter the book id: "))
    found = False

    with open(Filename,'r+b') as f:
        index = 0
        while True:
            f.seek(index * Record_Size)
            record = f.read(Record_Size)
            if not record:break
            book = unpack_record(record)
            if book["BookId"] == book_id:
                f.seek(index * Record_Size)
                book['Stock'] = 0
                f.write(pack_record(book["BookId"],book["Title"],book["Author"],book["Stock"]))
                found = True
                print("Book deleted(stock=0)")
                break
            index += 1

