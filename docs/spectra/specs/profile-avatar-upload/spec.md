# profile-avatar-upload Specification

## Purpose

Profile avatar upload lets a StudyTrack user manage one optional personal image while preserving a text-avatar fallback. It validates actual image data and persists uploaded media locally during development or in Cloudflare R2 for production.

## Requirements

### Requirement: Owner-managed optional profile avatar

The system SHALL store at most one optional avatar image for each UserProfile. An authenticated owner SHALL manage that avatar only from `/profile/edit/`, where the page SHALL render a current-avatar preview before the existing profile fields. Without an avatar, the preview SHALL render the existing themed circular text avatar using the first character of `display_name`, or `username` when `display_name` is empty. With an avatar, the preview SHALL render that image as a circular avatar. The owner SHALL be able to upload an avatar when none exists, replace it when one exists, and remove it when one exists. The system SHALL NOT implement human review, content moderation, AI image recognition, public profile lookup, friendship, chat, or avatar upload during signup.

#### Scenario: User uploads a first avatar

- **GIVEN** an authenticated user has no avatar
- **WHEN** the user submits a valid avatar from `/profile/edit/`
- **THEN** the system saves the avatar for that UserProfile
- **AND** redirects to `/profile/`
- **AND** the profile renders the saved avatar image instead of the text fallback.

#### Scenario: User replaces an avatar

- **GIVEN** an authenticated user has an existing avatar
- **WHEN** the user submits a new valid avatar from `/profile/edit/`
- **THEN** the system saves the new avatar for that UserProfile
- **AND** removes the obsolete stored avatar object after the profile save commits.

#### Scenario: User removes an avatar

- **GIVEN** an authenticated user has an existing avatar
- **WHEN** the user submits the remove-avatar control without a replacement image
- **THEN** the system clears the avatar field and removes the obsolete stored object after the profile save commits
- **AND** `/profile/` renders the themed text fallback.


<!-- @trace
source: avatar-upload
updated: 2026-11-27
code:
  - config/urls.py
  - staticfiles/final-study/css/home.397e936b1d05.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - apps/accounts/models.py
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/navbar.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/course-list.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/staticfiles.json
  - config/settings/base.py
  - staticfiles/core/studytrack-theme.css.gz
  - apps/core/templates/core/profile.html
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - apps/accounts/tests.py
  - apps/core/static/core/navbar.css
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/final-study/css/home.css
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/css/home.03d85e45020a.css
  - staticfiles/final-study/js/course-list.js
  - uv.lock
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/facebook/js/fbconnect.js
  - config/settings/dev.py
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/core/navbar.js
  - staticfiles/core/navbar.f40942726a84.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - apps/core/templates/core/profile_edit.html
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - apps/core/views.py
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - apps/accounts/forms.py
  - apps/core/context_processors.py
  - staticfiles/core/navbar.f40942726a84.css
  - pyproject.toml
  - staticfiles/core/navbar.js.gz
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - .env.example
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/core/studytrack-theme.css
tests:
  - apps/core/test_navigation.py
  - apps/core/test_profile.py
  - apps/core/test_media_settings.py
-->

---
### Requirement: Decoded avatar image validation

The system SHALL accept an avatar only when Pillow can decode and verify its uploaded bytes as JPEG, PNG, or WEBP. The system SHALL reject an avatar whose uploaded size exceeds 10 MiB, whose bytes cannot be decoded as an image, or whose decoded format is not JPEG, PNG, or WEBP. Acceptance SHALL NOT rely solely on filename extension, client MIME type, or the browser file picker. On validation failure, the system SHALL preserve the previously saved avatar and show a readable form error.

#### Scenario: Supported decoded image is accepted

- **GIVEN** an authenticated user selects a readable PNG image that is 10 MiB or smaller
- **WHEN** the user submits `/profile/edit/`
- **THEN** the system accepts the avatar regardless of its filename extension
- **AND** persists the image for that user.

##### Example: file-size boundary

| Uploaded decoded PNG size | Expected result |
| --- | --- |
| 10 MiB | accepted |
| 10 MiB + 1 byte | rejected |

#### Scenario: Invalid or unsupported image is rejected

