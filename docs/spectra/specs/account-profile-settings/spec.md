# account-profile-settings Specification

## Purpose

Account profile settings provide authenticated StudyTrack users with a private profile, editable personal presentation, and a persistent interface theme. They keep all learning records private while separating account management from study planning.

## Requirements

### Requirement: Private self profile

The system SHALL provide an authenticated self-profile route at `/profile/` that renders only the requesting user's profile. The page SHALL render a circular text avatar derived from the first character of `display_name`, or `username` when `display_name` is empty; the resolved display name, `username`, and a non-empty `bio`; an edit-profile link; and this privacy notice: `你的課程、錯題、行事曆與待辦事項皆為私人，其他使用者無法查看。` The page SHALL NOT render courses, chapters, questions, calendar data, tasks, today plans, weekly plans, progress, or learning statistics.

#### Scenario: A user views their self profile

- **GIVEN** an authenticated user has display name `小林`, username `lin`, and bio `準備研究所考試`
- **WHEN** the user requests `/profile/`
- **THEN** the response renders `小` as the text avatar, `小林`, `lin`, the bio, the privacy notice, and a link to `/profile/edit/`
- **AND** the response does not render the user's study records or learning statistics.

#### Scenario: A user without a display name or bio views their self profile

- **GIVEN** an authenticated user has username `lin` with an empty display name and empty bio
- **WHEN** the user requests `/profile/`
- **THEN** the response renders `l` as the text avatar and `lin` as the resolved display name
- **AND** the response omits the bio content area rather than rendering an empty bio block.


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

---
### Requirement: Private profile editing

The system SHALL provide an authenticated route at `/profile/edit/` where the requesting user can update only `display_name` and optional `bio`. The system SHALL reject a `bio` longer than 200 characters, preserve submitted valid values, and redirect a successful update to `/profile/`.

#### Scenario: A user saves profile changes

- **GIVEN** an authenticated user opens `/profile/edit/`
- **WHEN** the user submits a display name and an optional bio of 200 or fewer characters
- **THEN** the system saves those values for that user's UserProfile
- **AND** the response redirects to `/profile/` where the updated values render.

#### Scenario: A user submits an oversized bio

- **GIVEN** an authenticated user opens `/profile/edit/`
- **WHEN** the user submits a bio containing 201 characters
- **THEN** the system does not save the oversized bio
- **AND** the response shows a readable validation error.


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

---
### Requirement: Per-user persistent interface theme

The system SHALL store one selected interface theme on each UserProfile. The allowed values SHALL represent `lavender`, `sage`, `mist-blue`, `rose`, `apricot`, `graphite`, and `minimal-white`; new, missing, and invalid values SHALL resolve to `lavender`. The system SHALL provide an authenticated route at `/settings/` titled `偏好設定`, with selectable cards for all seven themes and a language section containing `語言`, `繁體中文（目前僅支援）`, and `更多語言即將推出`. Theme selection SHALL persist after refresh and future sign-in, and one user's selection SHALL NOT affect another user's rendered theme.

#### Scenario: A user saves a different theme

- **GIVEN** user A has theme `lavender`
- **WHEN** user A selects `mist-blue` on `/settings/`
- **THEN** the system saves `mist-blue` on user A's UserProfile
- **AND** future authenticated responses for user A render the mist-blue interface theme.

#### Scenario: Themes remain isolated by user

- **GIVEN** user A has theme `mist-blue` and user B has theme `lavender`
- **WHEN** each user refreshes an authenticated page or signs in again
- **THEN** user A receives the mist-blue interface theme
- **AND** user B receives the lavender interface theme.

#### Scenario: A visitor or invalid stored value receives the default

- **GIVEN** a visitor is unauthenticated or an authenticated UserProfile stores an unknown theme value
- **WHEN** the request renders the shared page shell
- **THEN** the page uses the lavender theme without an error.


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

---
### Requirement: Private account boundaries and deferred social features

The system SHALL expose no route, search result, invitation, conversation, group, or shared-learning view for another user's profile or records. Courses, chapters, questions, calendar entries, task lists, daily plans, weekly plans, and learning progress SHALL remain private to their owner. The profile data shape SHALL remain limited to fields that permit a future friendship policy to reveal an avatar, display name, username, and bio without granting access to learning records.

#### Scenario: A user accesses account features

- **WHEN** an authenticated user opens the self profile, profile editor, or settings page
- **THEN** the system exposes only that user's allowed profile and preference data
- **AND** it exposes no social discovery or another user's learning data.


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

---
### Requirement: Authentication protects account pages

The system SHALL require authentication for `/profile/`, `/profile/edit/`, and `/settings/`. An unauthenticated request to any of those routes SHALL use the existing login redirect behavior.

#### Scenario: A visitor requests an account page

- **WHEN** an unauthenticated visitor requests `/profile/`, `/profile/edit/`, or `/settings/`
- **THEN** the response redirects to the login page
- **AND** no personal profile or preference data is included in the response.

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