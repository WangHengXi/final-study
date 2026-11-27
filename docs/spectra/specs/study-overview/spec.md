# study-overview Specification

## Purpose

The study overview provides an authenticated personal entry point without replacing the public product homepage. It summarizes current study work and gives users a stable hub for their planning tools.

## Requirements

### Requirement: Authenticated study overview route

The system SHALL provide an authenticated study overview at `/overview/`. Successful login without a requested return URL SHALL redirect to this route. The overview SHALL show only the requesting user's current-day StudyTask records and SHALL provide an explicit empty state when none exist. The overview SHALL preserve its existing today-arrangement and weekly-plan functions and layout, and SHALL NOT embed or replace them with personal profile content; personal profile content belongs only to `/profile/`.

#### Scenario: Signed-in user opens the overview

- **GIVEN** an authenticated user owns a StudyTask scheduled for the current date
- **WHEN** the user requests `/overview/`
- **THEN** the response displays that task in the existing today-arrangement area
- **AND THEN** it displays the existing weekly-plan area and excludes tasks owned by other users
- **AND THEN** it does not render the self-profile content as part of the overview.

#### Scenario: User has no tasks today

- **GIVEN** an authenticated user owns no StudyTask scheduled for the current date
- **WHEN** the user requests `/overview/`
- **THEN** the response displays a no-tasks-today state and retains the existing weekly-plan layout.

#### Scenario: Successful sign-in uses the overview destination

- **WHEN** a user successfully signs in without a requested return URL
- **THEN** the response redirects to `/overview/`
- **AND** it does not redirect to `/profile/` or `/settings/`.

<!-- @trace
source: account-profile-settings
updated: 2026-11-27
code:
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - config/settings/dev.py
  - staticfiles/facebook/js/fbconnect.js.gz
  - apps/core/static/core/navbar.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/accounts/models.py
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - apps/core/tests.py
  - apps/core/context_processors.py
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - apps/accounts/tests.py
  - apps/accounts/migrations/0002_userprofile_bio_userprofile_theme.py
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/study-calendar.css
  - apps/core/urls.py
  - staticfiles/core/navbar.css.gz
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/facebook/js/fbconnect.js
  - apps/core/static/core/studytrack-theme.css
  - .env.example
  - apps/core/templates/core/settings.html
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/final-study/css/home.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/final-study/js/course-list.js
  - staticfiles/final-study/css/course-list.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - apps/core/templates/core/profile_edit.html
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - config/settings/base.py
  - staticfiles/staticfiles.json
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - apps/accounts/admin.py
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - apps/core/views.py
  - apps/accounts/forms.py
  - staticfiles/final-study/css/home.03d85e45020a.css
  - staticfiles/core/studytrack-theme.css
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - apps/core/templates/core/base.html
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/core/navbar.css
  - apps/core/templates/core/profile.html
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - static/final-study/css/home.css
  - staticfiles/final-study/js/course-list.js.gz
tests:
  - apps/core/test_profile.py
  - apps/core/test_navigation.py
  - apps/core/test_visual_theme.py
-->