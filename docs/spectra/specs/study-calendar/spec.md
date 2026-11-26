# study-calendar Specification

## Purpose

The study calendar gives each authenticated learner a private month view for planning daily study work. It connects a dated task to an optional existing course without exposing one user's plans to another user.

## Requirements

### Requirement: Private monthly study calendar

The system SHALL provide an authenticated calendar page at /learning/calendar/. It SHALL render the requested month query value in YYYY-MM format, or the current month when the value is absent or invalid. The calendar SHALL show only StudyTask records owned by the requesting user in that displayed month, grouped by scheduled date. It SHALL use the user-facing title "我的行事曆", describe the page as a general planner for courses, exams, reports, and life reminders, provide controls for the previous month and next month, and provide a create-task control for today.

Every displayed date cell SHALL provide a create-task action whose date query value is that cell's YYYY-MM-DD date, including cells outside the displayed month.

#### Scenario: User views a month containing personal tasks

- **GIVEN** an authenticated user owns a task scheduled for 2026-12-08 and another user owns a task scheduled for 2026-12-08
- **WHEN** the authenticated user requests /learning/calendar/?month=2026-12
- **THEN** the December calendar includes the authenticated user's task and excludes the other user's task
- **AND THEN** the calendar provides links targeting November 2026 and January 2027.

#### Scenario: User starts a task from a calendar date

- **WHEN** an authenticated user opens the action for the calendar cell dated 2026-11-26
- **THEN** the action targets the create-task route with date=2026-11-26
- **AND THEN** the create form displays 2026-11-26 as its scheduled date.

#### Scenario: Invalid month preserves calendar access

- **WHEN** an authenticated user requests the calendar with month=not-a-month
- **THEN** the response is successful
- **AND THEN** it renders the current month rather than returning a server error.


<!-- @trace
source: generalize-calendar-and-daily-planner
updated: 2026-11-26
code:
  - apps/learning/templates/learning/study_task_form.html
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - apps/learning/tests.py
  - config/settings/dev.py
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - apps/learning/models.py
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/core/studytrack-theme.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - static/final-study/css/study-calendar.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - .env.example
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/final-study/css/course-list.css
  - staticfiles/staticfiles.json
  - staticfiles/final-study/css/home.03d85e45020a.css
  - apps/learning/views.py
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - static/final-study/css/home.css
  - staticfiles/final-study/css/home.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/final-study/js/course-list.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - apps/core/templates/core/dashboard.html
  - apps/learning/forms.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - apps/core/views.py
  - staticfiles/final-study/css/course-list.css.gz
  - apps/core/tests.py
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/core/navbar.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - apps/learning/migrations/0008_studytask_category.py
  - staticfiles/core/navbar.css
-->

---
### Requirement: Create and edit a dated study task

The system SHALL let an authenticated user create and edit a StudyTask containing a required title of no more than 120 characters, a required scheduled date, a required category with default value general, an optional note, and an optional course selected only from that user's courses. The form SHALL use the user-facing labels "事項", "安排日期", "分類", and "關聯課程（選填）". A successful submission SHALL redirect to a page that displays the task's scheduled month. Invalid input SHALL preserve submitted values, show field errors, and SHALL NOT persist a task or an update.

The create route SHALL use a valid date query parameter in YYYY-MM-DD format as the initial scheduled date. When the date parameter is absent or invalid, it SHALL use the current date as the initial scheduled date.

The rendered `scheduled_date` HTML date input SHALL contain the same valid initial date as a `value` in YYYY-MM-DD format.

Calendar task labels SHALL use the same fixed category background and text colors as the overview task chips.

#### Scenario: User creates a task without a course

- **WHEN** an authenticated user submits a title, scheduled date, and category without selecting a course
- **THEN** a StudyTask owned by that user is created with no course relation
- **AND THEN** the redirect shows the task's scheduled month.

#### Scenario: User creates a task linked to an owned course

