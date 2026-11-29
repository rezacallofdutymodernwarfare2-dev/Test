CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(100),
    email VARCHAR(150),
    age INTEGER,
    city VARCHAR(100)
);
INSERT INTO users (username, email, age, city)
VALUES
('ali', 'ali@gmail.com', 22, 'Tehran'),
('reza', 'reza@gmail.com', 25, 'Florida'),
('sara', 'sara@gmail.com', 21, 'Baku'),
('mohammad', 'mohammad@gmail.com', 28, 'Berlin');
SELECT * FROM users;