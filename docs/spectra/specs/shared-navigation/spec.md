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

The default shared navbar SHALL give authenticated users access to the StudyTrack home page, their study dashboard, study calendar, course list, study-buddies page, and a safe logout action without requiring a pre-existing UserProfile. It SHALL retain the existing Overview, calendar, course, and announced future-analysis navigation entries. It SHALL provide a usable `讀書夥伴` link in the main-menu disclosure that targets `/study-buddies/`; when the authenticated user has pending received study-buddy invitations or unread received study-buddy activities, that link SHALL display a visible non-text-only attention indicator. It SHALL also provide a right-aligned account control containing a circular avatar and the resolved profile name, which is `display_name` when non-empty and `username` otherwise. When the authenticated user's UserProfile has a usable saved avatar, the circular avatar SHALL render that image with `object-fit: cover`; otherwise it SHALL render the first character of the resolved profile name as the existing themed text avatar.

The authenticated navbar SHALL contain a main-menu disclosure and an account-menu disclosure. At most one disclosure SHALL be open at a time: opening either disclosure SHALL close the other, and activating an already open disclosure SHALL close it. A pointer interaction outside both disclosures SHALL close both. Activating any navigation link inside either disclosure, or submitting the account-menu logout form, SHALL close both before the browser continues navigation or submission. A newly rendered page SHALL initialize both disclosures closed.

The account disclosure SHALL reveal usable links labelled `我的個人頁` and `偏好設定` that target `/profile/` and `/settings/`, plus a CSRF-protected POST logout action. It SHALL NOT reveal an `編輯個人資料` link or the `讀書夥伴` link. The self-profile page SHALL retain its edit-profile control targeting `/profile/edit/`.

#### Scenario: An authenticated user opens the account control

- **GIVEN** an authenticated user has display name `小林`, username `lin`, and a saved avatar
- **WHEN** the user opens the account control
- **THEN** the navbar renders the saved avatar as the circular account avatar and the account label `小林`
- **AND** the account disclosure contains usable `我的個人頁` and `偏好設定` links and a CSRF-protected POST logout action
- **AND** the account disclosure does not contain an `編輯個人資料` link or a `讀書夥伴` link.

#### Scenario: Authenticated user opens the study-buddies link

- **GIVEN** an authenticated user has no pending invitations or unread buddy activities
- **WHEN** the user opens the main-menu disclosure
- **THEN** the disclosure contains a usable `讀書夥伴` link targeting `/study-buddies/`
- **AND** the link does not show an attention indicator.

#### Scenario: Navigation indicates new study-buddy attention

- **GIVEN** an authenticated user has a pending received study-buddy invitation or unread received buddy activity
- **WHEN** the user loads a page with the shared navbar
- **THEN** the main-menu `讀書夥伴` link displays a visible attention indicator
- **AND** the account-menu control does not become the study-buddy entry point.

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

#### Scenario: A user without a profile or avatar uses authenticated navigation

- **GIVEN** an authenticated user has no pre-existing UserProfile or an empty avatar field
- **WHEN** the user loads an authenticated page with the shared navbar
- **THEN** the navigation remains renderable with the username as the account label and first-character text avatar
- **AND** the main-menu and account-menu disclosures retain the same mutually exclusive behavior.


