from calendar import Calendar
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone as datetime_timezone
import logging
import mimetypes

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import BooleanField, Count, Exists, OuterRef, Q, Subquery, Sum
from django.http import FileResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views import View

from .analytics import build_review_analytics
from .course_list_cache import get_cached_course_payload, invalidate_course_list
from .models import ActiveStudyTimer, Attempt, Chapter, Course, CourseSetting, Question, QuestionImage, StudyRecord, StudyTask
from .forms import AttemptForm, CourseSettingForm, QuestionForm, StudyTaskForm, StudyTimerStartForm
from .review import get_due_review_questions


logger = logging.getLogger(__name__)


def format_focus_duration(seconds):
    hours, remainder = divmod(seconds, 60 * 60)
    minutes = remainder // 60
    if hours:
        return f"{hours} 小時 {minutes} 分鐘"
    return f"{minutes} 分鐘"


class JsonLoginRequiredMixin(LoginRequiredMixin):
    def handle_no_permission(self):
        return JsonResponse(
            {"error": "authentication_required"},
            status=401,
        )


class StudyTimerView(LoginRequiredMixin, View):
    template_name = "learning/study_timer.html"

    def get(self, request):
        active_timer = (
            ActiveStudyTimer.objects.filter(owner=request.user)
            .select_related("course")
            .first()
        )
        if active_timer:
            advance_pomodoro_timer(active_timer, timezone.now())
        awaiting_continue = bool(
            active_timer
            and active_timer.mode == ActiveStudyTimer.Mode.POMODORO
            and active_timer.phase == ActiveStudyTimer.Phase.BREAK
            and timer_break_is_complete(active_timer, timezone.now())
        )
        form = StudyTimerStartForm(owner=request.user)
        return render(
            request,
            self.template_name,
            {
                "form": form,
                "has_courses": form.fields["course"].queryset.exists(),
                "active_timer": active_timer,
                "awaiting_continue": awaiting_continue,
            },
        )


class StudyTimerStartView(LoginRequiredMixin, View):
    def post(self, request):
        active_timer = ActiveStudyTimer.objects.filter(owner=request.user).first()
        if active_timer:
            return redirect("learning:study-timer")

        form = StudyTimerStartForm(request.POST, owner=request.user)
        if form.is_valid():
            timer = ActiveStudyTimer.objects.create(
                owner=request.user,
                course=form.cleaned_data["course"],
                mode=form.cleaned_data["mode"],
                phase=ActiveStudyTimer.Phase.FOCUS,
                focus_minutes=form.cleaned_data["focus_minutes"],
                break_minutes=form.cleaned_data["break_minutes"],
            )
            return redirect("learning:study-timer")

        return render(
            request,
            StudyTimerView.template_name,
            {
                "form": form,
                "has_courses": form.fields["course"].queryset.exists(),
                "active_timer": None,
            },
            status=400,
        )


def advance_pomodoro_timer(timer, now):
    """Persist all Pomodoro phase transitions that elapsed before ``now``."""
    if timer.mode != ActiveStudyTimer.Mode.POMODORO:
        return timer

    minutes = timer.focus_minutes if timer.phase == ActiveStudyTimer.Phase.FOCUS else timer.break_minutes
    if not minutes:
        return timer
    phase_seconds = minutes * 60
    elapsed_seconds = max(0, int((now - timer.phase_started_at).total_seconds()))
    if timer.phase == ActiveStudyTimer.Phase.FOCUS and elapsed_seconds >= phase_seconds:
        timer.accumulated_focus_seconds += phase_seconds
        timer.phase = ActiveStudyTimer.Phase.BREAK
        timer.phase_started_at += timedelta(seconds=phase_seconds)

    timer.save(update_fields=["phase", "phase_started_at", "accumulated_focus_seconds", "updated_at"])
    return timer


def timer_break_is_complete(timer, now):
    return (
        timer.mode == ActiveStudyTimer.Mode.POMODORO
        and timer.phase == ActiveStudyTimer.Phase.BREAK
        and timer.break_minutes
        and now >= timer.phase_started_at + timedelta(minutes=timer.break_minutes)
    )


