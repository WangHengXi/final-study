## Purpose

Social account onboarding collects the StudyTrack identity chosen by a first-time Google user before an account exists. It prevents provider-derived email prefixes from becoming the user's public account name and keeps friend discovery unambiguous.

## ADDED Requirements

### Requirement: Google first-time sign-in collects account and display names

The system SHALL show a social account onboarding form after a first-time Google authorization and before creating the StudyTrack user. The form SHALL require an account name and a display name. The account name SHALL be stored as the user's unique `username` without the `@` prefix. The display name SHALL be stored as `UserProfile.display_name` and SHALL be permitted to match another user's display name. The form SHALL label the fields `帳號名稱` and `顯示名稱`. A Google-provided name SHALL only be used as an editable initial value for the display name.

#### Scenario: A first-time Google user completes onboarding

- **GIVEN** Google has authorized an email address that is not connected to a StudyTrack user
- **WHEN** the visitor submits available account name `lin-study` and display name `小林`
- **THEN** the system creates the social account connection, a user with username `lin-study`, and a UserProfile with display name `小林`
- **AND THEN** the system signs the user in and continues to the normal post-login destination.

#### Scenario: A Google user can use a display name already used by someone else

- **GIVEN** an existing StudyTrack user has display name `小林`
- **WHEN** a first-time Google user submits available account name `lin-study` and display name `小林`
- **THEN** the system completes onboarding for the new user
- **AND THEN** both users retain the display name `小林`.

### Requirement: Social account onboarding rejects an unavailable account name

The system SHALL reject an onboarding submission when its account name is blank, does not satisfy the application's existing username validation, or is already used by another user. The system SHALL preserve the submitted display name and return a readable error attached to the account-name field. The system SHALL NOT create a User, UserProfile, or social account connection for a rejected submission.

#### Scenario: A Google user submits an account name that is already used

- **GIVEN** a StudyTrack user already has username `lin-study`
- **WHEN** a first-time Google user submits account name `lin-study` and display name `小林`
- **THEN** the onboarding form reports that the account name is unavailable
- **AND THEN** no additional User, UserProfile, or social account connection is created.