<!-- @trace
source: study-buddies
updated: 2026-12-13
code:
  - staticfiles/admin/js/core.7e257fdf56dc.js
  - staticfiles/core/navbar.f40942726a84.css
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - staticfiles/admin/css/nav_sidebar.dd925738f4cc.css
  - apps/core/static/core/navbar.css
  - staticfiles/admin/js/cancel.js.gz
  - apps/learning/urls.py
  - staticfiles/admin/js/SelectFilter2.js
  - apps/learning/templates/learning/review_analytics.html
  - staticfiles/admin/css/changelists.css
  - staticfiles/admin/js/theme.91cf832f559e.js
  - staticfiles/admin/css/autocomplete.css.gz
  - static/final-study/css/review-analytics.css
  - staticfiles/core/navbar.476a11706574.js.gz
  - apps/core/context_processors.py
  - staticfiles/final-study/css/home.397e936b1d05.css
  - staticfiles/final-study/css/home.css
  - staticfiles/admin/css/nav_sidebar.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - apps/core/templates/core/profile.html
  - staticfiles/admin/js/cancel.js
  - staticfiles/admin/js/admin/DateTimeShortcuts.5a6d4ad12024.js.gz
  - staticfiles/admin/js/change_form.js.gz
  - staticfiles/admin/css/forms.css
  - staticfiles/admin/js/inlines.89b3c627c5dc.js
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/admin/js/autocomplete.01591ab27be7.js.gz
  - staticfiles/admin/js/SelectFilter2.6f887636b8dc.js
  - staticfiles/final-study/css/review-analytics.ddfacf9dd5a9.css.gz
  - scripts/import_sqlite_to_postgres.sh
  - apps/accounts/tests.py
  - staticfiles/admin/css/responsive.css.gz
  - staticfiles/admin/js/actions.fbd0e65a8a72.js.gz
  - staticfiles/admin/js/prepopulate_init.js
  - staticfiles/admin/js/SelectFilter2.js.gz
  - scripts/ensure_presentation_env.sh
  - templates/account/email/email_confirmation_signup_subject.txt
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/admin/js/cancel.ecc4c5ca7b32.js.gz
  - staticfiles/admin/js/calendar.1ba287b592e8.js.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.js
  - staticfiles/admin/js/popup_response.96190d343c22.js
  - staticfiles/admin/css/widgets.2bfb0f4bb90a.css
  - compose.presentation.yml
  - staticfiles/admin/css/base.428a30193bdc.css
  - staticfiles/admin/js/actions.js
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - apps/core/templates/core/dashboard.html
  - staticfiles/admin/css/responsive.ea11f463f024.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/admin/js/change_form.js
  - docs/presentation-compose.md
  - staticfiles/admin/css/dashboard.css.gz
  - staticfiles/admin/js/core.js.gz
  - staticfiles/admin/js/SelectBox.js
  - staticfiles/core/navbar.css
  - staticfiles/core/navbar.css.gz
  - staticfiles/core/navbar.f40942726a84.css.gz
  - staticfiles/admin/css/responsive.ea11f463f024.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - apps/learning/analytics.py
  - staticfiles/admin/css/dashboard.css
  - staticfiles/admin/js/SelectBox.7d3ce5a98007.js.gz
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/core/navbar.js.gz
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - static/final-study/css/course-list.css
  - staticfiles/final-study/js/course-list.js
  - apps/learning/views.py
  - staticfiles/admin/css/rtl.5958ec60a803.css.gz
  - staticfiles/admin/img/icon-deletelink.d730f4e28cce.svg
  - apps/social/tests.py
  - staticfiles/admin/css/changelists.dc127cbae4a6.css.gz
  - staticfiles/admin/css/unusable_password_field.b433f2a95fba.css
  - README.md
  - static/final-study/css/study-calendar.css
  - staticfiles/admin/css/base.428a30193bdc.css.gz
  - staticfiles/admin/js/change_form.9d8ca4f96b75.js
  - staticfiles/admin/js/urlify.js
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - apps/learning/templates/learning/course_detail.html
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/final-study/css/home.03d85e45020a.css
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/admin/js/urlify.ae970a820212.js
  - config/settings/dev.py
  - staticfiles/admin/js/calendar.1ba287b592e8.js
  - apps/learning/models.py
  - staticfiles/final-study/js/study-calendar.js
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - templates/account/email/email_confirmation_signup_message.html
  - uv.lock
  - apps/learning/storage.py
  - staticfiles/core/navbar.js
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/admin/js/jquery.init.b7781a0897fc.js
  - staticfiles/admin/js/filters.js.gz
  - staticfiles/core/studytrack-theme.css
  - static/final-study/js/study-calendar.js
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - docker-compose.yml
  - .env.example
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/admin/js/actions.js.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - config/urls.py
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/staticfiles.json
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - staticfiles/admin/js/theme.js.gz
  - staticfiles/admin/js/prepopulate_init.js.gz
  - staticfiles/admin/css/login.css
  - staticfiles/admin/js/theme.91cf832f559e.js.gz
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/admin/css/base.css
  - staticfiles/admin/js/admin/RelatedObjectLookups.js.gz
  - staticfiles/admin/css/dark_mode.css
  - staticfiles/admin/js/jquery.init.b7781a0897fc.js.gz
  - staticfiles/admin/js/calendar.js.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/admin/js/urlify.ae970a820212.js.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - apps/social/migrations/__init__.py
  - staticfiles/admin/css/login.a3b47c458e5d.css.gz
  - staticfiles/admin/css/changelists.css.gz
  - apps/learning/apps.py
  - apps/learning/tests.py
  - staticfiles/admin/css/widgets.css.gz
  - staticfiles/admin/js/nav_sidebar.3b9190d420b1.js
  - staticfiles/admin/css/login.a3b47c458e5d.css
  - staticfiles/admin/js/popup_response.js.gz
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/final-study/js/study-calendar.5856265eed60.js.gz
  - staticfiles/admin/css/autocomplete.css
  - staticfiles/admin/js/theme.js
  - staticfiles/admin/js/autocomplete.js
  - staticfiles/admin/img/icon-deletelink.svg
  - staticfiles/admin/js/core.7e257fdf56dc.js.gz
  - staticfiles/admin/js/prepopulate.bd2361dfd64d.js.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/admin/img/icon-deletelink.d730f4e28cce.svg.gz
  - staticfiles/admin/js/admin/RelatedObjectLookups.ed6240809a40.js
  - apps/learning/templates/learning/question_detail.html
  - apps/core/templates/core/profile_edit.html
  - staticfiles/admin/css/rtl.5958ec60a803.css
  - staticfiles/admin/js/filters.0e360b7a9f80.js
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - apps/core/views.py
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/learning/admin.py
  - staticfiles/admin/css/responsive_rtl.css.gz
  - staticfiles/admin/js/inlines.js
  - staticfiles/admin/css/responsive_rtl.css
  - staticfiles/admin/css/dashboard.e90f2068217b.css.gz
  - staticfiles/admin/js/jquery.init.js
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - templates/account/email_confirm.html
  - templates/account/verification_sent.html
  - apps/learning/review.py
  - staticfiles/admin/js/change_form.9d8ca4f96b75.js.gz
  - apps/core/tests.py
  - apps/social/templates/social/study_buddies.html
  - staticfiles/admin/css/forms.ed9e8bcc72ea.css.gz
  - staticfiles/final-study/css/study-calendar.5c4922a01b4d.css.gz
  - staticfiles/admin/js/actions.fbd0e65a8a72.js
  - staticfiles/admin/js/popup_response.js
  - pyproject.toml
  - staticfiles/admin/js/calendar.js
  - apps/learning/templates/learning/course_delete_confirm.html
  - staticfiles/admin/css/changelists.dc127cbae4a6.css
  - staticfiles/admin/css/widgets.css
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/core/navbar.54449e5502a8.css.gz
  - apps/social/migrations/0002_studybuddyactivity.py
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/admin/js/prepopulate_init.6cac7f3105b8.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - apps/social/migrations/0003_studybuddyvisit.py
  - staticfiles/final-study/js/study-calendar.js.gz
  - apps/learning/templates/learning/attempt_form.html
  - apps/learning/templates/learning/question_form.html
  - Dockerfile
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - staticfiles/admin/js/autocomplete.js.gz
  - apps/social/views.py
  - staticfiles/admin/img/icon-deletelink.svg.gz
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/admin/js/prepopulate.js.gz
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/admin/css/autocomplete.d24f10bdee41.css
  - staticfiles/admin/css/responsive_rtl.2429bcdc43db.css
  - staticfiles/admin/js/popup_response.96190d343c22.js.gz
  - staticfiles/final-study/css/course-list.css
  - staticfiles/final-study/css/study-calendar.66e0fd126c3e.css
  - staticfiles/admin/css/dark_mode.a364bd93cdcc.css
  - staticfiles/admin/css/widgets.2bfb0f4bb90a.css.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.5a6d4ad12024.js
  - staticfiles/admin/js/nav_sidebar.js.gz
  - staticfiles/admin/js/cancel.ecc4c5ca7b32.js
  - apps/accounts/forms.py
  - apps/social/apps.py
  - staticfiles/admin/css/forms.css.gz
  - staticfiles/admin/js/admin/RelatedObjectLookups.js
  - staticfiles/admin/js/core.js
  - apps/social/__init__.py
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - apps/learning/templates/learning/course_list.html
  - staticfiles/admin/js/autocomplete.01591ab27be7.js
  - apps/social/migrations/0001_initial.py
  - staticfiles/admin/js/nav_sidebar.3b9190d420b1.js.gz
  - staticfiles/admin/js/jquery.init.js.gz
  - test_email_otp.py
  - staticfiles/admin/js/admin/DateTimeShortcuts.js.gz
  - apps/social/urls.py
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/admin/js/filters.0e360b7a9f80.js.gz
  - staticfiles/admin/css/forms.ed9e8bcc72ea.css
  - staticfiles/admin/js/nav_sidebar.js
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/final-study/js/study-calendar.10b4bad0ace0.js.gz
  - .dockerignore
  - apps/social/models.py
  - staticfiles/admin/css/unusable_password_field.b433f2a95fba.css.gz
  - apps/accounts/email_backend.py
  - staticfiles/admin/css/responsive.css
  - staticfiles/admin/css/autocomplete.d24f10bdee41.css.gz
  - staticfiles/admin/css/rtl.css.gz
  - staticfiles/admin/js/prepopulate_init.6cac7f3105b8.js.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/final-study/css/study-calendar.5c4922a01b4d.css
  - staticfiles/admin/css/responsive_rtl.2429bcdc43db.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/admin/css/rtl.css
  - apps/social/templates/social/buddy_activity.html
  - staticfiles/admin/js/prepopulate.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/admin/js/prepopulate.bd2361dfd64d.js
  - staticfiles/admin/js/SelectBox.7d3ce5a98007.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - staticfiles/admin/css/login.css.gz
  - staticfiles/final-study/css/study-calendar.66e0fd126c3e.css.gz
  - config/settings/base.py
  - staticfiles/admin/js/inlines.89b3c627c5dc.js.gz
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/final-study/css/review-analytics.css
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - apps/learning/templates/learning/review.html
  - staticfiles/admin/js/admin/RelatedObjectLookups.ed6240809a40.js.gz
  - staticfiles/final-study/css/review-analytics.css.gz
  - staticfiles/admin/js/filters.js
  - apps/learning/signals.py
  - apps/learning/forms.py
  - staticfiles/admin/css/dark_mode.css.gz
  - staticfiles/final-study/css/review-analytics.ddfacf9dd5a9.css
  - staticfiles/admin/css/unusable_password_field.css.gz
  - staticfiles/admin/css/nav_sidebar.css.gz
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - apps/social/services.py
  - templates/account/email/email_confirmation_signup_message.txt
  - staticfiles/admin/css/unusable_password_field.css
  - staticfiles/admin/js/inlines.js.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/admin/css/dashboard.e90f2068217b.css
  - staticfiles/final-study/js/study-calendar.5856265eed60.js
  - staticfiles/core/navbar.54449e5502a8.css
  - staticfiles/admin/js/SelectFilter2.6f887636b8dc.js.gz
  - staticfiles/admin/css/nav_sidebar.dd925738f4cc.css.gz
  - apps/accounts/models.py
  - static/final-study/js/course-list.js
  - staticfiles/admin/js/SelectBox.js.gz
  - staticfiles/facebook/js/fbconnect.js
  - test_email_text.py
  - staticfiles/admin/css/dark_mode.a364bd93cdcc.css.gz
  - staticfiles/admin/js/urlify.js.gz
  - config/settings/prod.py
  - staticfiles/admin/css/base.css.gz
  - staticfiles/final-study/js/study-calendar.10b4bad0ace0.js
