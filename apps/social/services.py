from django.db.models import Q

from .models import FriendRequest, Friendship, StudyBuddyActivity, StudyBuddyVisit


def friendships_for(user):
    return Friendship.objects.filter(
        Q(first_user=user) | Q(second_user=user)
    ).select_related("first_user__profile", "second_user__profile")


def get_friendship_for_member(user, friendship_id):
    return friendships_for(user).get(pk=friendship_id)


def mark_study_buddies_viewed(user):
    return StudyBuddyVisit.objects.update_or_create(user=user)[0]


def has_study_buddy_attention(user):
    if FriendRequest.objects.filter(recipient=user).exists():
        return True
    visit = StudyBuddyVisit.objects.filter(user=user).only("viewed_at").first()
    activities = StudyBuddyActivity.objects.filter(
        friendship__in=friendships_for(user)
    ).exclude(sender=user)
    if visit:
        activities = activities.filter(created_at__gt=visit.viewed_at)
    return activities.exists()
