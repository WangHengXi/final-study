# study-dashboard Specification

## Purpose

The study dashboard is the authenticated starting point for daily preparation. It presents a learner's work for the current date and routes them to calendar planning and course management.

## Requirements

### Requirement: Authenticated users reach a personal study dashboard

The system SHALL use the study dashboard as the default destination after successful sign-in. An authenticated request to the home route SHALL render the dashboard, while an unauthenticated request to the same route SHALL render the public homepage.

#### Scenario: User signs in and reaches the dashboard

- **WHEN** a user successfully signs in without a requested return URL
- **THEN** the response redirects to the study dashboard
- **AND THEN** a subsequent home-route request renders the dashboard for that user.

#### Scenario: Visitor sees the public homepage

- **WHEN** an unauthenticated visitor requests the home route
- **THEN** the response renders the public homepage
- **AND THEN** it does not render personal study tasks.


<!-- @trace
source: refresh-landing-and-add-study-calendar
updated: 2026-11-26
code:
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - apps/core/views.py
  - apps/learning/templates/learning/question_form.html
  - apps/core/templates/core/dashboard.html
  - apps/learning/templates/learning/course_setting_form.html
  - static/final-study/css/study-calendar.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/learning/urls.py
  - apps/core/static/core/studytrack-theme.css
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/staticfiles.json
  - static/final-study/css/home.css
  - staticfiles/final-study/css/study-calendar.css.gz
  - apps/learning/models.py
  - apps/core/urls.py
  - config/settings/dev.py
  - staticfiles/core/studytrack-theme.css
  - apps/learning/templates/learning/study_task_form.html
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/final-study/css/home.css
  - staticfiles/final-study/js/course-list.js.gz
  - apps/core/tests.py
  - apps/learning/forms.py
  - apps/learning/tests.py
  - apps/core/static/core/navbar.css
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - apps/learning/views.py
  - config/settings/base.py
  - staticfiles/facebook/js/fbconnect.js
  - apps/learning/templates/learning/course_detail.html
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/facebook/js/fbconnect.js.gz
  - .env.example
  - apps/core/templates/core/home.html
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/course-list.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - apps/learning/templates/learning/course_form.html
  - apps/learning/migrations/0007_studytask.py
  - apps/learning/templates/learning/course_list.html
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/js/course-list.js
tests:
  - apps/core/test_navigation.py
  - apps/core/test_visual_theme.py
-->

---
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
### Requirement: Dashboard presents a private weekly plan

The dashboard SHALL show a desktop two-column layout: today's to-do list on the left and a Monday-to-Sunday weekly plan on the right. Each week day SHALL show its date, weekday, private items with their category and completion state, or the text 「尚無安排」 when empty, followed by a link to the complete calendar.

#### Scenario: Weekly plan groups only the current user's items

- **GIVEN** the signed-in user and a different user both have items this week
- **WHEN** the signed-in user opens the overview
- **THEN** the plan lists Monday through Sunday and only the signed-in user's items
- **AND** an empty day displays 「尚無安排」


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
### Requirement: Compact Morandi dashboard presentation

The dashboard SHALL render a centered desktop two-column card layout with today's to-do list at approximately 58 percent width and the weekly plan at approximately 42 percent width. It SHALL use the existing muted Morandi category colors, a compact sans-serif heading scale, private action controls, and a mobile single-column fallback without changing task data behavior.

The weekly plan SHALL render seven compact day rows. Empty days SHALL use a visual placeholder rather than the text 「尚無安排」. A day SHALL render at most two task labels and summarize remaining tasks as `+ N`.

#### Scenario: Desktop dashboard remains a two-column card layout

- **GIVEN** an authenticated user opens the overview at desktop width
- **WHEN** the page is rendered
- **THEN** today tasks and the weekly plan are sibling dashboard cards in a 58/42 grid
- **AND** the weekly plan has seven compact rows and a complete-calendar link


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
### Requirement: Reference dashboard layout and completion state

The dashboard SHALL use a centered desktop layout no wider than approximately 1200 pixels, a 58/42 two-card grid with a 24-pixel gap, and SHALL collapse to one column only below 768 pixels. The completed task control SHALL use a green circular surface with a white check. Today task rows SHALL not invent a deadline when no time data exists.

#### Scenario: Completed task remains operable in the reference layout

- **GIVEN** the owner has a completed task for today
- **WHEN** the dashboard is rendered and the completion control is submitted
- **THEN** the completed row has a green checked control and subdued struck-through title
- **AND** the existing owner-only completion request toggles persistent state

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