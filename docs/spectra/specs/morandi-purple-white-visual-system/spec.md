# morandi-purple-white-visual-system Specification

## Purpose

The Morandi purple-and-white visual system provides a single, restrained color language for StudyTrack's public and authenticated study surfaces. It removes decorative pink and green styling so the product presents a consistent, mature study-planning experience.

## Requirements

### Requirement: A shared Morandi purple-and-white palette

The system SHALL define shared CSS variables for general interface colors, including `--theme-primary`, `--theme-soft`, `--theme-accent`, and `--theme-border`, with derived page, surface, text, focus, hover, border, label, and selection roles. The `lavender` theme SHALL be the default for visitors, profiles without a selection, and invalid selections, and SHALL preserve the existing lavender-white appearance: primary `#82748E`, page background `#F8F6FA`, subtle surface `#EEEAF2`, accent `#EAD1D7`, border `#DED7E4`, and deep text `#393741`. Authenticated users SHALL receive their selected one of the seven built-in themes: lavender, sage, mist-blue, rose, apricot, graphite, or minimal-white. Decorative page surfaces, primary actions, labels, navigation controls, links on hover, default avatars, selected states, date highlights, weekly-plan highlights, borders, and pale sections SHALL consume shared theme roles rather than page-template color literals.

#### Scenario: A visitor and a signed-in user view supported surfaces

- **WHEN** a visitor opens the public homepage and a signed-in user opens the Overview, calendar, course list, course detail, course form, self profile, or settings page
- **THEN** each page renders general decorative surfaces, controls, text hierarchy, and borders through the shared theme roles
- **AND** the visitor and a signed-in user with the default choice render the lavender-white palette.

##### Example: Default theme values

- **GIVEN** a visitor has no authenticated profile and a signed-in user has `theme=lavender`
- **WHEN** either response renders the shared page shell
- **THEN** the theme roles expose primary `#82748E`, page background `#F8F6FA`, subtle surface `#EEEAF2`, accent `#EAD1D7`, border `#DED7E4`, and deep text `#393741`.

#### Scenario: An authenticated user applies a selected theme

- **GIVEN** an authenticated user has selected `sage`
- **WHEN** the user opens an authenticated page using the shared shell
- **THEN** the page uses the sage theme's general interface roles for controls, hover states, default avatar, selected states, dates, weekly-plan highlights, borders, pale sections, and labels
- **AND** the page does not require a template-local theme palette.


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
### Requirement: Decorative multicolor course styling is absent

The system SHALL use the active general theme for decorative course and interface styling rather than per-course decorative palettes. Task category indicators SHALL remain independent semantic colors: general uses gray-purple, study or review uses pale blue, exam uses pale pink or rose, assignment or report uses pale apricot or orange-pink, and life reminder uses pale green. The independent category colors SHALL remain visible in the monthly calendar, today's task list, weekly plan, and other task lists under every interface theme.

#### Scenario: A user reads course and calendar content

- **WHEN** a signed-in user views a course list, course detail, course-related form, calendar day, study task form, Overview task list, or weekly plan
- **THEN** decorative course and general interface elements use the active shared theme roles
- **AND** task category indicators retain their independent recognizable category colors.

##### Example: Category colors survive a theme change

- **GIVEN** a user has one general, study, exam, assignment, and life task
- **WHEN** the user changes the interface theme from lavender to graphite and opens the calendar and Overview
- **THEN** the general, study, exam, assignment, and life indicators remain gray-purple, blue, pink or rose, apricot or orange-pink, and green respectively.

#### Scenario: A user changes the interface theme

- **GIVEN** an authenticated user has task entries in each category
- **WHEN** the user changes the interface theme from lavender to graphite
- **THEN** the general interface changes to graphite roles
- **AND** general, study, exam, assignment, and life task indicators retain their respective gray-purple, blue, pink or rose, apricot or orange-pink, and green colors.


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
### Requirement: Interactive and validation feedback remain distinguishable

The system SHALL preserve visible keyboard focus, hover feedback, disabled-state readability, and form validation feedback while applying the single decorative palette. Validation errors MUST remain textual and readable, and MUST NOT depend on a pink, green, or rose decorative surface.

#### Scenario: A keyboard user and a form user receive feedback

- **WHEN** a user focuses a link, button, select, input, or textarea, or submits a form with an invalid required value
- **THEN** the focused control has a visible gray-purple focus treatment
- **AND** the invalid form presents readable validation feedback without adding a decorative multicolor card or surface.


