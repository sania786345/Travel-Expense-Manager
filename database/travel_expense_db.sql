create database travel_expense_db;

use travel_expense_db;


CREATE TABLE expenses (
    expense_id INT AUTO_INCREMENT PRIMARY KEY,
    travel_date DATE NOT NULL,
    destination VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    payment_method VARCHAR(50),
    description VARCHAR(255)
);

INSERT INTO expenses
(travel_date, destination, category, amount,
payment_method, description)
VALUES
('2026-01-10','Goa','Hotel',3500,'UPI','Hotel booking'),
('2026-01-11','Goa','Food',1200,'Cash','Lunch and dinner'),
('2026-01-12','Goa','Transport',800,'UPI','Taxi charges'),
('2026-01-13','Goa','Shopping',1500,'Card','Beach shopping'),
('2026-01-14','Goa','Tickets',1000,'UPI','Entry tickets'),

('2026-02-05','Mumbai','Shopping',2500,'Card','Clothes shopping'),
('2026-02-06','Mumbai','Food',900,'UPI','Restaurant bill'),
('2026-02-07','Mumbai','Hotel',4000,'Card','Hotel booking'),
('2026-02-08','Mumbai','Transport',1200,'Cash','Cab expenses'),
('2026-02-09','Mumbai','Tickets',700,'UPI','Movie tickets'),

('2026-03-10','Delhi','Transport',1500,'Cash','Cab expenses'),
('2026-03-11','Delhi','Food',1100,'UPI','Food expenses'),
('2026-03-12','Delhi','Hotel',3000,'Card','Hotel booking'),
('2026-03-13','Delhi','Shopping',2000,'UPI','Shopping'),
('2026-03-14','Delhi','Tickets',500,'Cash','Museum tickets');

SELECT * FROM expenses;

select *from monthly_budgets;

CREATE TABLE monthly_budgets (
    budget_id INT AUTO_INCREMENT PRIMARY KEY,
    budget_month VARCHAR(7) NOT NULL UNIQUE,
    budget_amount DECIMAL(10,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);