def timer_focus_seconds(timer, now):
    elapsed_seconds = max(0, int((now - timer.phase_started_at).total_seconds()))
    if timer.mode == ActiveStudyTimer.Mode.COUNT_UP:
        return timer.accumulated_focus_seconds + elapsed_seconds
    if timer.phase == ActiveStudyTimer.Phase.FOCUS:
        return timer.accumulated_focus_seconds + min(elapsed_seconds, timer.focus_minutes * 60)
    return timer.accumulated_focus_seconds


class StudyTimerStopView(LoginRequiredMixin, View):
    def post(self, request):
        with transaction.atomic():
            timer = ActiveStudyTimer.objects.select_for_update().filter(owner=request.user).first()
            if not timer:
                return redirect("learning:study-timer")
            now = timezone.now()
            advance_pomodoro_timer(timer, now)
            StudyRecord.objects.create(
                owner=request.user,
                course=timer.course,
                mode=timer.mode,
                started_at=timer.created_at,
                ended_at=now,
                focus_seconds=timer_focus_seconds(timer, now),
            )
            timer.delete()
        messages.success(request, "讀書時間已儲存，可以到讀書回顧查看本月統計。")
        return redirect("learning:study-timer")


class StudyTimerContinueView(LoginRequiredMixin, View):
    def post(self, request):
        with transaction.atomic():
            timer = ActiveStudyTimer.objects.select_for_update().filter(owner=request.user).first()
            if not timer:
                return redirect("learning:study-timer")
            now = timezone.now()
            timer.phase = ActiveStudyTimer.Phase.FOCUS
            timer.phase_started_at = now
            timer.save(update_fields=["phase", "phase_started_at", "updated_at"])
        messages.success(request, "休息結束，開始下一輪讀書。")
        return redirect("learning:study-timer")


class StudyTimerDiscardView(LoginRequiredMixin, View):
    def post(self, request):
        deleted, _ = ActiveStudyTimer.objects.filter(owner=request.user).delete()
        if deleted:
            messages.info(request, "已放棄這段計時，沒有儲存讀書紀錄。")
        return redirect("learning:study-timer")


class StudyTimeReviewView(LoginRequiredMixin, View):
    template_name = "learning/study_time_review.html"

    def get_month_start(self, value):
        try:
            if len(value) != 7 or value[4] != "-":
                raise ValueError
            return datetime.strptime(value, "%Y-%m").replace(tzinfo=datetime_timezone.utc)
        except (TypeError, ValueError):
            now = timezone.now()
            return datetime(now.year, now.month, 1, tzinfo=datetime_timezone.utc)

    def get(self, request):
        month_start = self.get_month_start(request.GET.get("month"))
        if month_start.month == 12:
            next_month = month_start.replace(year=month_start.year + 1, month=1)
        else:
            next_month = month_start.replace(month=month_start.month + 1)
        totals = (
            StudyRecord.objects.filter(
                owner=request.user,
                ended_at__gte=month_start,
                ended_at__lt=next_month,
            )
            .values("course__name")
            .annotate(focus_seconds=Sum("focus_seconds"))
            .order_by("course__name")
        )
        course_totals = [
            {
                "course_name": row["course__name"] or "已刪除課程",
                "focus_seconds": row["focus_seconds"],
                "focus_duration": format_focus_duration(row["focus_seconds"]),
            }
            for row in totals
        ]
        total_focus_seconds = sum(row["focus_seconds"] for row in course_totals)
        return render(
            request,
            self.template_name,
            {
                "display_month": month_start,
                "total_focus_seconds": total_focus_seconds,
                "total_focus_duration": format_focus_duration(total_focus_seconds),
                "course_totals": course_totals,
            },
        )


class CourseListView(LoginRequiredMixin, View):
    def get(self, request):
        keyword = request.GET.get("q", "").strip()

        context = {
            "keyword": keyword,
        }

        return render(
            request,
            "learning/course_list.html",
            context,
        )


