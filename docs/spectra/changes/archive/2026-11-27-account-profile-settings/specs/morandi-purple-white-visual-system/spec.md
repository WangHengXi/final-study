## MODIFIED Requirements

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
