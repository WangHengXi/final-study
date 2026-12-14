## Purpose

Study buddies let authenticated StudyTrack users form consent-based one-to-one friendships and exchange predefined study-status activities. The capability provides lightweight accountability without exposing private learning records or creating a free-form chat channel.

## ADDED Requirements

### Requirement: Search and invite a study buddy

The system SHALL provide an authenticated study-buddies page at `/study-buddies/` where a user can search for another user by an exact `@username` and send that user a study-buddy invitation. The search result SHALL identify the matched user by resolved display name, username, and avatar fallback or saved avatar. The system SHALL NOT create an invitation when the query is blank, does not match a user, matches the requesting user, targets an existing friend, or duplicates an invitation already pending from the requester to the target. The page SHALL show an understandable outcome for each rejected submission without exposing unrelated user data.

#### Scenario: User sends an invitation to an existing account

- **GIVEN** authenticated user `lin` and another user `wangcc` are not study buddies and have no pending invitation from `lin` to `wangcc`
- **WHEN** `lin` searches for `@wangcc` and sends an invitation
- **THEN** the system stores one pending invitation from `lin` to `wangcc`
- **AND** the page confirms that the invitation was sent.

#### Scenario: User cannot invite themself or duplicate a relationship

- **GIVEN** authenticated user `lin` submits either `@lin`, an already accepted buddy, or a user with an existing pending invitation from `lin`
- **WHEN** `lin` sends the invitation form
- **THEN** the system does not create another invitation or friendship
- **AND** the page explains why the action was not completed.

### Requirement: Accept and list study buddies

The study-buddies page SHALL show each pending invitation addressed to the requesting user and offer an acceptance action only to that recipient. Accepting an invitation SHALL create exactly one undirected friendship between the two users and remove or mark the accepted invitation so it no longer appears as pending. The page SHALL show each accepted buddy to both members with the buddy's resolved display name, username, and avatar, and SHALL link each buddy to their shared activity page.

#### Scenario: Recipient accepts an invitation

- **GIVEN** `lin` has sent a pending invitation to `wangcc`
- **WHEN** authenticated user `wangcc` accepts the invitation on `/study-buddies/`
- **THEN** the system creates one friendship between `lin` and `wangcc`
- **AND** both users see the other in their study-buddy list
- **AND** the invitation no longer appears as pending for `wangcc`.

#### Scenario: Another user cannot accept an invitation

- **GIVEN** `lin` has sent a pending invitation to `wangcc`
- **WHEN** a different authenticated user attempts the acceptance action
- **THEN** the system does not create a friendship
- **AND** the response does not disclose the invitation's private details.

### Requirement: Exchange predefined study activities with a buddy

For every accepted friendship, the system SHALL provide an authenticated shared activity page at `/study-buddies/<friendship-id>/` to both and only both friendship members. The page SHALL display the friendship members' resolved display names, usernames, and avatars; three actions labelled `我開始讀書了`, `提醒你該讀書囉`, and `我完成一段讀書時間了`; and the shared activities in reverse chronological order with sender identity and timestamp. Each action SHALL create an activity of its corresponding fixed type. The system SHALL NOT provide a free-text message input or accept arbitrary text as an activity.

#### Scenario: A buddy sends a fixed study activity

- **GIVEN** `lin` and `wangcc` are accepted study buddies
- **WHEN** `lin` activates `我開始讀書了` on their shared activity page
- **THEN** the page records an activity from `lin` with the fixed started-studying type
- **AND** both `lin` and `wangcc` see the activity with `lin` as sender after loading the page.

#### Scenario: Buddy activity history remains ordered and constrained

- **GIVEN** an accepted friendship has a reminder activity followed by a completed-study-block activity
- **WHEN** either friendship member loads the shared activity page
- **THEN** the completed-study-block activity appears before the reminder activity
- **AND** the page contains no free-text message control.

### Requirement: Preserve social and learning-data privacy

The system SHALL authorize every invitation, friendship, and study-buddy activity operation using the authenticated user. A user who is not a member of a friendship SHALL NOT read its shared activity page or create activity on it. Study-buddy pages SHALL NOT render either buddy's courses, chapters, questions, calendar entries, tasks, study duration, learning statistics, or other private learning records.

#### Scenario: Non-member cannot access a shared activity page

- **GIVEN** `lin` and `wangcc` are study buddies and `mei` is not a member of their friendship
- **WHEN** authenticated user `mei` requests their shared activity page
- **THEN** the response denies access without rendering the friendship's activities or either user's private learning records.

### Requirement: Show unread study-buddy attention state

The system SHALL determine whether each authenticated user has pending received invitations or study-buddy activities created by another buddy after that user last viewed the study-buddies page. The system SHALL expose that state to the shared navigation. Opening `/study-buddies/` SHALL clear the requesting user's attention state until a new received invitation or another buddy's later activity exists.

#### Scenario: Receiving a new buddy activity creates attention state

- **GIVEN** `lin` and `wangcc` are study buddies and `wangcc` has viewed `/study-buddies/`
- **WHEN** `lin` records `我開始讀書了` after that view
- **THEN** `wangcc` has study-buddy attention state
- **AND** `lin` does not receive attention state for their own activity.

#### Scenario: Viewing the buddy list clears current attention state

- **GIVEN** `wangcc` has study-buddy attention state from a received invitation or activity
- **WHEN** `wangcc` opens `/study-buddies/`
- **THEN** the shared navigation no longer shows study-buddy attention for `wangcc`
- **AND** a later received invitation or activity creates attention state again.