- **GIVEN** an authenticated user has an existing avatar
- **WHEN** the user submits unreadable bytes, a decoded GIF image, or an image larger than 10 MiB
- **THEN** the system rejects the submission with a readable validation error
- **AND** retains the existing avatar.


<!-- @trace
source: avatar-upload
updated: 2026-11-27
code:
  - config/urls.py
  - staticfiles/final-study/css/home.397e936b1d05.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - apps/accounts/models.py
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/navbar.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/course-list.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/staticfiles.json
  - config/settings/base.py
  - staticfiles/core/studytrack-theme.css.gz
  - apps/core/templates/core/profile.html
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - apps/accounts/tests.py
  - apps/core/static/core/navbar.css
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/final-study/css/home.css
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/css/home.03d85e45020a.css
  - staticfiles/final-study/js/course-list.js
  - uv.lock
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/facebook/js/fbconnect.js
  - config/settings/dev.py
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/core/navbar.js
  - staticfiles/core/navbar.f40942726a84.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - apps/core/templates/core/profile_edit.html
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - apps/core/views.py
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - apps/accounts/forms.py
  - apps/core/context_processors.py
  - staticfiles/core/navbar.f40942726a84.css
  - pyproject.toml
  - staticfiles/core/navbar.js.gz
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - .env.example
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/core/studytrack-theme.css
tests:
  - apps/core/test_navigation.py
  - apps/core/test_profile.py
  - apps/core/test_media_settings.py
-->

---
### Requirement: Avatar persistence and versioned public rendering

The system SHALL preserve a saved avatar when a profile-edit submission has neither an `avatar` file in `request.FILES` nor the remove-avatar control selected. A selected new avatar SHALL replace the saved avatar, and a selected remove-avatar control without a new file SHALL clear it. The profile page, edit preview, and authenticated navbar SHALL render the same URL for a saved avatar; that URL SHALL begin with `R2_PUBLIC_BASE_URL` in R2 mode and include a storage-name-derived version parameter. When a storage write or saved-avatar URL resolution fails, the system SHALL log the exception, preserve the existing saved avatar where applicable, and render a readable error instead of silently treating the avatar as absent.

#### Scenario: Updating only bio preserves saved avatar

- **GIVEN** an authenticated user has a saved avatar
- **WHEN** the user updates only `bio` from `/profile/edit/` without a new file or remove-avatar selection
- **THEN** the UserProfile retains the same avatar storage name and stored object
- **AND** `/profile/`, `/profile/edit/`, and the authenticated navbar render that saved avatar rather than a text fallback.

#### Scenario: Replacing avatar refreshes every rendered URL

- **GIVEN** an authenticated user has a saved avatar
- **WHEN** the user replaces it with a valid new image
- **THEN** the system stores a new R2 object and deletes the obsolete object after commit
- **AND** `/profile/`, `/profile/edit/`, and the authenticated navbar render the same new versioned public URL.

#### Scenario: Avatar storage failure is visible

- **GIVEN** an authenticated user has a saved avatar
- **WHEN** an attempted avatar replacement fails in storage
- **THEN** the response shows a readable avatar error and server logs include the storage exception
- **AND** the existing avatar remains saved.


<!-- @trace
source: avatar-upload
updated: 2026-11-27
code:
  - config/urls.py
  - staticfiles/final-study/css/home.397e936b1d05.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - apps/accounts/models.py
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/navbar.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/course-list.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/staticfiles.json
  - config/settings/base.py
  - staticfiles/core/studytrack-theme.css.gz
  - apps/core/templates/core/profile.html
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - apps/accounts/tests.py
  - apps/core/static/core/navbar.css
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/final-study/css/home.css
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/css/home.03d85e45020a.css
  - staticfiles/final-study/js/course-list.js
  - uv.lock
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/facebook/js/fbconnect.js
  - config/settings/dev.py
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/core/navbar.js
  - staticfiles/core/navbar.f40942726a84.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - apps/core/templates/core/profile_edit.html
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - apps/core/views.py
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - apps/accounts/forms.py
  - apps/core/context_processors.py
  - staticfiles/core/navbar.f40942726a84.css
  - pyproject.toml
  - staticfiles/core/navbar.js.gz
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - .env.example
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/core/studytrack-theme.css
tests:
  - apps/core/test_navigation.py
  - apps/core/test_profile.py
  - apps/core/test_media_settings.py
