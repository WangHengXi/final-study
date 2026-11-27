# shared-navigation Specification

## Purpose

提供一致且可安全渲染的全站導航與模板框架，減少 Django 模板的重複 head 與登入狀態標記，同時保留各頁的情境式導覽與既有視覺行為。

## Requirements

### Requirement: Shared application shell

The system SHALL provide a core-owned base template that lets user-facing pages supply their title, page-specific CSS, optional vendor assets, navigation override, and page content through documented template blocks.

#### Scenario: A learning page uses the shared shell

- **WHEN** an authenticated user requests a course list, course detail, course creation, question creation, or course-setting page
- **THEN** the response is rendered through the core base template
- **AND** it retains that page's existing `static/final-study/css/` stylesheet link
- **AND** it contains exactly one Tailwind CDN script.

##### Example: Course list retains its page stylesheet

- **GIVEN** an authenticated user requests `/learning/courses/`
- **WHEN** Django renders the response
- **THEN** the response contains `/static/final-study/css/course-list.css`
- **AND** it contains one `https://cdn.tailwindcss.com` script.

#### Scenario: The home page preserves its existing vendor asset behavior

- **WHEN** a visitor requests the home page
- **THEN** the response is rendered through the core base template
- **AND** it retains the home stylesheet and core theme stylesheet links
- **AND** it does not add a Tailwind CDN script.

##### Example: Home page does not add Tailwind

- **GIVEN** a visitor requests `/`
- **WHEN** Django renders the response
- **THEN** the response contains `/static/final-study/css/home.css` and `/static/core/studytrack-theme.css`
- **AND** it does not contain `https://cdn.tailwindcss.com`.


<!-- @trace
source: shared-core-navbar
updated: 2026-11-16
code:
  - apps/core/templates/core/includes/navbar.html
  - static/final-study/css/course-setting-form.css
  - static/final-study/css/question-form.css
  - apps/core/static/core/navbar.css
  - AGENTS.md
  - static/final-study/css/account.css
  - apps/learning/templates/learning/question_form.html
  - .agents/skills/spectra-discuss/SKILL.md
  - .agents/skills/spectra-debug/SKILL.md
  - .agents/skills/spectra-audit/SKILL.md
  - templates/account/logout.html
  - static/final-study/css/course-detail.css
  - apps/core/templates/core/base.html
  - apps/learning/templates/learning/course_list.html
  - .agents/skills/spectra-propose/SKILL.md
  - CLAUDE.md
  - .agents/skills/spectra-apply/SKILL.md
  - templates/account/signup.html
  - templates/account/login.html
  - apps/learning/templates/learning/course_detail.html
  - .agents/skills/spectra-ingest/SKILL.md
  - .agents/skills/spectra-review/SKILL.md
  - config/settings/base.py
  - .agents/skills/spectra-commit/SKILL.md
  - .agents/skills/spectra-analyze/SKILL.md
  - apps/core/static/core/studytrack-theme.css
  - static/final-study/css/course-list.css
  - .agents/skills/spectra-verify/SKILL.md
  - .spectra.yaml
  - apps/core/templates/core/home.html
  - .agents/skills/spectra-drift/SKILL.md
  - apps/learning/templates/learning/course_setting_form.html
  - apps/learning/templates/learning/course_form.html
  - apps/core/tests.py
  - .agents/skills/spectra-archive/SKILL.md
  - static/final-study/css/home.css
  - static/final-study/js/.gitkeep
tests:
  - apps/core/test_static_assets.py
  - apps/core/test_navigation.py
-->

---
### Requirement: Guest navigation

The default shared navbar SHALL give visitors access to the StudyTrack home page, login page, and signup page.

#### Scenario: A visitor views an account page

- **WHEN** an unauthenticated visitor requests the login or signup page
- **THEN** the response contains a brand link to the home page
- **AND** it contains links to login and signup
- **AND** it does not require a UserProfile to render.

##### Example: Login page shows all guest entry points

- **GIVEN** an unauthenticated visitor requests `/accounts/login/`
- **WHEN** Django renders the response
- **THEN** the navbar contains links to `/`, `/accounts/login/`, and `/accounts/signup/`.


