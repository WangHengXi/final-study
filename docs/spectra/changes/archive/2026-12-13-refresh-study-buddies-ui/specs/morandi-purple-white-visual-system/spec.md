## ADDED Requirements

### Requirement: Study-buddy surfaces consume shared theme roles

The system SHALL render authenticated study-buddy list and activity surfaces through the shared general theme roles rather than a template-local fixed color palette. Their controls, cards, text hierarchy, borders, hover states, and focus treatment SHALL remain legible under every supported user theme.

#### Scenario: A user changes theme before opening a study-buddy page

- **GIVEN** an authenticated user has selected any supported interface theme
- **WHEN** the user opens `/study-buddies/` or an authorized buddy activity page
- **THEN** the page SHALL render its general surfaces and interactive controls through the active shared theme roles
- **AND** the page SHALL not require a social-template-local fixed color palette.

#### Scenario: A keyboard user navigates the study-buddy interface

- **WHEN** a keyboard user focuses a study-buddy search field, invitation action, buddy link, or fixed-activity control
- **THEN** the focused control SHALL have visible focus feedback using the shared theme roles
- **AND** its label and state SHALL remain readable without relying on color alone.