class StudyCalendarView(LoginRequiredMixin, View):
    template_name = "learning/study_calendar.html"

    def get_display_month(self, month_value):
        if month_value:
            try:
                if len(month_value) != 7 or month_value[4] != "-":
                    raise ValueError
                return datetime.strptime(month_value, "%Y-%m").date().replace(
                    day=1
                )
            except (TypeError, ValueError):
                pass
        return date.today().replace(day=1)

    def get(self, request):
        today = date.today()
        display_month = self.get_display_month(request.GET.get("month"))
        next_month = (display_month.replace(day=28) + timedelta(days=4)).replace(
            day=1
        )
        previous_month = (display_month - timedelta(days=1)).replace(day=1)
        tasks = StudyTask.objects.filter(
            owner=request.user,
            scheduled_date__gte=display_month,
            scheduled_date__lt=next_month,
        ).select_related("course")
        tasks_by_date = defaultdict(list)
        for task in tasks:
            tasks_by_date[task.scheduled_date].append(task)

        calendar_weeks = []
        for week in Calendar(firstweekday=6).monthdatescalendar(
            display_month.year,
            display_month.month,
        ):
            calendar_weeks.append(
                [
                    {
                        "date": day,
                        "is_current_month": day.month == display_month.month,
                        "is_today": day == today,
                        "tasks": tasks_by_date[day],
                    }
                    for day in week
                ]
            )

        return render(
            request,
            self.template_name,
            {
                "display_month": display_month,
                "previous_month": previous_month,
                "next_month": next_month,
                "calendar_weeks": calendar_weeks,
                "today": today,
            },
        )


class StudyTaskCreateView(LoginRequiredMixin, View):
    template_name = "learning/study_task_form.html"

    def get_initial(self, request):
        date_value = request.GET.get("date")
        if date_value:
            try:
                return {"scheduled_date": date.fromisoformat(date_value)}
            except ValueError:
                pass
        return {"scheduled_date": date.today()}

    def get(self, request):
        return render(
            request,
            self.template_name,
            {
                "form": StudyTaskForm(
                    owner=request.user,
                    initial=self.get_initial(request),
                ),
                "form_title": "新增事項",
            },
        )

    def post(self, request):
        form = StudyTaskForm(request.POST, owner=request.user)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            recurrence_dates = form.get_recurrence_dates()
            if recurrence_dates:
                tasks = [
                    StudyTask(
                        owner=request.user,
                        scheduled_date=scheduled_date,
                        title=task.title,
                        category=task.category,
                        course=task.course,
                        notes=task.notes,
                    )
                    for scheduled_date in recurrence_dates
                ]
                with transaction.atomic():
                    StudyTask.objects.bulk_create(tasks)
            else:
                task.save()
            return self.redirect_to_task_month(task)

        return render(
            request,
            self.template_name,
            {"form": form, "form_title": "新增事項"},
            status=400,
        )

    def redirect_to_task_month(self, task):
        calendar_url = reverse("learning:study-calendar")
        return redirect(
            f"{calendar_url}?month={task.scheduled_date.strftime('%Y-%m')}"
        )


class StudyTaskEditView(StudyTaskCreateView):
    def get_task(self, request, task_id):
        return get_object_or_404(
            StudyTask,
            id=task_id,
            owner=request.user,
        )

    def get(self, request, task_id):
        task = self.get_task(request, task_id)
        return render(
            request,
            self.template_name,
            {
                "form": StudyTaskForm(owner=request.user, instance=task),
                "form_title": "編輯事項",
                "task": task,
            },
        )

    def post(self, request, task_id):
        task = self.get_task(request, task_id)
        form = StudyTaskForm(
            request.POST,
            owner=request.user,
            instance=task,
        )
        if form.is_valid():
            task = form.save()
            return self.redirect_to_task_month(task)

        return render(
            request,
            self.template_name,
            {
                "form": form,
                "form_title": "編輯事項",
                "task": task,
            },
            status=400,
        )


class StudyTaskActionMixin:
    def get_task(self, request, task_id):
        return get_object_or_404(
            StudyTask,
            id=task_id,
            owner=request.user,
        )

    def redirect_to_task_month(self, task):
        calendar_url = reverse("learning:study-calendar")
        return redirect(
            f"{calendar_url}?month={task.scheduled_date.strftime('%Y-%m')}"
        )

    def redirect_after_toggle(self, request, task):
        if request.POST.get("return_to") == "overview":
            return redirect("core:overview")
        return self.redirect_to_task_month(task)


