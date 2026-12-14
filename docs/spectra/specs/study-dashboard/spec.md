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

---
### Requirement: Dashboard keeps the daily review section adjacent to daily tasks

On desktop layouts, the study dashboard SHALL render the daily tasks section and the daily review section as vertically consecutive sections in the same left column. The weekly plan SHALL occupy the separate right column. The daily review section SHALL follow the rendered height of the daily tasks section and SHALL NOT be positioned by the weekly plan's height. On narrow layouts, the dashboard SHALL render the sections in this reading order: daily tasks, daily review, weekly plan.

#### Scenario: Empty daily tasks keep daily review near the top

- **GIVEN** an authenticated user has no current-date StudyTask records
- **WHEN** the user opens the study dashboard on a desktop layout
- **THEN** the daily review section renders directly after the daily tasks empty state in the left column
- **AND THEN** the weekly plan remains in the right column without creating vertical space before the daily review section.

#### Scenario: Additional daily tasks move daily review naturally

- **GIVEN** an authenticated user has multiple current-date StudyTask records
- **WHEN** the user opens the study dashboard on a desktop layout
- **THEN** the daily review section renders after all daily task entries in the left column
- **AND THEN** its vertical position changes only with the rendered daily tasks content.

#### Scenario: Narrow layout preserves priority reading order

- **WHEN** an authenticated user opens the study dashboard on a narrow layout
- **THEN** the daily tasks section appears before the daily review section
- **AND THEN** the daily review section appears before the weekly plan.

