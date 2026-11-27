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