from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.db import transaction
from django.http import Http404
from django.shortcuts import redirect, render
from django.views import View

from .models import FriendRequest, Friendship, StudyBuddyActivity
from .services import get_friendship_for_member, friendships_for, mark_study_buddies_viewed


class StudyBuddyView(LoginRequiredMixin, View):
    template_name = "social/study_buddies.html"

    def get(self, request):
        mark_study_buddies_viewed(request.user)
        username = request.GET.get("username", "").strip()
        search_result = self._find_user(username)
        return render(request, self.template_name, self._context(request, username, search_result))

    def post(self, request):
        action = request.POST.get("action")
        if action == "accept":
            return self._accept(request)
        if action != "invite":
            messages.error(request, "無法送出邀請，請重新操作。")
            return redirect("social:study-buddies")

        username = request.POST.get("username", "").strip()
        recipient = self._find_user(username)
        error = self._invitation_error(request.user, recipient)
        if error:
            messages.error(request, f"無法送出邀請：{error}")
            return redirect("social:study-buddies")

        FriendRequest.objects.create(sender=request.user, recipient=recipient)
        messages.success(request, "邀請已送出。")
        return redirect("social:study-buddies")

    def _accept(self, request):
        with transaction.atomic():
            invitation = FriendRequest.objects.filter(
                pk=request.POST.get("request_id"), recipient=request.user
            ).select_for_update().first()
            if invitation is None:
                messages.error(request, "無法處理這個邀請。")
                return redirect("social:study-buddies")
            Friendship.create_between(invitation.sender, invitation.recipient)
            invitation.delete()
        messages.success(request, "你們現在是讀書夥伴了。")
        return redirect("social:study-buddies")

    @staticmethod
    def _find_user(username):
        if not username.startswith("@") or len(username) == 1:
            return None
        return get_user_model().objects.filter(username=username[1:]).first()

    @staticmethod
    def _invitation_error(sender, recipient):
        if recipient is None:
            return "找不到這個帳號。"
        if recipient == sender:
            return "不能邀請自己。"
        if friendships_for(sender).filter(
            Q(first_user=recipient) | Q(second_user=recipient)
        ).exists():
            return "你們已經是讀書夥伴。"
        if FriendRequest.objects.filter(sender=sender, recipient=recipient).exists():
            return "你已經送出過邀請。"
        return ""

    @staticmethod
    def _context(request, username, search_result):
        friendships = friendships_for(request.user)
        return {
            "search_username": username,
            "search_result": search_result,
            "received_requests": FriendRequest.objects.filter(recipient=request.user),
            "friendships": [
                {
                    "friendship": friendship,
                    "buddy": (
                        friendship.second_user
                        if friendship.first_user_id == request.user.id
                        else friendship.first_user
                    ),
                }
                for friendship in friendships
            ],
        }


class BuddyActivityView(LoginRequiredMixin, View):
    template_name = "social/buddy_activity.html"

    def _friendship(self, request, friendship_id):
        try:
            return get_friendship_for_member(request.user, friendship_id)
        except Friendship.DoesNotExist as error:
            raise Http404 from error

    def get(self, request, friendship_id):
        friendship = self._friendship(request, friendship_id)
        return render(
            request,
            self.template_name,
            {"friendship": friendship, "activities": friendship.activities.select_related("sender")},
        )

    def post(self, request, friendship_id):
        friendship = self._friendship(request, friendship_id)
        activity_type = request.POST.get("activity_type")
        if activity_type not in StudyBuddyActivity.ActivityType.values:
            messages.error(request, "無法送出這個讀書動態。")
            return redirect("social:buddy-activity", friendship_id=friendship.pk)
        StudyBuddyActivity.objects.create(
            friendship=friendship,
            sender=request.user,
            activity_type=activity_type,
        )
        return redirect("social:buddy-activity", friendship_id=friendship.pk)
