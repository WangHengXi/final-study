## Purpose

Email verification ensures that an email-and-password StudyTrack account is controlled by the person who registered it. It delivers mandatory verification through Resend and provides a branded recovery-aware confirmation experience.

## ADDED Requirements

### Requirement: Mandatory verification for email-and-password registration

The system SHALL create a pending email address and send a verification message when a visitor completes a valid email-and-password registration. The system SHALL NOT authenticate that account with its password until the recipient confirms the verification link. A valid unused confirmation link SHALL verify the matching email address and allow subsequent password login.

#### Scenario: New registration remains unavailable until verification

- **WHEN** a visitor completes a valid email-and-password registration with `learner@example.com`
- **THEN** the system creates the account with `learner@example.com` pending verification and shows the verification-sent page
- **AND THEN** a password login attempt for that account is rejected until its verification link is confirmed.

#### Scenario: Valid confirmation enables sign-in

- **GIVEN** an email-and-password account has a pending confirmation link
- **WHEN** its recipient opens the link and confirms the address
- **THEN** the system marks that email address verified
- **AND THEN** a later login with the registered password succeeds.

### Requirement: Resend delivery for Django email

The system SHALL deliver Django and django-allauth email through Resend's HTTPS email API. The sender address SHALL come from `RESEND_FROM_EMAIL` and the API credential SHALL come from `RESEND_API_KEY`; neither value SHALL be embedded in tracked source files or written to application logs by this capability. The backend SHALL carry the message subject, recipients, plain-text content, and HTML content when present. If either required setting is absent while the Resend backend is active, the application configuration SHALL fail with an error that identifies the missing setting.

#### Scenario: Signup verification message is accepted by Resend

- **GIVEN** Resend credentials and a verified sender are configured
- **WHEN** allauth sends a signup verification message with text and HTML content
- **THEN** the backend submits the configured sender, recipient, subject, text content, and HTML content to Resend's email API
- **AND THEN** the message is reported as sent only after Resend accepts the request.

#### Scenario: Delivery failure follows Django's silent-send contract

- **GIVEN** Resend rejects an outgoing message or the request fails
- **WHEN** the message is sent with `fail_silently` disabled
- **THEN** the backend raises a delivery error
- **WHEN** the same message is sent with `fail_silently` enabled
- **THEN** the backend reports zero messages sent.

### Requirement: Branded verification message and confirmation recovery

The system SHALL render the signup verification email in Traditional Chinese with a StudyTrack-branded HTML version and an equivalent plain-text version. Both versions SHALL identify the verification purpose and provide the confirmation URL. The HTML version SHALL provide a prominent confirmation action and a visible fallback URL. The verification-sent page SHALL tell the registrant to check their inbox and spam folder. An invalid or expired confirmation link SHALL render a recovery path to request another confirmation message and SHALL NOT reveal the confirmation key.

#### Scenario: Recipient receives accessible verification content

- **WHEN** the system renders a signup verification message for a new account
- **THEN** it renders a Traditional Chinese subject, plain-text body, and HTML body that identify StudyTrack and the email-confirmation action
- **AND THEN** the HTML body contains a confirmation action and the same usable confirmation URL visible as text.

##### Example: Confirmation URL is available in both email formats

- **GIVEN** a pending signup for `learner@example.com` with confirmation URL `https://test.studytrack.fun/accounts/confirm-email/example-key/`
- **WHEN** the signup verification message is rendered
- **THEN** its plain-text and HTML bodies both contain that URL and the HTML body contains a confirmation action pointing to it.

#### Scenario: Invalid confirmation link offers recovery

- **WHEN** a visitor opens an invalid or expired email-confirmation link
- **THEN** the system renders a Traditional Chinese explanation that the link cannot be used
- **AND THEN** it provides a route to request another confirmation message without revealing the invalid key.

##### Example: Invalid link does not disclose its key

- **GIVEN** a visitor requests `/accounts/confirm-email/not-a-valid-key/`
- **WHEN** the confirmation page is rendered
- **THEN** it provides the account-email recovery route and does not render `not-a-valid-key` in its visible content.

#### Scenario: Pending account can request another verification message

- **GIVEN** an account has an unverified email address
- **WHEN** the account holder requests another verification message through the account email page
- **THEN** the system sends another verification message through the configured Resend backend.
