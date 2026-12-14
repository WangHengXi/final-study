## Purpose

Timed study records let authenticated learners measure actual study time against their own courses. The capability preserves active timer state across page reloads and provides private monthly totals and course-level duration summaries.

## ADDED Requirements

### Requirement: Course-linked timer setup

The system SHALL provide an authenticated study-timer page where the requesting user selects one Course they own before starting a timer. The page SHALL offer `pomodoro` and `count_up` modes. In `pomodoro` mode, the user SHALL provide positive whole-minute focus and break durations. In `count_up` mode, the timer SHALL run without a configured end time. The system SHALL reject a course outside the requesting user's ownership, an unknown mode, or non-positive/non-integer Pomodoro durations without creating an active timer or a completed study record.

#### Scenario: Learner starts a configurable Pomodoro timer

- **GIVEN** an authenticated learner owns the course `Probability`
- **WHEN** the learner selects `Probability`, chooses Pomodoro mode, sets a 30-minute focus duration and a 10-minute break duration, and starts the timer
- **THEN** the system creates one active timer linked to `Probability` in its focus phase with the chosen durations.

#### Scenario: Learner cannot start a timer for another user's course

- **GIVEN** another authenticated user owns the course `Linear Algebra`
- **WHEN** the learner submits `Linear Algebra` as the selected course when starting a timer
- **THEN** the system does not create an active timer or study record for the learner.

### Requirement: Active timer recovery and exclusive ownership

The system SHALL persist an active timer's owner, selected course, mode, current phase, phase start timestamp, configured durations, and accumulated focus seconds. A requesting user SHALL have no more than one active timer. When the user opens the study-timer page with an active timer, the system SHALL render enough saved state for the page to derive and continuously display the current elapsed or remaining time from the saved timestamp. Reloading the page SHALL NOT reset the timer. Starting a timer while one is already active SHALL resume or return the existing active timer instead of creating a second timer.

#### Scenario: Count-up timer survives a page reload

- **GIVEN** a learner has an active count-up timer that started at 09:00:00 UTC
- **WHEN** the learner reloads the study-timer page at 09:15:00 UTC
- **THEN** the page renders that active timer and displays 15 minutes of elapsed focus time without creating another active timer.

#### Scenario: Pomodoro timer derives the current phase after returning

- **GIVEN** a learner has an active Pomodoro timer with a 25-minute focus phase that began at 09:00:00 UTC
- **WHEN** the learner opens the study-timer page at 09:25:00 UTC
- **THEN** the page represents the timer as entering its break phase and the completed 25 focus minutes are included in the active timer's accumulated focus time.

### Requirement: Focus-only completion and discard

The system SHALL let the owner end or discard an active timer. Ending a timer SHALL create one completed study record containing only its focus seconds and remove the active timer. In Pomodoro mode, completed and partial focus phases SHALL count, while break seconds SHALL NOT count. Discarding a timer SHALL remove the active timer without creating a completed study record. The server SHALL derive the recorded focus seconds from persisted timer state and server time rather than accepting a total duration supplied by the browser.

#### Scenario: Ending a count-up timer records actual focus duration

- **GIVEN** a learner has an active count-up timer that began 42 minutes earlier
- **WHEN** the learner ends the timer
- **THEN** the system removes the active timer and creates one completed record with 42 minutes of focus time for its selected course.

#### Scenario: Pomodoro break time is excluded from the completed record

- **GIVEN** a Pomodoro timer has completed one 25-minute focus phase and is 4 minutes into its break phase
- **WHEN** the learner ends the timer
- **THEN** the completed study record contains 25 minutes of focus time and excludes the 4 break minutes.

#### Scenario: Discarding a timer does not affect monthly totals

- **GIVEN** a learner has an active timer with accumulated focus time
- **WHEN** the learner discards the timer
- **THEN** the system removes the active timer and creates no completed study record.

### Requirement: Private monthly study-time review

The system SHALL provide an authenticated monthly study-time review for a selected YYYY-MM month, defaulting to the current month when the parameter is absent or invalid. The review SHALL include the requesting user's total completed focus duration in that month and a per-course duration breakdown derived only from the requesting user's completed study records. Active and discarded timers SHALL be excluded. Records whose linked course was deleted SHALL remain included in the total and appear in an `已刪除課程` group. The review SHALL NOT include another user's records or expose their course information.

#### Scenario: Learner reviews monthly total and course breakdown

- **GIVEN** the learner has completed December records of 75 minutes for `Probability` and 45 minutes for `Linear Algebra`, plus one active 20-minute timer
- **WHEN** the learner opens the review for `2026-12`
- **THEN** the review reports 120 completed focus minutes, 75 minutes for `Probability`, and 45 minutes for `Linear Algebra`
- **AND THEN** it excludes the active timer.

##### Example: Monthly inclusion boundaries

| Record state and timestamp | Selected month | Included focus duration |
| --- | --- | --- |
| completed at 2026-12-01 09:00 UTC with 25 focus minutes | 2026-12 | 25 minutes |
| completed at 2026-11-30 23:59 UTC with 25 focus minutes | 2026-12 | 0 minutes |
| active in December with 25 accumulated focus minutes | 2026-12 | 0 minutes |
| discarded in December | 2026-12 | 0 minutes |

#### Scenario: Deleted course retains historic study time

- **GIVEN** a learner has a completed 50-minute study record linked to a course that is later deleted
- **WHEN** the learner opens the month containing that completed record
- **THEN** the 50 minutes remain in the total and appear in the `已刪除課程` group.

#### Scenario: Another learner's records stay private

- **GIVEN** another authenticated user has a completed 90-minute record in the same month
- **WHEN** the learner opens that month’s review
- **THEN** the 90-minute record and its course are absent from the learner's total and breakdown.
