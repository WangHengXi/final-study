from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase

from apps.social.models import FriendRequest, Friendship, StudyBuddyActivity, StudyBuddyVisit
from apps.social.services import get_friendship_for_member, has_study_buddy_attention, mark_study_buddies_viewed


class FriendshipModelTests(TestCase):
    def setUp(self):
        self.lin = get_user_model().objects.create_user(username="lin")
        self.wangcc = get_user_model().objects.create_user(username="wangcc")
        self.mei = get_user_model().objects.create_user(username="mei")

    def test_friend_request_rejects_self_invitation(self):
        invitation = FriendRequest(sender=self.lin, recipient=self.lin)

        with self.assertRaises(ValidationError):
            invitation.full_clean()

    def test_friendship_normalizes_members_and_prevents_reversed_duplicate(self):
        friendship = Friendship.create_between(self.wangcc, self.lin)

        self.assertEqual(friendship.members, (self.lin, self.wangcc))

        duplicate = Friendship(first_user=self.wangcc, second_user=self.lin)
        with self.assertRaises(ValidationError):
            duplicate.full_clean()

    def test_friend_request_persists_sender_recipient_and_created_time(self):
        invitation = FriendRequest.objects.create(sender=self.lin, recipient=self.wangcc)

        self.assertEqual(invitation.sender, self.lin)
        self.assertEqual(invitation.recipient, self.wangcc)
        self.assertIsNotNone(invitation.created_at)

    def test_activity_accepts_only_fixed_types_and_orders_newest_first(self):
        friendship = Friendship.create_between(self.lin, self.wangcc)
        reminder = StudyBuddyActivity.objects.create(
            friendship=friendship,
            sender=self.lin,
            activity_type=StudyBuddyActivity.ActivityType.STUDY_REMINDER,
        )
        completed = StudyBuddyActivity.objects.create(
            friendship=friendship,
            sender=self.wangcc,
            activity_type=StudyBuddyActivity.ActivityType.COMPLETED_STUDY_BLOCK,
        )

        self.assertEqual(
            list(StudyBuddyActivity.objects.all()),
            [completed, reminder],
        )
        self.assertEqual(completed.label, "我完成一段讀書時間了")

        invalid = StudyBuddyActivity(
            friendship=friendship,
            sender=self.lin,
            activity_type="hello world",
        )
        with self.assertRaises(ValidationError):
            invalid.full_clean()

    def test_activity_sender_must_belong_to_its_friendship(self):
        friendship = Friendship.create_between(self.lin, self.wangcc)
        activity = StudyBuddyActivity(
            friendship=friendship,
            sender=self.mei,
            activity_type=StudyBuddyActivity.ActivityType.STARTED_STUDYING,
        )

        with self.assertRaises(ValidationError):
            activity.full_clean()

    def test_friendship_lookup_does_not_disclose_another_users_relationship(self):
        friendship = Friendship.create_between(self.lin, self.wangcc)

        self.assertEqual(get_friendship_for_member(self.lin, friendship.pk), friendship)
        with self.assertRaises(Friendship.DoesNotExist):
            get_friendship_for_member(self.mei, friendship.pk)

    def test_received_invitation_and_later_buddy_activity_create_attention(self):
        self.assertFalse(has_study_buddy_attention(self.wangcc))
        FriendRequest.objects.create(sender=self.lin, recipient=self.wangcc)
        self.assertTrue(has_study_buddy_attention(self.wangcc))

        FriendRequest.objects.all().delete()
        friendship = Friendship.create_between(self.lin, self.wangcc)
        mark_study_buddies_viewed(self.wangcc)
        StudyBuddyActivity.objects.create(
            friendship=friendship,
            sender=self.lin,
            activity_type=StudyBuddyActivity.ActivityType.STARTED_STUDYING,
        )
        self.assertTrue(has_study_buddy_attention(self.wangcc))
        self.assertFalse(has_study_buddy_attention(self.lin))

    def test_view_mark_clears_current_attention_until_a_later_activity(self):
        friendship = Friendship.create_between(self.lin, self.wangcc)
        StudyBuddyActivity.objects.create(
            friendship=friendship,
            sender=self.lin,
            activity_type=StudyBuddyActivity.ActivityType.STUDY_REMINDER,
        )
        mark_study_buddies_viewed(self.wangcc)

        self.assertFalse(has_study_buddy_attention(self.wangcc))
        self.assertIsNotNone(StudyBuddyVisit.objects.get(user=self.wangcc).viewed_at)
