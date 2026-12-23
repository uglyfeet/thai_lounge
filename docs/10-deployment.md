# Deployment — The Thai Lounge

## 1. Purpose

This document explains how to set up The Thai Lounge locally and how the application is deployed to Heroku.

## 2. Technologies Used

The project uses:

- Python and Django.
- Git and GitHub for source code management.
- Heroku for cloud hosting.
- Heroku PostgreSQL for the production database.
- WhiteNoise for serving static files.
- Stripe for test payment processing.
- Gmail SMTP for email verification messages.

## 3. Local Development Setup

To run the project locally:

1. Install Python and Git.
2. Clone the GitHub repository.
3. Open the project folder in VS Code or another suitable editor.
4. Create and activate a Python virtual environment.
5. Install dependencies using:

   `pip install -r requirements.txt`

6. Create a local `.env` file containing the required environment variables.
7. Run database migrations:

   `python manage.py migrate`

8. Start the development server:

   `python manage.py runserver`

9. Open the local website in a browser.

The `.env` file contains sensitive configuration and is excluded from Git using `.gitignore`.

## 4. GitHub Repository

The source code is maintained in GitHub:

https://github.com/uglyfeet/thai_lounge

The `main` branch is connected to Heroku. Automatic deployment is enabled, so changes pushed to this branch can trigger a new deployment.

## 5. Heroku Deployment

The application is hosted on Heroku.

**Live website:**

https://thai-lounge-c00f4f91aa07.herokuapp.com

The Heroku application uses:

- Gunicorn as the WSGI application server.
- Heroku PostgreSQL as the production database.
- WhiteNoise to serve static files.
- A `Procfile` to specify the web process.

The production database is separate from the local development database.

## 6. Production Configuration

Sensitive settings are configured using Heroku Config Vars rather than being committed to the source code.

These include:

- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`
- `STRIPE_SECRET_KEY`
- `STRIPE_PUBLISHABLE_KEY`
- `EMAIL_HOST_USER`
- `EMAIL_HOST_PASSWORD`
- `DEFAULT_FROM_EMAIL`

The deployed application uses `DEBUG=False`.

Database connection details are provided by Heroku through `DATABASE_URL`.

## 7. Database and Static Files

Database migrations are used to create and update the production database structure.

PostgreSQL is used for the live application, while SQLite is used for local development.

WhiteNoise is configured to serve the application's static files in production.

## 8. Payment and Email Configuration

Stripe is configured using test credentials so that payment functionality can be tested without processing real payments.

Gmail SMTP is configured to send customer email verification messages.

Sensitive payment and email credentials are stored in Heroku Config Vars.

## 9. Deployment Testing

Following deployment, the live website is checked to confirm that:

- The homepage and main pages load correctly.
- Customer registration and email verification work.
- Customers can log in and manage their bookings.
- Treatments are displayed correctly.
- Booking and payment functionality works.
- Account credit and gift credit features operate correctly.
- Static files and images display correctly.

## 10. Security

- Secret keys and credentials are excluded from the GitHub repository.
- Production debug mode is disabled.
- The deployed application uses an appropriate allowed-host configuration.
- Stripe handles card payment processing.
- Customer passwords are managed securely through Django authentication.

## 11. Deployment Status

The Thai Lounge has been deployed to Heroku and connected to GitHub automatic deployment.

The live application uses PostgreSQL and production configuration settings. Further improvements and manual testing are being completed before final assessment submission.