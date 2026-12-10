from rest_framework import viewsets

from users.models import Payment
from .models import Course, Lesson
from .serializers import CourseSerializer, LessonSerializer
from .permissions import IsCourseBuyerOrSuperuser, IsLessonBuyerOrSuperuser


class CoursesViewSet(viewsets.ModelViewSet):
    serializer_class = CourseSerializer
    permission_classes = [IsCourseBuyerOrSuperuser]

    def get_queryset(self):
        qs = Course.objects.all()
        user = self.request.user

        if not user.is_authenticated:
            return qs.none()

        if user.is_superuser:
            return qs

        from .permissions import is_moderator
        if is_moderator(user):
            return qs

        paid_course_ids = Payment.objects.filter(
            user=user,
            paid_course__isnull=False
        ).values_list('paid_course_id', flat=True)

        return qs.filter(id__in=paid_course_ids)


class LessonViewSet(viewsets.ModelViewSet):
    serializer_class = LessonSerializer
    permission_classes = [IsLessonBuyerOrSuperuser]

    def get_queryset(self):
        qs = Lesson.objects.all()
        user = self.request.user

        if not user.is_authenticated:
            return qs.none()

        if user.is_superuser:
            return qs

        from .permissions import is_moderator
        if is_moderator(user):
            return qs

        course_ids = Payment.objects.filter(
            user=user,
            paid_course__isnull=False
        ).values_list('paid_course_id', flat=True)

        lesson_ids = Payment.objects.filter(
            user=user,
            paid_lesson__isnull=False
        ).values_list('paid_lesson_id', flat=True)

        return qs.filter(course_id__in=course_ids) | qs.filter(id__in=lesson_ids)
