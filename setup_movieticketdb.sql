DROP DATABASE IF EXISTS MovieTicketDB;

CREATE DATABASE MovieTicketDB;

USE MovieTicketDB;

CREATE TABLE Admin (
    Admin_id INT PRIMARY KEY AUTO_INCREMENT,
    Admin_name VARCHAR(100) NOT NULL,
    Admin_role VARCHAR(50)
);

CREATE TABLE MovieTicket_Website (
    Website_name VARCHAR(100) ,
    Website_url VARCHAR(255) PRIMARY KEY NOT NULL UNIQUE,
    Contact_no VARCHAR(15),
    Admin_id INT,
    FOREIGN KEY (Admin_id) REFERENCES Admin(Admin_id)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);
CREATE TABLE Customer (
    Cust_id INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(100) NOT NULL,
    Email_id VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE Movie (
    Movie_id INT PRIMARY KEY AUTO_INCREMENT,
    Movie_title VARCHAR(255) NOT NULL,
    Movie_description TEXT
);

CREATE TABLE Theatre (
    Theatre_id INT PRIMARY KEY AUTO_INCREMENT,
    Theatre_name VARCHAR(100) NOT NULL,
    Location VARCHAR(255),
    City VARCHAR(50)
);


CREATE TABLE Screen (
    Screen_id INT PRIMARY KEY AUTO_INCREMENT,
    Screen_name VARCHAR(50) NOT NULL,
    No_of_seats INT NOT NULL,
    Theatre_id INT,
    FOREIGN KEY (Theatre_id) REFERENCES Theatre(Theatre_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE Movie_Show (
    Show_id INT PRIMARY KEY AUTO_INCREMENT,
    Show_date DATE NOT NULL,
    Show_starttime TIME NOT NULL,
    Language VARCHAR(20),
    Movie_id INT,
    Theatre_id INT,
	Website_url VARCHAR(255),
    FOREIGN KEY (Movie_id) REFERENCES Movie(Movie_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (Theatre_id) REFERENCES Theatre(Theatre_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
	FOREIGN KEY (Website_url) REFERENCES MovieTicket_Website(Website_url)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE Tickets (
    Ticket_id INT NOT NULL AUTO_INCREMENT,
    Cust_id INT NOT NULL,
    Seat_no VARCHAR(10) NOT NULL,
    Price DECIMAL(8, 2) NOT NULL,
    Show_id INT,
    PRIMARY KEY (Ticket_id, Cust_id),
    FOREIGN KEY (Cust_id) REFERENCES Customer(Cust_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (Show_id) REFERENCES Movie_Show(Show_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);
CREATE TABLE Mobile_no (
    Cust_id INT NOT NULL,
    Mobile_number VARCHAR(15) NOT NULL,
    FOREIGN KEY (Cust_id) REFERENCES Customer(Cust_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    PRIMARY KEY (Cust_id, Mobile_number)
);
SHOW TABLES;
desc customer;

USE MovieTicketDB;

INSERT INTO Admin (Admin_name, Admin_role) 
VALUES ('Main Admin', 'Super Admin');

INSERT INTO MovieTicket_Website (Website_name, Website_url, Contact_no, Admin_id) 
VALUES ('BookMyTicket', 'https://bookmyticket.com', '9876543210', 1);

INSERT INTO Customer (Name, Email_id) 
VALUES 
('Alice Smith', 'alice@email.com'),
('Bob Johnson', 'bob@email.com'),
('Charlie Brown', 'charlie@email.com');

INSERT INTO Mobile_no (Cust_id, Mobile_number) 
VALUES 
(1, '1112223333'),
(1, '1112224444'), 
(2, '4445556666');

INSERT INTO Movie (Movie_title, Movie_description) 
VALUES 
('Epic Adventure Movie', 'A thrilling quest in a fantasy world.'),
('Sci-Fi Odyssey', 'A journey through space and time.'),
('Downtown Comedy', 'A hilarious look at city life.');

INSERT INTO Theatre (Theatre_name, Location, City) 
VALUES 
('Grand Cinema', '123 Main St', 'Metropolis'),
('Rex Theatre', '456 Oak Ave', 'Metropolis'),
('Uptown Movies', '789 Pine Ln', 'Gotham');

INSERT INTO Screen (Screen_name, No_of_seats, Theatre_id) 
VALUES 
('Screen 1', 150, 1),
('Screen 2', 100, 1),
('Main Hall', 200, 2);

INSERT INTO Movie_Show (Show_date, Show_starttime, Language, Movie_id, Theatre_id, Website_url) 
VALUES 
('2025-11-10', '18:00:00', 'English', 1, 1, 'https://bookmyticket.com'),
('2025-11-10', '19:00:00', 'English', 2, 2, 'https://bookmyticket.com'),
('2025-11-11', '14:00:00', 'Hindi', 3, 1, 'https://bookmyticket.com');

INSERT INTO Tickets (Cust_id, Seat_no, Price, Show_id) 
VALUES 
(1, 'A10', 250.00, 1),
(1, 'A11', 250.00, 1),
(2, 'B5', 300.00, 2);

SELECT * FROM Movie;

SELECT Theatre_name, Location FROM Theatre WHERE City = 'Metropolis';

SELECT Name, Email_id FROM Customer WHERE Cust_id = 1;

UPDATE Customer
SET Email_id = 'alice.smith@newemail.com'
WHERE Cust_id = 1;

SELECT * FROM Customer WHERE Cust_id = 1;

DELETE FROM Tickets
WHERE Ticket_id = 2;

SELECT * FROM Tickets;

DROP PROCEDURE IF EXISTS sp_AddNewShow;
DROP FUNCTION IF EXISTS fn_GetShowRevenue;
DROP TRIGGER IF EXISTS trg_Before_Customer_Update;
DROP TABLE IF EXISTS Customer_Audit;

DELIMITER //
CREATE PROCEDURE sp_AddNewShow (
    IN p_Show_date DATE, 
    IN p_Show_starttime TIME, 
    IN p_Language VARCHAR(20), 
    IN p_Movie_id INT, 
    IN p_Theatre_id INT,
    IN p_Website_url VARCHAR(255)
)
BEGIN
    INSERT INTO Movie_Show (Show_date, Show_starttime, Language, Movie_id, Theatre_id, Website_url)
    VALUES (p_Show_date, p_Show_starttime, p_Language, p_Movie_id, p_Theatre_id, p_Website_url);
END //
DELIMITER ;

CALL sp_AddNewShow('2025-11-12', '20:00:00', 'English', 2, 2, 'https://bookmyticket.com');

SELECT * FROM Movie_Show WHERE Show_date = '2025-11-12';

DELIMITER //
CREATE FUNCTION fn_GetShowRevenue (
    f_Show_id INT
) 
RETURNS DECIMAL(10, 2)
DETERMINISTIC
READS SQL DATA
BEGIN
    DECLARE v_TotalRevenue DECIMAL(10, 2);
    
    SELECT SUM(Price) 
    INTO v_TotalRevenue 
    FROM Tickets 
    WHERE Show_id = f_Show_id;
    
    RETURN IFNULL(v_TotalRevenue, 0.00);
END //
DELIMITER ;

SELECT fn_GetShowRevenue(1) AS RevenueForShow1;

CREATE TABLE Customer_Audit (
    Audit_id INT PRIMARY KEY AUTO_INCREMENT,
    Cust_id INT,
    Old_Email VARCHAR(100),
    Change_Timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);

DELIMITER //
CREATE TRIGGER trg_Before_Customer_Update
BEFORE UPDATE ON Customer
FOR EACH ROW
BEGIN
    
    IF OLD.Email_id <> NEW.Email_id THEN
        INSERT INTO Customer_Audit (Cust_id, Old_Email) 
        VALUES (OLD.Cust_id, OLD.Email_id);
    END IF;
END //
DELIMITER ;
SELECT * FROM Customer_Audit;
UPDATE Customer SET Email_id = 'alice.ne@email.com' WHERE Cust_id = 1;

SELECT * FROM Customer_Audit;
select * from Customer;

-- (Dropping object first to make the script re-runnable)
DROP TRIGGER IF EXISTS trg_Check_Seat_Availability;

-- 4. TRIGGER 2 (Prevent Double Booking)
-- This trigger fires BEFORE a new ticket is inserted.
-- It checks if the seat (NEW.Seat_no) for that specific show (NEW.Show_id)
-- is already present in the Tickets table. If it is, it blocks the insertion.

DELIMITER //
CREATE TRIGGER trg_Check_Seat_Availability
BEFORE INSERT ON Tickets
FOR EACH ROW
BEGIN
    DECLARE v_Seat_Count INT;

    -- Check if a ticket already exists for this show and seat
    SELECT COUNT(*)
    INTO v_Seat_Count
    FROM Tickets
    WHERE Show_id = NEW.Show_id AND Seat_no = NEW.Seat_no;

    -- If v_Seat_Count is > 0, the seat is already booked.
    IF v_Seat_Count > 0 THEN
        -- Raise a user-defined error to stop the INSERT
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'This seat is already booked for this show. Please select another seat.';
    END IF;
END //
DELIMITER ;

-- --- TESTING THE NEW TRIGGER ---
-- First, let's look at the tickets for Show_id = 1
-- We know from our INSERTs that Cust_id 1 has seat 'A10'.
SELECT * FROM Tickets WHERE Show_id = 1;

-- Now, let's try to book the exact same seat ('A10') for the same show (1)
-- for a different customer (Cust_id = 2).
-- This command will fail, and MySQL will return an error,
-- which proves our trigger is working correctly!
INSERT INTO Tickets (Cust_id, Seat_no, Price, Show_id) 
VALUES (2, 'A10', 300.00, 1);

-- To prove it's not blocking all tickets, let's book a different seat ('A12')
-- for the same customer and show. This will SUCCEED.
INSERT INTO Tickets (Cust_id, Seat_no, Price, Show_id) 
VALUES (2, 'A12', 300.00, 1);

-- You can verify that the new (valid) ticket was added
SELECT * FROM Tickets WHERE Show_id = 1;