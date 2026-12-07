Feature: Movie Ticket Booking
Scenario: Successful booking
Given a movie has 20 seats
And a customer is 25 years old
When 2 tickets are booked
Then booking succeeds

Feature: Movie Ticket Booking
Scenario: Maximum tickets booked
Given a movie has 20 seats
And a customer is 25 years old
When 20 tickets are booked
Then booking succeeds

Feature: Movie Ticket Booking
Scenario: Underage customer
Given a movie has 20 seats
And a customer is 12 years old
When 1 ticket is booked
Then Booking Fails

Feature: Movie Ticket Booking
Scenario: Invalid ticket quantity
Given a movie has 20 seats
And a customer is 25 years old
When 0 tickets are booked
Then Booking Fails

Feature: Movie Ticket Booking
Scenario: Insufficient seats
Given a movie has 1 seat
And a customer is 25 years old
When 2 tickets are booked
Then Booking Fails

Feature: Movie Ticket Booking
Scenario: Sold out movie
Given a movie has 0 seats
And a customer is 25 years old
When 1 ticket is booked
Then Booking Fails
