## MODIFIED Requirements

### Requirement: Private monthly study calendar

The system SHALL provide an authenticated calendar page at `/learning/calendar/`. It SHALL render the requested month query value in YYYY-MM format, or the current month when the value is absent or invalid. The calendar SHALL show only StudyTask records owned by the requesting user in that displayed month, grouped by scheduled date. It SHALL use the user-facing title "我的行事曆", describe the page as a general planner for courses, exams, reports, and life reminders, provide a compact integrated toolbar with a create-task control for today, controls for the previous month and next month, a display of the selected month, and a control that returns to the month containing today.

Every displayed date cell SHALL provide a create-task action whose date query value is that cell's YYYY-MM-DD date, including cells outside the displayed month. The cell for the current date SHALL be visually distinguishable from other cells. Date-cell create actions SHALL retain an accessible label that identifies the date being created.

#### Scenario: User views a month containing personal tasks

- **GIVEN** an authenticated user owns a task scheduled for 2026-12-08 and another user owns a task scheduled for 2026-12-08
- **WHEN** the authenticated user requests `/learning/calendar/?month=2026-12`
- **THEN** the December calendar includes the authenticated user's task and excludes the other user's task
- **AND THEN** the compact toolbar provides links targeting November 2026, January 2027, and the month containing the current date.

#### Scenario: User starts a task from a calendar date

- **WHEN** an authenticated user opens the action for the calendar cell dated 2026-11-26
- **THEN** the action targets the create-task route with `date=2026-11-26`
- **AND THEN** the create form displays 2026-11-26 as its scheduled date.

#### Scenario: Invalid month preserves calendar access

- **WHEN** an authenticated user requests the calendar with `month=not-a-month`
- **THEN** the response is successful
- **AND THEN** it renders the current month rather than returning a server error.