<!-- @trace
source: improve-dashboard-review-visibility
updated: 2026-12-13
code:
  - locale/en/LC_MESSAGES/django.po
  - staticfiles/admin/js/prepopulate.js.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/admin/css/base.css.gz
  - staticfiles/admin/css/login.css.gz
  - apps/learning/urls.py
  - apps/social/apps.py
  - staticfiles/admin/js/popup_response.96190d343c22.js
  - staticfiles/final-study/css/course-list.css
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/final-study/css/study-calendar.5c4922a01b4d.css
  - static/final-study/js/study-timer.js
  - default_3.sqlite3
  - staticfiles/final-study/js/study-timer.1abd78335062.js.gz
  - staticfiles/admin/js/core.js
  - staticfiles/admin/css/changelists.css.gz
  - staticfiles/admin/js/actions.js.gz
  - staticfiles/admin/css/rtl.5958ec60a803.css.gz
  - staticfiles/admin/js/admin/RelatedObjectLookups.ed6240809a40.js.gz
  - apps/social/views.py
  - staticfiles/admin/js/popup_response.96190d343c22.js.gz
  - apps/learning/templates/learning/course_list.html
  - apps/learning/tests.py
  - apps/social/__init__.py
  - apps/social/migrations/__init__.py
  - staticfiles/admin/js/prepopulate.js
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/core/studytrack-theme.css
  - staticfiles/final-study/css/review-analytics.ddfacf9dd5a9.css.gz
  - staticfiles/final-study/css/study-calendar.5c4922a01b4d.css.gz
  - staticfiles/final-study/js/study-timer.js
  - staticfiles/social/study_buddies.33d981008047.css.gz
  - staticfiles/admin/img/icon-deletelink.d730f4e28cce.svg.gz
  - templates/account/signup.html
  - apps/learning/apps.py
  - README.md
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/admin/css/base.css
  - staticfiles/core/navbar.css.gz
  - default_4.sqlite3
  - staticfiles/admin/css/unusable_password_field.css
  - staticfiles/admin/css/responsive_rtl.css
  - staticfiles/admin/css/unusable_password_field.b433f2a95fba.css
  - staticfiles/admin/css/dashboard.e90f2068217b.css
  - apps/learning/review.py
  - apps/core/context_processors.py
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/admin/css/base.428a30193bdc.css
  - staticfiles/admin/css/dashboard.css.gz
  - staticfiles/admin/css/dashboard.e90f2068217b.css.gz
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - static/final-study/css/study-calendar.css
  - staticfiles/admin/css/widgets.css.gz
  - apps/accounts/forms.py
  - staticfiles/admin/js/change_form.js
  - staticfiles/final-study/js/study-calendar.10b4bad0ace0.js.gz
  - staticfiles/admin/css/responsive_rtl.2429bcdc43db.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/admin/js/urlify.ae970a820212.js.gz
  - staticfiles/admin/js/inlines.js.gz
  - staticfiles/admin/js/prepopulate.bd2361dfd64d.js
  - apps/core/templates/core/settings.html
  - scripts/import_sqlite_to_postgres.sh
  - apps/core/templates/core/profile.html
  - staticfiles/admin/css/changelists.dc127cbae4a6.css.gz
  - staticfiles/core/navbar.f40942726a84.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - apps/social/static/social/study_buddies.css
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/admin/js/popup_response.js
  - staticfiles/admin/js/autocomplete.01591ab27be7.js
  - staticfiles/admin/js/SelectBox.js.gz
  - apps/learning/forms.py
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - staticfiles/admin/css/forms.ed9e8bcc72ea.css.gz
  - staticfiles/admin/js/inlines.89b3c627c5dc.js
  - staticfiles/admin/js/theme.91cf832f559e.js.gz
  - apps/social/tests.py
  - config/urls.py
  - config/settings/base.py
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - staticfiles/final-study/js/study-calendar.5856265eed60.js.gz
  - staticfiles/final-study/css/home.css
  - staticfiles/admin/css/forms.ed9e8bcc72ea.css
  - staticfiles/admin/css/dark_mode.css.gz
  - apps/learning/templates/learning/attempt_form.html
  - staticfiles/admin/js/calendar.1ba287b592e8.js
  - staticfiles/admin/js/theme.91cf832f559e.js
  - apps/social/migrations/0002_studybuddyactivity.py
  - staticfiles/admin/css/rtl.5958ec60a803.css
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - apps/core/static/core/navbar.css
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/admin/css/forms.css
  - .dockerignore
  - staticfiles/admin/js/popup_response.js.gz
  - staticfiles/core/navbar.js
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - apps/core/templates/core/includes/navbar.html
  - templates/account/verification_sent.html
  - .env.example
  - apps/learning/storage.py
  - staticfiles/admin/css/autocomplete.d24f10bdee41.css
  - staticfiles/admin/img/icon-deletelink.svg.gz
  - staticfiles/admin/js/prepopulate_init.6cac7f3105b8.js.gz
  - staticfiles/final-study/css/study-calendar.66e0fd126c3e.css.gz
  - staticfiles/admin/js/theme.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - staticfiles/admin/js/actions.fbd0e65a8a72.js
  - staticfiles/final-study/css/home.397e936b1d05.css
  - staticfiles/admin/js/filters.js
  - templates/socialaccount/signup.html
  - apps/accounts/migrations/0004_userprofile_language.py
  - staticfiles/admin/css/nav_sidebar.dd925738f4cc.css
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - staticfiles/core/navbar.cdbbe00aa65e.css
  - templates/account/email/email_confirmation_signup_subject.txt
  - templates/account/email_confirm.html
  - staticfiles/staticfiles.json
  - staticfiles/admin/js/SelectBox.7d3ce5a98007.js
  - staticfiles/admin/css/login.a3b47c458e5d.css.gz
  - staticfiles/admin/css/responsive.ea11f463f024.css.gz
  - staticfiles/core/navbar.css
  - staticfiles/admin/css/nav_sidebar.dd925738f4cc.css.gz
  - staticfiles/admin/js/prepopulate_init.6cac7f3105b8.js
  - staticfiles/admin/js/urlify.ae970a820212.js
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/admin/js/jquery.init.b7781a0897fc.js
  - apps/learning/admin.py
  - staticfiles/admin/css/unusable_password_field.b433f2a95fba.css.gz
  - staticfiles/admin/js/actions.js
  - staticfiles/admin/js/autocomplete.01591ab27be7.js.gz
  - staticfiles/admin/js/cancel.js.gz
  - staticfiles/admin/js/jquery.init.js.gz
  - staticfiles/final-study/css/study-timer.cd709a0f1ce7.css.gz
  - staticfiles/final-study/js/study-calendar.js.gz
  - staticfiles/social/study_buddies.33d981008047.css
  - staticfiles/admin/js/filters.js.gz
  - compose.presentation.yml
  - staticfiles/admin/css/changelists.css
  - staticfiles/admin/js/admin/RelatedObjectLookups.js.gz
  - staticfiles/admin/js/filters.0e360b7a9f80.js.gz
  - staticfiles/admin/js/change_form.9d8ca4f96b75.js
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/admin/css/responsive.css.gz
  - apps/core/templates/core/base.html
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - staticfiles/core/navbar.54449e5502a8.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/admin/js/jquery.init.b7781a0897fc.js.gz
  - staticfiles/admin/js/core.7e257fdf56dc.js
  - staticfiles/admin/css/dark_mode.css
  - staticfiles/admin/css/login.css
  - apps/accounts/models.py
  - static/final-study/css/study-timer.css
  - staticfiles/admin/css/widgets.2bfb0f4bb90a.css
  - staticfiles/admin/css/responsive.ea11f463f024.css
  - staticfiles/final-study/js/study-calendar.js
  - apps/learning/analytics.py
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - apps/learning/templates/learning/study_time_review.html
  - staticfiles/admin/js/theme.js.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.js.gz
  - apps/core/views.py
  - docker-compose.yml
  - static/final-study/js/course-list.js
  - staticfiles/admin/js/cancel.ecc4c5ca7b32.js.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/js/study-timer.js.gz
  - staticfiles/admin/js/nav_sidebar.3b9190d420b1.js.gz
  - pyproject.toml
  - staticfiles/admin/js/autocomplete.js
  - staticfiles/admin/js/cancel.ecc4c5ca7b32.js
  - staticfiles/admin/js/nav_sidebar.js.gz
  - staticfiles/admin/js/prepopulate_init.js
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - apps/learning/models.py
  - staticfiles/admin/css/widgets.css
  - default_1.sqlite3
  - apps/learning/templates/learning/review_analytics.html
  - staticfiles/admin/css/dashboard.css
  - staticfiles/admin/css/nav_sidebar.css.gz
  - staticfiles/admin/css/responsive.css
  - staticfiles/admin/css/rtl.css
  - apps/accounts/email_backend.py
  - staticfiles/admin/js/SelectBox.7d3ce5a98007.js.gz
  - staticfiles/admin/js/SelectBox.js
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/core/navbar.cdbbe00aa65e.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/social/study_buddies.css
  - apps/learning/templates/learning/course_detail.html
  - staticfiles/admin/css/nav_sidebar.css
  - staticfiles/admin/css/base.428a30193bdc.css.gz
  - staticfiles/admin/js/urlify.js.gz
  - staticfiles/core/navbar.f40942726a84.css.gz
  - templates/account/email/email_confirmation_signup_message.html
  - apps/learning/templates/learning/question_detail.html
  - Dockerfile
  - staticfiles/admin/css/login.a3b47c458e5d.css
  - staticfiles/admin/js/SelectFilter2.6f887636b8dc.js
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/final-study/css/review-analytics.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/study-timer.css.gz
  - test_email_text.py
  - apps/learning/templates/learning/study_timer.html
  - staticfiles/admin/js/inlines.js
  - staticfiles/final-study/css/review-analytics.ddfacf9dd5a9.css
  - staticfiles/final-study/js/study-calendar.10b4bad0ace0.js
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/admin/css/dark_mode.a364bd93cdcc.css
  - apps/learning/templates/learning/question_form.html
  - staticfiles/core/navbar.54449e5502a8.css.gz
  - staticfiles/final-study/js/study-calendar.5856265eed60.js
  - templates/account/login.html
  - staticfiles/admin/css/autocomplete.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/admin/js/change_form.9d8ca4f96b75.js.gz
  - staticfiles/admin/css/changelists.dc127cbae4a6.css
  - staticfiles/core/navbar.js.gz
  - staticfiles/admin/css/autocomplete.css
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/social/study_buddies.css.gz
  - staticfiles/admin/css/responsive_rtl.css.gz
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/admin/img/icon-deletelink.d730f4e28cce.svg
  - staticfiles/admin/js/autocomplete.js.gz
  - apps/social/templates/social/study_buddies.html
  - staticfiles/admin/css/unusable_password_field.css.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.5a6d4ad12024.js.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/admin/js/change_form.js.gz
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/final-study/css/study-timer.cd709a0f1ce7.css
  - apps/social/templates/social/buddy_activity.html
  - staticfiles/admin/js/SelectFilter2.js.gz
  - staticfiles/admin/js/calendar.1ba287b592e8.js.gz
  - apps/core/urls.py
  - staticfiles/final-study/js/course-list.js
  - apps/social/migrations/0003_studybuddyvisit.py
  - apps/learning/migrations/0010_activestudytimer_studyrecord.py
  - locale/en/LC_MESSAGES/django.mo
  - scripts/ensure_presentation_env.sh
  - staticfiles/admin/js/urlify.js
  - static/final-study/css/course-list.css
  - apps/social/models.py
  - staticfiles/admin/css/autocomplete.d24f10bdee41.css.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.5a6d4ad12024.js
  - staticfiles/admin/js/core.js.gz
  - static/final-study/js/study-calendar.js
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/admin/css/responsive_rtl.2429bcdc43db.css
  - staticfiles/final-study/css/review-analytics.css.gz
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/final-study/js/study-timer.1abd78335062.js
  - uv.lock
  - staticfiles/admin/js/nav_sidebar.js
  - apps/core/templates/core/profile_edit.html
  - apps/learning/signals.py
  - staticfiles/admin/js/SelectFilter2.js
  - apps/social/migrations/0001_initial.py
  - staticfiles/admin/css/forms.css.gz
  - apps/core/templates/core/dashboard.html
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/admin/js/actions.fbd0e65a8a72.js.gz
  - staticfiles/final-study/css/study-timer.css
  - staticfiles/admin/js/nav_sidebar.3b9190d420b1.js
  - staticfiles/admin/js/admin/RelatedObjectLookups.ed6240809a40.js
  - staticfiles/final-study/css/study-calendar.66e0fd126c3e.css
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - apps/learning/templates/learning/review.html
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - templates/account/email/email_confirmation_signup_message.txt
  - staticfiles/admin/js/SelectFilter2.6f887636b8dc.js.gz
  - test_email_otp.py
  - staticfiles/admin/js/prepopulate_init.js.gz
  - staticfiles/final-study/css/home.bf4ec9063719.css
  - apps/accounts/tests.py
  - staticfiles/admin/js/admin/DateTimeShortcuts.js
  - staticfiles/admin/js/filters.0e360b7a9f80.js
  - staticfiles/admin/js/core.7e257fdf56dc.js.gz
  - apps/core/middleware.py
  - static/final-study/css/review-analytics.css
  - config/settings/dev.py
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/admin/css/widgets.2bfb0f4bb90a.css.gz
  - apps/learning/templates/learning/course_delete_confirm.html
  - apps/core/tests.py
  - staticfiles/admin/js/calendar.js.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - apps/social/services.py
  - apps/learning/views.py
  - staticfiles/admin/img/icon-deletelink.svg
  - staticfiles/admin/js/calendar.js
  - docs/presentation-compose.md
  - staticfiles/admin/js/jquery.init.js
  - staticfiles/admin/js/prepopulate.bd2361dfd64d.js.gz
  - config/settings/prod.py
  - static/final-study/css/home.css
  - staticfiles/admin/js/admin/RelatedObjectLookups.js
  - apps/social/urls.py
  - staticfiles/admin/css/rtl.css.gz
  - staticfiles/admin/js/cancel.js
  - staticfiles/admin/js/inlines.89b3c627c5dc.js.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - apps/accounts/social_forms.py
  - staticfiles/admin/css/dark_mode.a364bd93cdcc.css.gz
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/home.03d85e45020a.css
  - staticfiles/final-study/css/home.bf4ec9063719.css.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - default_2.sqlite3
tests:
  - apps/core/test_visual_theme.py
  - apps/core/test_static_assets.py
  - apps/social/test_views.py
  - apps/accounts/test_email_delivery.py
  - apps/core/test_profile.py
  - apps/core/test_media_settings.py
  - tests/study_calendar_controller.test.js
  - apps/core/test_navigation.py
-->