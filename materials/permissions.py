from rest_framework.permissions import BasePermission
from users.models import Payment


def is_moderator(user):
    return user.groups.filter(name='Модераторы').exists()


class IsCourseBuyerOrSuperuser(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        if user.is_superuser:
            return True

        if is_moderator(user):
            return request.method in ('GET', 'PUT', 'PATCH')

        return True

    def has_object_permission(self, request, view, obj):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        if user.is_superuser or (is_moderator(user) and request.method in ('GET', 'PUT', 'PATCH')):
            return True

        return Payment.objects.filter(user=user, paid_course=obj).exists()


class IsLessonBuyerOrSuperuser(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        if user.is_superuser:
            return True

        if is_moderator(user):
            return request.method in ('GET', 'PUT', 'PATCH')

        return True

    def has_object_permission(self, request, view, obj):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        if user.is_superuser or (is_moderator(user) and request.method in ('GET', 'PUT', 'PATCH')):
            return True

        course_paid = Payment.objects.filter(user=user, paid_course=obj.course).exists()
        lesson_paid = Payment.objects.filter(user=user, paid_lesson=obj).exists()
        return course_paid or lesson_paid
