CREATE DATABASE IF NOT EXISTS flight;

USE flight;

CREATE TABLE IF NOT EXISTS flights (
    id INT AUTO_INCREMENT PRIMARY KEY,
    Airline VARCHAR(100),
    Date_of_Journey DATE,
    Source VARCHAR(100),
    Destination VARCHAR(100),
    Route VARCHAR(255),
    Dep_Time VARCHAR(20),
    Duration VARCHAR(50),
    Total_Stops VARCHAR(50),
    Price DECIMAL(10,2),
    Flight_Availability VARCHAR(50)
);