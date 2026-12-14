## Purpose

Adaptive review workflow turns existing retry history and course review intervals into a private, actionable daily review queue. It helps learners identify due questions and complete retries without adding a new scheduling data model.

## ADDED Requirements

### Requirement: Private due-review queue

The system SHALL calculate a due-review queue for the authenticated user from Questions in Courses owned by that user. A Question SHALL enter the queue only when its Course has a CourseSetting, the authenticated user has at least one Attempt for that Question, and the local-date result of the user's latest Attempt plus the CourseSetting review interval is on or before the local current date. Questions without a CourseSetting, without an Attempt by the authenticated user, or with a due date after the local current date SHALL NOT enter the queue.

The system SHALL order due Questions by the latest Attempt: incorrect before correct; within the same correctness state, unfamiliar before ordinary, ordinary before familiar, and an empty confidence value last; then by earlier due date and earlier latest Attempt. The queue SHALL contain no Question owned by another user.

#### Scenario: Learner receives only due questions

- **GIVEN** an authenticated learner owns Questions with a three-day review interval and latest attempts on 2026-11-27 and 2026-11-28
- **WHEN** the local current date is 2026-11-30
- **THEN** the Question last attempted on 2026-11-27 is in the queue
- **AND THEN** the Question last attempted on 2026-11-28 is absent from the queue.

##### Example: Inclusion boundaries

| Question state | Local current date | Queue result |
| --- | --- | --- |
| latest attempt 2026-11-27, interval 3 | 2026-11-30 | included |
| latest attempt 2026-11-28, interval 3 | 2026-11-30 | absent |
| no Attempt, interval 3 | 2026-11-30 | absent |
| latest attempt 2026-11-20, no CourseSetting | 2026-11-30 | absent |

#### Scenario: Learner sees high-risk due questions first

- **GIVEN** an authenticated learner has due Questions whose latest Attempts are correct/familiar, incorrect/ordinary, incorrect/unfamiliar, and correct with empty confidence
- **WHEN** the system calculates the queue
- **THEN** it orders the Questions as incorrect/unfamiliar, incorrect/ordinary, correct/familiar, then correct with empty confidence.

#### Scenario: Another account's question is excluded

- **GIVEN** another authenticated user owns a Course with an overdue Question and an Attempt
- **WHEN** the learner calculates the due-review queue
- **THEN** the other user's Question is absent.

### Requirement: Continuous due-review session

The system SHALL provide an authenticated review route that presents one Question from the requesting user's current due-review queue and the existing Attempt result, confidence, and note inputs. The route SHALL present the Question's course and chapter context. A valid submission SHALL create one new Attempt for the displayed Question, associate it with the requesting user, recompute the due-review queue, and present the next available Question or the empty queue state.

The system SHALL reject a submission for a Question that is not in the requesting user's current due-review queue without creating an Attempt. When the queue is empty, the route SHALL render an empty state rather than an error. After the learner has submitted at least one valid review during the current browser session, the empty state SHALL render the count of completed questions, correct answers, and incorrect answers for that session.

#### Scenario: Learner completes a continuous review

- **GIVEN** an authenticated learner has two due Questions
- **WHEN** the learner submits a valid incorrect Attempt for the displayed first Question
- **THEN** the system stores one new Attempt for that Question
- **AND THEN** the route displays the next due Question or the empty state after recomputing the queue.

#### Scenario: Stale or foreign review submission is rejected

- **GIVEN** an authenticated learner submits a Question identifier that is not in that learner's current due-review queue
- **WHEN** the review route receives the submission
- **THEN** the system creates no Attempt
- **AND THEN** it redirects to the review route.

#### Scenario: Learner finishes all due reviews

- **GIVEN** the learner has completed one valid review in the current browser session and no due Questions remain
- **WHEN** the learner opens the review route
- **THEN** it renders the empty queue state with the session's completed, correct, and incorrect counts.

### Requirement: Overview review entry point

The authenticated overview SHALL display the count of Questions in the requesting user's due-review queue and a link to begin the continuous review route. When the count is zero, the overview SHALL render a distinct no-due-review state and SHALL NOT display Question content from the queue.

#### Scenario: Overview differentiates available and empty review work

- **GIVEN** one authenticated learner has two due Questions and another has none
- **WHEN** each learner opens the overview
- **THEN** the first learner sees a count of two and a link to begin review
- **AND THEN** the second learner sees the no-due-review state without Question content.