<!-- @trace
source: unify-morandi-purple-white-theme
updated: 2026-11-26
code:
  - apps/learning/templates/learning/course_form.html
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - apps/learning/templates/learning/study_calendar.html
  - apps/core/static/core/navbar.css
  - apps/learning/templates/learning/study_task_form.html
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - apps/learning/templates/learning/question_form.html
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - apps/learning/migrations/0007_studytask.py
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - apps/core/urls.py
  - staticfiles/final-study/css/study-calendar.css
  - apps/learning/templates/learning/course_setting_form.html
  - apps/learning/templates/learning/course_detail.html
  - apps/core/templates/core/home.html
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - apps/core/tests.py
  - staticfiles/final-study/css/course-list.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - .env.example
  - staticfiles/final-study/js/course-list.js
  - apps/learning/tests.py
  - staticfiles/core/studytrack-theme.css
  - apps/learning/views.py
  - apps/learning/templates/learning/course_list.html
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - apps/learning/models.py
  - config/settings/base.py
  - apps/core/templates/core/dashboard.html
  - static/final-study/css/study-calendar.css
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/staticfiles.json
  - apps/core/static/core/studytrack-theme.css
  - config/settings/dev.py
  - apps/learning/forms.py
  - staticfiles/final-study/css/home.css
  - staticfiles/core/studytrack-theme.css.gz
  - static/final-study/css/home.css
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - apps/learning/urls.py
  - apps/core/templates/core/includes/navbar.html
  - apps/core/views.py
tests:
  - apps/core/test_navigation.py
  - apps/core/test_visual_theme.py
-->

---
### Requirement: Deprecated decorative palette sources do not return

The shared theme and affected page styles SHALL define general interface palette roles directly rather than depend on override selectors for obsolete source values. The affected home, navigation, calendar, and course templates and stylesheets SHALL NOT contain retired decorative color values `#DFBEC7`, `#DFBCC6`, `#F0F3F0`, `#F0E7EB`, or `#E7ECE9` as general interface styling. The lavender accent value `#EAD1D7` SHALL remain an allowed shared theme value and SHALL NOT be treated as a retired source.

#### Scenario: Theme sources are inspected after a visual update

- **WHEN** the shared theme and affected page templates and stylesheets are checked
- **THEN** the retired decorative color values are absent from general interface styling
- **AND** the shared lavender accent value and independent task category colors remain available to supported surfaces.

##### Example: Allowed and retired values

- **WHEN** the shared theme and affected general-interface styles are searched for palette literals
- **THEN** `#EAD1D7` occurs only as an allowed lavender theme role or derived use
- **AND** `#DFBEC7`, `#DFBCC6`, `#F0F3F0`, `#F0E7EB`, and `#E7ECE9` do not occur as general interface styling.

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
### Requirement: Study-buddy surfaces consume shared theme roles

The system SHALL render authenticated study-buddy list and activity surfaces through the shared general theme roles rather than a template-local fixed color palette. Their controls, cards, text hierarchy, borders, hover states, and focus treatment SHALL remain legible under every supported user theme.

#### Scenario: A user changes theme before opening a study-buddy page

- **GIVEN** an authenticated user has selected any supported interface theme
- **WHEN** the user opens `/study-buddies/` or an authorized buddy activity page
- **THEN** the page SHALL render its general surfaces and interactive controls through the active shared theme roles
- **AND** the page SHALL not require a social-template-local fixed color palette.

#### Scenario: A keyboard user navigates the study-buddy interface

- **WHEN** a keyboard user focuses a study-buddy search field, invitation action, buddy link, or fixed-activity control
- **THEN** the focused control SHALL have visible focus feedback using the shared theme roles
- **AND** its label and state SHALL remain readable without relying on color alone.

