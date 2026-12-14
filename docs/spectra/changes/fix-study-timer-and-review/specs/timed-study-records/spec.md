## MODIFIED Requirements

### Requirement: Active timer recovery and exclusive ownership

The system SHALL persist an active timer's owner, selected course, mode, current phase, phase start timestamp, configured durations, accumulated focus seconds, and whether a completed Pomodoro break is awaiting the learner's confirmation. A requesting user SHALL have no more than one active timer. When the user opens the study-timer page with an active timer, the system SHALL render enough saved state for the page to derive and continuously display the current elapsed or remaining time from the saved timestamp. Reloading the page SHALL NOT reset the timer. Starting a timer while one is already active SHALL resume or return the existing active timer instead of creating a second timer.

#### Scenario: Count-up timer survives a page reload

- **GIVEN** a learner has an active count-up timer that started at 09:00:00 UTC
- **WHEN** the learner reloads the study-timer page at 09:15:00 UTC
- **THEN** the page renders that active timer and displays 15 minutes of elapsed focus time without creating another active timer.

#### Scenario: Pomodoro focus switches to a visible break

- **GIVEN** a learner has an active Pomodoro timer with a 25-minute focus phase that began at 09:00:00 UTC
- **WHEN** the learner views the timer at 09:25:00 UTC
- **THEN** the page represents the timer as in its break phase, includes the completed 25 focus minutes, and visibly states that break time has started.

#### Scenario: Completed break waits for confirmation after reload

- **GIVEN** a learner's Pomodoro break ended while the learner was away from the timer page
- **WHEN** the learner reloads the timer page
- **THEN** the page asks whether to continue studying and does not start another focus phase.

## ADDED Requirements

### Requirement: Learner-controlled Pomodoro continuation

The system SHALL not automatically start another Pomodoro focus phase after a break ends. It SHALL present a learner with a usable continue-study action and a usable end-and-save action. The continue-study action SHALL begin the next focus phase for the existing timer and SHALL preserve accumulated completed focus seconds.

#### Scenario: Learner continues after a completed break

- **GIVEN** a learner has a Pomodoro timer awaiting confirmation after a completed break with 25 accumulated focus minutes
- **WHEN** the learner chooses to continue studying
- **THEN** the timer enters a new focus phase and retains the 25 accumulated focus minutes.

#### Scenario: Learner ends after a completed break

- **GIVEN** a learner has a Pomodoro timer awaiting confirmation after a completed break
- **WHEN** the learner chooses end and save
- **THEN** the completed record contains the accumulated focus minutes and the timer is removed.
