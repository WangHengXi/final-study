## ADDED Requirements

### Requirement: Per-user persistent interface language

The system SHALL provide every UserProfile with an interface-language preference restricted to `zh-hant` and `en`, defaulting to `zh-hant`. The authenticated settings page SHALL present both supported languages and allow the requesting user to save one choice. The saved choice SHALL determine that user's fixed interface copy on subsequent authenticated requests, including after a new sign-in, and SHALL remain isolated from other users. A submitted unsupported choice SHALL show a form error and SHALL NOT replace an existing valid preference.

#### Scenario: A user saves English as an interface preference

- **GIVEN** an authenticated user whose language preference is `zh-hant`
- **WHEN** the user selects English and saves the settings form
- **THEN** the user is returned to settings with English fixed interface copy
- **AND THEN** later authenticated requests for that user use English.

#### Scenario: Language choices remain isolated by user

- **GIVEN** one authenticated user has saved `en` and another has saved `zh-hant`
- **WHEN** each user requests the overview
- **THEN** the first response uses English fixed interface copy
- **AND THEN** the second response uses Traditional Chinese fixed interface copy.

#### Scenario: A tampered preference is rejected

- **GIVEN** an authenticated user whose language preference is `en`
- **WHEN** the user submits `fr` as the language preference
- **THEN** the response reports the invalid selection
- **AND THEN** the persisted preference remains `en`.
