-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: localhost
-- Generation Time: Feb 25, 2026 at 09:35 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.1.25

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `dumasokogarden`
--

-- --------------------------------------------------------

--
-- Table structure for table `product_details`
--

CREATE TABLE `product_details` (
  `products_id` int(11) NOT NULL,
  `product_name` varchar(255) NOT NULL,
  `product_description` text DEFAULT NULL,
  `product_cost` int(11) DEFAULT NULL,
  `product_photo` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `product_details`
--

INSERT INTO `product_details` (`products_id`, `product_name`, `product_description`, `product_cost`, `product_photo`) VALUES
(1, 'delamere_yoghurt', 'strawberry flavour', 150, '<FileStorage: \'drink3.avif\' (\'image/avif\')>'),
(2, 'delamere_yoghurt', 'strawberry flavour', 150, 'drink3.avif'),
(3, 'capucchino', 'cocoa flavuor', 300, 'drink2.avif'),
(4, 'milkshake', 'chocolate flavour', 250, 'drink5.avif'),
(5, 'boshbeb', 'peanuts', 250, 'seasonal3.avif'),
(6, 'boshbeb', 'peanuts', 250, 'seasonal3.avif');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `user_id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(50) NOT NULL,
  `email` varchar(50) DEFAULT NULL,
  `phone` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`user_id`, `username`, `password`, `email`, `phone`) VALUES
(1, 'JOHN KINARA', '1234', 'kinarajohn@gimail.com', '0118074341'),
(2, 'DEDAN KIMATHI', '2345', 'kimathidedan@gmial.com', '0789903245'),
(3, 'THOMAS SHELBY', '4567', 'shelbythomas@gmail.com', '078990967'),
(4, 'MUNGAI EVE', '4576', 'evemungai@gmail.com', '0132346587'),
(5, 'MISS NJAGI', '6543', 'ngagimiss@gmail.com', '070984356'),
(6, 'COLLO BLUE', '3445', 'bluecollo@gmail.com', '0787654532'),
(7, 'TWINS AFRICANA', '2343', 'africanatwins@gmail.com', '0745435678'),
(8, 'ESSY CUTE', '2112', 'cuteessy@gmail.com', '0789009876'),
(11, 'marry', '1234', 'marry@gmail.com', '0102166177'),
(12, 'mwihoko alice', '3456', 'alicemwihoko@gmail.com', '0789900098'),
(14, 'marry', '1234', 'marry@gmail.com', '0102166177');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `product_details`
--
ALTER TABLE `product_details`
  ADD PRIMARY KEY (`products_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`user_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `product_details`
--
ALTER TABLE `product_details`
  MODIFY `products_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `user_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=15;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