class StudyTaskToggleView(LoginRequiredMixin, StudyTaskActionMixin, View):
    def wants_json(self, request):
        return "application/json" in request.headers.get("Accept", "")

    def handle_no_permission(self):
        if self.wants_json(self.request):
            return JsonResponse({"error": "authentication_required"}, status=401)
        return super().handle_no_permission()

    def post(self, request, task_id):
        task = self.get_task(request, task_id)
        task.is_completed = not task.is_completed
        task.save(update_fields=["is_completed", "updated_at"])
        if self.wants_json(request):
            return JsonResponse({"id": task.id, "is_completed": task.is_completed})
        return self.redirect_after_toggle(request, task)


class StudyTaskDeleteView(LoginRequiredMixin, StudyTaskActionMixin, View):
    def wants_json(self, request):
        return "application/json" in request.headers.get("Accept", "")

    def handle_no_permission(self):
        if self.wants_json(self.request):
            return JsonResponse({"error": "authentication_required"}, status=401)
        return super().handle_no_permission()

    def post(self, request, task_id):
        task = self.get_task(request, task_id)
        response = self.redirect_to_task_month(task)
        task_id = task.id
        task.delete()
        if self.wants_json(request):
            return JsonResponse({"id": task_id})
        return response


class CourseDataView(JsonLoginRequiredMixin, View):
    page_size = 10

    def get(self, request):
        keyword = request.GET.get("q", "").strip()
        page_text = request.GET.get("page", "1")

        try:
            page_number = int(page_text)
        except (TypeError, ValueError):
            return JsonResponse({"error": "invalid_page"}, status=400)

        if page_number < 1:
            return JsonResponse({"error": "invalid_page"}, status=400)

        payload = get_cached_course_payload(
            user_id=request.user.id,
            keyword=keyword,
            page=page_number,
            loader=lambda: self.build_payload(
                request,
                keyword,
                page_number,
            ),
        )

        return JsonResponse(payload)

    def build_payload(self, request, keyword, page_number):
        latest_attempts = Attempt.objects.filter(
            question__chapter__course=OuterRef("pk"),
            user=request.user,
        ).order_by("-attempted_at", "-created_at")
        courses = Course.objects.filter(
            owner=request.user,
        ).select_related("owner", "owner__profile").annotate(
            chapter_count=Count("chapters", distinct=True),
            question_count=Count("chapters__questions", distinct=True),
            has_learning_setting=Exists(
                CourseSetting.objects.filter(course=OuterRef("pk"))
            ),
            attempt_count=Count(
                "chapters__questions__attempts",
                filter=Q(chapters__questions__attempts__user=request.user),
                distinct=True,
            ),
            last_attempted_at=Subquery(latest_attempts.values("attempted_at")[:1]),
            last_attempt_is_correct=Subquery(
                latest_attempts.values("is_correct")[:1],
                output_field=BooleanField(),
            ),
        ).order_by("-created_at")

        if keyword:
            courses = courses.filter(name__icontains=keyword)

        page = Paginator(courses, self.page_size).get_page(page_number)
        items = []
        for course in page.object_list:
            profile = getattr(course.owner, "profile", None)
            owner_display_name = (
                profile.display_name
                if profile and profile.display_name
                else course.owner.username
            )
            items.append(
                {
                    "id": course.id,
                    "name": course.name,
                    "code": course.code,
                    "owner_display_name": owner_display_name,
                    "detail_url": reverse(
                        "learning:course-detail",
                        args=[course.id],
                    ),
                    "chapter_count": course.chapter_count,
                    "question_count": course.question_count,
                    "has_learning_setting": course.has_learning_setting,
                    "attempt_count": course.attempt_count,
                    "last_attempted_at": course.last_attempted_at,
                    "last_attempt_is_correct": course.last_attempt_is_correct,
                }
            )

        return {
            "items": items,
            "page": page.number,
            "page_size": self.page_size,
            "total_count": page.paginator.count,
            "total_pages": page.paginator.num_pages,
        }


class CourseDetailView(LoginRequiredMixin, View):
    def get(self, request, course_id):
        course = get_object_or_404(
            Course.objects.select_related(
                "learning_setting",
                "owner",
                "owner__profile",
            ).prefetch_related(
                "chapters",
                "chapters__questions__tags",
            ),
            id=course_id,
            owner=request.user,
        )

        return render(
            request,
            "learning/course_detail.html",
            {"course": course},
        )


