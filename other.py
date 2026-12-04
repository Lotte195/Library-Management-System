from books import Book
from library import library

book10 = Book(year=1999, month = 1, day=1,  author = 'first author', title= "book1")


book1 =Book(year=1999, month =1,day= 1,book_number=112,author= " first author",title= "book one")
book2 = Book(year=2000,month= 1,day= 2,book_number=113,author= "second author", title="book two")
book3 = Book(year=2000, month=1,day=1,book_number=114, author="third author", title="book three")


# print(book1)
my_library = library()
my_library.addbook(book1)
my_library.addbook(book2)
my_library.addbook(book3)
test = my_library.search_by_year(2000)
print(test)