- **GIVEN** an authenticated user owns a course named "專業課"
- **WHEN** the user submits a task titled "閱讀第二章" for 2026-12-08, category study, and selects "專業課"
- **THEN** a StudyTask owned by that user is created with that date, category, and course
- **AND THEN** the redirect shows the December 2026 calendar.

#### Scenario: User cannot attach another user's course

- **GIVEN** an authenticated user submits a valid title and date with a course identifier owned by another user
- **WHEN** the system validates the submission
- **THEN** the response shows a course validation error
- **AND THEN** no StudyTask is created or reassigned.


<!-- @trace
source: generalize-calendar-and-daily-planner
updated: 2026-11-26
code:
  - apps/learning/templates/learning/study_task_form.html
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - apps/learning/tests.py
  - config/settings/dev.py
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - apps/learning/models.py
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/core/studytrack-theme.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - static/final-study/css/study-calendar.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - .env.example
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/final-study/css/course-list.css
  - staticfiles/staticfiles.json
  - staticfiles/final-study/css/home.03d85e45020a.css
  - apps/learning/views.py
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - static/final-study/css/home.css
  - staticfiles/final-study/css/home.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/final-study/js/course-list.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - apps/core/templates/core/dashboard.html
  - apps/learning/forms.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - apps/core/views.py
  - staticfiles/final-study/css/course-list.css.gz
  - apps/core/tests.py
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/core/navbar.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - apps/learning/migrations/0008_studytask_category.py
  - staticfiles/core/navbar.css
-->

---
### Requirement: Manage completion and removal of personal tasks

The system SHALL let an authenticated task owner toggle completion and delete a StudyTask through CSRF-protected POST requests. A completion request SHALL persist the new is_completed value. A completion request with return_to=overview SHALL redirect to the personal study dashboard; a request with return_to=calendar or an unrecognized return target SHALL redirect to the task's displayed month. A request targeting a StudyTask not owned by the current user SHALL return 404 and SHALL NOT change or disclose the task.

#### Scenario: Task owner completes a task from the calendar

- **GIVEN** an authenticated user owns an incomplete task scheduled for 2026-12-08
- **WHEN** the user submits the task completion action with return_to=calendar
- **THEN** the task is marked completed
- **AND THEN** the response redirects to the task's displayed month.

#### Scenario: Task owner completes a task from the dashboard

- **GIVEN** an authenticated user owns an incomplete task scheduled for the current date
- **WHEN** the user submits the task completion action with return_to=overview
- **THEN** the task is marked completed in persistent storage
- **AND THEN** the response redirects to the personal study dashboard.

#### Scenario: Other user cannot change a task

- **GIVEN** one authenticated user owns a StudyTask
- **WHEN** a different authenticated user submits an edit, completion, or deletion request using that task's identifier
- **THEN** the response status is 404
- **AND THEN** the owned task remains unchanged.


<!-- @trace
source: generalize-calendar-and-daily-planner
updated: 2026-11-26
code:
  - apps/learning/templates/learning/study_task_form.html
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - apps/learning/tests.py
  - config/settings/dev.py
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - apps/learning/models.py
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/core/studytrack-theme.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - static/final-study/css/study-calendar.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - .env.example
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/final-study/css/course-list.css
  - staticfiles/staticfiles.json
  - staticfiles/final-study/css/home.03d85e45020a.css
  - apps/learning/views.py
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - static/final-study/css/home.css
  - staticfiles/final-study/css/home.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/final-study/js/course-list.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - apps/core/templates/core/dashboard.html
  - apps/learning/forms.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - apps/core/views.py
  - staticfiles/final-study/css/course-list.css.gz
  - apps/core/tests.py
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/core/navbar.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - apps/learning/migrations/0008_studytask_category.py
  - staticfiles/core/navbar.css
-->

---
### Requirement: Categorized planner task presentation

