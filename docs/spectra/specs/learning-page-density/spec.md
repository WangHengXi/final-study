# learning-page-density Specification

## Purpose

Learning page density presents a course overview and calendar controls without burying the learner's current work below decorative empty space. It preserves the existing personal workflows while making practical next actions and truthful course status easier to scan on any screen size.

## Requirements

### Requirement: Responsive course workspace hierarchy

The system SHALL render `/learning/courses/` with a compact course header containing StudyTrack identification, the user-facing title "我的課程", a concise description, the loaded course count, and a direct create-course action. The search control SHALL remain available as a compact toolbar that retains the existing course-name query behavior. The course results SHALL render as responsive cards with one column on narrow screens, two columns on standard desktop widths, and up to three columns on wide screens.

Each course card SHALL provide the existing name, code, owner name, and detail action plus truthful chapter count, question count, learning-setting state, redo count, and latest redo state when present. A card without question or redo activity SHALL display an explicit empty preparation state. The interface SHALL NOT represent an unsupported completion percentage or invented recent activity.

#### Scenario: Learner scans owned course cards

- **GIVEN** an authenticated user has courses with and without questions and redo attempts
- **WHEN** the user opens the course list
- **THEN** every visible card provides its existing identification and detail action
- **AND THEN** it displays the truthful available metadata or an explicit empty preparation state.

#### Scenario: Course search and navigation remain available

- **WHEN** an authenticated user searches by course name, moves to another result page, or opens the create-course action
- **THEN** the existing query, pagination, detail, and create-course routes continue to perform their current actions.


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
### Requirement: Responsive interaction and theme continuity

The course workspace and calendar toolbar SHALL use existing shared theme roles for general surfaces, borders, text, focus, and interactive feedback. The calendar's fixed semantic category colors and completed-task treatment SHALL remain unchanged. Interactive controls SHALL expose a visible keyboard focus state and SHALL not depend on hover alone. Narrow-screen layouts SHALL wrap or stack controls without horizontal overflow, and reduced-motion preference SHALL suppress nonessential movement.

#### Scenario: Learner uses a narrow screen and keyboard

- **WHEN** an authenticated user views the course list or calendar at a narrow viewport or reaches an interactive element by keyboard
- **THEN** text and controls remain reachable without horizontal page overflow
- **AND THEN** the focused control is visibly identifiable without relying on motion.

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