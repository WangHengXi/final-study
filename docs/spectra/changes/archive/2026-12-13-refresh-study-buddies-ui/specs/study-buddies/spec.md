## Purpose

Study buddies lets authenticated StudyTrack users form accepted one-to-one learning partnerships and exchange a limited set of supportive study-status activities. It presents those relationships in a focused, low-distraction interface without exposing private learning data.

## ADDED Requirements

### Requirement: A user can discover and manage study-buddy relationships from a structured page

The system SHALL render `/study-buddies/` for authenticated users as a structured page containing a labelled buddy-search form, a received-invitations region, and a current-buddies region. The page SHALL use a dedicated external social stylesheet and SHALL retain the existing GET search, POST invitation, and POST invitation-acceptance contracts with CSRF protection.

#### Scenario: A user searches for a buddy

- **WHEN** an authenticated user submits an exact `@username` search on `/study-buddies/`
- **THEN** the page SHALL show the matching account as a distinguishable result with a labelled invitation action
- **AND** the action SHALL submit the existing invitation POST contract.

#### Scenario: A user sees a pending invitation

- **WHEN** an authenticated user has received a pending buddy invitation
- **THEN** the received-invitations region SHALL identify the sender and expose a labelled acceptance action
- **AND** the action SHALL submit the existing acceptance POST contract with CSRF protection.

#### Scenario: A user has no pending invitations or buddies

- **WHEN** an authenticated user has no received invitations or accepted study buddies
- **THEN** each empty region SHALL render a readable explanatory message
- **AND** the page SHALL direct the user toward the buddy-search action without exposing a broken link or empty interactive control.

#### Scenario: A user views accepted buddies

- **WHEN** an authenticated user has accepted study buddies
- **THEN** the current-buddies region SHALL render a distinguishable linked entry for each buddy
- **AND** each entry SHALL navigate to that pair's existing one-to-one activity page.

### Requirement: Study-buddy relationship data is presented with clear identity and responsive hierarchy

The study-buddies page SHALL present search results, invitations, and accepted buddies with human-readable identity information and non-color-only interaction cues. On a wide viewport, the invitation and current-buddies regions SHALL be arranged side by side; on a narrow viewport, they SHALL appear in a single vertical reading order.

#### Scenario: A user identifies a buddy-related account

- **WHEN** a search result, invitation, or accepted buddy is rendered
- **THEN** the user SHALL be able to identify the account through its existing display identity and `@username`
- **AND** an available avatar SHALL retain meaningful alternative text.

#### Scenario: A user uses a narrow viewport

- **WHEN** the study-buddies page is rendered in a narrow viewport
- **THEN** the invitation and current-buddies regions SHALL stack vertically
- **AND** search and relationship actions SHALL remain readable and operable without horizontal overlap.

### Requirement: A buddy pair can use fixed study-status shortcuts from a readable activity page

The system SHALL render the existing buddy activity page as a structured page with buddy context, three labelled fixed-activity controls, and an ordered activity history. The page SHALL retain separate CSRF-protected POST forms for `started_studying`, `study_reminder`, and `completed_study_block`, and SHALL NOT offer a free-text message field.

#### Scenario: A buddy sends a fixed activity

- **WHEN** a relationship member activates one of the three fixed-activity controls
- **THEN** the system SHALL submit the corresponding existing `activity_type` value
- **AND** the subsequent page SHALL show the activity in the ordered history.

#### Scenario: A buddy reads activity history

- **WHEN** a relationship member opens the activity page with recorded activities
- **THEN** each history entry SHALL visibly identify the sender, fixed activity label, and timestamp
- **AND** entries SHALL remain in the server-provided newest-first order.

#### Scenario: A buddy has no recorded activities

- **WHEN** a relationship member opens an activity page without activities
- **THEN** the history region SHALL show a readable empty-state message
- **AND** the three fixed-activity controls SHALL remain available.

### Requirement: The social interface preserves existing authorization and feedback behavior

The system SHALL preserve existing invitation validation feedback, friendship membership checks, and inaccessible activity-page behavior while applying the redesigned presentation. Status and validation feedback SHALL remain readable as text and SHALL NOT rely on color alone.

#### Scenario: An invitation cannot be sent

- **WHEN** an authenticated user submits an invalid, self, duplicate, or already accepted invitation
- **THEN** the system SHALL retain its existing readable failure feedback
- **AND** the feedback region SHALL remain visible without relying only on its color.

#### Scenario: A non-member requests an activity page

- **WHEN** a user who is not a member of a friendship requests that friendship's activity page
- **THEN** the system SHALL continue to return the existing inaccessible response
- **AND** the response SHALL not reveal the relationship or activity history.
