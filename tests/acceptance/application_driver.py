class SystemDriver:
	def __init__(self, BookingSystem):
		self.BookingSystem = BookingSystem

	def book_tickets(self, Customer, Movie, tickets):
		return self.BookingSystem.book_ticket(Customer, Movie, tickets)