<!-- @trace
source: shared-core-navbar
updated: 2026-11-16
code:
  - apps/core/templates/core/includes/navbar.html
  - static/final-study/css/course-setting-form.css
  - static/final-study/css/question-form.css
  - apps/core/static/core/navbar.css
  - AGENTS.md
  - static/final-study/css/account.css
  - apps/learning/templates/learning/question_form.html
  - .agents/skills/spectra-discuss/SKILL.md
  - .agents/skills/spectra-debug/SKILL.md
  - .agents/skills/spectra-audit/SKILL.md
  - templates/account/logout.html
  - static/final-study/css/course-detail.css
  - apps/core/templates/core/base.html
  - apps/learning/templates/learning/course_list.html
  - .agents/skills/spectra-propose/SKILL.md
  - CLAUDE.md
  - .agents/skills/spectra-apply/SKILL.md
  - templates/account/signup.html
  - templates/account/login.html
  - apps/learning/templates/learning/course_detail.html
  - .agents/skills/spectra-ingest/SKILL.md
  - .agents/skills/spectra-review/SKILL.md
  - config/settings/base.py
  - .agents/skills/spectra-commit/SKILL.md
  - .agents/skills/spectra-analyze/SKILL.md
  - apps/core/static/core/studytrack-theme.css
  - static/final-study/css/course-list.css
  - .agents/skills/spectra-verify/SKILL.md
  - .spectra.yaml
  - apps/core/templates/core/home.html
  - .agents/skills/spectra-drift/SKILL.md
  - apps/learning/templates/learning/course_setting_form.html
  - apps/learning/templates/learning/course_form.html
  - apps/core/tests.py
  - .agents/skills/spectra-archive/SKILL.md
  - static/final-study/css/home.css
  - static/final-study/js/.gitkeep
tests:
  - apps/core/test_static_assets.py
  - apps/core/test_navigation.py
-->

---
### Requirement: Authenticated navigation

The default shared navbar SHALL give authenticated users access to the StudyTrack home page, their study dashboard, study calendar, course list, and a safe logout action without requiring a pre-existing UserProfile. It SHALL retain the existing Overview, calendar, course, and announced future-analysis navigation entries. It SHALL also provide a right-aligned account control containing a circular default text avatar and the resolved profile name, which is `display_name` when non-empty and `username` otherwise.

The authenticated navbar SHALL contain a main-menu disclosure and an account-menu disclosure. At most one disclosure SHALL be open at a time: opening either disclosure SHALL close the other, and activating an already open disclosure SHALL close it. A pointer interaction outside both disclosures SHALL close both. Activating any navigation link inside either disclosure, or submitting the account-menu logout form, SHALL close both before the browser continues navigation or submission. A newly rendered page SHALL initialize both disclosures closed.

The account disclosure SHALL reveal usable links labelled `我的個人頁` and `偏好設定` that target `/profile/` and `/settings/`, plus a CSRF-protected POST logout action. It SHALL NOT reveal an `編輯個人資料` link. The self-profile page SHALL retain its edit-profile control targeting `/profile/edit/`.

#### Scenario: An authenticated user opens the account control

- **GIVEN** an authenticated user has display name `小林` and username `lin`
- **WHEN** the user opens the account control
- **THEN** the navbar renders the circular avatar text `小` and the account label `小林`
- **AND** the account disclosure contains usable `我的個人頁` and `偏好設定` links and a CSRF-protected POST logout action
- **AND** the account disclosure does not contain an `編輯個人資料` link.

#### Scenario: Opening one disclosure closes the other

- **GIVEN** an authenticated user has opened the main-menu disclosure
- **WHEN** the user opens the account-menu disclosure
- **THEN** the main-menu disclosure is closed
- **AND** only the account-menu disclosure remains open.

#### Scenario: User dismisses or navigates from a disclosure

- **GIVEN** an authenticated user has opened either navbar disclosure
- **WHEN** the user clicks outside both disclosures or activates a link inside the open disclosure
- **THEN** both disclosures are closed before any resulting navigation
- **AND** the destination page renders both disclosures closed.

#### Scenario: User edits their profile from the self-profile page

- **GIVEN** an authenticated user is viewing `/profile/`
- **WHEN** the user activates the page's `編輯個人資料` control
- **THEN** the browser navigates to `/profile/edit/`.

#### Scenario: A user without a profile uses authenticated navigation

- **GIVEN** an authenticated user has no pre-existing `UserProfile`
- **WHEN** the user loads an authenticated page with the shared navbar
- **THEN** the navigation remains renderable with the username as the account label
- **AND** the main-menu and account-menu disclosures retain the same mutually exclusive behavior.


