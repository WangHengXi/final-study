## MODIFIED Requirements

### Requirement: Manage completion and removal of personal tasks

The system SHALL let an authenticated task owner toggle completion and delete a StudyTask through CSRF-protected POST requests. A completion request SHALL persist the new is_completed value. A completion request from the monthly calendar that accepts JSON SHALL return status 200 with the task id and persisted is_completed value, without a redirect. A non-JSON completion request with return_to=overview SHALL redirect to the personal study dashboard; a non-JSON request with return_to=calendar or an unrecognized return target SHALL redirect to the task's displayed month. A request targeting a StudyTask not owned by the current user SHALL return 404 and SHALL NOT change or disclose the task.

#### Scenario: Task owner completes a task from the calendar without navigating away

- **GIVEN** an authenticated user owns an incomplete task scheduled for 2026-12-08
- **WHEN** the calendar submits the task completion action with an Accept header for JSON
- **THEN** the task is marked completed
- **AND THEN** the response is JSON containing that task's id and is_completed set to true
- **AND THEN** the calendar remains on the displayed month without a full-page navigation.

#### Scenario: Task owner completes a task from the dashboard

- **GIVEN** an authenticated user owns an incomplete task scheduled for the current date
- **WHEN** the user submits the task completion action with return_to=overview without requesting JSON
- **THEN** the task is marked completed in persistent storage
- **AND THEN** the response redirects to the personal study dashboard.

#### Scenario: Other user cannot change a task

- **GIVEN** one authenticated user owns a StudyTask
- **WHEN** a different authenticated user submits an edit, completion, or deletion request using that task's identifier
- **THEN** the response status is 404
- **AND THEN** the owned task remains unchanged.

### Requirement: Categorized planner task presentation

The system SHALL assign every StudyTask one fixed category: general, study, exam, assignment, or life. Calendar task entries SHALL render the fixed English abbreviations GEN, STD, EXM, WRK, and LIF for those categories respectively, while retaining the corresponding Chinese category name in an accessible name or tooltip. Each calendar task SHALL keep its completion and deletion controls visible and keyboard accessible when its title or linked course name is long; only the title presentation SHALL be truncated. A completed entry SHALL retain its category identity while rendering in a visually subdued completed state.

#### Scenario: Calendar uses compact, accessible category and action presentation

- **GIVEN** an authenticated user owns tasks categorized as general, study, exam, assignment, and life in one displayed month, including a task with a long title
- **WHEN** the user opens the calendar
- **THEN** the entries render GEN, STD, EXM, WRK, and LIF respectively
- **AND THEN** every category abbreviation exposes its Chinese category name through an accessible name or tooltip
- **AND THEN** the long-title task retains visible, keyboard-accessible completion and deletion controls
- **AND THEN** a completed task remains visually distinguishable from an incomplete task of the same category.
