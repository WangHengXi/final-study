## MODIFIED Requirements

### Requirement: Dashboard summarizes only today's personal tasks

The study dashboard SHALL display every current-date StudyTask owned by the authenticated user as a personal To-do List under the user-facing heading "今天有什麼安排？". Each entry SHALL show its category presentation, title, optional course name, and a CSRF-protected circular completion control. The dashboard SHALL visually distinguish incomplete and completed entries: a completed entry SHALL display a completed control, struck-through title text, and subdued color while preserving category recognition.

The dashboard SHALL provide a control labeled "新增今天事項" that targets the create-task route with the current date, plus links to the user's calendar and courses. It SHALL include an explicit empty state when the user has no task for the current date.

#### Scenario: Dashboard excludes another user's task

- **GIVEN** two users each own a StudyTask scheduled for the current date
- **WHEN** one user opens the study dashboard
- **THEN** the dashboard displays only that user's task
- **AND THEN** it distinguishes whether that task is complete.

#### Scenario: Dashboard toggles a personal task without leaving the planner context

- **GIVEN** an authenticated user owns an incomplete task for the current date
- **WHEN** the user submits that task's completion control from the dashboard
- **THEN** the stored is_completed value becomes true
- **AND THEN** the response renders the personal study dashboard with the task in its completed visual state.

#### Scenario: Dashboard shows optional course relation only when present

- **GIVEN** an authenticated user owns one current-date task with a course and one current-date task without a course
- **WHEN** the user opens the study dashboard
- **THEN** both tasks display their category and title
- **AND THEN** only the linked task displays a course name.

#### Scenario: Dashboard handles no tasks today

- **GIVEN** an authenticated user owns no StudyTask scheduled for the current date
- **WHEN** the user opens the study dashboard
- **THEN** the dashboard displays a no-tasks-today message
- **AND THEN** it provides a link to create a task for the current date.

## ADDED Requirements

### Requirement: Dashboard presents a private weekly plan

The dashboard SHALL show a desktop two-column layout: today's to-do list on the left and a Monday-to-Sunday weekly plan on the right. Each week day SHALL show its date, weekday, private items with their category and completion state, or the text 「尚無安排」 when empty, followed by a link to the complete calendar.

#### Scenario: Weekly plan groups only the current user's items

- **GIVEN** the signed-in user and a different user both have items this week
- **WHEN** the signed-in user opens the overview
- **THEN** the plan lists Monday through Sunday and only the signed-in user's items
- **AND** an empty day displays 「尚無安排」

### Requirement: Compact Morandi dashboard presentation

The dashboard SHALL render a centered desktop two-column card layout with today's to-do list at approximately 58 percent width and the weekly plan at approximately 42 percent width. It SHALL use the existing muted Morandi category colors, a compact sans-serif heading scale, private action controls, and a mobile single-column fallback without changing task data behavior.

The weekly plan SHALL render seven compact day rows. Empty days SHALL use a visual placeholder rather than the text 「尚無安排」. A day SHALL render at most two task labels and summarize remaining tasks as `+ N`.

#### Scenario: Desktop dashboard remains a two-column card layout

- **GIVEN** an authenticated user opens the overview at desktop width
- **WHEN** the page is rendered
- **THEN** today tasks and the weekly plan are sibling dashboard cards in a 58/42 grid
- **AND** the weekly plan has seven compact rows and a complete-calendar link

### Requirement: Reference dashboard layout and completion state

The dashboard SHALL use a centered desktop layout no wider than approximately 1200 pixels, a 58/42 two-card grid with a 24-pixel gap, and SHALL collapse to one column only below 768 pixels. The completed task control SHALL use a green circular surface with a white check. Today task rows SHALL not invent a deadline when no time data exists.

#### Scenario: Completed task remains operable in the reference layout

- **GIVEN** the owner has a completed task for today
- **WHEN** the dashboard is rendered and the completion control is submitted
- **THEN** the completed row has a green checked control and subdued struck-through title
- **AND** the existing owner-only completion request toggles persistent state
