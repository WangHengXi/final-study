## MODIFIED Requirements

### Requirement: Authenticated navigation

The default shared navbar SHALL give authenticated users access to the StudyTrack home page, their study dashboard, study calendar, course list, and a safe logout action without requiring a pre-existing UserProfile. It SHALL retain the existing Overview, calendar, course, and announced future-analysis navigation entries. It SHALL also provide a right-aligned account control containing a circular default text avatar and the resolved profile name, which is `display_name` when non-empty and `username` otherwise. Opening that control SHALL reveal usable links labelled `我的個人頁`, `編輯個人資料`, and `偏好設定` that target `/profile/`, `/profile/edit/`, and `/settings/`, plus a CSRF-protected POST logout action.

#### Scenario: An authenticated user opens the account control

- **GIVEN** an authenticated user has display name `小林` and username `lin`
- **WHEN** the user renders a page using the default shared navbar and opens the account control
- **THEN** the control renders a circular text avatar and `小林`
- **AND** the menu contains working links to `/profile/`, `/profile/edit/`, and `/settings/` and a CSRF-protected logout form
- **AND** the navbar still contains the Overview, calendar, and course-list entries.

#### Scenario: An authenticated user without a UserProfile views a learning page

- **WHEN** an authenticated Django user without a UserProfile requests a course list page they are authorized to access
- **THEN** the response renders successfully
- **AND THEN** the navbar contains links to the home page, study dashboard, study calendar, course list, `/profile/`, `/profile/edit/`, and `/settings/`
- **AND THEN** the account control uses the username as its resolved name and the response contains a POST logout form with a CSRF token.

##### Example: User without a profile can navigate

- **GIVEN** an authenticated user named `no-profile-user` has no UserProfile and requests `/learning/courses/`
- **WHEN** Django renders the response
- **THEN** the response status is 200
- **AND THEN** the navbar contains links to `/`, the study dashboard, `/learning/calendar/`, `/learning/courses/`, `/profile/`, `/profile/edit/`, and `/settings/`
- **AND THEN** it contains a POST form targeting `/accounts/logout/` with `csrfmiddlewaretoken`.
