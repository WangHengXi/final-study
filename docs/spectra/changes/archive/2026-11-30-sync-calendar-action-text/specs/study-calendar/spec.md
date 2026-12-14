## MODIFIED Requirements

### Requirement: Manage completion and removal of personal tasks

The system SHALL let an authenticated task owner toggle completion and delete a StudyTask through CSRF-protected POST requests. A completion request SHALL persist the new is_completed value. A completion request from the monthly calendar that accepts JSON SHALL return status 200 with the task id and persisted is_completed value, without a redirect. A deletion request from the monthly calendar that accepts JSON SHALL delete the task and return status 200 with the deleted task id, without a redirect. A non-JSON completion request with return_to=overview SHALL redirect to the personal study dashboard; a non-JSON completion request with return_to=calendar or an unrecognized return target SHALL redirect to the task's displayed month. A non-JSON deletion request SHALL redirect to the deleted task's displayed month. A request targeting a StudyTask not owned by the current user SHALL return 404 and SHALL NOT change or disclose the task.

The monthly calendar SHALL render visible text controls for each task: an incomplete task SHALL show "完成" and "刪除"; a completed task SHALL show "取消完成" and "刪除". The controls SHALL retain accessible names that identify the affected task and action. After a successful JSON completion response, the calendar SHALL update the same task's visible completion control and accessible name to match the persisted is_completed value without a full-page navigation or reload. On a successful JSON deletion response, the calendar SHALL remove only the deleted task entry without a full-page navigation or reload. On deletion failure, the calendar SHALL retain the entry, show an error message, and allow a later retry.

#### Scenario: Task owner completes a task from the calendar without navigating away

- **GIVEN** an authenticated user owns an incomplete task scheduled for 2026-12-08
- **WHEN** the calendar submits the task completion action with an Accept header for JSON
- **THEN** the task is marked completed
- **AND THEN** the response is JSON containing that task's id and is_completed set to true
- **AND THEN** the calendar remains on the displayed month without a full-page navigation.

#### Scenario: Calendar control text reflects completion state

- **GIVEN** an authenticated user opens a month containing one incomplete task and one completed task
- **WHEN** the calendar renders their task controls
- **THEN** the incomplete task shows visible controls labeled "完成" and "刪除"
- **AND THEN** the completed task shows visible controls labeled "取消完成" and "刪除".

#### Scenario: Calendar control text updates after a completion toggle

- **GIVEN** an authenticated user views an incomplete calendar task titled "讀第 2 章"
- **WHEN** its JSON completion request succeeds with is_completed set to true
- **THEN** the same task remains in the displayed month with the completed style
- **AND THEN** its visible completion control is labeled "取消完成"
- **AND THEN** its accessible name identifies "讀第 2 章" and marking it incomplete.

#### Scenario: Calendar control text updates after an incomplete toggle

- **GIVEN** an authenticated user views a completed calendar task titled "讀第 2 章"
- **WHEN** its JSON completion request succeeds with is_completed set to false
- **THEN** the same task remains in the displayed month without the completed style
- **AND THEN** its visible completion control is labeled "完成"
- **AND THEN** its accessible name identifies "讀第 2 章" and completing it.

#### Scenario: Task owner deletes a task from the calendar without navigating away

- **GIVEN** an authenticated user owns a task scheduled for 2026-12-08 and views December 2026 in the calendar
- **WHEN** the calendar submits the deletion action with an Accept header for JSON
- **THEN** the task is deleted
- **AND THEN** the response is JSON containing that task's id
- **AND THEN** only that task entry is removed while the calendar remains on December 2026 without a full-page navigation.

#### Scenario: Calendar retains a task after a failed deletion

- **GIVEN** an authenticated user views an owned task in the calendar
- **WHEN** the background deletion request fails or returns an invalid success response
- **THEN** the task entry remains visible
- **AND THEN** the calendar shows an error message and enables the deletion action for retry.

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
