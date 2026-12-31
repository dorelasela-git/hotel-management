-- LOCAL TEST DATA ONLY (not for production).
-- Room types use the same ids in booking_db and maintenance_db, so the
-- guest frontend (booking_db) and the room list (maintenance_db) agree.
-- Safe to re-run: fixed ids + ON DUPLICATE KEY UPDATE.
-- Run after schema.sql:
--   docker exec -i hotel-mysql sh -c 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD"' < api/local/seed.sql

-- ---------- booking_db: room types shown on the guest frontend ----------
USE booking_db;

INSERT INTO room_types (id, name, capacity, price_per_night, currency) VALUES
  (1, 'Standard Double', 2, 120.00, 'EUR'),
  (2, 'Superior Twin',   2, 160.00, 'EUR'),
  (3, 'Family Suite',    4, 240.00, 'EUR')
ON DUPLICATE KEY UPDATE
  name = VALUES(name),
  capacity = VALUES(capacity),
  price_per_night = VALUES(price_per_night),
  currency = VALUES(currency);

-- ---------- maintenance_db: room type details and physical rooms ----------
USE maintenance_db;

INSERT INTO room_types (id, code, name, description, capacity) VALUES
  (1, 'STD', 'Standard Double', 'Bright double room with a queen bed, desk and city view.', 2),
  (2, 'SUP', 'Superior Twin', 'Spacious twin room with two single beds, a sofa and a balcony.', 2),
  (3, 'FAM', 'Family Suite', 'Two-room suite with a king bed, a sofa bed and a kitchenette.', 4)
ON DUPLICATE KEY UPDATE
  code = VALUES(code),
  name = VALUES(name),
  description = VALUES(description),
  capacity = VALUES(capacity);

INSERT INTO rooms (id, room_number, floor, room_type_id, capacity, state, is_active, notes) VALUES
  (1, '101', 1, 1, 2, 'AVAILABLE',   1, NULL),
  (2, '102', 1, 1, 2, 'MAINTENANCE', 1, 'Shower head to be replaced'),
  (3, '201', 2, 2, 2, 'AVAILABLE',   1, NULL),
  (4, '202', 2, 2, 2, 'CLEANING',    1, NULL),
  (5, '301', 3, 3, 4, 'AVAILABLE',   1, NULL),
  (6, '302', 3, 3, 4, 'AVAILABLE',   1, NULL)
ON DUPLICATE KEY UPDATE
  room_number = VALUES(room_number),
  floor = VALUES(floor),
  room_type_id = VALUES(room_type_id),
  capacity = VALUES(capacity),
  state = VALUES(state),
  is_active = VALUES(is_active),
  notes = VALUES(notes);
