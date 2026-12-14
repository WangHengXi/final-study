# question-images-and-attempts Specification

## Purpose

Private question images and redo attempts let a learner preserve image-based mistakes and review every retry without exposing records to other accounts. The capability protects stored media independently from the public profile-avatar flow.

## Requirements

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


<!-- @trace
source: question-images-and-attempts
updated: 2026-11-29
code:
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/facebook/js/fbconnect.js
  - static/final-study/css/course-list.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - apps/learning/templates/learning/course_detail.html
  - staticfiles/core/studytrack-theme.css
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/home.03d85e45020a.css
  - static/final-study/js/course-list.js
  - staticfiles/final-study/css/course-list.css
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/final-study/css/home.397e936b1d05.css
  - apps/accounts/tests.py
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/learning/templates/learning/attempt_form.html
  - config/settings/dev.py
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - apps/learning/admin.py
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/staticfiles.json
  - apps/accounts/forms.py
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - apps/learning/templates/learning/question_detail.html
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - apps/learning/templates/learning/question_form.html
  - apps/learning/views.py
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/core/navbar.js
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - apps/learning/apps.py
  - apps/learning/templates/learning/course_list.html
  - apps/accounts/models.py
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/core/navbar.js.gz
  - static/final-study/css/study-calendar.css
  - apps/core/views.py
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - apps/learning/models.py
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - apps/learning/urls.py
  - apps/core/context_processors.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/final-study/js/course-list.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - staticfiles/final-study/css/course-list.css.gz
  - apps/learning/signals.py
  - config/settings/base.py
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/final-study/css/home.css
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - .env.example
  - apps/core/templates/core/profile_edit.html
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - apps/core/templates/core/profile.html
  - apps/learning/storage.py
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - staticfiles/final-study/js/course-list.js.gz
  - apps/learning/tests.py
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - uv.lock
  - pyproject.toml
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - apps/core/static/core/navbar.css
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - staticfiles/core/navbar.f40942726a84.css.gz
  - apps/learning/forms.py
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - config/urls.py
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/core/navbar.f40942726a84.css
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/core/navbar.css.gz
tests:
  - apps/core/test_profile.py
  - apps/core/test_navigation.py
  - apps/core/test_visual_theme.py
  - apps/core/test_media_settings.py
-->

---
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


<!-- @trace
source: question-images-and-attempts
updated: 2026-11-29
code:
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/facebook/js/fbconnect.js
  - static/final-study/css/course-list.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - apps/learning/templates/learning/course_detail.html
  - staticfiles/core/studytrack-theme.css
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/home.03d85e45020a.css
  - static/final-study/js/course-list.js
  - staticfiles/final-study/css/course-list.css
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/final-study/css/home.397e936b1d05.css
  - apps/accounts/tests.py
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/learning/templates/learning/attempt_form.html
  - config/settings/dev.py
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - apps/learning/admin.py
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/staticfiles.json
  - apps/accounts/forms.py
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - apps/learning/templates/learning/question_detail.html
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - apps/learning/templates/learning/question_form.html
  - apps/learning/views.py
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/core/navbar.js
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - apps/learning/apps.py
  - apps/learning/templates/learning/course_list.html
  - apps/accounts/models.py
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/core/navbar.js.gz
  - static/final-study/css/study-calendar.css
  - apps/core/views.py
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - apps/learning/models.py
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - apps/learning/urls.py
  - apps/core/context_processors.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/final-study/js/course-list.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - staticfiles/final-study/css/course-list.css.gz
  - apps/learning/signals.py
  - config/settings/base.py
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/final-study/css/home.css
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - .env.example
  - apps/core/templates/core/profile_edit.html
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - apps/core/templates/core/profile.html
  - apps/learning/storage.py
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - staticfiles/final-study/js/course-list.js.gz
  - apps/learning/tests.py
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - uv.lock
  - pyproject.toml
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - apps/core/static/core/navbar.css
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - staticfiles/core/navbar.f40942726a84.css.gz
  - apps/learning/forms.py
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - config/urls.py
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/core/navbar.f40942726a84.css
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/core/navbar.css.gz
tests:
  - apps/core/test_profile.py
  - apps/core/test_navigation.py
  - apps/core/test_visual_theme.py
  - apps/core/test_media_settings.py
-->

---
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


