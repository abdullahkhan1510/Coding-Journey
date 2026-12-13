class BookRecord:
    def __init__(self,book_id,title,pages):
        self.book_id = book_id
        self.title = title
        self.pages = pages
    
    def describe(self):
        return self.title + " ("+ str(self.pages) + " pages)"
    
    def is_long(self):
        return self.pages >= 300
books = []
for i in range(3):
    bookid = int(input("Enter book id: "))
    title = input("Enter title: ")
    pages = int(input("Enter pages: "))
    books.append(BookRecord(bookid,title,pages))
for i in range (3):
    print(books[i].describe())

count = 0
for i in range(3):
    if books[i].is_long():
        count += 1
    else:
        pass
print(f"Long books: {count}")