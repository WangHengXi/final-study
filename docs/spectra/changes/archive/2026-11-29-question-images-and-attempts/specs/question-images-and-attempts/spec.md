## Purpose

Private question images and redo attempts let a learner preserve image-based mistakes and review every retry without exposing records to other accounts. The capability protects stored media independently from the public profile-avatar flow.

## ADDED Requirements

### Requirement: Rich private question content

The system SHALL let an authenticated course owner create and edit a Question with textual content, one or more question images, or both. A Question title SHALL be optional, and the rendered fallback title for an empty title SHALL identify it as an unnamed question. A submitted Question SHALL contain at least one non-empty textual field or one valid image. The system SHALL preserve existing Course, Chapter, and Tag relationships.

A Question SHALL contain no more than five images. Each submitted image SHALL be at most 5 MB, SHALL be opened and verified as a real image by the server, and SHALL have a verified JPEG, PNG, or WEBP format. Filename extensions and browser MIME declarations alone SHALL NOT determine acceptance.

#### Scenario: Owner creates text-only, image-only, and mixed questions

- **GIVEN** an authenticated user owns a chapter
- **WHEN** the user submits a valid text-only question, a valid image-only question, or a valid question with text and multiple valid images
- **THEN** the system creates the Question in that chapter
- **AND THEN** it persists every accepted image in display order when images were submitted.

##### Example: accepted content combinations

| Submitted title/content | Submitted valid images | Stored result |
| --- | --- | --- |
| `Median` / `Find the median` | none | text-only Question |
| empty / empty | one PNG | image-only Question with unnamed fallback title |
| `Integration` / `Solve part b` | two JPEG files | Question with text and two images |

#### Scenario: Invalid image submission changes nothing

- **GIVEN** an authenticated user owns a chapter
- **WHEN** the user submits more than five images, an image larger than 5 MB, a corrupt image, or a verified format other than JPEG, PNG, or WEBP
- **THEN** the system returns a form error
- **AND THEN** it creates no QuestionImage from that submission.

### Requirement: Private question image storage and delivery

The system SHALL store QuestionImage objects in a private storage location that is separate from the public profile-avatar storage. The system SHALL use the existing R2 credentials and endpoint for production private image storage while using a dedicated private R2 bucket. The system SHALL NOT change the existing public avatar bucket, default storage, avatar upload behavior, or avatar display behavior.

A rendered question image SHALL use an application route that verifies the authenticated requester owns the image's Question through its Chapter and Course. The route SHALL stream the original image inline only after ownership validation and SHALL NOT expose a direct storage or R2 URL in HTML. Unauthenticated users and users who do not own the Question SHALL NOT receive image content, even when they know an image id, filename, or historical URL.

#### Scenario: Owner reads an image through the protected route

- **GIVEN** an authenticated user owns a Question with a stored WEBP image
- **WHEN** the user opens that image from the Question detail page
- **THEN** the protected route returns the WEBP content inline
- **AND THEN** the page source contains the protected application route instead of a storage URL.

#### Scenario: A non-owner cannot read a private image

- **GIVEN** one user owns a QuestionImage and another authenticated user knows its identifier
- **WHEN** the other user requests its protected image route
- **THEN** the system returns no image content.

### Requirement: Independent image retention and deletion

The system SHALL display a Question's images as distortion-free thumbnails with a protected original-image link. An owner editing only textual Question fields SHALL retain every existing image. The owner SHALL be able to delete exactly one image at a time, and deleting one image SHALL NOT delete the Question or its remaining images. The system SHALL remove the backing private-storage object after a successful committed deletion of its QuestionImage or parent Question.

#### Scenario: Text-only edit retains all images

- **GIVEN** an owner has a Question with two stored images
- **WHEN** the owner edits the title, content, error reason, or tags without selecting a new image
- **THEN** the Question retains the same two images.

#### Scenario: Owner deletes one image

- **GIVEN** an owner has a Question with three stored images
- **WHEN** the owner deletes the middle image
- **THEN** the Question retains the first and third images
- **AND THEN** the deleted image is unavailable from the protected route.

### Requirement: Cumulative private redo attempts

The system SHALL let a Question owner create multiple Attempt records for the same Question. Each Attempt SHALL record its Question, the creating user, attempted time, correct or incorrect result, optional confidence selected from unfamiliar, ordinary, or familiar, optional note, and created time. Each create action SHALL add a new record and SHALL NOT overwrite an earlier Attempt.

The Question detail page SHALL display each stored Attempt's attempted date, correctness, confidence when present, and note when present in reverse attempted-time order. The Question owner SHALL be able to edit or delete only that owner's Attempt.

#### Scenario: Three retries retain all history

- **GIVEN** an owner has a Question with no Attempt records
- **WHEN** the owner creates three attempts with different results and notes
- **THEN** the Question detail page displays all three records
- **AND THEN** the oldest stored record remains unchanged.

#### Scenario: Another account cannot manage a redo attempt

- **GIVEN** one user owns a Question and an Attempt on that Question
- **WHEN** a different authenticated user requests the Question, creates an Attempt, edits the Attempt, or deletes the Attempt
- **THEN** the system does not disclose or change the Question or Attempt.

### Requirement: Owner-scoped question lifecycle

The system SHALL provide Question detail, edit, and delete actions for the course owner. Every Question, QuestionImage, and Attempt lookup outside Django Admin SHALL constrain ownership through `Question.chapter.course.owner`. Attempts SHALL also constrain their stored user to the authenticated owner. The Question detail page SHALL link from the existing course detail list without removing that list.

#### Scenario: Owner opens and deletes a question

- **GIVEN** an authenticated user owns a Question in a personal Course
- **WHEN** the user opens the Question detail page and submits its delete action
- **THEN** the system displays the Question before deletion and removes its related images and attempts after deletion.

#### Scenario: Guest cannot access question management

- **GIVEN** a Question exists for an authenticated course owner
- **WHEN** a guest requests any Question detail, edit, delete, image, or Attempt management route
- **THEN** the system does not disclose Question data or private image content.
