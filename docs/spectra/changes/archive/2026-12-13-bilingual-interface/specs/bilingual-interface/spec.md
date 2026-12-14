## Purpose

The bilingual interface lets StudyTrack visitors and authenticated users use the product in Traditional Chinese or English. It keeps application-owned interface copy localized while preserving learner-authored content exactly as entered.

## ADDED Requirements

### Requirement: Full-site fixed interface copy is available in Traditional Chinese and English

The system SHALL provide Traditional Chinese (`zh-hant`) and English (`en`) translations for all user-visible, application-owned fixed copy in the public home, core, learning, social, and account flows. The system SHALL localize page titles, navigation labels, headings, controls, form labels, fixed hints, empty states, validation and error messages, confirmation messages, and user-visible JavaScript state messages. Each rendered page SHALL declare the active language through its HTML `lang` attribute. The system SHALL use the same active language for Django templates, server-side forms, and account templates.

#### Scenario: A visitor views representative pages in English

- **WHEN** a visitor activates English and requests the home page, login page, course list, and study-buddies page where access permits rendering
- **THEN** each page renders its application-owned fixed copy in English
- **AND THEN** each response declares `lang="en"`.

#### Scenario: An authenticated user views representative pages in Traditional Chinese

- **GIVEN** an authenticated user whose active language is `zh-hant`
- **WHEN** the user requests the overview, a course form, a social page, and account settings
- **THEN** each page renders its application-owned fixed copy in Traditional Chinese
- **AND THEN** each response declares `lang="zh-Hant"`.

### Requirement: Language selection has safe fallback behavior

The system SHALL accept only `zh-hant` and `en` as interface languages. When a request lacks a valid saved or session language, or supplies an unsupported language value, the system SHALL render Traditional Chinese and SHALL NOT raise an unhandled exception. A language-changing request SHALL only redirect to a safe local return location.

#### Scenario: An unsupported language does not alter the interface state

- **GIVEN** a visitor has no saved language preference
- **WHEN** the visitor submits an unsupported language value
- **THEN** the following rendered page uses Traditional Chinese
- **AND THEN** the response does not redirect to an external location.

### Requirement: Learner-authored content remains language-neutral

The system SHALL preserve and display user-authored text exactly as stored regardless of the active interface language. This includes course names, course codes, chapters, tasks, questions, answers, notes, display names, bios, and other persisted user-provided text. The system SHALL NOT automatically translate, overwrite, or create parallel translations for that content as part of language selection.

#### Scenario: English interface retains Traditional Chinese learner content

- **GIVEN** an authenticated user owns a course named `微積分期末複習` and a task named `完成第 3 章習題`
- **WHEN** the user activates English and views the course and task
- **THEN** the surrounding system copy is English
- **AND THEN** the course name and task name remain `微積分期末複習` and `完成第 3 章習題`.

#### Scenario: Traditional Chinese interface retains English learner content

- **GIVEN** an authenticated user owns a course named `Data Structures` and a question titled `Explain breadth-first search`
- **WHEN** the user activates Traditional Chinese and views the course and question
- **THEN** the surrounding system copy is Traditional Chinese
- **AND THEN** the course name and question title remain `Data Structures` and `Explain breadth-first search`.
