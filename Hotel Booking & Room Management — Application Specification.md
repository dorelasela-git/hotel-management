# Hotel Booking & Room Management

Application specification · Version 0.1 (draft for team review) · Times in Europe/Tirane

**Purpose.** A system that lets guests book rooms online, lets hotel staff keep room status accurate (free, occupied, out of service), and produces an invoice automatically once a guest checks out and the room is freed. The three parts run as separate services that communicate through events, so they are eventually consistent rather than updated in one step.

## Contents

1. [1. Overview and actors](#overview)
2. [2. Module A — Online booking](#booking)
3. [3. Module B — Room maintenance](#maintenance)
4. [4. Module C — Billing](#billing)
5. [5. Shared platform features](#platform)
6. [6. User interfaces](#frontend)
7. [7. Events and end-to-end flows](#events)
8. [8. Data ownership](#data)
9. [9. Non-functional requirements](#nonfunctional)
10. [10. Out of scope and open questions](#scope)

MVP must be built for the first release. Should is planned if time allows. Later is recorded but not planned.

## 1. Overview and actors

The system manages a single hotel property with a fixed set of rooms. It covers the path from a guest searching for a room to the invoice being issued after checkout.

| Actor                | Description                                      | Main tasks                                                                                     |
| -------------------- | ------------------------------------------------ | ---------------------------------------------------------------------------------------------- |
| Guest                | Person booking a room through the public website | Search, book, view and cancel own reservations                                                 |
| Receptionist         | Front-desk staff                                 | Manage reservations, check guests in and out, view room board, view invoices                   |
| Accountant / Manager | Finance and management                           | System owner Issue and correct invoices, record payments, view reports, manage rooms and rates |

## 2. Module A — Online booking

Client-facing service. Owns reservations and the availability rules that prevent double booking.

### 2.1 Guest accounts and access

- Registration with email and password, with email verification MVP
- Login and logout; session or token-based authentication MVP
- Profile page: name, phone, email, preferred language (Albanian or English) MVP

### 2.2 Searching and viewing rooms

- Search by check-in date, check-out date, number of guests and room type MVP
- Results show only rooms that are free for every night of the requested stay MVP
- Room type detail page: description, photos, amenities, capacity, price per night MVP

### 2.3 Making a reservation

- Select a room, enter guest details then confirm MVP
- Reservation starts as _Pending_ and becomes _Confirmed_ once all its nights are secured MVP
- Double-booking prevention: the same room cannot be reserved twice for the same night, even with simultaneous requests MVP

### 2.4 Managing reservations

- Guest views own upcoming and past reservations MVP
- Receptionist searches, views and edits any reservation by reservation number, guest name or date MVP
- Check-in: receptionist marks the guest as arrived; status becomes _Checked in_ MVP
- Check-out: receptionist marks the guest as departed; this publishes the event that frees the room and starts billing MVP

### 2.5 Reservation statuses

| Status      | Meaning                             |
| ----------- | ----------------------------------- |
| Pending     | Created, waiting for confirmation   |
| Confirmed   | Room secured for all nights         |
| Checked in  | Guest has arrived; room is occupied |
| Checked out | Guest has left; room is freed       |

## 3. Module B — Room maintenance (Admin)

Autonomous service. It is the source of truth for the physical state of each room. It decides when a room is free, occupied or out of service, and it informs the other modules when that changes.

### 3.1 Room master data

- Create, edit: room number, floor, room type, capacity, and notes MVP
- Room types: name, description, capacity (price is managed in the booking module) MVP
- Deactivate a room without deleting its history MVP

### 3.2 Room states

| State                            | Meaning                                            | Allowed next states                                           |
| -------------------------------- | -------------------------------------------------- | ------------------------------------------------------------- |
| **Libera** (free)                | Ready to be booked or occupied                     | Zënë, In servizio                                             |
| **Zënë** (occupied)              | A guest is in the room                             | Libera (after checkout only)                                  |
| **In servizio** (out of service) | Not available: repair, inspection, or planned work | Libera (when work is finished and no conflicting reservation) |

- Every state change is validated: for example, a room cannot become _Zënë_ while _In servizio_ MVP
- Every state change is written to a history log with time, user, previous state, new state and reason MVP
- Concurrent changes to the same room are detected and the second one is rejected rather than overwriting the first MVP

## 4. Module C — Billing (Reception)

Works after a room is freed. It does not block checkout: it reacts to the `RoomFreed` event, often a short time later, and creates the invoice then.

### 4.1 Invoice creation

- When `RoomFreed` arrives, create an invoice for the stay: one line per night, plus any extra charges MVP
- Guest name, address and tax number on the invoice, taken from the reservation data MVP
- PDF invoice generated on issue MVP

### 4.3 Payments(Client View)

- Record a payment against an invoice: cash, card, bank transfer, with amount and date MVP
- Online card payment

### 4.4 Reliability of event processing

- Every incoming event is processed exactly once in effect: a duplicate event does not create a second invoice MVP

### 4.5 Reporting

- Invoice list (number, guest, date, status) MVP

## 5. Shared platform features

### 5.1 Security and access

- Role-based access: Guest, Receptionist, Accountant/Administrator. Each role sees only the screens and actions it needs MVP
- Passwords stored only as strong hashes; login attempts limited to slow down guessing MVP
- All traffic over HTTPS MVP
- Guests see only their own reservations and invoices MVP

### 5.4 Operations

- One-command local environment (Docker Compose) with MySQL, the message broker and all services MVP
- Database migrations versioned per service MVP

## 6. User interfaces

There are two web applications, both built in React, sharing one component library.

### 6.1 Public website (guests)

- Home page with the search form (dates, guests)
- Search results and room type pages
- Booking flow: select room, guest details, review, confirm
- Account pages: my reservations, reservation detail, cancel, profile
- English versions

### 6.2 Staff application

- **Room board:** all rooms on one screen, coloured by state (Libera, Zënë, In servizio), with quick actions
- **Reservations:** calendar and list views; check-in, check-out, new walk-in booking
- **Billing:** invoice list, invoice detail, charges, payments, credit notes, PDF download
- **Administration:** users and roles, room and room type setup

## 7. Events and end-to-end flows

### 7.1 Events

| Event                | Published by | Used by              | Purpose                                                                      |
| -------------------- | ------------ | -------------------- | ---------------------------------------------------------------------------- |
| ReservationConfirmed | Booking      | Maintenance, Billing | Mark room as occupied for those nights; billing keeps a copy of stay details |
| GuestCheckedIn       | Booking      | Maintenance          | Room becomes occupied                                                        |
| GuestCheckedOut      | Booking      | Maintenance          | Room is released                                                             |
| RoomStatusChanged    | Maintenance  | Booking              | Update which rooms can be sold                                               |
| PaymentRecorded      | Billing      | Reporting            | Update payment status                                                        |

### 7.2 Flow: booking a room

1. Guest submits a reservation with an idempotency key.
2. Booking checks availability and locks the nights in one transaction.
3. Reservation is marked Confirmed; the event is published.
4. Maintenance records the reservation; Billing stores the stay details.

### 7.3 Flow: checkin - checkout to invoice

1'. Checkin

1. Receptionist checks the guest out in the staff application.
2. Booking publishes `GuestCheckedOut`.
3. Maintenance sets the room to Libera and publishes `RoomFreed`.

### 7.4 Flow: room taken out of service

1. Maintenance sets a room In servizio (or an urgent ticket does it automatically).
2. Maintenance publishes `RoomStatusChanged`.
3. Booking stops selling that room for future nights.

## 8. Data ownership

Each module has its own MySQL database. No module reads another module's tables; data needed from another module arrives through events.

| Database       | Main tables                                                                                              |
| -------------- | -------------------------------------------------------------------------------------------------------- |
| booking_db     | guests, users, room_types (booking view), reservations, reservation_nights, outbox, idempotency_keys     |
| maintenance_db | rooms, room_types, room_status_history, maintenance_tickets, maintenance_windows, cleaning_tasks, outbox |
| billing_db     | stay_snapshots, invoices, invoice_lines, credit_notes, payments, tax_rates, processed_messages, outbox   |

## 9. Non-functional requirements

| Area | Requirement (proposed; to confirm with the team) |
| ---- | ------------------------------------------------ |

| Double booking | Never allowed, under any load or retry |
|
| Availability | Checkout and room status changes keep working even if billing or email is down |
| Data protection | Only the personal data needed for bookings and invoices is collected
|

## 10. Out of scope and open questions

### 10.2 Decisions needed from the team

- **Online payment:** is card payment taken at booking time, or only invoices and manual payments? Which provider?
  card payment from guest, invoices in the dashboard of admin
- **Invoice issue:** manual issue by the accountant, or automatic?
  automatic
- **Who may check in or out:** only receptionists, or also managers?
  receptionists
