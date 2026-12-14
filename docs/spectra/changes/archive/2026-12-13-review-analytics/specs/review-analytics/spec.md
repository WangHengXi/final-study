## Purpose

Review analytics turns a learner's private retry history into transparent weakness summaries, short-term accuracy trends, and an actionable daily review starting point. It helps the learner understand where to focus without changing the existing review schedule.

## ADDED Requirements

### Requirement: Private weakness summaries by course and chapter

The system SHALL provide an authenticated review analytics page at `/learning/review/analytics/`. The page SHALL calculate course and chapter summaries only from Questions in Courses owned by the requesting user and Attempts made by that same user. Each summary SHALL include attempt count, correct attempt count, and accuracy percentage. Summaries with zero attempts SHALL NOT be rendered as a weakness result.

Each course summary SHALL include its configured target accuracy and SHALL identify whether its accuracy is below that target. Course summaries SHALL be ordered by ascending accuracy and then course name. Chapter summaries SHALL be ordered by ascending accuracy and then the chapter's existing display order. The page SHALL NOT render another user's course, chapter, question, or Attempt information.

#### Scenario: Learner identifies a below-target course and weakest chapter

- **GIVEN** the learner owns Course A with target accuracy 80, Course B with target accuracy 70, and Chapters A1 and A2
- **AND** the learner has 1 correct and 3 incorrect Attempts in A1, 3 correct and 1 incorrect Attempts in A2, and 3 correct and 1 incorrect Attempt in Course B
- **WHEN** the learner requests `/learning/review/analytics/`
- **THEN** Course A is identified as below its 80 percent target, Course B is identified as meeting its 70 percent target, and A1 appears before A2 in the chapter summary.

##### Example: accuracy calculation

| Attempts | Correct attempts | Accuracy |
| --- | --- | --- |
| 4 | 1 | 25 percent |
| 4 | 3 | 75 percent |

#### Scenario: Another learner's records remain absent

- **GIVEN** a different learner owns a course with incorrect Attempts
- **WHEN** the requesting learner requests `/learning/review/analytics/`
- **THEN** the response contains no course, chapter, question, attempt count, or accuracy derived from the other learner's records.

### Requirement: Recent accuracy trend uses consecutive local-date windows

The analytics page SHALL compare the requesting user's Attempt accuracy in two consecutive seven-day local-date windows. The recent window SHALL start six local calendar days before the local current date and end on the local current date. The previous window SHALL start thirteen local calendar days before the local current date and end seven local calendar days before the local current date.

When both windows contain at least one Attempt, the page SHALL show each window's attempt count and accuracy, and SHALL identify the trend as improving when recent accuracy is greater, stable when equal, or declining when lower. When either window contains no Attempt, the page SHALL show that there is insufficient data and SHALL NOT identify the trend as improving, stable, or declining.

#### Scenario: Learner sees an improving recent trend

- **GIVEN** the local current date is 2026-12-13
- **AND** the learner has 2 correct Attempts out of 4 from 2026-12-07 through 2026-12-13
- **AND** the learner has 1 correct Attempt out of 4 from 2026-11-30 through 2026-12-06
- **WHEN** the learner requests `/learning/review/analytics/`
- **THEN** the page reports 50 percent for the recent window, 25 percent for the previous window, and an improving trend.

#### Scenario: Missing data does not produce a trend conclusion

- **GIVEN** the requesting learner has Attempts only in the recent seven-day window
- **WHEN** the learner requests `/learning/review/analytics/`
- **THEN** the page reports insufficient data and does not report an improving, stable, or declining trend.

### Requirement: Existing due-review order drives today's priority list

The analytics page SHALL obtain today's priority Questions from the existing private due-review queue for the requesting user. It SHALL render at most the first five Questions in that queue, in exactly the queue's existing order, with each Question's course and chapter identification. The page SHALL render a link to `/learning/review/` when the queue contains at least one Question.

When the due-review queue is empty, the page SHALL render a clear no-due-reviews state and SHALL NOT render a Question as a priority item.

#### Scenario: Learner starts the highest-priority due review

- **GIVEN** the requesting learner's due-review queue contains six Questions in a defined existing order
- **WHEN** the learner requests `/learning/review/analytics/`
- **THEN** the page renders the first five Questions in that same order and renders a link to `/learning/review/`.

#### Scenario: Learner has no due reviews

- **GIVEN** the requesting learner's due-review queue is empty
- **WHEN** the learner requests `/learning/review/analytics/`
- **THEN** the page renders the no-due-reviews state and no priority Question.

### Requirement: Analytics explains unavailable data

When the requesting user has no qualifying Attempts, the analytics page SHALL render a clear empty state for weakness summaries and the insufficient-data trend state. The page SHALL remain successful and SHALL provide a route to the learner's courses or existing review workflow as the relevant next action.

#### Scenario: New learner opens analytics without retry history

- **GIVEN** the requesting learner owns Courses and Questions but has no Attempts
- **WHEN** the learner requests `/learning/review/analytics/`
- **THEN** the response is successful, shows that no weakness summary is available yet, shows insufficient trend data, and provides a relevant next action without inventing accuracy or a trend.