class CourseOwnerMixin:
    def get_course(self, request, course_id):
        return get_object_or_404(Course, id=course_id, owner=request.user)


class CourseDeleteConfirmView(LoginRequiredMixin, CourseOwnerMixin, View):
    template_name = "learning/course_delete_confirm.html"

    def get(self, request, course_id):
        return render(request, self.template_name, {"course": self.get_course(request, course_id)})


class CourseDeleteView(LoginRequiredMixin, CourseOwnerMixin, View):
    def post(self, request, course_id):
        course = self.get_course(request, course_id)
        course.delete()
        return redirect("learning:course-list")

class CourseCreateView(LoginRequiredMixin, View):
    template_name = "learning/course_form.html"

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        name = request.POST.get("name", "").strip()
        code = request.POST.get("code", "").strip()

        context = {
            "name": name,
            "code": code,
        }

        if not name or not code:
            context["error"] = "請填寫課程名稱與課程代碼。"
            return render(
                request,
                self.template_name,
                context,
                status=400,
            )

        if len(name) > 100 or len(code) > 12:
            context["error"] = "課程名稱最多 100 字，課程代碼最多 12 字。"
            return render(
                request,
                self.template_name,
                context,
                status=400,
            )

        if Course.objects.filter(
            owner=request.user,
            code=code,
        ).exists():
            context["error"] = "你的課程中已經有這個代碼，請改用其他代碼。"
            return render(
                request,
                self.template_name,
                context,
                status=400,
            )

        course = Course.objects.create(
            name=name,
            code=code,
            owner=request.user,
        )
        invalidate_course_list(request.user.id)

        return redirect(
            "learning:course-detail",
            course_id=course.id,
        )

class ChapterCreateView(LoginRequiredMixin, View):
    def post(self, request, course_id):
        # 只能在自己建立的課程中新增章節
        course = get_object_or_404(
            Course,
            id=course_id,
            owner=request.user,
        )

        name = request.POST.get("name", "").strip()
        order_text = request.POST.get("order", "").strip()

        error = ""

        if not name:
            error = "請填寫章節名稱。"
        elif len(name) > 100:
            error = "章節名稱最多 100 個字元。"

        try:
            order = int(order_text)
            if not 1 <= order <= 32767:
                error = error or "章節順序請填寫 1～32767 的整數。"
        except ValueError:
            order = None
            error = error or "章節順序請填寫整數。"

        if error:
            return render(
                request,
                "learning/course_detail.html",
                {
                    "course": course,
                    "chapter_error": error,
                    "chapter_name": name,
                    "chapter_order": order_text,
                },
                status=400,
            )

        Chapter.objects.create(
            course=course,
            name=name,
            order=order,
        )

        return redirect(
            "learning:course-detail",
            course_id=course.id,
        )

def save_question_images(question, uploads):
    created_images = []
    try:
        first_sort_order = question.images.count()
        for offset, upload in enumerate(uploads):
            created_images.append(
                QuestionImage.objects.create(
                    question=question,
                    image=upload,
                    sort_order=first_sort_order + offset,
                )
            )
    except Exception:
        for question_image in created_images:
            storage = question_image.image.storage
            image_name = question_image.image.name
            question_image.delete()
            if image_name:
                try:
                    storage.delete(image_name)
                except Exception:
                    logger.exception("Could not clean up private question image %s", image_name)
        raise


class QuestionOwnerMixin:
    def get_question(self, request, question_id):
        return get_object_or_404(
            Question.objects.select_related("chapter", "chapter__course").prefetch_related(
                "tags", "images", "attempts"
            ),
            id=question_id,
            chapter__course__owner=request.user,
        )


