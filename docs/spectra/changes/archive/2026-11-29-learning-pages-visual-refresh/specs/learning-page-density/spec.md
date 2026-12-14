## Purpose

Learning page density presents a course overview and calendar controls without burying the learner's current work below decorative empty space. It preserves the existing personal workflows while making practical next actions and truthful course status easier to scan on any screen size.

## ADDED Requirements

### Requirement: Responsive course workspace hierarchy

The system SHALL render `/learning/courses/` with a compact course header containing StudyTrack identification, the user-facing title "我的課程", a concise description, the loaded course count, and a direct create-course action. The search control SHALL remain available as a compact toolbar that retains the existing course-name query behavior. The course results SHALL render as responsive cards with one column on narrow screens, two columns on standard desktop widths, and up to three columns on wide screens.

Each course card SHALL provide the existing name, code, owner name, and detail action plus truthful chapter count, question count, learning-setting state, redo count, and latest redo state when present. A card without question or redo activity SHALL display an explicit empty preparation state. The interface SHALL NOT represent an unsupported completion percentage or invented recent activity.

#### Scenario: Learner scans owned course cards

- **GIVEN** an authenticated user has courses with and without questions and redo attempts
- **WHEN** the user opens the course list
- **THEN** every visible card provides its existing identification and detail action
- **AND THEN** it displays the truthful available metadata or an explicit empty preparation state.

#### Scenario: Course search and navigation remain available

- **WHEN** an authenticated user searches by course name, moves to another result page, or opens the create-course action
- **THEN** the existing query, pagination, detail, and create-course routes continue to perform their current actions.

### Requirement: Responsive interaction and theme continuity

The course workspace and calendar toolbar SHALL use existing shared theme roles for general surfaces, borders, text, focus, and interactive feedback. The calendar's fixed semantic category colors and completed-task treatment SHALL remain unchanged. Interactive controls SHALL expose a visible keyboard focus state and SHALL not depend on hover alone. Narrow-screen layouts SHALL wrap or stack controls without horizontal overflow, and reduced-motion preference SHALL suppress nonessential movement.

#### Scenario: Learner uses a narrow screen and keyboard

- **WHEN** an authenticated user views the course list or calendar at a narrow viewport or reaches an interactive element by keyboard
- **THEN** text and controls remain reachable without horizontal page overflow
- **AND THEN** the focused control is visibly identifiable without relying on motion.
