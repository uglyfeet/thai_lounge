# Testing Strategy

## Purpose

The purpose of testing is to check that The Thai Lounge works correctly, meets its functional requirements, protects customer information and provides a positive user experience.

Testing is carried out throughout development, with particular attention to customer registration, bookings, payments and account management.

## 1. Manual Testing

Manual testing is the main method used to check the application.

Tests cover:

- Customer registration and email verification.
- Customer login and logout.
- Display of treatment names, descriptions, durations and prices.
- Booking appointments using the treatment booking buttons.
- Validation of booking dates and appointment times.
- Prevention of overlapping appointments.
- Viewing, editing and cancelling personal bookings.
- Adding credit to customer accounts.
- Purchasing gift credit for other registered customers.
- Paying for bookings using account credit, Stripe or a combination of both.
- Returning credit to customer accounts when paid bookings are cancelled.
- Access permissions and customer account security.
- Administration of treatments and bookings.

Detailed test procedures, expected results and actual results are recorded in `12-manual-test-procedures.md`.

## 2. Automated Testing

Django provides an automated testing framework which can be used to test application functionality.

Automated tests have not been implemented as part of the current project. The application is instead checked using Django's system checks and manual testing.

The command `python manage.py check` is used to identify configuration and application issues.

## 3. Security Testing

Security checks include:

- Ensuring customers can only manage their own bookings.
- Requiring authentication for restricted customer pages.
- Protecting administrator functionality.
- Keeping secret configuration values outside the public GitHub repository.
- Using Stripe to process card payments rather than storing card details within the application.
- Checking that account credit transactions are recorded correctly.

## 4. Browser and Responsive Testing

The website is checked using a desktop browser and a mobile device.

Testing covers:

- Navigation and page layout.
- Readability of text.
- Form controls and validation.
- Treatment listings and booking buttons.
- Booking and payment processes.
- Mobile usability and responsive layout.

## 5. Defect Recording and Retesting

Any problems identified during testing are investigated and corrected.

After a correction, the affected functionality is tested again to confirm that the problem has been resolved and that existing features continue to work.

GitHub is used to maintain a record of project changes through regular commits.

## Completion Criteria

Testing is considered complete when:

- Mandatory application features have been checked.
- Important customer journeys have been tested.
- Security and access restrictions have been checked.
- Significant defects have been corrected and retested.
- The deployed website has been checked.
- Manual test results and supporting evidence have been recorded.