class QuestionCreateView(LoginRequiredMixin, View):
    template_name = "learning/question_form.html"

    def get_chapter(self, request, chapter_id):
        return get_object_or_404(
            Chapter.objects.select_related("course"),
            id=chapter_id,
            course__owner=request.user,
        )

    def get(self, request, chapter_id):
        chapter = self.get_chapter(request, chapter_id)

        return render(
            request,
            self.template_name,
            {
                "chapter": chapter,
                "form": QuestionForm(),
            },
        )

    def post(self, request, chapter_id):
        chapter = self.get_chapter(request, chapter_id)
        form = QuestionForm(request.POST, request.FILES)

        if form.is_valid():
            try:
                with transaction.atomic():
                    question = form.save(commit=False)
                    question.chapter = chapter
                    question.save()
                    form.save_m2m()
                    save_question_images(question, form.cleaned_data["images"])
            except Exception:
                logger.exception("Could not save question images for chapter %s", chapter.pk)
                form.add_error("images", "目前無法儲存題目圖片，請稍後再試。")
            else:
                return redirect("learning:question-detail", question_id=question.id)

        return render(
            request,
            self.template_name,
            {
                "chapter": chapter,
                "form": form,
            },
            status=400,
        )


class QuestionDetailView(LoginRequiredMixin, QuestionOwnerMixin, View):
    template_name = "learning/question_detail.html"

    def get(self, request, question_id):
        return render(
            request,
            self.template_name,
            {"question": self.get_question(request, question_id)},
        )


class QuestionImageView(LoginRequiredMixin, View):
    def get(self, request, image_id):
        question_image = get_object_or_404(
            QuestionImage.objects.select_related("question__chapter__course"),
            id=image_id,
            question__chapter__course__owner=request.user,
        )
        content_type, _ = mimetypes.guess_type(question_image.image.name)
        return FileResponse(
            question_image.image.open("rb"),
            content_type=content_type or "application/octet-stream",
        )


class QuestionImageDeleteView(LoginRequiredMixin, QuestionOwnerMixin, View):
    def post(self, request, question_id, image_id):
        question = self.get_question(request, question_id)
        question_image = get_object_or_404(
            QuestionImage,
            id=image_id,
            question=question,
        )
        question_image.delete()
        return redirect("learning:question-detail", question_id=question.id)


class AttemptOwnerMixin(QuestionOwnerMixin):
    def get_attempt(self, request, question_id, attempt_id):
        question = self.get_question(request, question_id)
        attempt = get_object_or_404(
            Attempt,
            id=attempt_id,
            question=question,
            user=request.user,
        )
        return question, attempt


class AttemptCreateView(LoginRequiredMixin, QuestionOwnerMixin, View):
    template_name = "learning/attempt_form.html"

    def get(self, request, question_id):
        question = self.get_question(request, question_id)
        return render(
            request,
            self.template_name,
            {"question": question, "form": AttemptForm(), "form_title": "新增重做紀錄"},
        )

    def post(self, request, question_id):
        question = self.get_question(request, question_id)
        form = AttemptForm(request.POST)
        if form.is_valid():
            attempt = form.save(commit=False)
            attempt.question = question
            attempt.user = request.user
            attempt.save()
            return redirect("learning:question-detail", question_id=question.id)
        return render(
            request,
            self.template_name,
            {"question": question, "form": form, "form_title": "新增重做紀錄"},
            status=400,
        )


class AttemptUpdateView(LoginRequiredMixin, AttemptOwnerMixin, View):
    template_name = "learning/attempt_form.html"

    def get(self, request, question_id, attempt_id):
        question, attempt = self.get_attempt(request, question_id, attempt_id)
        return render(
            request,
            self.template_name,
            {
                "question": question,
                "attempt": attempt,
                "form": AttemptForm(instance=attempt),
                "form_title": "編輯重做紀錄",
            },
        )

    def post(self, request, question_id, attempt_id):
        question, attempt = self.get_attempt(request, question_id, attempt_id)
        form = AttemptForm(request.POST, instance=attempt)
        if form.is_valid():
            form.save()
            return redirect("learning:question-detail", question_id=question.id)
        return render(
            request,
            self.template_name,
            {
                "question": question,
                "attempt": attempt,
                "form": form,
                "form_title": "編輯重做紀錄",
            },
            status=400,
        )


class AttemptDeleteView(LoginRequiredMixin, AttemptOwnerMixin, View):
    def post(self, request, question_id, attempt_id):
        question, attempt = self.get_attempt(request, question_id, attempt_id)
        attempt.delete()
        return redirect("learning:question-detail", question_id=question.id)


