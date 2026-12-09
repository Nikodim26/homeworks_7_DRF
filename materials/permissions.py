from rest_framework.permissions import BasePermission

from users.models import Payment


class IsCourseBuyerOrSuperuser(BasePermission):
    """ KRUD на курсы: супер — всё, обычный пользователь — только купленные. """

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if user.is_superuser:
            return True
        return Payment.objects.filter(user=user, paid_course=obj).exists()


class IsLessonBuyerOrSuperuser(BasePermission):
    """ KRUD на уроки: супер — всё, обычный пользователь — только купленные. """

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        if user.is_superuser:
            return True

        return Payment.objects.filter(user=user, paid_lesson=obj).exists()