-->

---
### Requirement: Environment-specific durable avatar storage

The system SHALL use local Django media storage with `MEDIA_ROOT` and `MEDIA_URL` when `R2_MEDIA_ENABLED` is false or absent. When `R2_MEDIA_ENABLED` is true, the system SHALL use Cloudflare R2 through an S3-compatible Django storage backend configured exclusively from `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_BUCKET_NAME`, `R2_ENDPOINT_URL`, and `R2_PUBLIC_BASE_URL`. In R2 mode, every named setting SHALL be present and valid before Django starts, and avatar URLs SHALL use the configured public base URL. The system SHALL NOT serve mutable avatar media through WhiteNoise static-file storage.

#### Scenario: Local development stores media locally

- **GIVEN** `R2_MEDIA_ENABLED` is absent or false
- **WHEN** a developer uploads a valid avatar
- **THEN** Django stores the file beneath `MEDIA_ROOT`
- **AND** the returned avatar URL begins with `MEDIA_URL`.

#### Scenario: Production R2 configuration is incomplete

- **GIVEN** `R2_MEDIA_ENABLED` is true and one required R2 setting is absent
- **WHEN** Django loads settings
- **THEN** settings initialization fails with a configuration error
- **AND** the system does not write avatar media to local disk.

#### Scenario: Production R2 configuration produces public avatar URLs

- **GIVEN** `R2_MEDIA_ENABLED` is true with all required R2 settings
- **WHEN** an avatar URL is resolved
- **THEN** the URL begins with `R2_PUBLIC_BASE_URL`
- **AND** no R2 credential appears in the URL or rendered template.


<!-- @trace
source: avatar-upload
updated: 2026-11-27
code:
  - config/urls.py
  - staticfiles/final-study/css/home.397e936b1d05.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - apps/accounts/models.py
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/navbar.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/course-list.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/staticfiles.json
  - config/settings/base.py
  - staticfiles/core/studytrack-theme.css.gz
  - apps/core/templates/core/profile.html
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - apps/accounts/tests.py
  - apps/core/static/core/navbar.css
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/final-study/css/home.css
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/css/home.03d85e45020a.css
  - staticfiles/final-study/js/course-list.js
  - uv.lock
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/facebook/js/fbconnect.js
  - config/settings/dev.py
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/core/navbar.js
  - staticfiles/core/navbar.f40942726a84.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - apps/core/templates/core/profile_edit.html
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - apps/core/views.py
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - apps/accounts/forms.py
  - apps/core/context_processors.py
  - staticfiles/core/navbar.f40942726a84.css
  - pyproject.toml
  - staticfiles/core/navbar.js.gz
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - .env.example
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/core/studytrack-theme.css
tests:
  - apps/core/test_navigation.py
  - apps/core/test_profile.py
  - apps/core/test_media_settings.py
-->

---
### Requirement: Shared circular avatar presentation

The system SHALL render a saved avatar in the self profile, profile-edit preview, and authenticated shared account control. Each image presentation SHALL use a circular container and `object-fit: cover` so the source image is cropped without distortion. When no saved avatar is available, each location SHALL render the existing themed text avatar instead. The avatar field SHALL remain suitable for a future friend basic-profile presentation without adding any public profile route in this change.

#### Scenario: Uploaded avatar is shared across profile surfaces

- **GIVEN** an authenticated user has a saved avatar
- **WHEN** the user views `/profile/`, `/profile/edit/`, and an authenticated page with the shared navbar
- **THEN** each location renders the same avatar image URL in its own circular presentation.

#### Scenario: Missing avatar uses the text fallback everywhere

- **GIVEN** an authenticated user has no saved avatar
- **WHEN** the user views `/profile/`, `/profile/edit/`, and an authenticated page with the shared navbar
- **THEN** each location renders the user's existing text fallback
- **AND** no empty or broken image element is rendered.