<!-- @trace
source: question-images-and-attempts
updated: 2026-11-29
code:
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/facebook/js/fbconnect.js
  - static/final-study/css/course-list.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - apps/learning/templates/learning/course_detail.html
  - staticfiles/core/studytrack-theme.css
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/home.03d85e45020a.css
  - static/final-study/js/course-list.js
  - staticfiles/final-study/css/course-list.css
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/final-study/css/home.397e936b1d05.css
  - apps/accounts/tests.py
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/learning/templates/learning/attempt_form.html
  - config/settings/dev.py
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - apps/learning/admin.py
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/staticfiles.json
  - apps/accounts/forms.py
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - apps/learning/templates/learning/question_detail.html
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - apps/learning/templates/learning/question_form.html
  - apps/learning/views.py
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/core/navbar.js
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - apps/learning/apps.py
  - apps/learning/templates/learning/course_list.html
  - apps/accounts/models.py
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/core/navbar.js.gz
  - static/final-study/css/study-calendar.css
  - apps/core/views.py
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - apps/learning/models.py
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - apps/learning/urls.py
  - apps/core/context_processors.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/final-study/js/course-list.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - staticfiles/final-study/css/course-list.css.gz
  - apps/learning/signals.py
  - config/settings/base.py
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/final-study/css/home.css
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - .env.example
  - apps/core/templates/core/profile_edit.html
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - apps/core/templates/core/profile.html
  - apps/learning/storage.py
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - staticfiles/final-study/js/course-list.js.gz
  - apps/learning/tests.py
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - uv.lock
  - pyproject.toml
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - apps/core/static/core/navbar.css
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - staticfiles/core/navbar.f40942726a84.css.gz
  - apps/learning/forms.py
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - config/urls.py
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/core/navbar.f40942726a84.css
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/core/navbar.css.gz
tests:
  - apps/core/test_profile.py
  - apps/core/test_navigation.py
  - apps/core/test_visual_theme.py
  - apps/core/test_media_settings.py
-->

---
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


<!-- @trace
source: question-images-and-attempts
updated: 2026-11-29
code:
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/facebook/js/fbconnect.js
  - static/final-study/css/course-list.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - apps/learning/templates/learning/course_detail.html
  - staticfiles/core/studytrack-theme.css
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/home.03d85e45020a.css
  - static/final-study/js/course-list.js
  - staticfiles/final-study/css/course-list.css
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/final-study/css/home.397e936b1d05.css
  - apps/accounts/tests.py
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/learning/templates/learning/attempt_form.html
  - config/settings/dev.py
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - apps/learning/admin.py
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/staticfiles.json
  - apps/accounts/forms.py
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - apps/learning/templates/learning/question_detail.html
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - apps/learning/templates/learning/question_form.html
  - apps/learning/views.py
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/core/navbar.js
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - apps/learning/apps.py
  - apps/learning/templates/learning/course_list.html
  - apps/accounts/models.py
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/core/navbar.js.gz
  - static/final-study/css/study-calendar.css
  - apps/core/views.py
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - apps/learning/models.py
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - apps/learning/urls.py
  - apps/core/context_processors.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/final-study/js/course-list.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - staticfiles/final-study/css/course-list.css.gz
  - apps/learning/signals.py
  - config/settings/base.py
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/final-study/css/home.css
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - .env.example
  - apps/core/templates/core/profile_edit.html
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - apps/core/templates/core/profile.html
  - apps/learning/storage.py
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - staticfiles/final-study/js/course-list.js.gz
  - apps/learning/tests.py
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - uv.lock
  - pyproject.toml
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - apps/core/static/core/navbar.css
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - staticfiles/core/navbar.f40942726a84.css.gz
  - apps/learning/forms.py
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - config/urls.py
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/core/navbar.f40942726a84.css
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/core/navbar.css.gz
tests:
  - apps/core/test_profile.py
  - apps/core/test_navigation.py
  - apps/core/test_visual_theme.py
  - apps/core/test_media_settings.py
-->

---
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

<!-- @trace
source: question-images-and-attempts
updated: 2026-11-29
code:
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/facebook/js/fbconnect.js
  - static/final-study/css/course-list.css
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - apps/learning/templates/learning/course_detail.html
  - staticfiles/core/studytrack-theme.css
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/home.03d85e45020a.css
  - static/final-study/js/course-list.js
  - staticfiles/final-study/css/course-list.css
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/final-study/css/home.397e936b1d05.css
  - apps/accounts/tests.py
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/learning/templates/learning/attempt_form.html
  - config/settings/dev.py
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - apps/learning/admin.py
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/staticfiles.json
  - apps/accounts/forms.py
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - apps/learning/templates/learning/question_detail.html
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - apps/learning/templates/learning/question_form.html
  - apps/learning/views.py
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/core/navbar.js
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - apps/learning/apps.py
  - apps/learning/templates/learning/course_list.html
  - apps/accounts/models.py
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/core/navbar.js.gz
  - static/final-study/css/study-calendar.css
  - apps/core/views.py
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - apps/learning/models.py
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - apps/learning/urls.py
  - apps/core/context_processors.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/final-study/js/course-list.js
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - staticfiles/final-study/css/course-list.css.gz
  - apps/learning/signals.py
  - config/settings/base.py
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/final-study/css/home.css
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - .env.example
  - apps/core/templates/core/profile_edit.html
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - apps/core/templates/core/profile.html
  - apps/learning/storage.py
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - staticfiles/final-study/js/course-list.js.gz
  - apps/learning/tests.py
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - uv.lock
  - pyproject.toml
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - apps/core/static/core/navbar.css
  - staticfiles/final-study/css/study-calendar.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - staticfiles/core/navbar.f40942726a84.css.gz
  - apps/learning/forms.py
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - config/urls.py
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/core/navbar.f40942726a84.css
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/core/navbar.css.gz
tests:
  - apps/core/test_profile.py
  - apps/core/test_navigation.py
  - apps/core/test_visual_theme.py
  - apps/core/test_media_settings.py