The system SHALL assign every StudyTask one fixed category: general, study, exam, assignment, or life. Calendar task entries SHALL render a recognizable low-saturation category label or card state for every category. A completed entry SHALL retain its category identity while rendering in a visually subdued completed state.

#### Scenario: Calendar distinguishes categories without using vivid colors

- **GIVEN** an authenticated user owns tasks categorized as general, study, exam, assignment, and life in one displayed month
- **WHEN** the user opens the calendar
- **THEN** every task renders a category-specific presentation state using the established muted Morandi palette
- **AND THEN** a completed task renders a subdued state that remains distinguishable from an incomplete task of the same category.


<!-- @trace
source: generalize-calendar-and-daily-planner
updated: 2026-11-26
code:
  - apps/learning/templates/learning/study_task_form.html
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - apps/learning/tests.py
  - config/settings/dev.py
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - apps/learning/models.py
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/core/studytrack-theme.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - static/final-study/css/study-calendar.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - .env.example
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/final-study/css/course-list.css
  - staticfiles/staticfiles.json
  - staticfiles/final-study/css/home.03d85e45020a.css
  - apps/learning/views.py
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - static/final-study/css/home.css
  - staticfiles/final-study/css/home.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/final-study/js/course-list.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - apps/core/templates/core/dashboard.html
  - apps/learning/forms.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - apps/core/views.py
  - staticfiles/final-study/css/course-list.css.gz
  - apps/core/tests.py
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/core/navbar.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - apps/learning/migrations/0008_studytask_category.py
  - staticfiles/core/navbar.css
-->

---
### Requirement: Create independently completable weekly recurring tasks

When creating an item, the system SHALL default to no recurrence and SHALL offer weekly recurrence with one or more selected weekdays and a required inclusive end date. It SHALL create one private, independently completable item for every selected weekday between the scheduled date and end date, inclusive.

#### Scenario: A weekly item expands into separate private items

##### Example: Tuesday and Thursday study plan

- **GIVEN** the owner sets scheduled date to 2026-11-26, selects Tuesday and Thursday, and selects 2026-12-31 as the end date
- **WHEN** they submit the weekly recurring item
- **THEN** the system creates an item for 2026-11-26, 2026-12-01, 2026-12-03 and each later selected weekday through 2026-12-31
- **AND** completing the 2026-12-01 item does not complete any other item

#### Scenario: Invalid weekly recurrence creates no items

- **WHEN** the owner omits weekdays or the end date, selects an end date before the scheduled date, or selects a range that would produce more than 366 items
- **THEN** the form shows an error and the system creates no items

#### Scenario: Invalid create date uses today

- **WHEN** an authenticated user requests the create route with date=not-a-date
- **THEN** the response is successful
- **AND THEN** the scheduled date field displays the current date.

#### Scenario: Date query renders in the date input

- **WHEN** an authenticated user opens the create route with date=2026-11-26
- **THEN** the rendered input named scheduled_date has type date and value 2026-11-26

<!-- @trace
source: generalize-calendar-and-daily-planner
updated: 2026-11-26
code:
  - apps/learning/templates/learning/study_task_form.html
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - apps/learning/tests.py
  - config/settings/dev.py
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - apps/learning/models.py
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/core/studytrack-theme.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - static/final-study/css/study-calendar.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - .env.example
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/final-study/css/course-list.css
  - staticfiles/staticfiles.json
  - staticfiles/final-study/css/home.03d85e45020a.css
  - apps/learning/views.py
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - static/final-study/css/home.css
  - staticfiles/final-study/css/home.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/final-study/js/course-list.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - apps/core/templates/core/dashboard.html
  - apps/learning/forms.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - apps/core/views.py
  - staticfiles/final-study/css/course-list.css.gz
  - apps/core/tests.py
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/core/navbar.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - apps/learning/migrations/0008_studytask_category.py
  - staticfiles/core/navbar.css
-->