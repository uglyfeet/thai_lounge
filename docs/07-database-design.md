# Database Design — The Thai Lounge

## 1. Purpose

The database stores customer accounts, treatments, bookings, payments, account credit and gift purchases for The Thai Lounge website.

The application uses Django's built-in User model for customer authentication. The deployed application uses PostgreSQL, while local development uses SQLite.

## 2. Database Models

### 2.1 User

Uses Django's built-in Django User model.

Stores customer account information, including:

- Username
- Email address
- Hashed password
- Account status

Customer accounts must complete email verification before becoming active.

### 2.2 Treatment

Stores the treatments offered by the business.

| Field | Description |
|---|---|
| `name` | Treatment name (maximum 100 characters) |
| `description` | Treatment details |
| `duration` | Treatment length in minutes |
| `price` | Treatment price |
| `active` | Whether the treatment is available to book |

### 2.3 Booking

Stores customer appointments.

| Field | Description |
|---|---|
| `customer` | Foreign key linking to the customer account |
| `treatment` | Foreign key linking to the selected treatment |
| `reference` | Unique, automatically generated booking reference |
| `status` | Confirmed, cancelled or amended |
| `booking_date` | Appointment date |
| `booking_time` | Appointment start time |
| `created_at` | Date and time the booking was created |

Each booking receives a unique reference beginning with `TL-`.

The customer relationship uses `CASCADE`, while the treatment relationship uses `PROTECT` to prevent a treatment with existing bookings from being deleted.

### 2.4 Payment

Stores payment information associated with a booking.

| Field | Description |
|---|---|
| `booking` | One-to-one relationship with a booking |
| `stripe_payment_id` | Stripe payment reference |
| `amount` | Total payment amount |
| `credit_amount` | Amount paid using account credit |
| `stripe_amount` | Amount paid through Stripe |
| `status` | Payment status |
| `created_at` | Date and time the payment record was created |

The credit and Stripe amounts allow a booking to be paid using a combination of payment methods.

### 2.5 CreditAccount

Stores the credit account belonging to a customer.

| Field | Description |
|---|---|
| `customer` | One-to-one relationship with the customer account |
| `created_at` | Date and time the account was created |

The account balance is calculated by adding its credit transactions. The balance is not stored as a separate database field.

### 2.6 CreditTransaction

Records all changes to a customer's account credit.

| Field | Description |
|---|---|
| `account` | Foreign key linking to the credit account |
| `booking` | Optional foreign key linking to a booking |
| `amount` | Transaction amount |
| `transaction_type` | Credit, debit, refund or adjustment |
| `description` | Explanation of the transaction |
| `stripe_reference` | Optional Stripe reference |
| `idempotency_key` | Unique key used to prevent duplicate transactions |
| `created_at` | Date and time the transaction was created |

Existing credit transactions cannot be edited or deleted through the model. This helps maintain an accurate transaction history.

The optional booking relationship allows transactions to be associated with relevant appointments.

### 2.7 GiftPurchase

Records purchases of gift credit.

| Field | Description |
|---|---|
| `recipient` | Foreign key linking to the recipient's credit account |
| `amount` | Gift amount |
| `sender_name` | Optional sender name |
| `message` | Optional gift message |
| `stripe_session_id` | Unique Stripe Checkout session reference |
| `stripe_payment_intent` | Stripe payment intent reference |
| `status` | Pending or paid |
| `created_at` | Date and time the gift purchase was created |

A gift purchase is associated with the recipient's credit account and records the payment status.

## 3. Database Relationships

The main relationships are:

- One customer can have multiple bookings.
- One customer has one credit account.
- One treatment can be associated with multiple bookings.
- Each booking belongs to one customer and one treatment.
- Each booking can have one payment record.
- One credit account can have multiple credit transactions.
- A credit transaction can optionally relate to a booking.
- One credit account can receive multiple gift purchases.

## 4. Relationship Overview

```text
User
 ├── Booking
 │    ├── Treatment
 │    ├── Payment
 │    └── CreditTransaction
 │
 └── CreditAccount
      ├── CreditTransaction
      └── GiftPurchase
```

## 5. Data Integrity and Security

- Django authentication manages customer passwords securely.
- Customer records are protected by login and access permissions.
- Foreign key relationships maintain links between related records.
- Unique booking references identify individual appointments.
- Unique payment relationships prevent multiple Payment records for one booking.
- Credit balances are calculated from transaction records.
- Credit transactions cannot be edited or deleted through the model.
- Idempotency keys help prevent duplicate credit transactions.
- Stripe processes card payments without the application storing card details.
- Secret keys and other sensitive settings are stored outside the source code.

## 6. Database Implementation

The database models are organised into separate Django applications:

- `accounts` — customer credit accounts, transactions and gift purchases.
- `treatments` — treatment information.
- `bookings` — customer appointments.
- `payments` — booking payment records.

Django migrations are used to manage database changes. PostgreSQL is used for the deployed application.

## 7. Design Status

The database design has been implemented using Django models and deployed to PostgreSQL. The design supports customer bookings, payment processing, account credit and gift purchases.