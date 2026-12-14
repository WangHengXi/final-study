## MODIFIED Requirements

### Requirement: Private self profile

The system SHALL provide an authenticated self-profile route at `/profile/` that renders only the requesting user's profile. The page SHALL render a circular avatar at its existing avatar position: when the requesting user's UserProfile has a usable saved avatar, it SHALL render that image with circular `object-fit: cover` presentation; otherwise it SHALL render text derived from the first character of `display_name`, or `username` when `display_name` is empty. The page SHALL render the resolved display name, `username`, and a non-empty `bio`; an edit-profile link; and this privacy notice: `你的課程、錯題、行事曆與待辦事項皆為私人，其他使用者無法查看。` The page SHALL NOT render courses, chapters, questions, calendar data, tasks, today plans, weekly plans, progress, or learning statistics.

#### Scenario: A user views their self profile

- **GIVEN** an authenticated user has display name `小林`, username `lin`, bio `準備研究所考試`, and a saved avatar
- **WHEN** the user requests `/profile/`
- **THEN** the response renders the saved avatar as the circular profile avatar, `小林`, `lin`, the bio, the privacy notice, and a link to `/profile/edit/`
- **AND** the response does not render the user's study records or learning statistics.

#### Scenario: A user without a display name, bio, or avatar views their self profile

- **GIVEN** an authenticated user has username `lin` with an empty display name, empty bio, and no avatar
- **WHEN** the user requests `/profile/`
- **THEN** the response renders `l` as the text avatar and `lin` as the resolved display name
- **AND** the response omits the bio content area rather than rendering an empty bio block.

### Requirement: Private profile editing

The system SHALL provide an authenticated route at `/profile/edit/` where the requesting user can update only `display_name`, optional `bio`, and their optional avatar. The edit form SHALL use multipart encoding and render the current avatar preview above the existing display-name and bio fields. The system SHALL reject a `bio` longer than 200 characters, preserve submitted valid values, and redirect a successful update to `/profile/`. The form SHALL offer upload when no avatar exists, replacement when an avatar exists, and an explicit removal control when an avatar exists.

#### Scenario: A user saves profile changes and an avatar

- **GIVEN** an authenticated user opens `/profile/edit/`
- **WHEN** the user submits a display name, an optional bio of 200 or fewer characters, and a valid avatar
- **THEN** the system saves those values for that user's UserProfile
- **AND** the response redirects to `/profile/` where the updated values and avatar render.

#### Scenario: A user submits an oversized bio

- **GIVEN** an authenticated user opens `/profile/edit/`
- **WHEN** the user submits a bio containing 201 characters
- **THEN** the system does not save the oversized bio
- **AND** the response shows a readable validation error.

#### Scenario: A user removes a profile avatar

- **GIVEN** an authenticated user has a saved avatar
- **WHEN** the user selects the remove-avatar control and submits `/profile/edit/`
- **THEN** the response redirects to `/profile/`
- **AND** the profile renders the text-avatar fallback.
