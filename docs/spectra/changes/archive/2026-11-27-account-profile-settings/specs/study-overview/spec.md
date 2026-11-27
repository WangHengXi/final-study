## MODIFIED Requirements

### Requirement: Authenticated study overview route

The system SHALL provide an authenticated study overview at `/overview/`. Successful login without a requested return URL SHALL redirect to this route. The overview SHALL show only the requesting user's current-day StudyTask records and SHALL provide an explicit empty state when none exist. The overview SHALL preserve its existing today-arrangement and weekly-plan functions and layout, and SHALL NOT embed or replace them with personal profile content; personal profile content belongs only to `/profile/`.

#### Scenario: Signed-in user opens the overview

- **GIVEN** an authenticated user owns a StudyTask scheduled for the current date
- **WHEN** the user requests `/overview/`
- **THEN** the response displays that task in the existing today-arrangement area
- **AND THEN** it displays the existing weekly-plan area and excludes tasks owned by other users
- **AND THEN** it does not render the self-profile content as part of the overview.

#### Scenario: User has no tasks today

- **GIVEN** an authenticated user owns no StudyTask scheduled for the current date
- **WHEN** the user requests `/overview/`
- **THEN** the response displays a no-tasks-today state and retains the existing weekly-plan layout.

#### Scenario: Successful sign-in uses the overview destination

- **WHEN** a user successfully signs in without a requested return URL
- **THEN** the response redirects to `/overview/`
- **AND** it does not redirect to `/profile/` or `/settings/`.
