-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: May 13, 2026 at 10:33 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `atm_system`
--

-- --------------------------------------------------------

--
-- Table structure for table `accounts`
--

CREATE TABLE `accounts` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `account_number` varchar(20) NOT NULL,
  `balance` decimal(12,2) DEFAULT 0.00,
  `account_type` enum('SAVINGS','CURRENT') DEFAULT 'SAVINGS',
  `status` enum('ACTIVE','BLOCKED') DEFAULT 'ACTIVE'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `accounts`
--

INSERT INTO `accounts` (`id`, `user_id`, `account_number`, `balance`, `account_type`, `status`) VALUES
(4, 5, 'atm1001', 500.00, 'SAVINGS', 'ACTIVE'),
(5, 6, 'atm1002', 100.00, 'SAVINGS', 'ACTIVE');

-- --------------------------------------------------------

--
-- Table structure for table `remittances`
--

CREATE TABLE `remittances` (
  `id` int(11) NOT NULL,
  `transfer_number` varchar(30) NOT NULL,
  `sender_name` varchar(100) NOT NULL,
  `receiver_name` varchar(100) NOT NULL,
  `phone_number` varchar(20) NOT NULL,
  `network_name` varchar(50) NOT NULL,
  `amount` decimal(12,2) NOT NULL,
  `status` enum('Pending','Collected') DEFAULT 'Pending',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `transactions`
--

CREATE TABLE `transactions` (
  `id` int(11) NOT NULL,
  `sender_account` varchar(20) DEFAULT NULL,
  `receiver_account` varchar(20) DEFAULT NULL,
  `transaction_type` enum('DEPOSIT','WITHDRAW','TRANSFER','SEND REMITTANCE','COLLECT REMITTANCE') NOT NULL,
  `amount` decimal(12,2) NOT NULL,
  `transaction_date` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `transactions`
--

INSERT INTO `transactions` (`id`, `sender_account`, `receiver_account`, `transaction_type`, `amount`, `transaction_date`) VALUES
(133, NULL, 'atm1001', 'DEPOSIT', 200.00, '2026-05-12 18:20:18'),
(134, 'atm1001', NULL, 'WITHDRAW', 100.00, '2026-05-12 18:20:38'),
(135, 'atm1001', NULL, 'WITHDRAW', 200.00, '2026-05-12 18:21:06'),
(136, NULL, 'atm1001', 'DEPOSIT', 300.00, '2026-05-12 18:38:07'),
(137, NULL, 'atm1001', 'DEPOSIT', 200.00, '2026-05-12 19:33:54'),
(138, NULL, 'atm1001', 'DEPOSIT', 200.00, '2026-05-12 21:37:05'),
(139, 'atm1001', NULL, 'WITHDRAW', 100.00, '2026-05-12 21:37:14'),
(140, 'atm1001', 'atm1002', 'TRANSFER', 100.00, '2026-05-12 21:37:34');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `full_name` varchar(100) NOT NULL,
  `phone` varchar(20) NOT NULL,
  `pin` varchar(10) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `status` enum('ACTIVE','BLOCKED') DEFAULT 'ACTIVE',
  `is_locked` tinyint(1) DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `full_name`, `phone`, `pin`, `created_at`, `status`, `is_locked`) VALUES
(5, 'Abdulmajeed', '771944930', '7720', '2026-05-12 17:50:15', 'ACTIVE', 0),
(6, 'Ahmed', '777539336', '1234', '2026-05-12 18:04:35', 'ACTIVE', 0);

-- --------------------------------------------------------

--
-- Table structure for table `virtual_cards`
--

CREATE TABLE `virtual_cards` (
  `id` int(11) NOT NULL,
  `account_number` varchar(20) NOT NULL,
  `card_number` varchar(25) NOT NULL,
  `cvv` varchar(4) NOT NULL,
  `expiry_date` varchar(10) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `virtual_cards`
--

INSERT INTO `virtual_cards` (`id`, `account_number`, `card_number`, `cvv`, `expiry_date`, `created_at`) VALUES
(1, 'atm1001', '1315 7307 5271 2873', '149', '02/34', '2026-05-11 19:32:25'),
(2, 'atm1002', '3321 2257 4419 9792', '171', '11/30', '2026-05-12 18:12:44');

-- --------------------------------------------------------

--
-- Table structure for table `wallets`
--

CREATE TABLE `wallets` (
  `id` int(11) NOT NULL,
  `wallet_name` varchar(50) NOT NULL,
  `phone_number` varchar(20) NOT NULL,
  `balance` decimal(12,2) DEFAULT 0.00,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `wallets`
--

INSERT INTO `wallets` (`id`, `wallet_name`, `phone_number`, `balance`, `created_at`) VALUES
(22, 'Flousak', '777111222', 400.00, '2026-05-10 17:45:03'),
(23, 'Jawali', '777111222', 3200.00, '2026-05-10 17:45:03'),
(24, 'Nagaz', '777111222', 7400.00, '2026-05-10 17:45:03'),
(25, 'Flousak', '733444555', 2100.00, '2026-05-10 17:45:03'),
(26, 'Jawali', '733444555', 6800.00, '2026-05-10 17:45:03'),
(27, 'Nagaz', '711888999', 1500.00, '2026-05-10 17:45:03'),
(28, 'Flousak', '700123456', 9200.00, '2026-05-10 17:45:03'),
(29, 'Jawali', '700123456', 4100.00, '2026-05-10 17:45:03'),
(30, 'Nagaz', '755999888', 5600.00, '2026-05-10 17:45:03');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `accounts`
--
ALTER TABLE `accounts`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `account_number` (`account_number`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `remittances`
--
ALTER TABLE `remittances`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `transfer_number` (`transfer_number`);

--
-- Indexes for table `transactions`
--
ALTER TABLE `transactions`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `phone` (`phone`);

--
-- Indexes for table `virtual_cards`
--
ALTER TABLE `virtual_cards`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `card_number` (`card_number`);

--
-- Indexes for table `wallets`
--
ALTER TABLE `wallets`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `unique_wallet_account` (`wallet_name`,`phone_number`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `accounts`
--
ALTER TABLE `accounts`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `remittances`
--
ALTER TABLE `remittances`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=19;

--
-- AUTO_INCREMENT for table `transactions`
--
ALTER TABLE `transactions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=141;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `virtual_cards`
--
ALTER TABLE `virtual_cards`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `wallets`
--
ALTER TABLE `wallets`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=31;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `accounts`
--
ALTER TABLE `accounts`
  ADD CONSTRAINT `accounts_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
