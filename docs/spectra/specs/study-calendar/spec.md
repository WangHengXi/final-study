# study-calendar Specification

## Purpose

The study calendar gives each authenticated learner a private month view for planning daily study work. It connects a dated task to an optional existing course without exposing one user's plans to another user.

## Requirements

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


<!-- @trace
source: learning-pages-visual-refresh
updated: 2026-11-29
code:
  - staticfiles/final-study/js/course-list.js.gz
  - apps/learning/tests.py
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/core/navbar.js
  - staticfiles/final-study/css/home.css
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - apps/core/views.py
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - apps/accounts/models.py
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - static/final-study/js/course-list.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - uv.lock
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - apps/learning/storage.py
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/core/navbar.f40942726a84.css
  - apps/core/templates/core/profile_edit.html
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/final-study/js/course-list.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - apps/learning/urls.py
  - .env.example
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/core/navbar.js.gz
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - apps/core/context_processors.py
  - staticfiles/core/navbar.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/core/navbar.47270de3b015.css.gz
  - apps/learning/templates/learning/attempt_form.html
  - config/urls.py
  - apps/learning/admin.py
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - apps/core/static/core/navbar.css
  - staticfiles/final-study/css/home.03d85e45020a.css
  - apps/learning/signals.py
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - apps/learning/models.py
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - static/final-study/css/study-calendar.css
  - apps/learning/views.py
  - staticfiles/core/navbar.f40942726a84.css.gz
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - apps/learning/templates/learning/question_detail.html
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - apps/learning/templates/learning/course_detail.html
  - apps/learning/apps.py
  - staticfiles/core/studytrack-theme.css
  - static/final-study/css/course-list.css
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - apps/accounts/tests.py
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - apps/learning/templates/learning/question_form.html
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/core/navbar.47270de3b015.css
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - pyproject.toml
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - apps/learning/forms.py
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - config/settings/base.py
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - apps/core/templates/core/profile.html
  - apps/accounts/forms.py
  - config/settings/dev.py
  - staticfiles/final-study/css/course-list.css
  - staticfiles/core/navbar.css.gz
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/home.397e936b1d05.css
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - apps/learning/templates/learning/course_list.html
  - staticfiles/staticfiles.json
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
tests:
  - apps/core/test_navigation.py
  - apps/core/test_visual_theme.py
  - apps/core/test_profile.py
  - apps/core/test_media_settings.py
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


