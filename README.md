# The Thai Lounge

## Project Overview

The Thai Lounge is a full-stack Django web application developed for a Thai massage business.

The website allows customers to browse massage treatments, register and verify their email addresses, book appointments and manage their bookings.

Customers can also manage account credit, purchase gift credit and pay for bookings using account credit or Stripe.

The application includes an administration area where the business owner can manage treatments and bookings.

## Project Goals

- Display available treatments, descriptions, prices and durations.
- Allow customers to register and securely log in.
- Verify customer email addresses during registration.
- Enable customers to create, view, edit and cancel bookings.
- Prevent invalid dates and overlapping appointments.
- Provide customer account credit and gift credit functionality.
- Integrate Stripe for online payments.
- Return payments for cancelled bookings to customer account credit.
- Provide secure administration features.
- Deliver a responsive and user-friendly website.

## Technologies

### Frontend
- HTML5
- CSS3
- JavaScript
- Bootstrap

### Backend
- Python
- Django
- Django ORM

### Database and Payments
- SQLite for local development
- PostgreSQL for production
- Stripe for payment processing

### Deployment and Tools
- Heroku
- GitHub
- WhiteNoise
- Gunicorn
- Cloud-based environment configuration

## Main Features

### Customer Accounts
- Customer registration and email verification.
- Secure login and logout.
- Individual customer accounts.

### Treatments and Bookings
- Browse available massage treatments.
- View treatment descriptions, durations and prices.
- Book directly from individual treatment listings.
- View, edit and cancel personal bookings.
- Booking validation to prevent past dates and overlapping appointments.

### Account Credit and Payments
- View account credit balance and transaction history.
- Add credit using Stripe.
- Purchase gift credit for another registered customer.
- Pay for bookings using account credit, Stripe or a combination of both.
- Receive account credit refunds when cancelling paid bookings.

### Administration
- Manage treatments through Django Admin.
- View and manage customer bookings.

## Project Documentation

The following documents describe the planning, design, development and testing of the application.

1. [Project Vision](docs/01-project-vision.md)
2. [Functional Requirements](docs/02-functional-requirements.md)
3. [Non-Functional Requirements](docs/03-non-functional-requirements.md)
4. [User Personas](docs/04-user-personas.md)
5. [User Stories](docs/05-user-stories.md)
6. [Wireframes](docs/06-wireframes.md)
7. [Database Design](docs/07-database-design.md)
8. [Flowcharts](docs/08-flowcharts.md)
9. [Testing Strategy](docs/09-testing-strategy.md)
10. [Deployment](docs/10-deployment.md)
11. [Product Backlog](docs/11-product-backlog.md)
12. [Manual Test Procedures](docs/12-manual-test-procedures.md)

## Testing

The application is checked using Django's system checks and manual testing.

Manual test procedures cover customer registration, bookings, account credit, gift purchases, payments, refunds, security, administration and mobile responsiveness.

Test results and supporting screenshots are recorded as part of the project evidence.

## Deployment

The application is deployed to Heroku and uses a PostgreSQL production database.

GitHub is connected to Heroku to support deployment from the main branch.

## Project Status

The main application features have been implemented and deployed. Registration, email verification, treatment browsing, bookings and payment functionality have been tested.

Further visual improvements, additional manual testing and assessment evidence are being completed before final submission.