-->

---
### Requirement: Continuous creation of private redo attempts

The system SHALL retain the existing Question-detail workflow that lets a Question owner create, edit, and delete only that owner's individual Attempt records. The system SHALL additionally let the authenticated owner create an Attempt through the due-review route for a Question that the due-review queue selected. Each valid due-review submission SHALL create a new independent Attempt with the displayed Question, requesting user, submitted result, optional confidence, optional note, attempted time, and created time; it SHALL NOT overwrite an earlier Attempt.

#### Scenario: Review submission preserves prior retry history

- **GIVEN** a Question owner has two existing Attempt records and the Question is selected by the owner's due-review queue
- **WHEN** the owner submits a valid Attempt through the due-review route
- **THEN** the Question has three Attempt records
- **AND THEN** the original two records retain their stored values.

#### Scenario: Existing single-attempt management remains available

- **GIVEN** a Question owner has an Attempt created through the due-review route
- **WHEN** the owner opens the Question detail page
- **THEN** the page displays that Attempt with the existing history
- **AND THEN** the owner can use the existing individual edit and delete actions for that Attempt.

<!-- @trace
source: adaptive-review-workflow
updated: 2026-11-30
code:
  - apps/learning/templates/learning/study_calendar.html
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/final-study/js/course-list.js
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - apps/core/context_processors.py
  - staticfiles/final-study/css/course-list.5f9c6075e014.css.gz
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - apps/core/templates/core/profile_edit.html
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - apps/learning/templates/learning/course_detail.html
  - staticfiles/final-study/css/home.03d85e45020a.css
  - config/settings/base.py
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - apps/learning/forms.py
  - apps/core/templates/core/profile.html
  - apps/core/tests.py
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/final-study/css/course-list.5f9c6075e014.css
  - config/settings/dev.py
  - apps/learning/views.py
  - staticfiles/core/navbar.js
  - staticfiles/final-study/js/course-list.js.gz
  - config/urls.py
  - staticfiles/core/navbar.f40942726a84.css.gz
  - apps/core/views.py
  - staticfiles/core/navbar.js.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js.gz
  - apps/learning/tests.py
  - staticfiles/final-study/css/home.css
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - apps/core/static/core/navbar.css
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - apps/core/templates/core/dashboard.html
  - apps/learning/templates/learning/course_list.html
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - apps/accounts/tests.py
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - apps/learning/admin.py
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - apps/learning/review.py
  - apps/learning/migrations/0009_alter_question_title_questionimage_attempt.py
  - apps/learning/templates/learning/review.html
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - static/final-study/css/study-calendar.css
  - pyproject.toml
  - static/final-study/css/course-list.css
  - staticfiles/staticfiles.json
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - apps/learning/templates/learning/question_detail.html
  - apps/learning/templates/learning/attempt_form.html
  - apps/learning/signals.py
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/final-study/css/course-list.css
  - staticfiles/core/navbar.47270de3b015.css.gz
  - apps/accounts/models.py
  - staticfiles/core/navbar.f40942726a84.css
  - apps/learning/apps.py
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/core/studytrack-theme.css
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/core/studytrack-theme.css.gz
  - apps/learning/templates/learning/question_form.html
  - apps/learning/models.py
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/core/navbar.css.gz
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - apps/accounts/forms.py
  - apps/learning/storage.py
  - static/final-study/js/course-list.js
  - staticfiles/facebook/js/fbconnect.js
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - .env.example
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/final-study/js/course-list.65a6fa3260f1.js
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/final-study/css/course-list.css.gz
  - apps/learning/urls.py
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/home.397e936b1d05.css
  - staticfiles/final-study/css/study-calendar.78db25b59422.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - uv.lock
  - staticfiles/final-study/css/study-calendar.78db25b59422.css
  - staticfiles/final-study/css/home.5717c0c9a34a.css
tests:
  - apps/core/test_visual_theme.py
  - apps/core/test_media_settings.py
  - apps/core/test_static_assets.py
  - apps/core/test_profile.py
  - apps/core/test_navigation.py
-->