<!-- @trace
source: sync-calendar-action-text
updated: 2026-11-30
code:
  - staticfiles/core/navbar.css
  - staticfiles/admin/js/admin/RelatedObjectLookups.js
  - static/final-study/css/course-list.css
  - staticfiles/admin/js/core.js
  - staticfiles/core/navbar.f40942726a84.css.gz
  - staticfiles/core/studytrack-theme.css
  - staticfiles/admin/css/responsive_rtl.2429bcdc43db.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - staticfiles/admin/img/icon-deletelink.svg
  - staticfiles/admin/js/nav_sidebar.3b9190d420b1.js.gz
  - staticfiles/admin/js/SelectBox.js.gz
  - staticfiles/core/navbar.js.gz
  - staticfiles/admin/css/base.428a30193bdc.css
  - apps/learning/storage.py
  - staticfiles/admin/css/dark_mode.css.gz
  - staticfiles/admin/css/responsive.ea11f463f024.css.gz
  - staticfiles/admin/css/dark_mode.css
  - staticfiles/admin/js/autocomplete.01591ab27be7.js
  - staticfiles/admin/js/core.7e257fdf56dc.js.gz
  - staticfiles/admin/js/admin/RelatedObjectLookups.ed6240809a40.js
  - staticfiles/admin/js/SelectFilter2.js.gz
  - static/final-study/css/study-calendar.css
  - staticfiles/final-study/css/study-calendar.66e0fd126c3e.css.gz
  - staticfiles/admin/css/responsive.css
  - staticfiles/admin/css/widgets.css
  - staticfiles/admin/js/admin/DateTimeShortcuts.5a6d4ad12024.js
  - templates/account/email/email_confirmation_signup_subject.txt
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - staticfiles/admin/js/SelectBox.7d3ce5a98007.js.gz
  - staticfiles/admin/css/forms.css
  - staticfiles/admin/js/popup_response.96190d343c22.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/admin/js/change_form.js.gz
  - staticfiles/admin/img/icon-deletelink.d730f4e28cce.svg.gz
  - apps/accounts/forms.py
  - staticfiles/final-study/js/study-calendar.js.gz
  - apps/accounts/tests.py
  - staticfiles/admin/js/actions.js.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/admin/js/nav_sidebar.js
  - staticfiles/admin/js/theme.91cf832f559e.js.gz
  - staticfiles/admin/css/changelists.dc127cbae4a6.css.gz
  - staticfiles/admin/js/prepopulate.bd2361dfd64d.js
  - staticfiles/staticfiles.json
  - apps/learning/templates/learning/course_list.html
  - staticfiles/admin/js/core.js.gz
  - staticfiles/admin/js/SelectFilter2.6f887636b8dc.js.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - apps/learning/templates/learning/review.html
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/admin/css/login.css
  - staticfiles/admin/css/dashboard.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/admin/css/nav_sidebar.dd925738f4cc.css
  - staticfiles/admin/css/forms.ed9e8bcc72ea.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/admin/css/base.css.gz
  - staticfiles/admin/js/change_form.js
  - apps/learning/templates/learning/question_form.html
  - staticfiles/admin/js/urlify.ae970a820212.js.gz
  - staticfiles/final-study/css/study-calendar.css
  - apps/accounts/models.py
  - staticfiles/admin/js/popup_response.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/admin/css/nav_sidebar.dd925738f4cc.css.gz
  - staticfiles/admin/js/jquery.init.b7781a0897fc.js
  - staticfiles/admin/css/rtl.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/study-calendar.5c4922a01b4d.css.gz
  - apps/core/views.py
  - staticfiles/admin/css/autocomplete.css
  - staticfiles/admin/js/calendar.js.gz
  - apps/core/templates/core/dashboard.html
  - staticfiles/admin/js/inlines.89b3c627c5dc.js
  - staticfiles/admin/css/forms.css.gz
  - staticfiles/admin/js/SelectBox.7d3ce5a98007.js
  - staticfiles/admin/css/responsive_rtl.css
  - staticfiles/final-study/css/home.70d5095283a4.css
  - apps/learning/forms.py
  - staticfiles/admin/css/unusable_password_field.css.gz
  - staticfiles/admin/js/prepopulate.js
  - staticfiles/final-study/css/study-calendar.5c4922a01b4d.css
  - staticfiles/admin/js/prepopulate_init.js
  - staticfiles/admin/img/icon-deletelink.svg.gz
  - staticfiles/admin/js/jquery.init.js
  - apps/learning/templates/learning/question_detail.html
  - staticfiles/admin/css/login.a3b47c458e5d.css.gz
  - staticfiles/admin/js/nav_sidebar.3b9190d420b1.js
  - staticfiles/admin/js/SelectFilter2.js
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/admin/js/inlines.js
  - staticfiles/final-study/js/study-calendar.10b4bad0ace0.js.gz
  - test_email_text.py
  - templates/account/verification_sent.html
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/final-study/js/course-list.js
  - staticfiles/admin/js/cancel.ecc4c5ca7b32.js
  - apps/accounts/email_backend.py
  - staticfiles/admin/css/base.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/admin/css/responsive_rtl.css.gz
  - staticfiles/admin/js/actions.js
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - apps/core/static/core/navbar.css
  - staticfiles/admin/js/filters.0e360b7a9f80.js
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/admin/js/filters.js.gz
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/admin/css/rtl.css
  - staticfiles/admin/js/nav_sidebar.js.gz
  - staticfiles/admin/css/responsive.ea11f463f024.css
  - staticfiles/admin/css/nav_sidebar.css
  - staticfiles/admin/js/calendar.1ba287b592e8.js.gz
  - templates/account/email/email_confirmation_signup_message.html
  - staticfiles/admin/css/login.a3b47c458e5d.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - config/settings/base.py
  - staticfiles/admin/css/dark_mode.a364bd93cdcc.css.gz
  - apps/learning/signals.py
  - staticfiles/admin/js/inlines.js.gz
  - apps/learning/models.py
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/admin/js/prepopulate.bd2361dfd64d.js.gz
  - staticfiles/final-study/js/study-calendar.5856265eed60.js.gz
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/core/navbar.css.gz
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/admin/js/calendar.1ba287b592e8.js
  - apps/learning/admin.py
  - staticfiles/admin/js/prepopulate_init.6cac7f3105b8.js.gz
  - staticfiles/admin/js/urlify.js.gz
  - apps/core/tests.py
  - staticfiles/admin/css/login.css.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - staticfiles/admin/js/popup_response.96190d343c22.js
  - staticfiles/admin/js/theme.js
  - staticfiles/admin/js/actions.fbd0e65a8a72.js
  - staticfiles/final-study/css/home.397e936b1d05.css
  - static/final-study/js/study-calendar.js
  - staticfiles/final-study/js/study-calendar.10b4bad0ace0.js
  - apps/learning/review.py
  - apps/learning/urls.py
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - staticfiles/admin/js/filters.0e360b7a9f80.js.gz
  - static/final-study/js/course-list.js
  - staticfiles/admin/css/rtl.5958ec60a803.css
  - staticfiles/admin/js/SelectFilter2.6f887636b8dc.js
  - staticfiles/admin/css/responsive.css.gz
  - staticfiles/admin/css/nav_sidebar.css.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - apps/learning/templates/learning/study_calendar.html
  - apps/core/templates/core/profile_edit.html
  - staticfiles/admin/js/cancel.ecc4c5ca7b32.js.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/admin/css/dashboard.e90f2068217b.css
  - staticfiles/admin/js/admin/RelatedObjectLookups.js.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.js
  - staticfiles/admin/js/admin/DateTimeShortcuts.5a6d4ad12024.js.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/admin/js/core.7e257fdf56dc.js
  - staticfiles/admin/css/dashboard.e90f2068217b.css.gz
  - staticfiles/final-study/css/course-list.css
  - config/settings/dev.py
  - config/urls.py
  - staticfiles/admin/css/dashboard.css
  - staticfiles/admin/css/rtl.5958ec60a803.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/core/navbar.js
  - staticfiles/admin/css/unusable_password_field.b433f2a95fba.css.gz
  - staticfiles/admin/js/change_form.9d8ca4f96b75.js
  - staticfiles/admin/js/prepopulate.js.gz
  - staticfiles/admin/js/popup_response.js.gz
  - staticfiles/admin/css/changelists.css.gz
  - templates/account/email/email_confirmation_signup_message.txt
  - staticfiles/admin/js/theme.js.gz
  - staticfiles/final-study/js/course-list.js.gz
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/admin/css/autocomplete.d24f10bdee41.css
  - staticfiles/admin/css/base.428a30193bdc.css.gz
  - staticfiles/admin/js/admin/RelatedObjectLookups.ed6240809a40.js.gz
  - staticfiles/admin/js/calendar.js
  - staticfiles/admin/js/admin/DateTimeShortcuts.js.gz
  - staticfiles/admin/css/widgets.2bfb0f4bb90a.css
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - staticfiles/final-study/css/home.03d85e45020a.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/admin/js/inlines.89b3c627c5dc.js.gz
  - staticfiles/final-study/js/study-calendar.5856265eed60.js
  - test_email_otp.py
  - .env.example
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/admin/js/cancel.js.gz
  - staticfiles/admin/css/responsive_rtl.2429bcdc43db.css.gz
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - staticfiles/admin/js/prepopulate_init.js.gz
  - templates/account/email_confirm.html
  - staticfiles/final-study/css/home.css
  - staticfiles/admin/js/autocomplete.01591ab27be7.js.gz
  - staticfiles/admin/css/changelists.css
  - staticfiles/final-study/css/study-calendar.66e0fd126c3e.css
  - staticfiles/admin/css/forms.ed9e8bcc72ea.css.gz
  - staticfiles/admin/js/change_form.9d8ca4f96b75.js.gz
  - staticfiles/admin/js/jquery.init.js.gz
  - staticfiles/admin/css/autocomplete.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/core/navbar.f40942726a84.css
  - apps/learning/templates/learning/course_detail.html
  - staticfiles/admin/js/urlify.js
  - staticfiles/admin/js/prepopulate_init.6cac7f3105b8.js
  - staticfiles/admin/js/theme.91cf832f559e.js
  - staticfiles/admin/js/autocomplete.js
  - staticfiles/admin/js/cancel.js
  - apps/learning/views.py
  - apps/learning/templates/learning/attempt_form.html
  - staticfiles/admin/css/widgets.2bfb0f4bb90a.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/admin/css/changelists.dc127cbae4a6.css
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/admin/js/filters.js
  - staticfiles/admin/img/icon-deletelink.d730f4e28cce.svg
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - apps/learning/templates/learning/course_delete_confirm.html
  - staticfiles/admin/css/unusable_password_field.b433f2a95fba.css
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/admin/js/autocomplete.js.gz
  - staticfiles/admin/css/dark_mode.a364bd93cdcc.css
  - staticfiles/admin/js/actions.fbd0e65a8a72.js.gz
  - apps/core/context_processors.py
  - staticfiles/admin/js/jquery.init.b7781a0897fc.js.gz
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - apps/learning/apps.py
  - staticfiles/final-study/js/study-calendar.js
  - staticfiles/admin/css/widgets.css.gz
  - staticfiles/admin/css/unusable_password_field.css
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - staticfiles/admin/js/SelectBox.js
  - apps/core/templates/core/profile.html
  - apps/learning/tests.py
  - staticfiles/admin/css/autocomplete.d24f10bdee41.css.gz
  - uv.lock
  - pyproject.toml
  - staticfiles/admin/js/urlify.ae970a820212.js
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
tests:
  - apps/core/test_navigation.py
  - apps/core/test_visual_theme.py
  - apps/core/test_static_assets.py
  - apps/accounts/test_email_delivery.py
  - apps/core/test_media_settings.py
  - apps/core/test_profile.py
  - tests/study_calendar_controller.test.js