<!-- @trace
source: fix-navbar-menu-interactions
updated: 2026-11-27
code:
  - apps/core/views.py
  - config/settings/base.py
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/core/studytrack-theme.css.gz
  - apps/accounts/models.py
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/core/navbar.f40942726a84.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - apps/core/templates/core/profile_edit.html
  - staticfiles/final-study/css/course-list.css
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/final-study/css/home.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/home.397e936b1d05.css
  - apps/core/templates/core/profile.html
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/final-study/js/course-list.js
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/core/navbar.js.gz
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - apps/core/context_processors.py
  - apps/core/static/core/navbar.js
  - config/settings/dev.py
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/core/navbar.css.gz
  - apps/accounts/admin.py
  - staticfiles/final-study/css/home.03d85e45020a.css
  - staticfiles/facebook/js/fbconnect.js.gz
  - apps/core/templates/core/base.html
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/core/navbar.js
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - apps/core/static/core/navbar.css
  - staticfiles/core/navbar.f40942726a84.css.gz
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - staticfiles/staticfiles.json
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - apps/core/tests.py
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - .env.example
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/core/studytrack-theme.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - apps/core/templates/core/settings.html
  - apps/accounts/migrations/0002_userprofile_bio_userprofile_theme.py
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - apps/core/urls.py
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - apps/accounts/tests.py
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - apps/accounts/forms.py
  - static/final-study/css/home.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - apps/core/static/core/studytrack-theme.css
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
tests:
  - apps/core/test_profile.py
  - apps/core/test_visual_theme.py
  - tests/navbar_controller.test.js
  - apps/core/test_navigation.py
-->

---
### Requirement: Page-specific navigation remains available

The shared navbar SHALL not remove existing context-specific return links or replace the home page's existing branded header.

#### Scenario: A course detail page retains its return link

- **WHEN** a user requests a course detail page
- **THEN** the response contains the existing link back to the course list.

##### Example: Course detail retains the course-list return target

- **GIVEN** an authenticated course owner requests `/learning/courses/<course_id>/`
- **WHEN** Django renders the response
- **THEN** the response contains a link to `/learning/courses/` labelled `回到課程列表`.

#### Scenario: The home page avoids duplicate navigation

- **WHEN** a visitor requests the home page
- **THEN** the response contains the existing brand-and-tagline header
- **AND** it does not render the default shared navbar in addition to that header.

##### Example: Home page has one branded header

- **GIVEN** a visitor requests `/`
- **WHEN** Django renders the response
- **THEN** the response contains the existing header note `把每一次練習，收進自己的節奏。`
- **AND** it does not contain the default navbar identifier.

<!-- @trace
source: shared-core-navbar
updated: 2026-11-16
code:
  - apps/core/templates/core/includes/navbar.html
  - static/final-study/css/course-setting-form.css
  - static/final-study/css/question-form.css
  - apps/core/static/core/navbar.css
  - AGENTS.md
  - static/final-study/css/account.css
  - apps/learning/templates/learning/question_form.html
  - .agents/skills/spectra-discuss/SKILL.md
  - .agents/skills/spectra-debug/SKILL.md
  - .agents/skills/spectra-audit/SKILL.md
  - templates/account/logout.html
  - static/final-study/css/course-detail.css
  - apps/core/templates/core/base.html
  - apps/learning/templates/learning/course_list.html
  - .agents/skills/spectra-propose/SKILL.md
  - CLAUDE.md
  - .agents/skills/spectra-apply/SKILL.md
  - templates/account/signup.html
  - templates/account/login.html
  - apps/learning/templates/learning/course_detail.html
  - .agents/skills/spectra-ingest/SKILL.md
  - .agents/skills/spectra-review/SKILL.md
  - config/settings/base.py
  - .agents/skills/spectra-commit/SKILL.md
  - .agents/skills/spectra-analyze/SKILL.md
  - apps/core/static/core/studytrack-theme.css
  - static/final-study/css/course-list.css
  - .agents/skills/spectra-verify/SKILL.md
  - .spectra.yaml
  - apps/core/templates/core/home.html
  - .agents/skills/spectra-drift/SKILL.md
  - apps/learning/templates/learning/course_setting_form.html
  - apps/learning/templates/learning/course_form.html
  - apps/core/tests.py
  - .agents/skills/spectra-archive/SKILL.md
  - static/final-study/css/home.css
  - static/final-study/js/.gitkeep
tests:
  - apps/core/test_static_assets.py
  - apps/core/test_navigation.py
-->