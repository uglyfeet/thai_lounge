# Product Backlog

## Purpose

This backlog lists the main tasks required to develop and complete The Thai Lounge website. Tasks are prioritised according to the project requirements, with mandatory assessment requirements taking priority.

## Development Tasks

### 1. Project Setup
- [x] Create the Django project and applications.
- [x] Set up the virtual environment and dependencies.
- [x] Create the GitHub repository.
- [x] Organise the Django apps and project settings.
- [x] Configure Git and deployment requirements.

### 2. Database and Treatments
- [x] Design and create the database models.
- [x] Establish relationships between customers, treatments, bookings and payments.
- [x] Add account credit, credit transactions and gift purchases.
- [x] Add treatment names, descriptions, durations and prices.
- [x] Display active treatments on the website.

### 3. Customer Accounts
- [x] Implement registration, login and logout.
- [x] Add email verification during registration.
- [x] Prevent duplicate email addresses.
- [x] Protect customer-only pages.
- [x] Ensure customers can only manage their own bookings and account information.

### 4. Appointment Booking
- [x] Allow customers to book directly from individual treatment listings.
- [x] Display available appointment dates and times.
- [x] Validate booking details.
- [x] Prevent past bookings and conflicting appointments.
- [x] Allow customers to view, edit and cancel their bookings.
- [x] Generate unique booking references.

### 5. Payments and Account Credit
- [x] Integrate Stripe Checkout in test mode.
- [x] Record payment information against bookings.
- [x] Provide payment using account credit or Stripe.
- [x] Allow customers to add credit to their accounts.
- [x] Allow customers to purchase credit as a gift for another member.
- [x] Return paid booking amounts to account credit when a booking is cancelled.
- [x] Handle unpaid booking cancellations without issuing a refund.
- [x] Test payment processing without using real payments.

### 6. Owner Management
- [x] Provide Django Admin for managing treatments and bookings.
- [x] Protect management functions from unauthorised access.

### 7. User Interface
- [x] Create a consistent website layout and navigation.
- [x] Add forms and validation messages.
- [x] Apply consistent colours, typography and styling.
- [x] Add responsive layout features.
- [ ] Add final luxury spa photography.
- [ ] Complete final desktop and mobile presentation checks.

### 8. Testing and Deployment
- [x] Configure the production database using Heroku PostgreSQL.
- [x] Deploy the website to Heroku.
- [x] Connect GitHub to Heroku for automatic deployment.
- [x] Test registration and email verification on the deployed website.
- [x] Test treatment listings and booking creation on the deployed website.
- [ ] Complete and record the manual test procedures.
- [ ] Correct any significant defects found during testing.
- [ ] Deploy the latest website changes.
- [ ] Complete final README and project documentation checks.

## Backlog Status

The main website functionality has been implemented and the application has been deployed. The remaining tasks focus on final presentation improvements, completing manual test evidence and checking the latest changes before final submission.

The backlog will be updated as outstanding tasks are completed.

## Future Enhancements

These features are outside the initial MS4 scope unless required by the assessment brief.

- Allow customers to select a preferred massage therapist when booking.
- Store staff details and manage individual staff availability.
- Display appointment times based on the selected therapist's availability.
- Prevent bookings that conflict with a therapist's existing appointments.