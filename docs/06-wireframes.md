# Wireframes — The Thai Lounge

## 1. Purpose

The wireframes describe the planned layout of the main website pages before development begins. The design aims to provide a consistent, attractive and responsive experience that reflects the relaxing atmosphere of a Thai massage business.

## 2. Shared Page Layout

All pages use a consistent layout containing:

- A header with the business name, lotus logo and navigation.
- A main content area.
- Clear buttons and labelled forms.
- A footer containing contact information and relevant links.

The navigation provides access to the main website pages, treatments, customer bookings and account features. Administrative access is restricted to authorised users.

## 3. Homepage

The homepage contains:

- The Thai Lounge name and welcome message.
- A prominent spa image representing the business.
- A short introduction to the treatments and services.
- A prominent button directing visitors to the treatments page.
- A section highlighting the available treatments.

The visual design uses a relaxing colour palette of deep green, sage, warm cream and gold.

## 4. Treatments Page

The treatments page displays available treatments in individual sections or cards. Each contains:

- Treatment name.
- Description.
- Duration.
- Price.
- A prominent Book Now button.

Selecting Book Now takes the customer to the booking form with the chosen treatment already selected.

## 5. Registration and Login Pages

These pages contain clearly labelled forms for customer registration and login.

New customers must verify their email address before their account becomes active. Validation errors and confirmation messages are displayed clearly.

## 6. Booking Page

The booking page allows a logged-in customer to:

- Select a treatment.
- Choose an appointment date.
- Select an available time.
- Review the booking details and price.
- Continue to the payment options.

Unavailable appointment times are prevented, and conflicting bookings are rejected.

## 7. Customer Bookings Page

This page displays the customer's bookings, including:

- Treatment.
- Appointment date and time.
- Booking status.
- Payment status where appropriate.

Customers can view, edit or cancel their own bookings.

## 8. Account Credit and Gift Pages

Customers can access account credit features to:

- View their available credit balance.
- Add credit using Stripe.
- Send gift credit to another registered customer.
- View relevant credit transaction information.

## 9. Payment Pages

The payment options page allows customers to choose between:

- Paying using available account credit.
- Paying through Stripe.
- Combining account credit with a Stripe payment where necessary.

Clear confirmation messages are displayed following successful payment. Paid booking cancellations return the amount paid to the customer's account credit.

## 10. Administration Pages

The business owner uses the protected Django administration area to manage:

- Treatments and their details.
- Customer bookings.
- Customer accounts.
- Payment and credit transaction information.

## 11. Responsive Design

The website adapts to desktop, tablet and mobile screens. Navigation, treatment sections, images and forms remain readable and usable on smaller screens.

## 12. Design Status

These wireframes describe the intended page structure. The final implementation has been developed and refined during testing to improve usability, presentation and responsiveness.

Further visual improvements, including bespoke spa photography, are planned as part of the final presentation work.