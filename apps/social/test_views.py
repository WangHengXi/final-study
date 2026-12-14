from django.contrib.auth import get_user_model
from django.contrib.staticfiles import finders
from django.test import TestCase
from django.templatetags.static import static
from django.urls import reverse

from apps.social.models import FriendRequest, Friendship, StudyBuddyActivity


class StudyBuddyViewTests(TestCase):
    def setUp(self):
        self.lin = get_user_model().objects.create_user(username="lin", password="password")
        self.wangcc = get_user_model().objects.create_user(username="wangcc", password="password")
        self.mei = get_user_model().objects.create_user(username="mei", password="password")
        self.url = reverse("social:study-buddies")

    def test_user_searches_and_sends_an_invitation(self):
        self.client.force_login(self.lin)

        response = self.client.get(self.url, {"username": "@wangcc"})

        self.assertContains(response, "@wangcc")
        response = self.client.post(
            self.url,
            {"action": "invite", "username": "@wangcc"},
            follow=True,
        )

        self.assertTrue(
            FriendRequest.objects.filter(sender=self.lin, recipient=self.wangcc).exists()
        )
        self.assertContains(response, "邀請已送出")

    def test_account_name_change_keeps_existing_friendship_and_uses_new_search_name(self):
        friendship = Friendship.create_between(self.lin, self.wangcc)
        StudyBuddyActivity.objects.create(
            friendship=friendship,
            sender=self.wangcc,
            activity_type="started_studying",
        )
        self.wangcc.username = "wang-study"
        self.wangcc.save(update_fields=["username"])
        self.client.force_login(self.lin)

        response = self.client.get(self.url, {"username": "@wang-study"})

        self.assertContains(response, "@wang-study")
        self.assertEqual(Friendship.objects.get().pk, friendship.pk)
        self.assertTrue(StudyBuddyActivity.objects.filter(friendship=friendship).exists())

    def test_buddy_pages_load_the_shared_social_stylesheet_and_structure(self):
        friendship = Friendship.create_between(self.lin, self.wangcc)
        self.client.force_login(self.lin)

        buddies_response = self.client.get(self.url)
        activity_response = self.client.get(
            reverse("social:buddy-activity", args=[friendship.pk])
        )

        stylesheet_url = static("social/study_buddies.css")
        self.assertIsNotNone(finders.find("social/study_buddies.css"))
        for response in (buddies_response, activity_response):
            self.assertContains(response, f'href="{stylesheet_url}"')
            self.assertNotContains(response, "<style>")
            self.assertContains(response, 'class="study-buddies-page"')

        self.assertContains(buddies_response, 'id="buddy-username"')
        self.assertContains(buddies_response, "尋找讀書夥伴")
        self.assertContains(activity_response, "我開始讀書了")
        self.assertContains(activity_response, "提醒你該讀書囉")
        self.assertContains(activity_response, "我完成一段讀書時間了")

    def test_invalid_and_duplicate_invitations_do_not_create_records(self):
        self.client.force_login(self.lin)

        for username in ("", "@missing", "@lin"):
            response = self.client.post(
                self.url,
                {"action": "invite", "username": username},
                follow=True,
            )
            self.assertContains(response, "無法送出邀請")
        self.assertEqual(FriendRequest.objects.count(), 0)

        FriendRequest.objects.create(sender=self.lin, recipient=self.wangcc)
        response = self.client.post(
            self.url,
            {"action": "invite", "username": "@wangcc"},
            follow=True,
        )
        self.assertEqual(FriendRequest.objects.count(), 1)
        self.assertContains(response, "無法送出邀請")

        Friendship.create_between(self.lin, self.wangcc)
        response = self.client.post(
            self.url,
            {"action": "invite", "username": "@wangcc"},
            follow=True,
        )
        self.assertEqual(FriendRequest.objects.count(), 1)
        self.assertContains(response, "無法送出邀請")

    def test_recipient_accepts_invitation_and_both_users_see_friendship(self):
        invitation = FriendRequest.objects.create(sender=self.lin, recipient=self.wangcc)
        self.client.force_login(self.wangcc)

        response = self.client.post(
            self.url,
            {"action": "accept", "request_id": invitation.pk},
            follow=True,
        )

        self.assertEqual(FriendRequest.objects.count(), 0)
        friendship = Friendship.objects.get()
        self.assertContains(response, "@lin")

        self.client.force_login(self.lin)
        response = self.client.get(self.url)
        self.assertContains(response, "@wangcc")
        self.assertContains(response, str(friendship.pk))

    def test_third_party_cannot_accept_invitation(self):
        invitation = FriendRequest.objects.create(sender=self.lin, recipient=self.wangcc)
        self.client.force_login(self.mei)

        response = self.client.post(
            self.url,
            {"action": "accept", "request_id": invitation.pk},
            follow=True,
        )

        self.assertTrue(FriendRequest.objects.filter(pk=invitation.pk).exists())
        self.assertFalse(Friendship.objects.exists())
        self.assertNotContains(response, "lin 邀請 wangcc")

    def test_buddies_exchange_fixed_activities_in_reverse_order(self):
        friendship = Friendship.create_between(self.lin, self.wangcc)
        url = reverse("social:buddy-activity", args=[friendship.pk])
        self.client.force_login(self.lin)

        response = self.client.post(
            url, {"activity_type": "started_studying"}, follow=True
        )

        self.assertContains(response, "我開始讀書了")
        self.assertTrue(
            StudyBuddyActivity.objects.filter(
                friendship=friendship,
                sender=self.lin,
                activity_type="started_studying",
            ).exists()
        )
        StudyBuddyActivity.objects.create(
            friendship=friendship,
            sender=self.wangcc,
            activity_type="completed_study_block",
        )
        response = self.client.get(url)
        self.assertLess(
            response.content.find("我完成一段讀書時間了".encode()),
            response.content.rfind("我開始讀書了".encode()),
        )
        self.assertNotContains(response, 'name="message"')

    def test_non_member_cannot_read_or_post_to_activity_page(self):
        friendship = Friendship.create_between(self.lin, self.wangcc)
        url = reverse("social:buddy-activity", args=[friendship.pk])
        self.client.force_login(self.mei)

        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)
        response = self.client.post(url, {"activity_type": "study_reminder"})
        self.assertEqual(response.status_code, 404)
        self.assertFalse(StudyBuddyActivity.objects.exists())