-->

---
### Requirement: Categorized planner task presentation

The system SHALL assign every StudyTask one fixed category: general, study, exam, assignment, or life. Calendar task entries SHALL render the fixed English abbreviations GEN, STD, EXM, WRK, and LIF for those categories respectively, while retaining the corresponding Chinese category name in an accessible name or tooltip. Each calendar task SHALL keep its completion and deletion controls visible and keyboard accessible when its title or linked course name is long; only the title presentation SHALL be truncated. A completed entry SHALL retain its category identity while rendering in a visually subdued completed state.

#### Scenario: Calendar uses compact, accessible category and action presentation

- **GIVEN** an authenticated user owns tasks categorized as general, study, exam, assignment, and life in one displayed month, including a task with a long title
- **WHEN** the user opens the calendar
- **THEN** the entries render GEN, STD, EXM, WRK, and LIF respectively
- **AND THEN** every category abbreviation exposes its Chinese category name through an accessible name or tooltip
- **AND THEN** the long-title task retains visible, keyboard-accessible completion and deletion controls
- **AND THEN** a completed task remains visually distinguishable from an incomplete task of the same category.


<!-- @trace
source: safe-delete-course-and-calendar-actions
updated: 2026-11-30
code:
  - staticfiles/admin/css/nav_sidebar.dd925738f4cc.css.gz
  - apps/learning/forms.py
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - staticfiles/admin/js/actions.js
  - staticfiles/core/navbar.js.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - static/final-study/js/study-calendar.js
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/admin/css/widgets.css.gz
  - staticfiles/final-study/css/course-list.css.gz
  - test_email_otp.py
  - staticfiles/admin/js/inlines.89b3c627c5dc.js.gz
  - apps/core/templates/core/profile.html
  - templates/account/email/email_confirmation_signup_message.html
  - staticfiles/admin/css/autocomplete.d24f10bdee41.css
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/admin/js/nav_sidebar.js
  - apps/learning/templates/learning/question_form.html
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/admin/css/base.428a30193bdc.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - staticfiles/admin/js/actions.fbd0e65a8a72.js.gz
  - staticfiles/admin/js/calendar.1ba287b592e8.js.gz
  - apps/accounts/email_backend.py
  - staticfiles/final-study/js/study-calendar.js
  - apps/core/templates/core/profile_edit.html
  - staticfiles/admin/js/nav_sidebar.js.gz
  - staticfiles/admin/js/admin/RelatedObjectLookups.ed6240809a40.js
  - staticfiles/admin/js/admin/RelatedObjectLookups.js.gz
  - staticfiles/admin/css/unusable_password_field.css
  - staticfiles/final-study/css/study-calendar.66e0fd126c3e.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - apps/learning/admin.py
  - staticfiles/admin/js/calendar.js
  - staticfiles/admin/js/prepopulate_init.js.gz
  - staticfiles/core/studytrack-theme.css
  - staticfiles/core/navbar.f40942726a84.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/admin/css/autocomplete.d24f10bdee41.css.gz
  - staticfiles/final-study/css/home.css
  - staticfiles/admin/css/rtl.css
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - staticfiles/core/navbar.f40942726a84.css.gz
  - staticfiles/admin/css/login.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - apps/learning/signals.py
  - staticfiles/admin/js/SelectFilter2.js
  - staticfiles/admin/css/dark_mode.a364bd93cdcc.css
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/admin/css/widgets.2bfb0f4bb90a.css.gz
  - staticfiles/admin/css/dark_mode.a364bd93cdcc.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/admin/css/changelists.css
  - staticfiles/admin/js/calendar.js.gz
  - staticfiles/admin/css/unusable_password_field.css.gz
  - staticfiles/admin/js/SelectFilter2.js.gz
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/admin/js/admin/RelatedObjectLookups.js
  - staticfiles/admin/img/icon-deletelink.d730f4e28cce.svg
  - apps/learning/urls.py
  - staticfiles/admin/css/forms.css.gz
  - staticfiles/admin/img/icon-deletelink.d730f4e28cce.svg.gz
  - staticfiles/admin/js/calendar.1ba287b592e8.js
  - staticfiles/admin/js/actions.js.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/admin/css/responsive_rtl.css
  - staticfiles/admin/js/theme.js
  - staticfiles/final-study/css/study-calendar.66e0fd126c3e.css
  - apps/learning/storage.py
  - staticfiles/admin/js/filters.js.gz
  - staticfiles/admin/css/autocomplete.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/admin/js/admin/DateTimeShortcuts.js.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/admin/js/cancel.ecc4c5ca7b32.js.gz
  - staticfiles/admin/js/jquery.init.js
  - apps/learning/views.py
  - staticfiles/admin/css/nav_sidebar.css
  - staticfiles/final-study/css/course-list.css
  - static/final-study/js/course-list.js
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/admin/css/responsive_rtl.css.gz
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.5a6d4ad12024.js
  - staticfiles/admin/js/SelectBox.js
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - templates/account/verification_sent.html
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/admin/css/widgets.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/admin/css/base.css.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/admin/css/base.428a30193bdc.css.gz
  - staticfiles/admin/js/core.7e257fdf56dc.js.gz
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - staticfiles/admin/css/login.a3b47c458e5d.css.gz
  - staticfiles/admin/css/rtl.5958ec60a803.css.gz
  - staticfiles/admin/js/cancel.js
  - staticfiles/admin/css/responsive.ea11f463f024.css.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - staticfiles/admin/js/prepopulate_init.6cac7f3105b8.js
  - staticfiles/admin/css/base.css
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/admin/css/changelists.dc127cbae4a6.css
  - staticfiles/admin/js/change_form.9d8ca4f96b75.js.gz
  - staticfiles/admin/js/core.js.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/admin/js/popup_response.96190d343c22.js
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/admin/css/rtl.css.gz
  - staticfiles/admin/js/autocomplete.js.gz
  - staticfiles/admin/js/theme.91cf832f559e.js.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - templates/account/email/email_confirmation_signup_subject.txt
  - templates/account/email_confirm.html
  - test_email_text.py
  - staticfiles/admin/js/inlines.js.gz
  - staticfiles/admin/js/change_form.js
  - staticfiles/admin/css/unusable_password_field.b433f2a95fba.css.gz
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - static/final-study/css/course-list.css
  - staticfiles/admin/css/changelists.css.gz
  - staticfiles/admin/js/jquery.init.b7781a0897fc.js
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/admin/img/icon-deletelink.svg
  - staticfiles/admin/js/prepopulate.bd2361dfd64d.js.gz
  - staticfiles/admin/css/nav_sidebar.dd925738f4cc.css
  - apps/accounts/models.py
  - staticfiles/admin/js/nav_sidebar.3b9190d420b1.js.gz
  - staticfiles/admin/js/popup_response.js.gz
  - staticfiles/admin/css/dashboard.css.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.5a6d4ad12024.js.gz
  - staticfiles/admin/js/autocomplete.01591ab27be7.js
  - staticfiles/admin/js/SelectFilter2.6f887636b8dc.js
  - staticfiles/staticfiles.json
  - apps/core/views.py
  - staticfiles/admin/css/dashboard.css
  - staticfiles/admin/css/dashboard.e90f2068217b.css.gz
  - staticfiles/final-study/css/home.03d85e45020a.css
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/admin/js/theme.js.gz
  - staticfiles/admin/css/responsive.ea11f463f024.css
  - staticfiles/admin/js/SelectFilter2.6f887636b8dc.js.gz
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/core/navbar.css.gz
  - apps/learning/templates/learning/course_delete_confirm.html
  - staticfiles/admin/css/autocomplete.css
  - staticfiles/admin/css/responsive_rtl.2429bcdc43db.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/admin/js/actions.fbd0e65a8a72.js
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/admin/js/core.js
  - staticfiles/admin/js/urlify.js
  - config/urls.py
  - apps/core/templates/core/dashboard.html
  - apps/learning/templates/learning/review.html
  - apps/core/tests.py
  - apps/learning/apps.py
  - staticfiles/admin/js/autocomplete.js
  - staticfiles/admin/js/SelectBox.7d3ce5a98007.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/admin/css/responsive_rtl.2429bcdc43db.css
  - staticfiles/admin/img/icon-deletelink.svg.gz
  - staticfiles/admin/css/changelists.dc127cbae4a6.css.gz
  - staticfiles/admin/js/jquery.init.js.gz
  - staticfiles/admin/js/change_form.js.gz
  - staticfiles/admin/css/responsive.css.gz
  - staticfiles/final-study/js/study-calendar.10b4bad0ace0.js.gz
  - uv.lock
  - staticfiles/admin/js/admin/RelatedObjectLookups.ed6240809a40.js.gz
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - staticfiles/admin/css/forms.ed9e8bcc72ea.css
  - staticfiles/admin/css/unusable_password_field.b433f2a95fba.css
  - staticfiles/admin/js/prepopulate.bd2361dfd64d.js
  - apps/accounts/forms.py
  - apps/learning/models.py
  - apps/learning/templates/learning/attempt_form.html
  - staticfiles/admin/js/popup_response.js
  - staticfiles/admin/js/prepopulate_init.js
  - staticfiles/admin/js/popup_response.96190d343c22.js.gz
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/admin/js/inlines.js
  - staticfiles/admin/js/prepopulate_init.6cac7f3105b8.js.gz
  - staticfiles/admin/js/autocomplete.01591ab27be7.js.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/admin/css/widgets.2bfb0f4bb90a.css
  - apps/accounts/tests.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/admin/js/SelectBox.js.gz
  - apps/core/static/core/navbar.css
  - templates/account/email/email_confirmation_signup_message.txt
  - staticfiles/core/navbar.js
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/admin/js/filters.js
  - static/final-study/css/study-calendar.css
  - staticfiles/core/navbar.476a11706574.js.gz
  - apps/learning/templates/learning/course_list.html
  - staticfiles/admin/css/dark_mode.css
  - staticfiles/final-study/css/home.397e936b1d05.css
  - staticfiles/admin/js/nav_sidebar.3b9190d420b1.js
  - staticfiles/admin/js/core.7e257fdf56dc.js
  - staticfiles/admin/css/rtl.5958ec60a803.css
  - staticfiles/admin/js/urlify.ae970a820212.js.gz
  - apps/core/context_processors.py
  - staticfiles/admin/css/dashboard.e90f2068217b.css
  - staticfiles/admin/css/forms.ed9e8bcc72ea.css.gz
  - staticfiles/admin/js/urlify.ae970a820212.js
  - staticfiles/admin/css/forms.css
  - config/settings/dev.py
  - staticfiles/admin/js/inlines.89b3c627c5dc.js
  - apps/learning/tests.py
  - .env.example
  - apps/learning/templates/learning/question_detail.html
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/admin/js/prepopulate.js
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/admin/js/filters.0e360b7a9f80.js.gz
  - staticfiles/admin/js/cancel.ecc4c5ca7b32.js
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/js/study-calendar.10b4bad0ace0.js
  - staticfiles/admin/css/login.css.gz
  - staticfiles/admin/js/theme.91cf832f559e.js
  - staticfiles/final-study/js/study-calendar.js.gz
  - staticfiles/admin/css/nav_sidebar.css.gz
  - staticfiles/admin/css/dark_mode.css.gz
  - staticfiles/admin/js/cancel.js.gz
  - apps/learning/templates/learning/course_detail.html
  - staticfiles/admin/js/SelectBox.7d3ce5a98007.js.gz
  - staticfiles/admin/js/urlify.js.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.js
  - staticfiles/final-study/js/course-list.js
  - staticfiles/admin/css/login.a3b47c458e5d.css
  - staticfiles/admin/js/jquery.init.b7781a0897fc.js.gz
  - staticfiles/admin/js/change_form.9d8ca4f96b75.js
  - staticfiles/admin/js/prepopulate.js.gz
  - apps/learning/review.py
  - staticfiles/admin/js/filters.0e360b7a9f80.js
  - pyproject.toml
  - config/settings/base.py
  - staticfiles/admin/css/responsive.css
tests:
  - apps/accounts/test_email_delivery.py
  - apps/core/test_media_settings.py
  - apps/core/test_profile.py
  - apps/core/test_navigation.py
  - apps/core/test_static_assets.py
  - apps/core/test_visual_theme.py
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