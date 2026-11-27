## Purpose

Account profile settings provide authenticated StudyTrack users with a private profile, editable personal presentation, and a persistent interface theme. They keep all learning records private while separating account management from study planning.

## ADDED Requirements

### Requirement: Private self profile

The system SHALL provide an authenticated self-profile route at `/profile/` that renders only the requesting user's profile. The page SHALL render a circular text avatar derived from the first character of `display_name`, or `username` when `display_name` is empty; the resolved display name, `username`, and a non-empty `bio`; an edit-profile link; and this privacy notice: `你的課程、錯題、行事曆與待辦事項皆為私人，其他使用者無法查看。` The page SHALL NOT render courses, chapters, questions, calendar data, tasks, today plans, weekly plans, progress, or learning statistics.

#### Scenario: A user views their self profile

- **GIVEN** an authenticated user has display name `小林`, username `lin`, and bio `準備研究所考試`
- **WHEN** the user requests `/profile/`
- **THEN** the response renders `小` as the text avatar, `小林`, `lin`, the bio, the privacy notice, and a link to `/profile/edit/`
- **AND** the response does not render the user's study records or learning statistics.

#### Scenario: A user without a display name or bio views their self profile

- **GIVEN** an authenticated user has username `lin` with an empty display name and empty bio
- **WHEN** the user requests `/profile/`
- **THEN** the response renders `l` as the text avatar and `lin` as the resolved display name
- **AND** the response omits the bio content area rather than rendering an empty bio block.

### Requirement: Private profile editing

The system SHALL provide an authenticated route at `/profile/edit/` where the requesting user can update only `display_name` and optional `bio`. The system SHALL reject a `bio` longer than 200 characters, preserve submitted valid values, and redirect a successful update to `/profile/`.

#### Scenario: A user saves profile changes

- **GIVEN** an authenticated user opens `/profile/edit/`
- **WHEN** the user submits a display name and an optional bio of 200 or fewer characters
- **THEN** the system saves those values for that user's UserProfile
- **AND** the response redirects to `/profile/` where the updated values render.

#### Scenario: A user submits an oversized bio

- **GIVEN** an authenticated user opens `/profile/edit/`
- **WHEN** the user submits a bio containing 201 characters
- **THEN** the system does not save the oversized bio
- **AND** the response shows a readable validation error.

### Requirement: Per-user persistent interface theme

The system SHALL store one selected interface theme on each UserProfile. The allowed values SHALL represent `lavender`, `sage`, `mist-blue`, `rose`, `apricot`, `graphite`, and `minimal-white`; new, missing, and invalid values SHALL resolve to `lavender`. The system SHALL provide an authenticated route at `/settings/` titled `偏好設定`, with selectable cards for all seven themes and a language section containing `語言`, `繁體中文（目前僅支援）`, and `更多語言即將推出`. Theme selection SHALL persist after refresh and future sign-in, and one user's selection SHALL NOT affect another user's rendered theme.

#### Scenario: A user saves a different theme

- **GIVEN** user A has theme `lavender`
- **WHEN** user A selects `mist-blue` on `/settings/`
- **THEN** the system saves `mist-blue` on user A's UserProfile
- **AND** future authenticated responses for user A render the mist-blue interface theme.

#### Scenario: Themes remain isolated by user

- **GIVEN** user A has theme `mist-blue` and user B has theme `lavender`
- **WHEN** each user refreshes an authenticated page or signs in again
- **THEN** user A receives the mist-blue interface theme
- **AND** user B receives the lavender interface theme.

#### Scenario: A visitor or invalid stored value receives the default

- **GIVEN** a visitor is unauthenticated or an authenticated UserProfile stores an unknown theme value
- **WHEN** the request renders the shared page shell
- **THEN** the page uses the lavender theme without an error.

### Requirement: Private account boundaries and deferred social features

The system SHALL expose no route, search result, invitation, conversation, group, or shared-learning view for another user's profile or records. Courses, chapters, questions, calendar entries, task lists, daily plans, weekly plans, and learning progress SHALL remain private to their owner. The profile data shape SHALL remain limited to fields that permit a future friendship policy to reveal an avatar, display name, username, and bio without granting access to learning records.

#### Scenario: A user accesses account features

- **WHEN** an authenticated user opens the self profile, profile editor, or settings page
- **THEN** the system exposes only that user's allowed profile and preference data
- **AND** it exposes no social discovery or another user's learning data.

### Requirement: Authentication protects account pages

The system SHALL require authentication for `/profile/`, `/profile/edit/`, and `/settings/`. An unauthenticated request to any of those routes SHALL use the existing login redirect behavior.

#### Scenario: A visitor requests an account page

- **WHEN** an unauthenticated visitor requests `/profile/`, `/profile/edit/`, or `/settings/`
- **THEN** the response redirects to the login page
- **AND** no personal profile or preference data is included in the response.
