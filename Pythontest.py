class Library:

	def __init__(self,title,author,is_borrowed):
		self.title = title
		self.auth = author
		self.is_borrowed = is_borrowed

	def borrow(self):
		self.is_borrowed = True
		print(f'You have borrowed the book {self.title}')

	def return_book(self):
		self.is_borrowed = False
		print(f'You have returned the book {self.title}')

book = Library('Cartoon Guide to Physics', 'Larry Gonick',False)
book.borrow()
book.return_book()
book2 = Library('Julius Caesar','William Shakesphere',False)
book2.borrow()
book2.return_book()
book3 = Library('To Kill a Mockingbird','Harper Lee',False)
book3.borrow()
book3.return_book()