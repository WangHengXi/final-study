## MODIFIED Requirements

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