class ReviewView(LoginRequiredMixin, View):
    template_name = "learning/review.html"
    summary_key = "due_review_summary"

    def get_queue(self, request):
        return get_due_review_questions(request.user)

    def get_summary(self, request):
        return request.session.get(
            self.summary_key,
            {"completed": 0, "correct": 0, "incorrect": 0},
        )

    def render_review(self, request, form=None, status=200):
        queue = self.get_queue(request)
        question = queue[0] if queue else None
        return render(
            request,
            self.template_name,
            {
                "question": question,
                "form": form or AttemptForm(),
                "summary": self.get_summary(request),
            },
            status=status,
        )

    def get(self, request):
        return self.render_review(request)

    def post(self, request):
        queue = self.get_queue(request)
        question_id = request.POST.get("question_id")
        question = next((item for item in queue if str(item.id) == question_id), None)
        if question is None:
            return redirect("learning:review")

        form = AttemptForm(request.POST)
        if not form.is_valid():
            return render(
                request,
                self.template_name,
                {
                    "question": question,
                    "form": form,
                    "summary": self.get_summary(request),
                },
                status=400,
            )

        attempt = form.save(commit=False)
        attempt.question = question
        attempt.user = request.user
        attempt.save()
        summary = self.get_summary(request)
        summary["completed"] += 1
        if attempt.is_correct:
            summary["correct"] += 1
        else:
            summary["incorrect"] += 1
        request.session[self.summary_key] = summary
        return redirect("learning:review")


class ReviewAnalyticsView(LoginRequiredMixin, View):
    template_name = "learning/review_analytics.html"

    def get(self, request):
        return render(
            request,
            self.template_name,
            {"analytics": build_review_analytics(request.user)},
        )


class QuestionUpdateView(LoginRequiredMixin, QuestionOwnerMixin, View):
    template_name = "learning/question_form.html"

    def get(self, request, question_id):
        question = self.get_question(request, question_id)
        return render(
            request,
            self.template_name,
            {
                "chapter": question.chapter,
                "question": question,
                "form": QuestionForm(
                    instance=question,
                    existing_image_count=question.images.count(),
                ),
            },
        )

    def post(self, request, question_id):
        question = self.get_question(request, question_id)
        form = QuestionForm(
            request.POST,
            request.FILES,
            instance=question,
            existing_image_count=question.images.count(),
        )

        if form.is_valid():
            try:
                with transaction.atomic():
                    question = form.save()
                    save_question_images(question, form.cleaned_data["images"])
            except Exception:
                logger.exception("Could not update question %s", question.pk)
                form.add_error("images", "目前無法儲存題目圖片，請稍後再試。")
            else:
                return redirect("learning:question-detail", question_id=question.id)

        return render(
            request,
            self.template_name,
            {"chapter": question.chapter, "question": question, "form": form},
            status=400,
        )


class QuestionDeleteView(LoginRequiredMixin, QuestionOwnerMixin, View):
    def post(self, request, question_id):
        question = self.get_question(request, question_id)
        course_id = question.chapter.course_id
        question.delete()
        return redirect("learning:course-detail", course_id=course_id)
class CourseSettingUpdateView(LoginRequiredMixin, View):
    template_name = "learning/course_setting_form.html"

    def get_course(self, request, course_id):
        return get_object_or_404(
            Course,
            id=course_id,
            owner=request.user,
        )

    def get(self, request, course_id):
        course = self.get_course(request, course_id)
        setting = CourseSetting.objects.filter(course=course).first()

        form = CourseSettingForm(instance=setting)

        return render(
            request,
            self.template_name,
            {
                "course": course,
                "form": form,
            },
        )

    def post(self, request, course_id):
        course = self.get_course(request, course_id)
        setting = CourseSetting.objects.filter(course=course).first()

        form = CourseSettingForm(
            request.POST,
            instance=setting,
        )

        if form.is_valid():
            CourseSetting.objects.update_or_create(
                course=course,
                defaults={
                    "target_accuracy": form.cleaned_data["target_accuracy"],
                    "review_interval": form.cleaned_data["review_interval"],
                },
            )

            return redirect(
                "learning:course-detail",
                course_id=course.id,
            )

        return render(
            request,
            self.template_name,
            {
                "course": course,
                "form": form,
            },
            status=400,
        )
