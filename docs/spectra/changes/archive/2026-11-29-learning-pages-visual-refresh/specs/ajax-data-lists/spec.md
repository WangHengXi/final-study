## MODIFIED Requirements

### Requirement: Authenticated paginated course data

The system SHALL provide an authenticated JSON endpoint at `/learning/courses/data/` for the requesting user's courses. The endpoint SHALL accept an optional `q` query parameter and a positive integer `page` query parameter, defaulting to page 1, and SHALL return at most 10 courses per page in descending creation order. A successful response SHALL include each course's id, name, code, display name of its owner, detail URL, chapter count, question count, learning-setting presence, attempt count, latest attempted time, and latest attempt correctness when an attempt exists, plus `page`, `page_size`, `total_count`, and `total_pages` pagination metadata. Courses without attempts SHALL represent latest attempted time and latest attempt correctness as null values. The `q` filter SHALL match course names case-insensitively and SHALL use the same trimmed search value as the course list page.

#### Scenario: A user reads a filtered second page

- **GIVEN** the authenticated user owns more than 10 courses whose names match the supplied query
- **WHEN** the user requests `/learning/courses/data/?q=math&page=2`
- **THEN** the response is JSON containing only that user's second page of matching courses
- **AND THEN** every item includes the existing identifiers, truthful aggregate metadata, and pagination metadata.

##### Example: Page size boundary and empty attempt state

- **GIVEN** the user owns 11 courses matching `q=math`, and the course on page 2 has zero attempts
- **WHEN** the user requests `/learning/courses/data/?q=math&page=2`
- **THEN** the response reports `page` as 2, `page_size` as 10, `total_count` as 11, and `total_pages` as 2
- **AND THEN** `items` contains one course with `last_attempted_at` and `last_attempt_is_correct` set to null.

#### Scenario: Invalid page input is rejected as JSON

- **WHEN** an authenticated user requests the data endpoint with a non-positive or non-integer `page` value
- **THEN** the response status is 400
- **AND THEN** the response is JSON that identifies the invalid request without exposing internal implementation details.

#### Scenario: An unauthenticated request does not receive an HTML login page as data

- **WHEN** an unauthenticated visitor requests the data endpoint
- **THEN** the response status is 401
- **AND THEN** the response is JSON that identifies authentication as required.
