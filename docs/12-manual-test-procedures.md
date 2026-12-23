# Manual Test Procedures – The Thai Lounge

## 1. Introduction

This document describes the manual testing carried out on The Thai Lounge web application. The purpose is to check that the website functions correctly, is easy to use, protects customer information and works across desktop and mobile devices.

Testing is performed manually using the website through a web browser.

## 2. Test Results

Each test records:
- **Test ID:** Unique test reference.
- **Test description:** What is being tested.
- **Test steps:** Actions performed.
- **Expected result:** What should happen.
- **Actual result:** What happened during testing.
- **Status:** Pass, Fail or Not Tested.
- **Evidence:** Screenshot reference, where applicable.

## 3. Registration and Email Verification

| ID | Test procedure | Expected result | Actual result | Status |
|---|---|---|---|---|
| T01 | Register using valid customer details. | Account is created and verification email is sent. | To be recorded | Not tested |
| T02 | Enter the correct verification code. | Account is verified and customer can access the website. | To be recorded | Not tested |
| T03 | Attempt registration using an existing email address. | Duplicate email address is rejected. | To be recorded | Not tested |
| T04 | Enter an incorrect verification code. | Account is not verified. | To be recorded | Not tested |

## 4. Login and Account Management

| ID | Test procedure | Expected result | Actual result | Status |
|---|---|---|---|---|
| T05 | Log in using valid credentials. | Customer is successfully logged in. | To be recorded | Not tested |
| T06 | Attempt login using incorrect credentials. | Login is rejected. | To be recorded | Not tested |
| T07 | Log out of the account. | Customer is logged out and protected pages require login. | To be recorded | Not tested |

## 5. Treatments

| ID | Test procedure | Expected result | Actual result | Status |
|---|---|---|---|---|
| T08 | Open the Treatments page. | Available treatments, descriptions, durations and prices are displayed. | To be recorded | Not tested |
| T09 | Select Book Now beneath a treatment. | Booking form opens with the selected treatment preselected. | To be recorded | Not tested |
| T10 | Add a new active treatment through Django Admin. | New treatment appears on the Treatments page. | To be recorded | Not tested |

## 6. Creating and Managing Bookings

| ID | Test procedure | Expected result | Actual result | Status |
|---|---|---|---|---|
| T11 | Create a booking using valid details. | Booking is saved against the logged-in customer. | To be recorded | Not tested |
| T12 | Attempt to book a date in the past. | Invalid booking date is rejected. | To be recorded | Not tested |
| T13 | Attempt to book an overlapping appointment. | Conflicting booking is rejected. | To be recorded | Not tested |
| T14 | Open My Bookings. | Customer can see their own bookings. | To be recorded | Not tested |
| T15 | Edit an existing booking. | Customer can update their own booking. | To be recorded | Not tested |
| T16 | Cancel an existing booking. | Booking is cancelled successfully. | To be recorded | Not tested |
| T17 | Attempt to access another customer's booking. | Customer cannot edit or cancel another customer's booking. | To be recorded | Not tested |

## 7. Account Credit

| ID | Test procedure | Expected result | Actual result | Status |
|---|---|---|---|---|
| T18 | Open the customer account page. | Credit balance and transaction history are displayed. | To be recorded | Not tested |
| T19 | Add credit using a valid Stripe test payment. | Payment succeeds and account balance increases. | To be recorded | Not tested |
| T20 | Attempt to add an amount outside the permitted limits. | Invalid amount is rejected. | To be recorded | Not tested |

## 8. Gift Credit

| ID | Test procedure | Expected result | Actual result | Status |
|---|---|---|---|---|
| T21 | Purchase gift credit for an existing registered customer. | Gift purchase completes and recipient receives the credit. | To be recorded | Not tested |
| T22 | Attempt to send gift credit to an unregistered email address. | Invalid recipient is rejected. | To be recorded | Not tested |

## 9. Booking Payments

| ID | Test procedure | Expected result | Actual result | Status |
|---|---|---|---|---|
| T23 | Pay for a booking using sufficient account credit. | Booking payment completes and credit balance is reduced. | To be recorded | Not tested |
| T24 | Pay using Stripe. | Stripe test payment completes successfully. | To be recorded | Not tested |
| T25 | Pay using a combination of account credit and Stripe. | Credit is deducted and remaining amount is charged through Stripe. | To be recorded | Not tested |

## 10. Cancellation and Refunds

| ID | Test procedure | Expected result | Actual result | Status |
|---|---|---|---|---|
| T26 | Cancel a paid booking. | Booking is cancelled and the paid amount is returned to account credit. | To be recorded | Not tested |
| T27 | Cancel an unpaid booking. | Booking is cancelled without issuing a refund. | To be recorded | Not tested |
| T28 | Check My Bookings after cancellation. | Cancelled booking is no longer displayed as an active booking. | To be recorded | Not tested |

## 11. Security and Access Control

| ID | Test procedure | Expected result | Actual result | Status |
|---|---|---|---|---|
| T29 | Attempt to access booking pages without logging in. | Customer is redirected to the login page. | To be recorded | Not tested |
| T30 | Attempt to access another customer's account information. | Private customer information is protected. | To be recorded | Not tested |
| T31 | Check that secret configuration values are not exposed in the public repository. | Sensitive credentials remain in environment configuration. | To be recorded | Not tested |

## 12. Mobile Responsiveness

| ID | Test procedure | Expected result | Actual result | Status |
|---|---|---|---|---|
| T32 | Open the website on a desktop browser. | Pages display correctly. | To be recorded | Not tested |
| T33 | Open the website on a mobile device. | Layout adjusts to the smaller screen. | To be recorded | Not tested |
| T34 | Navigate the website using a mobile device. | Navigation and buttons remain usable. | To be recorded | Not tested |
| T35 | Complete a booking using a mobile device. | Booking form works correctly on mobile. | To be recorded | Not tested |

## 13. Administration

| ID | Test procedure | Expected result | Actual result | Status |
|---|---|---|---|---|
| T36 | Log in to Django Admin using authorised administrator credentials. | Administration area is accessible. | To be recorded | Not tested |
| T37 | Add or update a treatment through Django Admin. | Treatment information is saved correctly. | To be recorded | Not tested |
| T38 | Review customer bookings through Django Admin. | Administrator can view booking records. | To be recorded | Not tested |

## 14. Evidence

Screenshots will be captured during testing and stored in the project documentation evidence folder.

Evidence should demonstrate important application features, including:

- Successful customer registration and email verification.
- Treatments page and booking buttons.
- Successful booking and My Bookings page.
- Customer account and credit balance.
- Successful gift credit purchase.
- Successful Stripe test payment.
- Cancellation and credit refund.
- Website appearance on desktop and mobile.
- Django Admin functionality.

## 15. Conclusion

Manual testing is used to verify that The Thai Lounge operates as expected and that its main features are accessible and usable.

The results recorded in this document provide evidence of the application's functionality, security, payment processes and responsive design.

Any failed tests should be investigated, corrected and repeated before the final submission.