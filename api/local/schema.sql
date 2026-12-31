-- LOCAL TEST SCHEMA ONLY (not the production TiDB schema)
-- Column names match the TiDB tables read earlier; column TYPES are guesses.
-- Covers the tables that api/app.py queries. Run with:
--   docker exec -i hotel-mysql mysql -uroot -p < api/local/schema.sql

CREATE DATABASE IF NOT EXISTS booking_db;
CREATE DATABASE IF NOT EXISTS maintenance_db;
CREATE DATABASE IF NOT EXISTS billing_db;

-- ---------- booking_db ----------
USE booking_db;

CREATE TABLE IF NOT EXISTS room_types (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  capacity INT NOT NULL,
  price_per_night DECIMAL(10,2) NOT NULL DEFAULT 0,
  currency CHAR(3) NOT NULL DEFAULT 'EUR'
);

CREATE TABLE IF NOT EXISTS guests (
  id INT AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(200) NOT NULL,
  phone VARCHAR(50),
  email VARCHAR(255),
  preferred_language VARCHAR(10) DEFAULT 'en',
  address TEXT,
  tax_number VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS reservations (
  id INT AUTO_INCREMENT PRIMARY KEY,
  reservation_number VARCHAR(50) NOT NULL UNIQUE,
  guest_id INT NOT NULL,
  room_type_id INT NOT NULL,
  room_id INT NULL,
  check_in DATE NOT NULL,
  check_out DATE NOT NULL,
  num_guests INT NOT NULL DEFAULT 1,
  status VARCHAR(20) NOT NULL DEFAULT 'confirmed',
  total_amount DECIMAL(10,2) NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  email VARCHAR(255) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  user_role VARCHAR(20) NOT NULL DEFAULT 'GUEST',
  email_verified_at DATETIME NULL
);

-- ---------- maintenance_db ----------
USE maintenance_db;

CREATE TABLE IF NOT EXISTS room_types (
  id INT AUTO_INCREMENT PRIMARY KEY,
  code VARCHAR(20),
  name VARCHAR(100) NOT NULL,
  description TEXT,
  capacity INT NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS rooms (
  id INT AUTO_INCREMENT PRIMARY KEY,
  room_number VARCHAR(10) NOT NULL UNIQUE,
  floor INT,
  room_type_id INT NOT NULL,
  capacity INT,
  state VARCHAR(30) NOT NULL DEFAULT 'AVAILABLE',
  state_version INT NOT NULL DEFAULT 0,
  is_active TINYINT(1) NOT NULL DEFAULT 1,
  notes TEXT,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS room_status_history (
  id INT AUTO_INCREMENT PRIMARY KEY,
  room_id INT NOT NULL,
  from_state VARCHAR(30),
  to_state VARCHAR(30) NOT NULL,
  reason_code VARCHAR(50),
  reason_text TEXT,
  actor_type VARCHAR(20),
  actor_id VARCHAR(50),
  source_ref VARCHAR(100),
  changed_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- ---------- billing_db ----------
USE billing_db;

CREATE TABLE IF NOT EXISTS invoices (
  id VARCHAR(36) PRIMARY KEY,
  invoice_number VARCHAR(50),
  series VARCHAR(10),
  reservation_id INT,
  stay_snapshot_id VARCHAR(36),
  status VARCHAR(20),
  payment_status VARCHAR(20),
  guest_name VARCHAR(200),
  guest_address TEXT,
  guest_tax_number VARCHAR(50),
  tax_rate_id INT,
  tax_rate_percent DECIMAL(5,2),
  tax_rate_effective_from DATE,
  subtotal_amount DECIMAL(12,2) DEFAULT 0,
  tax_amount DECIMAL(12,2) DEFAULT 0,
  total_amount DECIMAL(12,2) DEFAULT 0,
  currency CHAR(3) DEFAULT 'EUR',
  issue_date DATE,
  issued_at DATETIME NULL,
  pdf_path VARCHAR(255),
  version INT DEFAULT 1,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS invoice_lines (
  id VARCHAR(36) PRIMARY KEY,
  invoice_id VARCHAR(36) NOT NULL,
  line_no INT,
  line_type VARCHAR(30),
  description TEXT,
  service_date DATE,
  quantity DECIMAL(10,2) DEFAULT 1,
  unit_amount DECIMAL(12,2) DEFAULT 0,
  net_amount DECIMAL(12,2) DEFAULT 0,
  tax_amount DECIMAL(12,2) DEFAULT 0,
  discount_reason VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS payments (
  id VARCHAR(36) PRIMARY KEY,
  invoice_id VARCHAR(36),
  entry_type VARCHAR(20),
  method VARCHAR(30),
  amount DECIMAL(12,2),
  paid_on DATE,
  recorded_by VARCHAR(100),
  notes TEXT,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
