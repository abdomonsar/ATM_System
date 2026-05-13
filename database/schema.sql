CREATE DATABASE IF NOT EXISTS atm_system;

USE atm_system;

CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,

    full_name VARCHAR(100) NOT NULL,

    phone VARCHAR(20)
    UNIQUE NOT NULL,

    pin VARCHAR(10) NOT NULL,

    created_at TIMESTAMP
    DEFAULT CURRENT_TIMESTAMP,

    status ENUM('ACTIVE', 'BLOCKED')
    DEFAULT 'ACTIVE'
);

CREATE TABLE IF NOT EXISTS accounts (
    id INT PRIMARY KEY AUTO_INCREMENT,

    user_id INT NOT NULL,

    account_number VARCHAR(20)
    UNIQUE NOT NULL,

    balance DECIMAL(12,2)
    DEFAULT 0.00,

    account_type ENUM(
        'SAVINGS',
        'CURRENT'
    ) DEFAULT 'SAVINGS',

    status ENUM(
        'ACTIVE',
        'BLOCKED'
    ) DEFAULT 'ACTIVE',

    FOREIGN KEY (user_id)
    REFERENCES users(id)
    ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS transactions (
    id INT PRIMARY KEY AUTO_INCREMENT,

    sender_account VARCHAR(20),

    receiver_account VARCHAR(20),

    transaction_type ENUM(
        'DEPOSIT',
        'WITHDRAW',
        'TRANSFER'
    ) NOT NULL,

    amount DECIMAL(12,2)
    NOT NULL,

    transaction_date TIMESTAMP
    DEFAULT CURRENT_TIMESTAMP
);