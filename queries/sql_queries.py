# Admin
INSERT_ADMIN = "INSERT INTO Admin (Admin_name, Admin_role) VALUES (%s, %s)"
SELECT_ADMINS = "SELECT * FROM Admin"

# Website
INSERT_WEBSITE = "INSERT INTO MovieTicket_Website (Website_name, Website_url, Contact_no, Admin_id) VALUES (%s, %s, %s, %s)"
SELECT_WEBSITES = "SELECT * FROM MovieTicket_Website"

# Customer
INSERT_CUSTOMER = "INSERT INTO Customer (Name, Email_id) VALUES (%s, %s)"
SELECT_CUSTOMERS = "SELECT * FROM Customer"

# Mobile
INSERT_MOBILE = "INSERT INTO Mobile_no (Cust_id, Mobile_number) VALUES (%s, %s)"
SELECT_MOBILES = "SELECT * FROM Mobile_no"

# Movie
INSERT_MOVIE = "INSERT INTO Movie (Movie_title, Movie_description) VALUES (%s, %s)"
SELECT_MOVIES = "SELECT * FROM Movie"

# Theatre
INSERT_THEATRE = "INSERT INTO Theatre (Theatre_name, Location, City) VALUES (%s, %s, %s)"
SELECT_THEATRES = "SELECT * FROM Theatre"

# Screen
INSERT_SCREEN = "INSERT INTO Screen (Screen_name, No_of_seats, Theatre_id) VALUES (%s, %s, %s)"
SELECT_SCREENS = "SELECT * FROM Screen"

# Show (with stored procedure)
INSERT_SHOW = "CALL sp_AddNewShow(%s, %s, %s, %s, %s, %s)"
SELECT_SHOWS = """
SELECT ms.Show_id, ms.Show_date, ms.Show_starttime, ms.Language,
       m.Movie_title, t.Theatre_name, mw.Website_name
FROM Movie_Show ms
JOIN Movie m ON ms.Movie_id = m.Movie_id
JOIN Theatre t ON ms.Theatre_id = t.Theatre_id
JOIN MovieTicket_Website mw ON ms.Website_url = mw.Website_url
"""

# Ticket
INSERT_TICKET = "INSERT INTO Tickets (Cust_id, Seat_no, Price, Show_id) VALUES (%s, %s, %s, %s)"
SELECT_TICKETS = "SELECT * FROM Tickets"

# Revenue
SHOW_REVENUE = "SELECT fn_GetShowRevenue(%s) AS Revenue"

# Add to queries/sql_queries.py
SELECT_BOOKED_SEATS = "SELECT Seat_no FROM Tickets WHERE Show_id = %s ORDER BY Seat_no"
