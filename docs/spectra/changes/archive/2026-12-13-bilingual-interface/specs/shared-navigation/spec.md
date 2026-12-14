## ADDED Requirements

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