<!-- @trace
source: refresh-study-buddies-ui
updated: 2026-12-13
code:
  - staticfiles/admin/css/autocomplete.css
  - staticfiles/admin/css/responsive.ea11f463f024.css.gz
  - apps/social/static/social/study_buddies.css
  - templates/account/email/email_confirmation_signup_subject.txt
  - staticfiles/admin/css/login.a3b47c458e5d.css.gz
  - apps/learning/apps.py
  - apps/core/templates/core/profile_edit.html
  - apps/learning/admin.py
  - staticfiles/admin/js/jquery.init.js
  - apps/social/templates/social/buddy_activity.html
  - staticfiles/admin/css/autocomplete.d24f10bdee41.css.gz
  - staticfiles/admin/js/actions.js
  - apps/social/templates/social/study_buddies.html
  - staticfiles/admin/js/change_form.9d8ca4f96b75.js
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/admin/css/autocomplete.d24f10bdee41.css
  - apps/social/views.py
  - staticfiles/admin/js/prepopulate.js.gz
  - staticfiles/final-study/css/home.css
  - staticfiles/admin/js/SelectFilter2.6f887636b8dc.js
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/admin/css/login.css.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.js
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/final-study/js/study-calendar.5856265eed60.js.gz
  - staticfiles/admin/js/prepopulate_init.js.gz
  - test_email_text.py
  - staticfiles/admin/js/calendar.js.gz
  - staticfiles/admin/js/nav_sidebar.js
  - staticfiles/admin/css/autocomplete.css.gz
  - staticfiles/admin/css/responsive.ea11f463f024.css
  - config/settings/base.py
  - staticfiles/admin/js/cancel.ecc4c5ca7b32.js.gz
  - staticfiles/admin/css/rtl.5958ec60a803.css
  - staticfiles/admin/css/rtl.5958ec60a803.css.gz
  - staticfiles/core/navbar.js
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/admin/css/responsive.css.gz
  - apps/learning/templates/learning/attempt_form.html
  - config/settings/prod.py
  - staticfiles/admin/js/SelectBox.js.gz
  - templates/account/email/email_confirmation_signup_message.txt
  - apps/core/context_processors.py
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - scripts/ensure_presentation_env.sh
  - staticfiles/admin/css/base.css.gz
  - staticfiles/admin/js/filters.0e360b7a9f80.js.gz
  - apps/social/services.py
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/admin/css/dashboard.css.gz
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/admin/js/SelectBox.7d3ce5a98007.js
  - apps/learning/forms.py
  - apps/accounts/models.py
  - static/final-study/css/course-list.css
  - staticfiles/admin/js/admin/RelatedObjectLookups.ed6240809a40.js
  - staticfiles/social/study_buddies.css
  - apps/core/views.py
  - staticfiles/admin/css/nav_sidebar.css.gz
  - apps/social/apps.py
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/admin/js/cancel.js.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/social/study_buddies.css.gz
  - staticfiles/admin/css/responsive_rtl.2429bcdc43db.css.gz
  - staticfiles/admin/js/calendar.1ba287b592e8.js
  - apps/social/migrations/0003_studybuddyvisit.py
  - staticfiles/admin/css/changelists.css.gz
  - README.md
  - staticfiles/admin/js/change_form.9d8ca4f96b75.js.gz
  - staticfiles/admin/css/nav_sidebar.dd925738f4cc.css
  - default_4.sqlite3
  - templates/account/email/email_confirmation_signup_message.html
  - apps/learning/tests.py
  - staticfiles/admin/js/calendar.1ba287b592e8.js.gz
  - staticfiles/admin/css/unusable_password_field.css
  - staticfiles/core/navbar.css.gz
  - staticfiles/admin/js/prepopulate_init.6cac7f3105b8.js
  - templates/account/email_confirm.html
  - staticfiles/admin/js/autocomplete.01591ab27be7.js.gz
  - staticfiles/admin/js/core.js
  - apps/social/migrations/__init__.py
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/admin/css/changelists.css
  - staticfiles/admin/js/popup_response.js.gz
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/admin/js/inlines.js
  - pyproject.toml
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/study-calendar.66e0fd126c3e.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.5a6d4ad12024.js.gz
  - staticfiles/admin/css/forms.css
  - staticfiles/admin/js/inlines.89b3c627c5dc.js
  - apps/social/__init__.py
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - apps/core/templates/core/profile.html
  - staticfiles/admin/js/cancel.js
  - apps/learning/templates/learning/course_list.html
  - staticfiles/admin/css/responsive.css
  - staticfiles/admin/css/unusable_password_field.css.gz
  - staticfiles/admin/js/popup_response.96190d343c22.js.gz
  - staticfiles/admin/js/nav_sidebar.3b9190d420b1.js
  - docs/presentation-compose.md
  - staticfiles/admin/css/forms.css.gz
  - staticfiles/admin/css/dashboard.css
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/admin/js/SelectFilter2.6f887636b8dc.js.gz
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - apps/learning/analytics.py
  - staticfiles/admin/img/icon-deletelink.svg.gz
  - staticfiles/admin/css/forms.ed9e8bcc72ea.css.gz
  - staticfiles/admin/js/calendar.js
  - staticfiles/admin/js/autocomplete.js
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - apps/social/models.py
  - default_1.sqlite3
  - uv.lock
  - staticfiles/admin/js/admin/DateTimeShortcuts.5a6d4ad12024.js
  - config/urls.py
  - default_2.sqlite3
  - .dockerignore
  - staticfiles/core/navbar.js.gz
  - staticfiles/core/studytrack-theme.css.gz
  - staticfiles/admin/css/widgets.2bfb0f4bb90a.css.gz
  - staticfiles/core/navbar.54449e5502a8.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - staticfiles/admin/js/urlify.js.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/final-study/css/study-calendar.5c4922a01b4d.css.gz
  - staticfiles/social/study_buddies.33d981008047.css
  - apps/accounts/email_backend.py
  - staticfiles/admin/js/core.7e257fdf56dc.js
  - staticfiles/social/study_buddies.33d981008047.css.gz
  - staticfiles/admin/css/base.428a30193bdc.css
  - staticfiles/core/studytrack-theme.css
  - staticfiles/admin/js/prepopulate_init.6cac7f3105b8.js.gz
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/core/navbar.54449e5502a8.css
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - staticfiles/staticfiles.json
  - test_email_otp.py
  - staticfiles/admin/js/filters.js.gz
  - staticfiles/admin/js/SelectBox.7d3ce5a98007.js.gz
  - staticfiles/admin/img/icon-deletelink.d730f4e28cce.svg.gz
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/admin/img/icon-deletelink.d730f4e28cce.svg
  - staticfiles/admin/js/theme.91cf832f559e.js.gz
  - staticfiles/admin/js/actions.fbd0e65a8a72.js.gz
  - staticfiles/admin/css/responsive_rtl.2429bcdc43db.css
  - staticfiles/final-study/css/course-list.css
  - staticfiles/admin/js/change_form.js.gz
  - staticfiles/final-study/css/home.397e936b1d05.css
  - staticfiles/admin/js/cancel.ecc4c5ca7b32.js
  - staticfiles/admin/js/admin/RelatedObjectLookups.js
  - apps/social/migrations/0001_initial.py
  - staticfiles/admin/css/changelists.dc127cbae4a6.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - apps/core/static/core/navbar.css
  - staticfiles/admin/css/widgets.css
  - staticfiles/admin/js/jquery.init.b7781a0897fc.js.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/admin/js/theme.js.gz
  - apps/core/tests.py
  - staticfiles/admin/js/admin/RelatedObjectLookups.js.gz
  - apps/learning/templates/learning/course_detail.html
  - apps/learning/views.py
  - staticfiles/admin/js/urlify.ae970a820212.js
  - staticfiles/admin/css/base.428a30193bdc.css.gz
  - staticfiles/admin/js/SelectFilter2.js
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - compose.presentation.yml
  - staticfiles/admin/js/admin/RelatedObjectLookups.ed6240809a40.js.gz
  - apps/core/templates/core/dashboard.html
  - staticfiles/admin/js/autocomplete.js.gz
  - default_3.sqlite3
  - apps/learning/storage.py
  - Dockerfile
  - staticfiles/admin/css/dark_mode.css
  - staticfiles/admin/css/rtl.css.gz
  - staticfiles/admin/js/popup_response.js
  - apps/social/tests.py
  - staticfiles/final-study/js/study-calendar.10b4bad0ace0.js.gz
  - staticfiles/final-study/css/review-analytics.ddfacf9dd5a9.css.gz
  - docker-compose.yml
  - staticfiles/admin/js/actions.fbd0e65a8a72.js
  - apps/learning/templates/learning/question_form.html
  - staticfiles/admin/js/SelectFilter2.js.gz
  - apps/learning/templates/learning/question_detail.html
  - staticfiles/admin/js/core.7e257fdf56dc.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/admin/css/dark_mode.a364bd93cdcc.css.gz
  - templates/account/verification_sent.html
  - apps/learning/signals.py
  - static/final-study/js/course-list.js
  - staticfiles/admin/img/icon-deletelink.svg
  - staticfiles/admin/js/SelectBox.js
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/navbar.f40942726a84.css
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/review-analytics.ddfacf9dd5a9.css
  - staticfiles/admin/css/nav_sidebar.css
  - apps/learning/review.py
  - apps/learning/models.py
  - staticfiles/admin/css/rtl.css
  - staticfiles/admin/js/core.js.gz
  - staticfiles/admin/js/jquery.init.js.gz
  - config/settings/dev.py
  - staticfiles/admin/css/dark_mode.a364bd93cdcc.css
  - staticfiles/admin/js/nav_sidebar.3b9190d420b1.js.gz
  - apps/learning/templates/learning/review_analytics.html
  - staticfiles/final-study/css/review-analytics.css
  - staticfiles/admin/css/dashboard.e90f2068217b.css.gz
  - staticfiles/final-study/css/home.03d85e45020a.css
  - staticfiles/admin/css/base.css
  - apps/learning/templates/learning/review.html
  - staticfiles/admin/js/popup_response.96190d343c22.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/admin/js/autocomplete.01591ab27be7.js
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/admin/js/admin/DateTimeShortcuts.js.gz
  - staticfiles/admin/js/inlines.89b3c627c5dc.js.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - apps/accounts/tests.py
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/css/review-analytics.css.gz
  - staticfiles/final-study/js/study-calendar.5856265eed60.js
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/admin/js/nav_sidebar.js.gz
  - staticfiles/admin/js/prepopulate_init.js
  - staticfiles/admin/css/forms.ed9e8bcc72ea.css
  - staticfiles/admin/css/changelists.dc127cbae4a6.css
  - static/final-study/css/study-calendar.css
  - staticfiles/admin/js/prepopulate.js
  - staticfiles/admin/js/theme.js
  - staticfiles/admin/js/urlify.ae970a820212.js.gz
  - staticfiles/admin/js/theme.91cf832f559e.js
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - apps/learning/templates/learning/course_delete_confirm.html
  - staticfiles/core/navbar.css
  - staticfiles/admin/js/jquery.init.b7781a0897fc.js
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/admin/js/inlines.js.gz
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - static/final-study/css/review-analytics.css
  - staticfiles/final-study/css/study-calendar.66e0fd126c3e.css.gz
  - staticfiles/final-study/js/study-calendar.js
  - staticfiles/admin/css/responsive_rtl.css.gz
  - staticfiles/admin/css/nav_sidebar.dd925738f4cc.css.gz
  - staticfiles/final-study/js/study-calendar.js.gz
  - staticfiles/admin/js/prepopulate.bd2361dfd64d.js.gz
  - apps/accounts/forms.py
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/admin/css/unusable_password_field.b433f2a95fba.css.gz
  - apps/social/migrations/0002_studybuddyactivity.py
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/admin/js/actions.js.gz
  - .env.example
  - staticfiles/admin/js/prepopulate.bd2361dfd64d.js
  - scripts/import_sqlite_to_postgres.sh
  - staticfiles/admin/css/dark_mode.css.gz
  - staticfiles/admin/css/widgets.2bfb0f4bb90a.css
  - staticfiles/admin/css/widgets.css.gz
  - static/final-study/js/study-calendar.js
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/final-study/js/study-calendar.10b4bad0ace0.js
  - staticfiles/admin/js/filters.js
  - apps/social/urls.py
  - staticfiles/final-study/js/course-list.js
  - staticfiles/final-study/css/study-calendar.5c4922a01b4d.css
  - staticfiles/admin/css/dashboard.e90f2068217b.css
  - staticfiles/admin/js/change_form.js
  - staticfiles/admin/css/responsive_rtl.css
  - staticfiles/core/navbar.f40942726a84.css.gz
  - staticfiles/admin/css/login.a3b47c458e5d.css
  - staticfiles/admin/css/login.css
  - staticfiles/admin/js/urlify.js
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - staticfiles/admin/css/unusable_password_field.b433f2a95fba.css
  - apps/learning/urls.py
  - staticfiles/admin/js/filters.0e360b7a9f80.js
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
tests:
  - tests/study_calendar_controller.test.js
  - apps/accounts/test_email_delivery.py
  - apps/core/test_navigation.py
  - apps/core/test_profile.py
  - apps/core/test_visual_theme.py
  - apps/social/test_views.py
  - apps/core/test_media_settings.py
  - apps/core/test_static_assets.py
-->