# Flowcharts — The Thai Lounge

## Purpose

This document describes the main processes used by The Thai Lounge website. The flows reflect the implemented application and explain how customers and the business owner interact with the system.

## 1. Customer Registration and Email Verification

1. Customer opens the registration page.
2. Customer enters their registration details.
3. The system validates the information.
4. If the information is invalid or the email address is already registered, an error message is displayed.
5. If the information is valid, the customer account is created but remains inactive.
6. The system sends an email verification code.
7. Customer enters the verification code.
8. The system checks that the code is correct and has not expired.
9. If verification fails, the customer is informed.
10. If verification succeeds, the account is activated and the customer is logged in.

## 2. Customer Login

1. Customer opens the login page.
2. Customer enters their username and password.
3. The system checks the login details.
4. If the details are incorrect or the account is inactive, access is refused and an error message is displayed.
5. If the details are correct and the account is active, the customer is logged in.

## 3. Booking an Appointment

1. Customer selects a treatment from the treatments page.
2. Customer selects Book Now.
3. The system opens the booking form with the chosen treatment selected.
4. If the customer is not logged in, they are redirected to the login page.
5. Customer selects an appointment date and time.
6. The system validates the booking details.
7. The system checks for past dates and conflicting appointments.
8. If the booking is invalid, an error message is displayed and the customer can amend the details.
9. If the booking is valid, the appointment is saved.
10. The customer can view the booking in My Bookings.

## 4. Booking Payment

1. Customer selects the option to pay for a booking.
2. The system displays the available payment methods and account credit balance.
3. Customer chooses to pay using account credit, Stripe or a combination of both.
4. If account credit is selected, the system checks the available balance.
5. If Stripe payment is required, the customer is directed to Stripe Checkout.
6. The system processes the payment result.
7. If payment succeeds, the payment record and relevant account transactions are updated.
8. If payment fails or is cancelled, the customer receives appropriate feedback.
9. The customer can view the payment information associated with their booking.

## 5. Adding Account Credit

1. Customer opens the account credit section.
2. Customer chooses an amount to add.
3. The system validates the amount.
4. Customer continues to Stripe Checkout.
5. Stripe processes the payment.
6. If payment succeeds, a credit transaction is recorded.
7. The customer's available balance is updated through the transaction history.
8. If payment fails or is cancelled, credit is not added and the customer receives appropriate feedback.

## 6. Sending Gift Credit

1. Customer opens the gift credit section.
2. Customer enters the recipient's email address and gift details.
3. The system checks the recipient and validates the gift amount.
4. A gift purchase is created with a pending status.
5. The customer continues to Stripe Checkout.
6. Stripe processes the payment.
7. If payment succeeds, the gift purchase is marked as paid and the gift credit is added to the recipient's account.
8. If payment fails or is cancelled, the gift remains unpaid and credit is not issued.

## 7. Cancelling a Booking and Refunds

1. Customer opens My Bookings.
2. Customer selects a booking to cancel.
3. The system checks that the booking belongs to the customer and is eligible for cancellation.
4. The customer confirms the cancellation.
5. The booking status is changed to cancelled.
6. If the booking was paid, the full amount paid is returned to the customer's account credit.
7. If the booking was unpaid, no credit refund is issued.
8. The customer receives confirmation of the cancellation.

## 8. Owner Management

1. Owner accesses the protected Django administration area.
2. Owner selects the relevant section.
3. Owner manages treatments, bookings, customer accounts or payment information.
4. The system validates and saves permitted changes.
5. Updated information is stored in the database.

## Design Status

These process descriptions reflect the implemented application. They provide a reference for the main customer and administration workflows.

Manual testing procedures and recorded results are maintained separately in `12-manual-test-procedures.md`.