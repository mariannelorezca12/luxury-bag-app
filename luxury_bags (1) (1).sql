-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 15, 2025 at 07:54 AM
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
-- Database: `luxury_bags`
--

-- --------------------------------------------------------

--
-- Table structure for table `branded_bags`
--

CREATE TABLE `branded_bags` (
  `id` int(10) UNSIGNED NOT NULL,
  `brand` varchar(50) NOT NULL,
  `type` varchar(50) NOT NULL,
  `material` varchar(250) NOT NULL,
  `color` varchar(50) NOT NULL,
  `price` decimal(10,2) NOT NULL,
  `stock` int(11) NOT NULL,
  `image` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `branded_bags`
--

INSERT INTO `branded_bags` (`id`, `brand`, `type`, `material`, `color`, `price`, `stock`, `image`) VALUES
(1, 'Louis Vuitton', 'Crossbody', 'Canvas', '  Metallic Rose, Gold, White, Beige', 2500.00, 2, NULL),
(5, 'Hermès', 'Clutch', 'Leather', 'pink', 2500.00, 5, NULL),
(7, 'Gucci', 'Chain Bag', 'Beaded Fabric', 'Blush Pink', 2500.00, 9, NULL),
(8, 'Chanel', 'Clutch', 'Mesh', 'Metallic Rose', 2000.00, 10, NULL),
(9, 'Prada', 'Shoulder Bag', 'Synthetic', 'Metallic Rose', 3000.00, 12, NULL),
(10, 'Hermes', 'Tote', 'Canvas', 'Beige', 2500.00, 350, NULL),
(11, 'Chanel', 'Bucket Bag', 'Synthetic', 'Emerald', 2500.00, 10, NULL),
(12, 'Hermès', 'Crossbody', 'Crystal', 'Beige', 2500.00, 16, NULL),
(13, 'Dior', 'Clutch', 'Vegan Leather', 'Navy Blue', 3000.00, 10, NULL),
(14, 'Hermes', 'Sling Bag', 'Vegan Leather', 'Mint Green', 2500.00, 19, NULL),
(15, 'Celine', 'Bucket Bag', 'Vegan Leather', 'Emerald', 2500.00, 16, NULL),
(16, 'PRADA', 'Shoulder Bag', 'Crystal', 'Navy Blue', 3000.00, 14, NULL),
(17, 'Hermes', 'Clutch', 'Crystal', 'Emerald', 3000.00, 15, NULL),
(18, 'Prada', 'Hand Bag', 'Mesh', 'Black', 3000.00, 200, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `orders`
--

CREATE TABLE `orders` (
  `id` int(10) UNSIGNED NOT NULL,
  `user_id` int(11) DEFAULT NULL,
  `brand` varchar(50) NOT NULL,
  `type` varchar(50) NOT NULL,
  `material` varchar(100) NOT NULL,
  `color` varchar(50) NOT NULL,
  `quantity` int(11) NOT NULL,
  `total` decimal(10,2) NOT NULL,
  `price` decimal(10,2) NOT NULL,
  `order_date` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `payment_method` varchar(50) NOT NULL DEFAULT current_timestamp(),
  `receipt` text NOT NULL,
  `transaction_no` varchar(50) NOT NULL,
  `payment_type` varchar(20) DEFAULT NULL,
  `installment_term` varchar(30) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `orders`
--

INSERT INTO `orders` (`id`, `user_id`, `brand`, `type`, `material`, `color`, `quantity`, `total`, `price`, `order_date`, `payment_method`, `receipt`, `transaction_no`, `payment_type`, `installment_term`) VALUES
(32, NULL, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2500.00, 0.00, '0000-00-00 00:00:00', '0', '', '', NULL, ''),
(33, NULL, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2500.00, 0.00, '0000-00-00 00:00:00', '0', '', '', NULL, ''),
(34, NULL, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2500.00, 0.00, '0000-00-00 00:00:00', '0', '', '', NULL, ''),
(35, NULL, 'Chanel', 'Clutch', '', 'White', 1, 3200.00, 0.00, '0000-00-00 00:00:00', '0', '', '', NULL, ''),
(36, NULL, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2500.00, 0.00, '0000-00-00 00:00:00', '0', '', '', NULL, ''),
(37, NULL, 'Chanel', 'Flap Bag', '', 'Pink', 1, 3200.00, 0.00, '0000-00-00 00:00:00', '0', '', '', NULL, ''),
(38, NULL, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2500.00, 0.00, '0000-00-00 00:00:00', '0', '', '', NULL, ''),
(39, NULL, 'Dior', 'Sling BAG', '', 'Pink', 1, 5000.00, 0.00, '0000-00-00 00:00:00', '0', '', '', NULL, ''),
(40, NULL, 'Chanel', 'Flap Bag', '', 'Black', 1, 2560.00, 0.00, '2025-06-21 07:55:15', '0', '', '', NULL, ''),
(41, NULL, 'Chanel', 'Flap Bag', '', 'Black', 1, 2560.00, 0.00, '2025-06-21 07:56:18', '0', '', '', NULL, ''),
(42, NULL, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2000.00, 0.00, '2025-06-21 08:07:05', '0', '', '', NULL, ''),
(43, NULL, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2000.00, 0.00, '2025-06-21 09:39:53', '0', '', '', NULL, ''),
(44, NULL, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2000.00, 0.00, '2025-06-21 09:56:39', '0', '', '', NULL, ''),
(45, NULL, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2500.00, 0.00, '2025-06-21 13:45:27', '0', '', '', NULL, ''),
(46, NULL, 'Chanel', 'Flap Bag', '', 'Black', 1, 3200.00, 0.00, '2025-06-21 13:47:58', '0', '', '', NULL, ''),
(47, NULL, 'Louis Vuitton', 'Crossbody', '', 'Brown', 1, 2500.00, 0.00, '0000-00-00 00:00:00', '0', '', '', NULL, ''),
(48, NULL, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2000.00, 0.00, '2025-06-23 02:41:45', 'Gcash', '', '', NULL, ''),
(49, 16, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2000.00, 2500.00, '2025-06-23 14:39:22', 'Cash', '', 'TXN83961', NULL, ''),
(50, 16, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2500.00, 2500.00, '2025-06-24 08:03:01', 'Cash', '', 'TXN84410', NULL, ''),
(51, 16, 'Gucci', 'Shoulder Bag', '', 'Red,Khaki,Brown', 1, 2800.00, 2800.00, '2025-06-24 08:11:04', 'Cash', '', 'TXN27203', NULL, ''),
(52, 16, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2500.00, 2500.00, '2025-06-24 08:18:49', 'Cash', '', 'TXN60191', NULL, ''),
(53, 16, 'Gucci', 'Shoulder Bag', '', 'Red,Khaki,Brown', 1, 2800.00, 2800.00, '2025-06-24 08:20:43', 'Cash', '', 'TXN75876', NULL, ''),
(54, 16, 'Gucci', 'Shoulder Bag', '', 'Red,Khaki,Brown', 1, 2800.00, 2800.00, '2025-06-24 08:23:39', 'Cash', '', 'TXN19994', NULL, ''),
(55, 16, 'Gucci', 'Shoulder Bag', '', 'Red,Khaki,Brown', 1, 2800.00, 2800.00, '2025-06-24 08:41:25', 'Cash', '', 'TXN24665', NULL, ''),
(56, 16, 'Gucci', 'Shoulder Bag', '', 'Red,Khaki,Brown', 1, 2800.00, 2800.00, '2025-06-24 08:49:03', 'Cash', '', 'TXN43819', NULL, ''),
(57, 16, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2500.00, 2500.00, '2025-06-24 08:51:08', 'Cash', '', 'TXN91148', NULL, ''),
(58, 16, 'Chanel', 'Flap Bag', '', 'Black', 1, 3200.00, 3200.00, '2025-06-24 08:53:38', 'Cash', '', 'TXN31749', NULL, ''),
(59, 16, 'hermes', 'sling bag', '', 'pink, red', 1, 1500.00, 1500.00, '2025-06-24 09:24:41', 'Cash', '', 'TXN24277', NULL, ''),
(60, 16, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2500.00, 2500.00, '2025-06-25 06:05:15', 'Cash', '', 'TXN88584', NULL, ''),
(61, 16, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2500.00, 2500.00, '2025-06-25 06:23:59', 'Cash', '', 'TXN65747', NULL, ''),
(62, 16, 'Gucci', 'Shoulder Bag', '', 'Red,Khaki,Brown', 1, 2240.00, 2800.00, '2025-06-25 06:44:05', 'Cash', '', 'TXN82816', NULL, ''),
(63, 16, 'Dior', 'sling bag', '', 'pink', 1, 2500.00, 2500.00, '2025-06-25 06:59:50', 'Cash', '', 'TXN95191', NULL, ''),
(64, 16, 'Dior', 'sling bag', '', 'pink', 1, 2500.00, 2500.00, '2025-06-25 07:15:50', 'Cash', '', 'TXN87785', NULL, ''),
(65, 16, 'Dior', 'sling bag', '', 'pink', 1, 2000.00, 2500.00, '2025-06-25 07:38:04', 'E-Wallet', '', 'TXN29037', NULL, ''),
(66, 16, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 2500.00, 2500.00, '2025-06-25 07:54:32', 'E-Wallet', '', 'TXN79123', NULL, ''),
(67, 16, 'Dior', 'sling bag', '', 'pink', 1, 2000.00, 2500.00, '2025-06-25 07:59:51', 'GCash', '', 'TXN12237', NULL, ''),
(68, 16, 'Louis Vuitton', 'Tote', '', 'Brown', 2, 5000.00, 2500.00, '2025-06-25 08:06:18', 'E-Wallet', '', 'TXN20434', NULL, ''),
(69, 16, 'Louis Vuitton', 'Tote', '', 'Brown', 2, 5000.00, 2500.00, '2025-06-27 05:37:58', 'GCash', '', 'TXN82931', NULL, ''),
(70, 16, 'Louis Vuitton', 'Tote', '', 'Brown', 2, 5000.00, 2500.00, '2025-06-27 05:48:59', 'GCash', '', 'TXN10993', NULL, ''),
(71, 16, 'Dior', 'sling bag', '', 'pink', 1, 2500.00, 2500.00, '2025-06-27 05:53:52', 'E-Wallet', '', 'TXN54301', NULL, ''),
(72, 16, 'Dior', 'sling bag', '', 'pink', 1, 2500.00, 2500.00, '2025-06-27 05:54:29', 'GCash', '', 'TXN97025', NULL, ''),
(73, 16, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 5000.00, 2500.00, '2025-06-27 06:13:09', 'E-Wallet', '', 'TXN66308', NULL, ''),
(74, 16, 'Dior', 'sling bag', '', 'pink', 1, 5000.00, 2500.00, '2025-06-27 06:13:09', 'E-Wallet', '', 'TXN66308', NULL, ''),
(75, 16, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 5500.00, 2500.00, '2025-06-27 06:56:46', 'E-Wallet', '', 'TXN26118', NULL, ''),
(76, 16, 'Dior', 'BackPack', '', 'Black', 1, 5500.00, 3000.00, '2025-06-27 06:56:46', 'E-Wallet', '', 'TXN26118', NULL, ''),
(77, NULL, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 0.00, 2500.00, '2025-06-27 08:09:23', 'E-Wallet', '', '', NULL, ''),
(78, NULL, 'Louis Vuitton', 'Tote', '', 'Brown', 1, 0.00, 2500.00, '2025-06-27 08:09:23', 'E-Wallet', '', '', NULL, ''),
(79, 16, 'Gucci', 'Shoulder Bag', '', 'Red', 1, 2800.00, 2800.00, '2025-06-28 04:33:59', 'card', '', 'TXN63440', NULL, ''),
(80, 16, 'Louis Vuitton', 'Tote', 'Leather', 'Brown', 1, 2500.00, 2500.00, '2025-06-28 04:35:05', 'card', '', 'TXN81729', NULL, ''),
(81, 16, 'Gucci', 'Shoulder Bag', '', 'Red', 1, 10300.00, 2800.00, '2025-07-01 05:47:12', 'E-Wallet', '', 'TXN16928', NULL, ''),
(82, 16, 'Dior', 'sling bag', '', 'pink', 3, 10300.00, 2500.00, '2025-07-01 05:47:12', 'E-Wallet', '', 'TXN16928', NULL, ''),
(83, 16, 'Louis Vuitton', 'Tote', 'Leather', 'Brown', 1, 2500.00, 2500.00, '2025-07-01 08:49:36', 'Card', '', 'TXN10687', 'Installment', '3 months'),
(84, 16, 'Louis Vuitton', 'Tote', 'Leather', 'Brown', 1, 2500.00, 2500.00, '2025-07-01 08:49:42', 'Card', '', 'TXN60134', 'Installment', '3 months'),
(85, 16, 'Louis Vuitton', 'Tote', 'Leather', 'Brown', 1, 2000.00, 2500.00, '2025-07-01 08:53:17', 'Card', '', 'TXN48521', 'Installment', '3 months'),
(86, 16, 'Louis Vuitton', 'Tote', 'Leather', 'Brown', 1, 2000.00, 2500.00, '2025-07-01 08:53:17', 'Card', '', 'TXN48521', 'Installment', '3 months'),
(87, 16, 'Louis Vuitton', 'Tote', 'Leather', 'Brown', 1, 2000.00, 2500.00, '2025-07-01 08:55:57', 'Card', '', 'TXN20972', 'Installment', '3 months'),
(88, 16, 'Louis Vuitton', 'Tote', 'Leather', 'Brown', 1, 2000.00, 2500.00, '2025-07-01 08:55:57', 'Card', '', 'TXN20972', 'Installment', '3 months'),
(89, 16, 'Louis Vuitton', 'Tote', 'Leather', 'Brown', 1, 2000.00, 2500.00, '2025-07-01 09:02:37', 'Card', '', 'TXN35355', 'Installment', '3 months'),
(90, 16, 'Louis Vuitton', 'Tote', 'Leather', 'Brown', 1, 2000.00, 2500.00, '2025-07-01 09:02:37', 'Card', '', 'TXN35355', 'Installment', '3 months'),
(91, 16, 'Louis Vuitton', 'Tote', 'Leather', 'Brown', 1, 2500.00, 2500.00, '2025-07-01 13:45:35', 'Card', '', 'TXN18599', 'Installment', '12 months'),
(92, 16, 'Louis Vuitton', 'Tote', 'Leather', 'Brown', 1, 2500.00, 2500.00, '2025-07-01 13:45:35', 'Card', '', 'TXN18599', 'Installment', '12 months'),
(93, 16, 'Chanel', 'Flap Bag', 'Synthetic', 'Black', 1, 2560.00, 3200.00, '2025-07-01 13:57:58', 'Card', '', 'TXN77868', 'Installment', '12 months'),
(94, 16, 'Chanel', 'Flap Bag', 'Synthetic', 'Black', 1, 2560.00, 3200.00, '2025-07-01 13:57:58', 'Card', '', 'TXN77868', 'Installment', '12 months'),
(95, 16, 'Louis Vuitton', 'Crossbody', 'Leather', 'Brown', 1, 2000.00, 2500.00, '2025-07-01 15:13:26', 'Card', '', 'TXN80182', 'Installment', '3 months'),
(96, 16, 'Louis Vuitton', 'Crossbody', 'Leather', 'Brown', 1, 2000.00, 2500.00, '2025-07-01 15:13:26', 'Card', '', 'TXN80182', 'Installment', '3 months'),
(97, 16, 'Louis Vuitton', 'Crossbody', 'Canvas', 'Brown', 1, 2000.00, 2500.00, '2025-07-02 08:58:19', 'Card', '', 'TXN50093', 'Installment', '12 months'),
(98, 16, 'Louis Vuitton', 'Crossbody', 'Canvas', 'Brown', 1, 2000.00, 2500.00, '2025-07-02 08:58:19', 'Card', '', 'TXN50093', 'Installment', '12 months'),
(99, 16, 'Chanel', 'Shoulder', 'Suede', 'Emerald', 1, 2560.00, 3200.00, '2025-07-03 08:59:57', 'GCash', '', 'TXN11392', 'Installment', '12 months'),
(100, 16, 'Chanel', 'Shoulder', 'Suede', 'Emerald', 1, 2560.00, 3200.00, '2025-07-03 08:59:57', 'GCash', '', 'TXN11392', 'Installment', '12 months'),
(101, 16, 'Louis Vuitton', 'Crossbody', 'Canvas', '  Metallic Rose', 2, 4000.00, 2500.00, '2025-07-03 09:01:18', 'GCash', '', 'TXN36543', 'Full', '3 months'),
(102, 16, 'Louis Vuitton', 'Crossbody', 'Canvas', '  Metallic Rose', 2, 4000.00, 2500.00, '2025-07-03 09:01:18', 'GCash', '', 'TXN36543', 'Full', '3 months'),
(103, 16, 'Louis Vuitton', 'Crossbody', 'Canvas', '  Metallic Rose', 2, 4000.00, 2500.00, '2025-07-04 08:02:42', 'Card', '', 'TXN20709', 'Installment', '12 months'),
(104, 16, 'Louis Vuitton', 'Crossbody', 'Canvas', '  Metallic Rose', 2, 4000.00, 2500.00, '2025-07-04 08:02:42', 'Card', '', 'TXN20709', 'Installment', '12 months'),
(105, 35, 'Louis Vuitton', 'Crossbody', 'Canvas', '  Metallic Rose', 2, 6000.00, 2500.00, '2025-07-04 14:13:26', 'Card', '', 'TXN49236', 'Installment', '3 months'),
(106, 35, 'Gucci', 'Chain Bag', 'Beaded Fabric', 'Blush Pink', 1, 6000.00, 2500.00, '2025-07-04 14:13:26', 'Card', '', 'TXN49236', 'Installment', '3 months'),
(107, 35, 'Louis Vuitton', 'Crossbody', 'Canvas', '  Metallic Rose', 2, 6000.00, 2500.00, '2025-07-04 14:13:26', 'Card', '', 'TXN49236', 'Installment', '3 months'),
(108, 35, 'Gucci', 'Chain Bag', 'Beaded Fabric', 'Blush Pink', 1, 6000.00, 2500.00, '2025-07-04 14:13:26', 'Card', '', 'TXN49236', 'Installment', '3 months'),
(109, 16, 'Louis Vuitton', 'Crossbody', 'Canvas', '  Metallic Rose', 1, 2500.00, 2500.00, '2025-07-20 05:11:08', 'Card', '', 'TXN42989', 'Installment', '12 months'),
(110, 16, 'Louis Vuitton', 'Crossbody', 'Canvas', '  Metallic Rose', 1, 2500.00, 2500.00, '2025-07-20 05:11:08', 'Card', '', 'TXN42989', 'Installment', '12 months');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(50) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `material` varchar(100) NOT NULL,
  `is_admin` tinyint(1) DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `password`, `email`, `created_at`, `material`, `is_admin`) VALUES
(15, 'mm', 'scrypt:32768:8:1$QPqrI8unnwG1JluF$6624ed712eef4b9e8f6149143829da337a495e8590a7f5ad53f126dd3cb1e59d87', 'mm@yahoo.com', '2025-06-19 12:48:13', '', 0),
(16, 'maria', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'ria@yahoo.com', '2025-06-21 08:47:31', '', 0),
(17, 'nicos', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'nicos@yahoo.com', '2025-06-21 09:44:06', '', 0),
(19, 'nn', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'nn@email.com', '2025-06-21 09:52:50', '', 0),
(21, 'bb', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'bb@hot.com', '2025-06-21 12:47:41', '', 0),
(22, 'aa', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'aa@email.com', '2025-06-21 12:49:21', '', 0),
(24, 'ee', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'ee@email.com', '2025-06-21 12:54:50', '', 0),
(25, 'ho', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'ho@email.com', '2025-06-21 13:11:22', '', 0),
(27, 'dd', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'mm@email.com', '2025-06-21 13:33:36', '', 0),
(28, 'krezel mayuga', '5994471abb01112afcc18159f6cc74b4f511b99806da59b3caf5a9c173cacfc5', 'mayuga@gmail.com', '2025-06-23 01:12:16', '', 0),
(29, 'badeth', '5994471abb01112afcc18159f6cc74b4f511b99806da59b3caf5a9c173cacfc5', 'badeth@gmail.com', '2025-06-23 01:16:30', '', 0),
(30, 'ff', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'ff@email.com', '2025-06-23 14:54:05', '', 0),
(31, 'admin', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9', 'admin@example.com', '2025-06-24 09:07:13', '', 1),
(33, 'nics', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'nics@email.com', '2025-07-01 15:01:17', '', 0),
(34, 'yy', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'yy@email.com', '2025-07-01 15:06:06', '', 0),
(35, 'jayjay', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'jayjay@email.com', '2025-07-04 13:37:18', '', 0),
(37, 'krezel', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'krezel@email.com', '2025-07-07 05:35:08', '', 0),
(38, 'Nicos123', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'nicos@gmail.com', '2025-12-15 06:45:17', '', 0);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `branded_bags`
--
ALTER TABLE `branded_bags`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `orders`
--
ALTER TABLE `orders`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `branded_bags`
--
ALTER TABLE `branded_bags`
  MODIFY `id` int(10) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=19;

--
-- AUTO_INCREMENT for table `orders`
--
ALTER TABLE `orders`
  MODIFY `id` int(10) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=111;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=39;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