<!-- @trace
source: avatar-upload
updated: 2026-11-27
code:
  - config/urls.py
  - staticfiles/final-study/css/home.397e936b1d05.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css
  - apps/accounts/models.py
  - apps/core/templates/core/includes/navbar.html
  - staticfiles/core/navbar.b3d2e1ac1757.css
  - staticfiles/core/navbar.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css
  - staticfiles/final-study/css/course-list.665fc8c21769.css
  - staticfiles/final-study/css/course-list.css
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css.gz
  - staticfiles/staticfiles.json
  - config/settings/base.py
  - staticfiles/core/studytrack-theme.css.gz
  - apps/core/templates/core/profile.html
  - staticfiles/core/studytrack-theme.1548516580d0.css.gz
  - staticfiles/final-study/css/study-calendar.css.gz
  - apps/accounts/tests.py
  - apps/core/static/core/navbar.css
  - staticfiles/core/navbar.47270de3b015.css
  - staticfiles/final-study/css/home.css
  - staticfiles/core/navbar.css
  - staticfiles/final-study/css/study-calendar.d1c52399f567.css
  - staticfiles/final-study/css/home.03d85e45020a.css
  - staticfiles/final-study/js/course-list.js
  - uv.lock
  - media/profile-avatars/1/38b8d671924b4de498547ab636e6026a.jpg
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css
  - staticfiles/final-study/css/home.ecd173c0dd65.css
  - staticfiles/facebook/js/fbconnect.js
  - config/settings/dev.py
  - staticfiles/final-study/js/course-list.js.gz
  - staticfiles/final-study/css/course-list.css.gz
  - staticfiles/core/navbar.476a11706574.js
  - staticfiles/core/navbar.js
  - staticfiles/core/navbar.f40942726a84.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js
  - apps/accounts/migrations/0003_userprofile_avatar.py
  - staticfiles/final-study/css/home.5717c0c9a34a.css.gz
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js.gz
  - staticfiles/core/navbar.476a11706574.js.gz
  - staticfiles/final-study/css/home.css.gz
  - staticfiles/core/navbar.0ee8b3a3f164.css.gz
  - staticfiles/final-study/css/home.6d88c3e6e35b.css
  - apps/core/templates/core/profile_edit.html
  - staticfiles/core/navbar.47270de3b015.css.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css.gz
  - staticfiles/core/studytrack-theme.1548516580d0.css
  - staticfiles/core/navbar.b3d2e1ac1757.css.gz
  - staticfiles/final-study/css/home.70d5095283a4.css
  - staticfiles/final-study/css/home.70d5095283a4.css.gz
  - staticfiles/core/navbar.bb3ede49cf4d.css.gz
  - staticfiles/core/studytrack-theme.a05ee7da02a5.css.gz
  - apps/core/views.py
  - staticfiles/final-study/css/home.6d88c3e6e35b.css.gz
  - staticfiles/final-study/css/course-list.665fc8c21769.css.gz
  - staticfiles/final-study/css/home.397e936b1d05.css.gz
  - apps/accounts/forms.py
  - apps/core/context_processors.py
  - staticfiles/core/navbar.f40942726a84.css
  - pyproject.toml
  - staticfiles/core/navbar.js.gz
  - staticfiles/final-study/css/home.03d85e45020a.css.gz
  - staticfiles/final-study/css/home.ecd173c0dd65.css.gz
  - staticfiles/final-study/css/study-calendar.07c717a9d373.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css
  - staticfiles/final-study/css/study-calendar.css
  - staticfiles/final-study/css/study-calendar.f4e9877f5c9b.css.gz
  - staticfiles/final-study/css/study-calendar.ace1e748b3f7.css.gz
  - staticfiles/final-study/css/home.5717c0c9a34a.css
  - .env.example
  - staticfiles/facebook/js/fbconnect.js.gz
  - staticfiles/final-study/js/course-list.f6e433f1b9fb.js.gz
  - staticfiles/core/studytrack-theme.13dbf3fcf9b6.css
  - staticfiles/facebook/js/fbconnect.7274cde18d11.js
  - staticfiles/core/studytrack-theme.css
tests:
  - apps/core/test_navigation.py
  - apps/core/test_profile.py
  - apps/core/test_media_settings.py
-->