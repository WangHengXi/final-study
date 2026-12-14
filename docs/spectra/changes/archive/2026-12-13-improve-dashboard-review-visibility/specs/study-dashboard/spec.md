## ADDED Requirements

### Requirement: Dashboard keeps the daily review section adjacent to daily tasks

On desktop layouts, the study dashboard SHALL render the daily tasks section and the daily review section as vertically consecutive sections in the same left column. The weekly plan SHALL occupy the separate right column. The daily review section SHALL follow the rendered height of the daily tasks section and SHALL NOT be positioned by the weekly plan's height. On narrow layouts, the dashboard SHALL render the sections in this reading order: daily tasks, daily review, weekly plan.

#### Scenario: Empty daily tasks keep daily review near the top

- **GIVEN** an authenticated user has no current-date StudyTask records
- **WHEN** the user opens the study dashboard on a desktop layout
- **THEN** the daily review section renders directly after the daily tasks empty state in the left column
- **AND THEN** the weekly plan remains in the right column without creating vertical space before the daily review section.

#### Scenario: Additional daily tasks move daily review naturally

- **GIVEN** an authenticated user has multiple current-date StudyTask records
- **WHEN** the user opens the study dashboard on a desktop layout
- **THEN** the daily review section renders after all daily task entries in the left column
- **AND THEN** its vertical position changes only with the rendered daily tasks content.

#### Scenario: Narrow layout preserves priority reading order

- **WHEN** an authenticated user opens the study dashboard on a narrow layout
- **THEN** the daily tasks section appears before the daily review section
- **AND THEN** the daily review section appears before the weekly plan.