tests:
  - apps/core/test_media_settings.py
  - apps/social/test_views.py
  - apps/core/test_profile.py
  - tests/study_calendar_controller.test.js
  - apps/core/test_static_assets.py
  - apps/accounts/test_email_delivery.py
  - apps/core/test_navigation.py
  - apps/core/test_visual_theme.py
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

---
### Requirement: Shared shell exposes the active interface language

The core-owned base template and shared navigation SHALL render their application-owned labels in the active interface language. The base template SHALL set an HTML `lang` attribute matching the active language, using `zh-Hant` for Traditional Chinese and `en` for English. Guest and authenticated navigation SHALL retain their existing destinations, authentication boundaries, avatar behavior, and disclosure behavior when the language changes.

#### Scenario: Guest navigation changes language without changing destinations

- **GIVEN** a visitor has activated English
- **WHEN** the visitor requests the login page
- **THEN** the shared navigation renders its guest labels in English and the document declares `lang="en"`
- **AND THEN** the brand, login, and signup links retain their existing destinations.

#### Scenario: Authenticated navigation changes language without changing controls

- **GIVEN** an authenticated user has activated Traditional Chinese
- **WHEN** the user opens a page with the shared navigation
- **THEN** the shared navigation renders its authenticated labels in Traditional Chinese and the document declares `lang="zh-Hant"`
- **AND THEN** the main menu, account menu, profile, settings, and logout controls retain their existing availability and destinations.

