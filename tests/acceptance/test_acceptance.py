from src.movie_booking.movie import Movie
from src.movie_booking.customer import Customer
from src.movie_booking.booking_system import BookingSystem
from application_driver import SystemDriver

def test_Successful_booking():
	customer = Customer("Steve", 25)
	movie = Movie("Princess Mononoke", 20)
	driver = SystemDriver(BookingSystem())

	result = driver.book_tickets(customer, movie, 2)

	assert result['success'] is True
	assert result['message'] == 'Booking successful'

def test_All_tickets_tooked_successfully():
	customer = Customer("Steve", 25)
	movie = Movie("Princess Mononoke", 20)
	driver = SystemDriver(BookingSystem())
	
	result = driver.book_tickets(customer, movie, 20)
	
	assert result['success'] is True
	assert result['message'] == 'Booking successful'
	assert result['tickets'] == 20
	assert movie.available_seats == 0

def test_Under_age_customer_failure():
	customer = Customer("Tom", 12)
	movie = Movie("Princess Mononoke", 20)
	driver = SystemDriver(BookingSystem())
	
	result = driver.book_tickets(customer, movie, 1)
	
	assert result['success'] is False
	assert result['message'] == 'Customer does not meet age requirement'

def test_Invalid_ticket_quantity_failure():
	customer = Customer("Steve", 25)
	movie = Movie("Princess Mononoke", 20)
	driver = SystemDriver(BookingSystem())

	result = driver.book_tickets(customer, movie, 0)

	assert result['success'] is False
	assert result['message'] == 'Invalid ticket quantity'

def test_Insufficient_Seats_Failure():
	customer = Customer("Steve", 25)
	movie = Movie("Princess Mononoke", 1)
	driver = SystemDriver(BookingSystem())

	result = driver.book_tickets(customer, movie, 2)

	assert result['success'] is False
	assert result['message'] == 'Not enough seats available'

def test_Sold_out_movie_failure():
	customer = Customer("Steve", 25)
	movie = Movie("Princess Mononoke", 0)
	driver = SystemDriver(BookingSystem())

	result = driver.book_tickets(customer, movie, 1)

	assert result['success'] is False
	assert result['message'] == 'Movie sold out'