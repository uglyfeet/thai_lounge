# Non-Functional Requirements — The Thai Lounge

## 1. Usability

- **NFR1:** The website must be easy to navigate and suitable for users with different levels of technical ability.
- **NFR2:** Forms must provide clear instructions and helpful error messages.
- **NFR3:** The layout must adapt to desktop, tablet and mobile screens, with readable text and usable navigation.

## 2. Performance

- **NFR4:** Pages should load within a reasonable time under normal usage.
- **NFR5:** Images should be optimised to avoid unnecessarily slow page loading.

## 3. Security

- **NFR6:** Customer passwords must be handled securely using Django authentication.
- **NFR7:** Customer accounts must be verified by email before they become active.
- **NFR8:** Customers must only be able to access and manage their own bookings and account information.
- **NFR9:** Sensitive configuration, including secret keys, email credentials and Stripe credentials, must not be committed to GitHub.
- **NFR10:** Debug mode must be disabled in the deployed application.
- **NFR11:** Online payments must be processed through Stripe without storing card details in the application database.
- **NFR12:** Access to the administration area must be restricted to authorised staff.

## 4. Reliability

- **NFR13:** The system must validate booking information and prevent conflicting appointments.
- **NFR14:** Booking and payment statuses must be recorded accurately.
- **NFR15:** Account credit transactions must be recorded consistently to maintain accurate customer balances.
- **NFR16:** The credit transaction history must be protected against unauthorised changes.
- **NFR17:** The website should provide clear feedback when an operation fails.

## 5. Maintainability

- **NFR18:** The project must use Django apps to organise related functionality.
- **NFR19:** Code should be readable, consistently formatted and documented where appropriate.
- **NFR20:** Dependencies must be recorded in `requirements.txt`.

## 6. Accessibility

- **NFR21:** Forms must have associated labels and accessible validation messages.
- **NFR22:** Text must be readable, with sufficient contrast between text and background.
- **NFR23:** Interactive elements must be usable with a keyboard where practical.

## 7. Assessment and Deployment

- **NFR24:** The source code must be maintained in a GitHub repository with regular commits.
- **NFR25:** The README must link to the project documentation.
- **NFR26:** The deployed website must use appropriate production settings and protect sensitive information.
- **NFR27:** Production static files must be served using WhiteNoise.
- **NFR28:** The deployed application must use its configured PostgreSQL database.