<!-- @trace
source: bilingual-interface
updated: 2026-12-13
code:
  - staticfiles/final-study/css/study-timer.css.gz
  - staticfiles/final-study/js/study-calendar.5856265eed60.js.gz
  - staticfiles/staticfiles.json
  - templates/account/verification_sent.html
  - staticfiles/admin/js/theme.js
  - staticfiles/admin/css/base.428a30193bdc.css
  - staticfiles/admin/js/jquery.init.b7781a0897fc.js.gz
  - staticfiles/admin/css/rtl.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - staticfiles/final-study/js/study-timer.js.gz
  - staticfiles/admin/css/unusable_password_field.css
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - templates/account/email/email_confirmation_signup_message.txt
  - staticfiles/admin/js/urlify.ae970a820212.js.gz
  - staticfiles/admin/js/core.7e257fdf56dc.js.gz
  - uv.lock
  - staticfiles/admin/js/inlines.89b3c627c5dc.js
  - apps/learning/templates/learning/course_delete_confirm.html
  - staticfiles/admin/js/inlines.89b3c627c5dc.js.gz
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/admin/js/prepopulate.js
  - staticfiles/final-study/css/home.css
  - staticfiles/final-study/css/study-calendar.5c4922a01b4d.css
  - Dockerfile
  - staticfiles/admin/css/responsive.ea11f463f024.css.gz
  - staticfiles/admin/js/actions.fbd0e65a8a72.js.gz
  - staticfiles/admin/js/nav_sidebar.3b9190d420b1.js.gz
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/core/navbar.f40942726a84.css.gz
  - apps/accounts/models.py
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - docs/presentation-compose.md
  - staticfiles/admin/js/core.js
  - staticfiles/admin/js/autocomplete.01591ab27be7.js
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - apps/core/templates/core/dashboard.html
  - apps/learning/analytics.py
  - config/urls.py
  - staticfiles/admin/css/unusable_password_field.css.gz
  - apps/social/migrations/__init__.py
  - staticfiles/admin/js/admin/RelatedObjectLookups.js.gz
  - staticfiles/admin/css/dashboard.e90f2068217b.css.gz
  - apps/learning/migrations/0010_activestudytimer_studyrecord.py
  - staticfiles/admin/css/dashboard.e90f2068217b.css
  - staticfiles/admin/js/autocomplete.js
  - staticfiles/admin/js/admin/RelatedObjectLookups.ed6240809a40.js.gz
  - apps/learning/forms.py
  - staticfiles/admin/js/filters.0e360b7a9f80.js.gz
  - staticfiles/admin/js/prepopulate_init.6cac7f3105b8.js
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - apps/social/static/social/study_buddies.css
  - staticfiles/admin/css/nav_sidebar.css
  - staticfiles/admin/js/admin/DateTimeShortcuts.5a6d4ad12024.js
  - default_2.sqlite3
  - static/final-study/css/study-timer.css
  - staticfiles/admin/js/cancel.js.gz
  - staticfiles/admin/js/prepopulate_init.js
  - staticfiles/core/navbar.54449e5502a8.css
  - staticfiles/admin/css/base.css.gz
  - staticfiles/admin/js/autocomplete.01591ab27be7.js.gz
  - apps/social/__init__.py
  - apps/social/migrations/0002_studybuddyactivity.py
  - staticfiles/admin/js/popup_response.js
  - staticfiles/admin/js/SelectFilter2.6f887636b8dc.js
  - staticfiles/core/navbar.cdbbe00aa65e.css
  - staticfiles/final-study/css/home.397e936b1d05.css
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/admin/css/widgets.css
  - staticfiles/final-study/css/review-analytics.css.gz
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - staticfiles/final-study/css/home.70d5095283a4.css
  - static/final-study/js/course-list.js
  - default_1.sqlite3
  - staticfiles/admin/css/forms.ed9e8bcc72ea.css
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/admin/css/forms.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/css/study-calendar.66e0fd126c3e.css.gz
  - staticfiles/admin/js/theme.js.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/final-study/js/course-list.js
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/final-study/css/study-timer.css
  - apps/social/views.py
  - staticfiles/admin/css/dashboard.css.gz
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - templates/account/login.html
  - apps/social/templates/social/study_buddies.html
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - apps/social/migrations/0001_initial.py
  - staticfiles/admin/js/change_form.9d8ca4f96b75.js
  - staticfiles/final-study/js/study-calendar.5856265eed60.js
  - .dockerignore
  - staticfiles/core/navbar.css.gz
  - staticfiles/admin/js/theme.91cf832f559e.js
  - staticfiles/admin/js/urlify.ae970a820212.js
  - staticfiles/final-study/js/study-timer.1abd78335062.js.gz
  - apps/learning/review.py
  - staticfiles/core/navbar.54449e5502a8.css.gz
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - staticfiles/core/navbar.js.gz
  - apps/learning/templates/learning/review.html
  - staticfiles/final-study/css/study-calendar.5c4922a01b4d.css.gz
  - staticfiles/social/study_buddies.33d981008047.css
  - staticfiles/admin/js/calendar.1ba287b592e8.js
  - default_4.sqlite3
  - staticfiles/facebook/js/fbconnect.js
  - apps/core/middleware.py
  - staticfiles/admin/css/dark_mode.a364bd93cdcc.css
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/admin/js/urlify.js
  - apps/core/context_processors.py
  - staticfiles/admin/js/inlines.js.gz
  - staticfiles/admin/js/nav_sidebar.js
  - staticfiles/admin/js/prepopulate_init.js.gz
  - staticfiles/social/study_buddies.css
  - staticfiles/admin/js/core.js.gz
  - staticfiles/social/study_buddies.33d981008047.css.gz
  - staticfiles/final-study/js/study-timer.1abd78335062.js
  - staticfiles/admin/js/admin/DateTimeShortcuts.5a6d4ad12024.js.gz
  - staticfiles/admin/js/filters.0e360b7a9f80.js
  - locale/en/LC_MESSAGES/django.mo
  - staticfiles/admin/js/popup_response.96190d343c22.js
  - staticfiles/final-study/js/study-calendar.js.gz
  - staticfiles/final-study/css/home.bf4ec9063719.css.gz
  - staticfiles/admin/css/autocomplete.d24f10bdee41.css
  - staticfiles/admin/js/popup_response.96190d343c22.js.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.js.gz
  - staticfiles/core/navbar.cdbbe00aa65e.css.gz
  - staticfiles/admin/css/nav_sidebar.dd925738f4cc.css.gz
  - apps/accounts/social_forms.py
  - staticfiles/admin/css/responsive_rtl.2429bcdc43db.css
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/final-study/css/study-timer.cd709a0f1ce7.css.gz
  - staticfiles/core/navbar.css
  - static/final-study/css/course-list.css
  - staticfiles/admin/js/calendar.js.gz
  - staticfiles/final-study/css/review-analytics.ddfacf9dd5a9.css.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - templates/socialaccount/signup.html
  - test_email_text.py
  - staticfiles/admin/css/forms.ed9e8bcc72ea.css.gz
  - staticfiles/admin/js/cancel.ecc4c5ca7b32.js
  - staticfiles/admin/js/SelectBox.7d3ce5a98007.js
  - staticfiles/admin/js/urlify.js.gz
  - apps/learning/storage.py
  - staticfiles/admin/js/SelectBox.js
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - docker-compose.yml
  - staticfiles/admin/img/icon-deletelink.svg.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/review-analytics.css
  - test_email_otp.py
  - config/settings/prod.py
  - staticfiles/final-study/js/study-calendar.js
  - apps/social/migrations/0003_studybuddyvisit.py
  - scripts/ensure_presentation_env.sh
  - staticfiles/final-study/js/study-timer.js
  - apps/learning/templates/learning/question_detail.html
  - apps/accounts/forms.py
  - staticfiles/admin/img/icon-deletelink.svg
  - staticfiles/admin/js/admin/RelatedObjectLookups.js
  - staticfiles/admin/css/responsive.css.gz
  - staticfiles/admin/js/prepopulate.bd2361dfd64d.js
  - staticfiles/final-study/js/study-calendar.10b4bad0ace0.js.gz
  - static/final-study/js/study-timer.js
  - staticfiles/admin/css/base.css
  - static/final-study/css/study-calendar.css
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/admin/css/widgets.2bfb0f4bb90a.css
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - apps/social/services.py
  - staticfiles/admin/css/unusable_password_field.b433f2a95fba.css
  - staticfiles/admin/js/jquery.init.js.gz
  - staticfiles/admin/css/autocomplete.css
  - staticfiles/admin/css/autocomplete.d24f10bdee41.css.gz
  - staticfiles/admin/css/widgets.2bfb0f4bb90a.css.gz
  - apps/core/templates/core/profile_edit.html
  - staticfiles/admin/js/prepopulate.bd2361dfd64d.js.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/admin/js/core.7e257fdf56dc.js
  - staticfiles/admin/js/popup_response.js.gz
  - staticfiles/admin/css/responsive_rtl.css.gz
  - staticfiles/admin/js/cancel.ecc4c5ca7b32.js.gz
  - apps/learning/templates/learning/course_list.html
  - apps/social/templates/social/buddy_activity.html
  - staticfiles/admin/css/forms.css.gz
  - staticfiles/admin/js/cancel.js
  - apps/accounts/migrations/0004_userprofile_language.py
  - staticfiles/admin/css/rtl.5958ec60a803.css.gz
  - config/settings/dev.py
  - staticfiles/admin/js/change_form.js
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - locale/en/LC_MESSAGES/django.po
  - staticfiles/admin/css/nav_sidebar.dd925738f4cc.css
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/navbar.f40942726a84.css
  - staticfiles/final-study/css/home.bf4ec9063719.css
  - staticfiles/admin/js/change_form.js.gz
  - staticfiles/social/study_buddies.css.gz
  - apps/social/tests.py
  - staticfiles/admin/css/login.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - apps/learning/templates/learning/attempt_form.html
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/final-study/css/study-calendar.66e0fd126c3e.css
  - apps/learning/templates/learning/course_detail.html
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/admin/css/dashboard.css
  - staticfiles/final-study/css/study-timer.cd709a0f1ce7.css
  - staticfiles/admin/js/SelectFilter2.6f887636b8dc.js.gz
  - staticfiles/admin/js/jquery.init.js
  - staticfiles/admin/js/actions.fbd0e65a8a72.js
  - staticfiles/core/navbar.476a11706574.js
  - apps/social/urls.py
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/admin/css/responsive_rtl.css
  - apps/learning/apps.py
  - staticfiles/admin/css/changelists.css.gz
  - staticfiles/admin/css/dark_mode.a364bd93cdcc.css.gz
  - staticfiles/admin/css/login.a3b47c458e5d.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - apps/accounts/email_backend.py
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - static/final-study/css/home.css
  - staticfiles/admin/js/SelectFilter2.js.gz
  - static/final-study/css/review-analytics.css
  - apps/social/models.py
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/review-analytics.ddfacf9dd5a9.css
  - staticfiles/admin/css/nav_sidebar.css.gz
  - staticfiles/admin/css/responsive_rtl.2429bcdc43db.css.gz
  - staticfiles/admin/js/calendar.js
  - staticfiles/admin/js/admin/RelatedObjectLookups.ed6240809a40.js
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/admin/js/nav_sidebar.js.gz
  - apps/learning/tests.py
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/admin/js/SelectFilter2.js
  - templates/account/email_confirm.html
  - staticfiles/core/studytrack-theme.css.gz
  - apps/learning/models.py
  - apps/learning/urls.py
  - staticfiles/core/navbar.js
  - staticfiles/admin/js/theme.91cf832f559e.js.gz
  - staticfiles/admin/js/calendar.1ba287b592e8.js.gz
  - apps/core/tests.py
  - apps/learning/templates/learning/study_time_review.html
  - staticfiles/admin/css/responsive.ea11f463f024.css
  - staticfiles/admin/css/unusable_password_field.b433f2a95fba.css.gz
  - staticfiles/admin/css/dark_mode.css.gz
  - staticfiles/admin/js/filters.js.gz
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - templates/account/email/email_confirmation_signup_subject.txt
  - apps/social/apps.py
  - apps/learning/admin.py
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/admin/css/widgets.css.gz
  - apps/core/templates/core/profile.html
  - apps/learning/views.py
  - default_3.sqlite3
  - README.md
  - scripts/import_sqlite_to_postgres.sh
  - staticfiles/admin/css/autocomplete.css.gz
  - staticfiles/core/studytrack-theme.css
  - staticfiles/final-study/css/home.03d85e45020a.css
  - staticfiles/admin/js/admin/DateTimeShortcuts.js
  - staticfiles/admin/css/changelists.dc127cbae4a6.css.gz
  - staticfiles/admin/js/actions.js
  - staticfiles/admin/css/responsive.css
  - apps/core/static/core/navbar.css
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/course-list.css
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - templates/account/email/email_confirmation_signup_message.html
  - apps/learning/signals.py
  - .env.example
  - apps/learning/templates/learning/question_form.html
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/final-study/js/study-calendar.10b4bad0ace0.js
  - apps/core/templates/core/base.html
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - staticfiles/admin/js/prepopulate_init.6cac7f3105b8.js.gz
  - apps/learning/templates/learning/review_analytics.html
  - apps/learning/templates/learning/study_timer.html
  - static/final-study/js/study-calendar.js
  - staticfiles/admin/css/changelists.dc127cbae4a6.css
  - staticfiles/admin/js/jquery.init.b7781a0897fc.js
  - staticfiles/admin/img/icon-deletelink.d730f4e28cce.svg
  - staticfiles/admin/js/prepopulate.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/admin/css/base.428a30193bdc.css.gz
  - apps/core/urls.py
  - pyproject.toml
  - staticfiles/admin/css/rtl.5958ec60a803.css
  - staticfiles/admin/js/autocomplete.js.gz
  - staticfiles/admin/js/inlines.js
  - staticfiles/admin/css/rtl.css
  - compose.presentation.yml
  - staticfiles/admin/js/nav_sidebar.3b9190d420b1.js
  - staticfiles/admin/js/SelectBox.7d3ce5a98007.js.gz
  - apps/core/views.py
  - staticfiles/admin/css/login.css
  - staticfiles/admin/css/changelists.css
  - templates/account/signup.html
  - staticfiles/admin/js/actions.js.gz
  - apps/core/templates/core/settings.html
  - staticfiles/admin/js/filters.js
  - apps/accounts/tests.py
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - staticfiles/admin/js/change_form.9d8ca4f96b75.js.gz
  - staticfiles/admin/js/SelectBox.js.gz
  - staticfiles/admin/img/icon-deletelink.d730f4e28cce.svg.gz
  - staticfiles/admin/css/login.a3b47c458e5d.css
  - config/settings/base.py
  - staticfiles/admin/css/dark_mode.css
tests:
  - tests/study_calendar_controller.test.js
  - apps/core/test_visual_theme.py
  - apps/accounts/test_email_delivery.py
  - apps/core/test_navigation.py
  - apps/social/test_views.py
  - apps/core/test_profile.py
  - apps/core/test_static_assets.py
  - apps/core/test_media_settings.py
-->