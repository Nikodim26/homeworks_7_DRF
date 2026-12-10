from rest_framework.permissions import BasePermission

class IsOwnerOrSuperuser(BasePermission):
    """CRUD на пользователей — только супер или сам пользователь."""

    def has_permission(self, request, view):
        user = request.user
        if getattr(view, 'action', None) == 'list':
            return user and user.is_authenticated and user.is_superuser
        return user and user.is_authenticated

    def has_object_permission(self, request, view, obj):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        return obj == user or user.is_superuser


class IsPaymentOwnerOrSuperuser(BasePermission):
    """CRUD на платежи — только супер или владелец платежа."""

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if getattr(view, 'action', None) == 'list':
            return user.is_superuser
        return True

    def has_object_permission(self, request, view, obj):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        return obj.user == user or user.is_superuser
