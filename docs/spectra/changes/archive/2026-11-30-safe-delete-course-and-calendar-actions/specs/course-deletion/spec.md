## Purpose

Course deletion lets a course owner permanently remove an obsolete course after reviewing the affected learning records. It preserves unrelated study tasks while preventing unauthorized access to another user's course data.

## ADDED Requirements

### Requirement: Course owner can permanently remove a course

The system SHALL provide a confirmation page and a CSRF-protected final POST action that allow only the owner of a Course to permanently delete that Course. The confirmation page SHALL state that deleting the course permanently removes its chapters, questions, question images, learning setting, and attempts, while retaining linked StudyTask records with no course relation. A request for a Course not owned by the current user SHALL return 404 and SHALL NOT disclose or alter the Course.

#### Scenario: Owner confirms permanent course deletion

- **GIVEN** an authenticated user owns a Course with a chapter, question, question image, learning setting, attempt, and a linked StudyTask
- **WHEN** the user completes the course deletion confirmation
- **THEN** the Course and its chapter, question, question image, learning setting, and attempt no longer exist
- **AND THEN** the linked StudyTask still exists with no course relation
- **AND THEN** the user is redirected to the course list.

#### Scenario: Another user cannot confirm or delete a course

- **GIVEN** one authenticated user owns a Course
- **WHEN** a different authenticated user requests the deletion confirmation or submits the final deletion action for that Course
- **THEN** the response status is 404
- **AND THEN** the Course and its related records remain unchanged.
