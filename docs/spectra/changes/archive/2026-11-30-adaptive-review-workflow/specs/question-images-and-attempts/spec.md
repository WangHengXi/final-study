## ADDED Requirements

### Requirement: Continuous creation of private redo attempts

The system SHALL retain the existing Question-detail workflow that lets a Question owner create, edit, and delete only that owner's individual Attempt records. The system SHALL additionally let the authenticated owner create an Attempt through the due-review route for a Question that the due-review queue selected. Each valid due-review submission SHALL create a new independent Attempt with the displayed Question, requesting user, submitted result, optional confidence, optional note, attempted time, and created time; it SHALL NOT overwrite an earlier Attempt.

#### Scenario: Review submission preserves prior retry history

- **GIVEN** a Question owner has two existing Attempt records and the Question is selected by the owner's due-review queue
- **WHEN** the owner submits a valid Attempt through the due-review route
- **THEN** the Question has three Attempt records
- **AND THEN** the original two records retain their stored values.

#### Scenario: Existing single-attempt management remains available

- **GIVEN** a Question owner has an Attempt created through the due-review route
- **WHEN** the owner opens the Question detail page
- **THEN** the page displays that Attempt with the existing history
- **AND THEN** the owner can use the existing individual edit and delete actions for that Attempt.
