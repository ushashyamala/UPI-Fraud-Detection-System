CREATE DATABASE upi_fraud_detection;
SHOW DATABASES;
USE upi_fraud_detection;
SELECT DATABASE();
CREATE TABLE transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    transaction_id VARCHAR(50),
    sender VARCHAR(100),
    receiver VARCHAR(100),
    amount DECIMAL(15,2),
    transaction_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    prediction VARCHAR(20),
    fraud_probability FLOAT
);
SHOW TABLES;

CREATE TABLE manual_transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    transaction_id VARCHAR(50),
    sender VARCHAR(100),
    receiver VARCHAR(100),
    amount DECIMAL(15,2),
    transaction_type VARCHAR(30),
    prediction VARCHAR(20),
    fraud_probability FLOAT,
    transaction_time DATETIME DEFAULT CURRENT_TIMESTAMP
);
SHOW TABLES;
DESCRIBE transactions;
DESCRIBE manual_transactions;
SHOW TABLES;