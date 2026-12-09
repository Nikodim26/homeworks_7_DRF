from rest_framework.permissions import BasePermission


class IsModerator(BasePermission):

    def has_permission(self, request, view):
        return bool(
            request.user and request.user.is_authenticated and request.user.groups.filter(name='Модераторы').exists())


class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user or request.user.is_superuser


class IsOwnerOrSuperuser(BasePermission):
    """Полный CRUD на пользователей — только супер или сам пользователь."""
    
    def has_permission(self, request, view):
        user = request.user
        if getattr(view, 'action', None) == 'list':
            return bool(user and user.is_authenticated and user.is_superuser)
        return bool(user and user.is_authenticated)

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