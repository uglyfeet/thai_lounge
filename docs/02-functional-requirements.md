# Functional Requirements — The Thai Lounge

## 1. Introduction

This document describes the functions the Thai Lounge website must provide for customers and the business owner.

## 2. Customer Account Requirements

- **FR1:** Customers can register for an account using their details and email address.
- **FR2:** Customers must verify their email address before their account becomes active.
- **FR3:** Customers can log in and log out securely.
- **FR4:** The system prevents registration using an email address already in use.

## 3. Treatment Requirements

- **FR5:** Customers can view a list of available massage treatments.
- **FR6:** Each treatment displays its name, description, duration and price.
- **FR7:** Customers can select a treatment and proceed directly to make a booking.

## 4. Booking Requirements

- **FR8:** Customers can select an appointment date and available time.
- **FR9:** The system prevents bookings for dates in the past.
- **FR10:** The system prevents conflicting appointments.
- **FR11:** Customers can view their own bookings.
- **FR12:** Customers can edit or cancel their own bookings.
- **FR13:** Customers cannot access or change another customer's bookings.
- **FR14:** Cancelled bookings are no longer treated as active appointments.

## 5. Account Credit and Gift Requirements

- **FR15:** Customers can add credit to their account using Stripe.
- **FR16:** The system records credit transactions and displays the customer's available balance.
- **FR17:** Customers can purchase and send account credit as a gift to another registered member.
- **FR18:** The system records gift credit transactions against the relevant accounts.

## 6. Payment Requirements

- **FR19:** Customers can pay for bookings using their available account credit or Stripe.
- **FR20:** Customers can combine account credit with a Stripe payment when their credit balance does not cover the full cost.
- **FR21:** Stripe processes card payments without the website storing customers' card details.
- **FR22:** The system records payment details and associates payments with the relevant booking.
- **FR23:** The system displays clear payment confirmation messages.
- **FR24:** If a paid booking is cancelled, the amount paid is returned to the customer's account credit.
- **FR25:** Unpaid bookings can be cancelled without issuing a credit refund.

## 7. Business Owner Requirements

- **FR26:** The owner can securely access the administration area.
- **FR27:** The owner can create, view, update and delete treatments.
- **FR28:** The owner can manage bookings and treatment availability.
- **FR29:** The owner can view booking, payment and customer account information.

## 8. General Website Requirements

- **FR30:** The website provides clear navigation between its main pages.
- **FR31:** Forms validate required fields and display helpful error messages.
- **FR32:** The website displays correctly on desktop, tablet and mobile screens.
- **FR33:** The website provides customers with a clear way to contact the business.

## 9. Acceptance Criteria

The requirements will be considered met when the relevant features have been implemented and tested successfully.

Manual testing will cover registration and email verification, login, treatment selection, booking creation and management, appointment conflicts, account credit, gift credit, payment processing, cancellations, refunds and access permissions.

Stripe test payments will be used to check the payment process. Results and supporting evidence will be recorded in `12-manual-test-procedures.md`.